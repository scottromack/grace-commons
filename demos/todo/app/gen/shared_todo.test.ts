// Note: this is an automatically generated file. Do not edit.
// Generated from library/apps/shared-todo/index.md by tools/grace/gen_tests.py: one test for each row of the tables of runs
// under its Example section, named in plain words, given what stands before, when the call is made, then its answer
// and what stands after. The rules a row rests on are in the comment under its name.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { act, ATOMS, TABLES } from "../app.js";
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
    for (const item of words) {
      const [, w, note] = /^(.+?)(?: \(note: (.+)\))?$/.exec(item)!;
      const id = this.ok(await act(this.s, this.deps(), "add task", await this.session(this.lists.get(list)!.author),
        { "list id": this.lists.get(list)!.id, description: w, ...(note ? { note } : {}) }));
      this.tasks.set(w, { list, id });
    }
  }
  /** a second task of the same words, added while the first (done) stands: the first is then `the first <words>` */
  async again(words: string): Promise<void> {
    const first = this.tasks.get(words)!;
    this.tasks.set(`the first ${words}`, first);
    const id = this.ok(await act(this.s, this.deps(), "add task", await this.session(this.lists.get(first.list)!.author),
      { "list id": this.lists.get(first.list)!.id, description: words }));
    this.tasks.set(words, { list: first.list, id });
  }
  async takesOut(words: string): Promise<void> {
    const t = this.tasks.get(words)!;
    this.ok(await act(this.s, this.deps(), "delete task", await this.session(this.lists.get(t.list)!.author),
      { "list id": this.lists.get(t.list)!.id, "task id": t.id }));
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
  who(actor: string): string { return [...this.people].find(([, p]) => p.actor === actor)![0]; }
  /** the tasks of a read list's answer: each with its place, its words, its note and who checked it off, whose shown name
   *  is the person's own, and a pending task carries none */
  shape(out: any): Read[] {
    return out.tasks.map((t: any) => {
      const done = t.state.tag === "done";
      assert.equal("completedByShownName" in t, done);
      if (done) assert.equal(t.completedByShownName, this.who(t.completedBy.value));
      return { place: t.place, words: t.description, note: t.note.tag === "given" ? t.note.value : null,
        doneBy: done ? this.who(t.completedBy.value) : null };
    });
  }
  /** what the author reads from read list */
  async reads(list: string): Promise<Read[]> {
    const l = this.lists.get(list)!;
    return this.shape(this.ok(await act(this.s, this.deps(), "read list", await this.session(l.author), { "list id": l.id })));
  }
  /** the lists a person reads from read my lists, in the person's order: each with its name, its author, whose shown name is
   *  the author's own, and the count of its pending tasks */
  shapeLists(out: any): string[] {
    return out.map((l: any) => {
      assert.equal(l.authorShownName, this.who(l.author));
      return `${l.name} (by ${this.who(l.author)}, ${l.pendingTaskCount} pending)`;
    });
  }
  async listsOf(person: string): Promise<string[]> {
    return this.shapeLists(this.ok(await act(this.s, this.deps(), "read my lists", await this.session(person), {})));
  }
  /** nothing of the list stands: read list does not know it, and no record of the tasks, their order or the list names it */
  async gone(list: string): Promise<void> {
    const l = this.lists.get(list)!;
    assert.equal(this.refused(await act(this.s, this.deps(), "read list", await this.session(l.author), { "list id": l.id })), "notKnown");
    const ids = [l.id, ...[...this.tasks.values()].filter((t) => t.list === list).map((t) => t.id)];
    const text = JSON.stringify(await this.everything());
    for (const id of ids) assert.ok(!text.includes(`"${id}"`), `${id} still stands`);
  }
  /** the person holds the list's two scopes, author and member, from two grants */
  async authors(person: string, list: string): Promise<void> {
    const rows = (await this.s.readSet(await this.s.snapshot(), ATOMS.Permissions.table, [])).map((g: any) => g.record);
    const mine = rows.filter((g: any) => g.subjectRef === this.people.get(person)!.actor && g.actionScope.startsWith(`${this.list(list)}:`))
      .map((g: any) => g.actionScope).sort();
    assert.deepEqual(mine, [`${this.list(list)}:author`, `${this.list(list)}:member`]);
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

test("given ana is signed in, when ana calls make list with \"home\", then it answers the new list's id and ana's lists read: home (by ana, 0 pending); ana is author and member of home", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "make list", session, { name: "home" });
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.lists.values()].some((l) => l.id === id));
  w.lists.set("home", { id, author: "ana" });
  assert.deepEqual(await w.listsOf("ana"), ["home (by ana, 0 pending)"]);
  await w.authors("ana", "home");
});

test("given ana has the list work, when ana calls make list with \"home\", then it answers the new list's id and ana's lists read: work (by ana, 0 pending), home (by ana, 0 pending)", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.has("ana", "work");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "make list", session, { name: "home" });
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.lists.values()].some((l) => l.id === id));
  w.lists.set("home", { id, author: "ana" });
  assert.deepEqual(await w.listsOf("ana"), ["work (by ana, 0 pending)", "home (by ana, 0 pending)"]);
});

test("given ana is signed in, when ana calls make list with \" \", then it answers invalid-name and nothing changes", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "make list", session, { name: " " });
  assert.equal(w.refused(out), "invalidName");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when ana calls make list with a name one over the cap, then it answers invalid-name and nothing changes", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "make list", session, { name: "x".repeat(1025) });
  assert.equal(w.refused(out), "invalidName");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when ana calls make list with 7, then it answers invalid-request and nothing changes", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "make list", session, { name: 7 });
  assert.equal(w.refused(out), "invalidRequest");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when no one calls make list with \"home\", then it answers invalid and nothing changes", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.person("ana");
  const session = null;
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "make list", session, { name: "home" });
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when ana calls rename list on home with \"house\", then it answers ok and ana's lists read: house (by ana, 0 pending)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "rename list", session, { "list id": w.list("home"), name: "house" });
  w.ok(out);
  assert.deepEqual(await w.listsOf("ana"), ["house (by ana, 0 pending)"]);
});

test("given ana has the list home and ana has the list work, when ana calls rename list on home with \"house\", then it answers ok and ana's lists read: house (by ana, 0 pending), work (by ana, 0 pending)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("ana", "work");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "rename list", session, { "list id": w.list("home"), name: "house" });
  w.ok(out);
  assert.deepEqual(await w.listsOf("ana"), ["house (by ana, 0 pending)", "work (by ana, 0 pending)"]);
});

test("given ana has the list home, when ana calls rename list on home with \" \", then it answers invalid-name and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "rename list", session, { "list id": w.list("home"), name: " " });
  assert.equal(w.refused(out), "invalidName");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when ana calls rename list on home with a name one over the cap, then it answers invalid-name and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "rename list", session, { "list id": w.list("home"), name: "x".repeat(1025) });
  assert.equal(w.refused(out), "invalidName");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is on home, when bo calls rename list on home with \"mine\", then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "rename list", session, { "list id": w.list("home"), name: "mine" });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is signed in, when bo calls rename list on home with \"mine\", then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "rename list", session, { "list id": w.list("home"), name: "mine" });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when no one calls rename list on home with \"mine\", then it answers invalid and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = null;
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "rename list", session, { "list id": w.list("home"), name: "mine" });
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when no one calls rename list on home with 7, then it answers invalid and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = null;
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "rename list", session, { "list id": w.list("home"), name: 7 });
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is signed in, when bo calls rename list on home with 7, then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "rename list", session, { "list id": w.list("home"), name: 7 });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when ana calls rename list on home with 7, then it answers invalid-request and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "rename list", session, { "list id": w.list("home"), name: 7 });
  assert.equal(w.refused(out), "invalidRequest");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home is deleted, when ana calls rename list on home with \"house\", then it answers not-known and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.removes("home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "rename list", session, { "list id": w.list("home"), name: "house" });
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk and eggs, when ana calls delete list on home, then it answers ok and ana's lists read: none; home is gone", async () => {
  // rules: List Operation 8, Operation 9
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "delete list", session, { "list id": w.list("home") });
  w.ok(out);
  assert.deepEqual(await w.listsOf("ana"), []);
  await w.gone("home");
});

test("given ana has the list home, when ana calls delete list on home, then it answers ok and ana's lists read: none; home is gone", async () => {
  // rules: List Operation 8, Operation 9
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "delete list", session, { "list id": w.list("home") });
  w.ok(out);
  assert.deepEqual(await w.listsOf("ana"), []);
  await w.gone("home");
});

test("given ana has the list home and home is deleted, when ana calls delete list on home, then it answers ok and nothing changes", async () => {
  // rules: List Operation 8, Operation 9
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.removes("home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "delete list", session, { "list id": w.list("home") });
  w.ok(out);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is on home, when bo calls delete list on home, then it answers denied and nothing changes", async () => {
  // rules: List Operation 8, Operation 9
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "delete list", session, { "list id": w.list("home") });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is signed in, when bo calls delete list on home, then it answers denied and nothing changes", async () => {
  // rules: List Operation 8, Operation 9
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "delete list", session, { "list id": w.list("home") });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when no one calls delete list on home, then it answers invalid and nothing changes", async () => {
  // rules: List Operation 8, Operation 9
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = null;
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "delete list", session, { "list id": w.list("home") });
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk and eggs, when ana calls read my lists, then it answers the lists: home (by ana, 2 pending) and nothing changes", async () => {
  // rules: Credential Operation 52, List Operation 10, Permissions Operation 26, Permissions Operation 40, Task Operation 28, Task Operation 68
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "read my lists", session, {  });
  assert.deepEqual(w.shapeLists(w.ok(out)), ["home (by ana, 2 pending)"]);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list work and ana has the list home, when ana calls read my lists, then it answers the lists: work (by ana, 0 pending), home (by ana, 0 pending) and nothing changes", async () => {
  // rules: Credential Operation 52, List Operation 10, Permissions Operation 26, Permissions Operation 40, Task Operation 28, Task Operation 68
  const w = await Stand.make();
  await w.has("ana", "work");
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "read my lists", session, {  });
  assert.deepEqual(w.shapeLists(w.ok(out)), ["work (by ana, 0 pending)", "home (by ana, 0 pending)"]);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo has the list work, when ana calls read my lists, then it answers the lists: home (by ana, 0 pending) and nothing changes", async () => {
  // rules: Credential Operation 52, List Operation 10, Permissions Operation 26, Permissions Operation 40, Task Operation 28, Task Operation 68
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("bo", "work");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "read my lists", session, {  });
  assert.deepEqual(w.shapeLists(w.ok(out)), ["home (by ana, 0 pending)"]);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo has the list work and bo is on home, when bo calls read my lists, then it answers the lists: work (by bo, 0 pending), home (by ana, 0 pending) and nothing changes", async () => {
  // rules: Credential Operation 52, List Operation 10, Permissions Operation 26, Permissions Operation 40, Task Operation 28, Task Operation 68
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("bo", "work");
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "read my lists", session, {  });
  assert.deepEqual(w.shapeLists(w.ok(out)), ["work (by bo, 0 pending)", "home (by ana, 0 pending)"]);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk, eggs, bread and jam, bread is done and jam is removed, when ana calls read my lists, then it answers the lists: home (by ana, 2 pending) and nothing changes", async () => {
  // rules: Credential Operation 52, List Operation 10, Permissions Operation 26, Permissions Operation 40, Task Operation 28, Task Operation 68
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs", "bread", "jam"]);
  await w.done("bread");
  await w.takesOut("jam");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "read my lists", session, {  });
  assert.deepEqual(w.shapeLists(w.ok(out)), ["home (by ana, 2 pending)"]);
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when ana calls read my lists, then it answers no lists and nothing changes", async () => {
  // rules: Credential Operation 52, List Operation 10, Permissions Operation 26, Permissions Operation 40, Task Operation 28, Task Operation 68
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "read my lists", session, {  });
  assert.deepEqual(w.shapeLists(w.ok(out)), []);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home is deleted, when ana calls read my lists, then it answers no lists and nothing changes", async () => {
  // rules: Credential Operation 52, List Operation 10, Permissions Operation 26, Permissions Operation 40, Task Operation 28, Task Operation 68
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.removes("home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "read my lists", session, {  });
  assert.deepEqual(w.shapeLists(w.ok(out)), []);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when no one calls read my lists, then it answers invalid and nothing changes", async () => {
  // rules: Credential Operation 52, List Operation 10, Permissions Operation 26, Permissions Operation 40, Task Operation 28, Task Operation 68
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = null;
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "read my lists", session, {  });
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk and eggs, when ana calls read list on home, then it answers the tasks: 1 milk, 2 eggs and nothing changes", async () => {
  // rules: Assignment Operation 25, Bonds Key 21, Due Date Operation 13, Key 24, List Operation 10, Operation 27, Ordering Operation 6, Permissions Operation 26, Permissions Operation 40, Task Operation 28
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "read list", session, { "list id": w.list("home") });
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: null, doneBy: null }, { place: 2, words: "eggs", note: null, doneBy: null }]);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk, eggs and tea and eggs is removed, when ana calls read list on home, then it answers the tasks: 1 milk, 3 tea and nothing changes", async () => {
  // rules: Assignment Operation 25, Bonds Key 21, Due Date Operation 13, Key 24, List Operation 10, Operation 27, Ordering Operation 6, Permissions Operation 26, Permissions Operation 40, Task Operation 28
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs", "tea"]);
  await w.takesOut("eggs");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "read list", session, { "list id": w.list("home") });
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: null, doneBy: null }, { place: 3, words: "tea", note: null, doneBy: null }]);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and eggs and milk is done, when ana calls read list on home, then it answers the tasks: 1 milk (done by ana), 2 eggs and nothing changes", async () => {
  // rules: Assignment Operation 25, Bonds Key 21, Due Date Operation 13, Key 24, List Operation 10, Operation 27, Ordering Operation 6, Permissions Operation 26, Permissions Operation 40, Task Operation 28
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.done("milk");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "read list", session, { "list id": w.list("home") });
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: null, doneBy: "ana" }, { place: 2, words: "eggs", note: null, doneBy: null }]);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and eggs, milk is done and a week and a second have passed, when ana calls read list on home, then it answers the tasks: 2 eggs and nothing changes", async () => {
  // rules: Assignment Operation 25, Bonds Key 21, Due Date Operation 13, Key 24, List Operation 10, Operation 27, Ordering Operation 6, Permissions Operation 26, Permissions Operation 40, Task Operation 28
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.done("milk");
  w.passes();
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "read list", session, { "list id": w.list("home") });
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 2, words: "eggs", note: null, doneBy: null }]);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk (note: the oat kind) and eggs, when ana calls read list on home, then it answers the tasks: 1 milk (note: the oat kind), 2 eggs and nothing changes", async () => {
  // rules: Assignment Operation 25, Bonds Key 21, Due Date Operation 13, Key 24, List Operation 10, Operation 27, Ordering Operation 6, Permissions Operation 26, Permissions Operation 40, Task Operation 28
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk (note: the oat kind)", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "read list", session, { "list id": w.list("home") });
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: "the oat kind", doneBy: null }, { place: 2, words: "eggs", note: null, doneBy: null }]);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and eggs and bo is on home, when bo calls read list on home, then it answers the tasks: 1 milk, 2 eggs and nothing changes", async () => {
  // rules: Assignment Operation 25, Bonds Key 21, Due Date Operation 13, Key 24, List Operation 10, Operation 27, Ordering Operation 6, Permissions Operation 26, Permissions Operation 40, Task Operation 28
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "read list", session, { "list id": w.list("home") });
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: null, doneBy: null }, { place: 2, words: "eggs", note: null, doneBy: null }]);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is signed in, when bo calls read list on home, then it answers denied and nothing changes", async () => {
  // rules: Assignment Operation 25, Bonds Key 21, Due Date Operation 13, Key 24, List Operation 10, Operation 27, Ordering Operation 6, Permissions Operation 26, Permissions Operation 40, Task Operation 28
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "read list", session, { "list id": w.list("home") });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when no one calls read list on home, then it answers invalid and nothing changes", async () => {
  // rules: Assignment Operation 25, Bonds Key 21, Due Date Operation 13, Key 24, List Operation 10, Operation 27, Ordering Operation 6, Permissions Operation 26, Permissions Operation 40, Task Operation 28
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = null;
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "read list", session, { "list id": w.list("home") });
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home is deleted, when ana calls read list on home, then it answers not-known and nothing changes", async () => {
  // rules: Assignment Operation 25, Bonds Key 21, Due Date Operation 13, Key 24, List Operation 10, Operation 27, Ordering Operation 6, Permissions Operation 26, Permissions Operation 40, Task Operation 28
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.removes("home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "read list", session, { "list id": w.list("home") });
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk and eggs, when ana calls edit task on home with milk and \"oat milk\", then it answers ok and home reads 1 oat milk, 2 eggs", async () => {
  // rules: Task Operation 80
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "edit task", session, { "list id": w.list("home"), "task id": w.task("milk"), "new description": "oat milk" });
  w.ok(out);
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "oat milk", note: null, doneBy: null }, { place: 2, words: "eggs", note: null, doneBy: null }]);
});

test("given ana has the list home and home holds milk (note: the oat kind), when ana calls edit task on home with milk and \"milk\" and \"two litres\", then it answers ok and home reads 1 milk (note: two litres)", async () => {
  // rules: Task Operation 80
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk (note: the oat kind)"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "edit task", session, { "list id": w.list("home"), "task id": w.task("milk"), "new description": "milk", "new note": "two litres" });
  w.ok(out);
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: "two litres", doneBy: null }]);
});

test("given ana has the list home and home holds milk (note: the oat kind), when ana calls edit task on home with milk and \"milk\" and \"  \", then it answers ok and home reads 1 milk", async () => {
  // rules: Task Operation 80
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk (note: the oat kind)"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "edit task", session, { "list id": w.list("home"), "task id": w.task("milk"), "new description": "milk", "new note": "  " });
  w.ok(out);
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null }]);
});

test("given ana has the list home and home holds milk (note: the oat kind), when ana calls edit task on home with milk and \"oat milk\", then it answers ok and home reads 1 oat milk", async () => {
  // rules: Task Operation 80
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk (note: the oat kind)"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "edit task", session, { "list id": w.list("home"), "task id": w.task("milk"), "new description": "oat milk" });
  w.ok(out);
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "oat milk", note: null, doneBy: null }]);
});

test("given ana has the list home and home holds milk, when ana calls edit task on home with milk and \" \", then it answers invalid-description and nothing changes", async () => {
  // rules: Task Operation 80
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "edit task", session, { "list id": w.list("home"), "task id": w.task("milk"), "new description": " " });
  assert.equal(w.refused(out), "invalidDescription");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls edit task on home with milk and a description one over the cap, then it answers invalid-description and nothing changes", async () => {
  // rules: Task Operation 80
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "edit task", session, { "list id": w.list("home"), "task id": w.task("milk"), "new description": "x".repeat(1025) });
  assert.equal(w.refused(out), "invalidDescription");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls edit task on home with milk and \"milk\" and a note one over the cap, then it answers invalid-note and nothing changes", async () => {
  // rules: Task Operation 80
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "edit task", session, { "list id": w.list("home"), "task id": w.task("milk"), "new description": "milk", "new note": "x".repeat(4097) });
  assert.equal(w.refused(out), "invalidNote");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk and eggs, when ana calls edit task on home with milk and \"eggs\", then it answers duplicate-active and nothing changes", async () => {
  // rules: Task Operation 80
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "edit task", session, { "list id": w.list("home"), "task id": w.task("milk"), "new description": "eggs" });
  assert.equal(w.refused(out), "duplicateActive");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk and eggs, when ana calls edit task on home with a task no one added and \"x\", then it answers not-known and nothing changes", async () => {
  // rules: Task Operation 80
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "edit task", session, { "list id": w.list("home"), "task id": "no such task", "new description": "x" });
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and bo is on home, when bo calls edit task on home with milk and \"oat milk\", then it answers denied and nothing changes", async () => {
  // rules: Task Operation 80
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "edit task", session, { "list id": w.list("home"), "task id": w.task("milk"), "new description": "oat milk" });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and bo is signed in, when bo calls edit task on home with milk and \"oat milk\", then it answers denied and nothing changes", async () => {
  // rules: Task Operation 80
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "edit task", session, { "list id": w.list("home"), "task id": w.task("milk"), "new description": "oat milk" });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when no one calls edit task on home with milk and \"oat milk\", then it answers invalid and nothing changes", async () => {
  // rules: Task Operation 80
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = null;
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "edit task", session, { "list id": w.list("home"), "task id": w.task("milk"), "new description": "oat milk" });
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and home is deleted, when ana calls edit task on home with milk and \"oat milk\", then it answers not-known and nothing changes", async () => {
  // rules: Task Operation 80
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.removes("home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "edit task", session, { "list id": w.list("home"), "task id": w.task("milk"), "new description": "oat milk" });
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, eggs and bread, when ana calls move task on home with bread and 1, then it answers the place 1 and home reads 1 bread, 2 milk, 3 eggs", async () => {
  // rules: Ordering Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs", "bread"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "move task", session, { "list id": w.list("home"), "task id": w.task("bread"), place: 1 });
  assert.equal(w.ok(out), 1);
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "bread", note: null, doneBy: null }, { place: 2, words: "milk", note: null, doneBy: null }, { place: 3, words: "eggs", note: null, doneBy: null }]);
});

test("given ana has the list home and home holds milk, eggs and bread, when ana calls move task on home with milk and 3, then it answers the place 3 and home reads 1 eggs, 2 bread, 3 milk", async () => {
  // rules: Ordering Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs", "bread"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "move task", session, { "list id": w.list("home"), "task id": w.task("milk"), place: 3 });
  assert.equal(w.ok(out), 3);
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "eggs", note: null, doneBy: null }, { place: 2, words: "bread", note: null, doneBy: null }, { place: 3, words: "milk", note: null, doneBy: null }]);
});

test("given ana has the list home, home holds milk, eggs and tea and eggs is removed, when ana calls move task on home with milk and 3, then it answers the place 3 and home reads 2 tea, 3 milk", async () => {
  // rules: Ordering Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs", "tea"]);
  await w.takesOut("eggs");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "move task", session, { "list id": w.list("home"), "task id": w.task("milk"), place: 3 });
  assert.equal(w.ok(out), 3);
  assert.deepEqual(await w.reads("home"), [{ place: 2, words: "tea", note: null, doneBy: null }, { place: 3, words: "milk", note: null, doneBy: null }]);
});

test("given ana has the list home and home holds milk and eggs, when ana calls move task on home with milk and 3, then it answers invalid-place and nothing changes", async () => {
  // rules: Ordering Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "move task", session, { "list id": w.list("home"), "task id": w.task("milk"), place: 3 });
  assert.equal(w.refused(out), "invalidPlace");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk and eggs, when ana calls move task on home with eggs and 0, then it answers invalid-place and nothing changes", async () => {
  // rules: Ordering Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "move task", session, { "list id": w.list("home"), "task id": w.task("eggs"), place: 0 });
  assert.equal(w.refused(out), "invalidPlace");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and eggs and milk is done, when ana calls move task on home with milk and 1, then it answers not-known and nothing changes", async () => {
  // rules: Ordering Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.done("milk");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "move task", session, { "list id": w.list("home"), "task id": w.task("milk"), place: 1 });
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and eggs, milk is done and a week and a second have passed, when ana calls move task on home with milk and 1, then it answers not-known and nothing changes", async () => {
  // rules: Ordering Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.done("milk");
  w.passes();
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "move task", session, { "list id": w.list("home"), "task id": w.task("milk"), place: 1 });
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk and eggs, when ana calls move task on home with a task no one added and 1, then it answers not-known and nothing changes", async () => {
  // rules: Ordering Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "move task", session, { "list id": w.list("home"), "task id": "no such task", place: 1 });
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and bo is on home, when bo calls move task on home with milk and 1, then it answers denied and nothing changes", async () => {
  // rules: Ordering Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "move task", session, { "list id": w.list("home"), "task id": w.task("milk"), place: 1 });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and bo is signed in, when bo calls move task on home with milk and 1, then it answers denied and nothing changes", async () => {
  // rules: Ordering Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "move task", session, { "list id": w.list("home"), "task id": w.task("milk"), place: 1 });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when no one calls move task on home with milk and 1, then it answers invalid and nothing changes", async () => {
  // rules: Ordering Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = null;
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "move task", session, { "list id": w.list("home"), "task id": w.task("milk"), place: 1 });
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and home is deleted, when ana calls move task on home with milk and 1, then it answers not-known and nothing changes", async () => {
  // rules: Ordering Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.removes("home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "move task", session, { "list id": w.list("home"), "task id": w.task("milk"), place: 1 });
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and eggs and milk is done, when ana calls reopen task on home with milk, then it answers ok and home reads 1 milk, 2 eggs", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.done("milk");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "reopen task", session, { "list id": w.list("home"), "task id": w.task("milk") });
  w.ok(out);
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null }, { place: 2, words: "eggs", note: null, doneBy: null }]);
});

test("given ana has the list home, home holds milk and eggs, bo is on home and milk is done by bo, when ana calls reopen task on home with milk, then it answers ok and home reads 1 milk, 2 eggs", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.joins("bo", "home");
  await w.done("milk", "bo");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "reopen task", session, { "list id": w.list("home"), "task id": w.task("milk") });
  w.ok(out);
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null }, { place: 2, words: "eggs", note: null, doneBy: null }]);
});

test("given ana has the list home, home holds milk and eggs, bo is on home and milk is done, when bo calls reopen task on home with milk, then it answers ok and home reads 1 milk, 2 eggs", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.joins("bo", "home");
  await w.done("milk");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "reopen task", session, { "list id": w.list("home"), "task id": w.task("milk") });
  w.ok(out);
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null }, { place: 2, words: "eggs", note: null, doneBy: null }]);
});

test("given ana has the list home and home holds milk and eggs, when ana calls reopen task on home with milk, then it answers not-done and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "reopen task", session, { "list id": w.list("home"), "task id": w.task("milk") });
  assert.equal(w.refused(out), "notDone");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk, milk is done and another milk is added, when ana calls reopen task on home with the first milk, then it answers duplicate-active and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.done("milk");
  await w.again("milk");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "reopen task", session, { "list id": w.list("home"), "task id": w.task("the first milk") });
  assert.equal(w.refused(out), "duplicateActive");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and eggs, milk is done and a week and a second have passed, when ana calls reopen task on home with milk, then it answers not-known and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.done("milk");
  w.passes();
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "reopen task", session, { "list id": w.list("home"), "task id": w.task("milk") });
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk and eggs, when ana calls reopen task on home with a task no one added, then it answers not-known and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "reopen task", session, { "list id": w.list("home"), "task id": "no such task" });
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk, milk is done and bo is signed in, when bo calls reopen task on home with milk, then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.done("milk");
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "reopen task", session, { "list id": w.list("home"), "task id": w.task("milk") });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and milk is done, when no one calls reopen task on home with milk, then it answers invalid and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.done("milk");
  const session = null;
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "reopen task", session, { "list id": w.list("home"), "task id": w.task("milk") });
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk, milk is done and home is deleted, when ana calls reopen task on home with milk, then it answers not-known and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.done("milk");
  await w.removes("home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "reopen task", session, { "list id": w.list("home"), "task id": w.task("milk") });
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, eggs and tea, when ana calls delete task on home with eggs, then it answers ok and home reads 1 milk, 3 tea", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs", "tea"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "delete task", session, { "list id": w.list("home"), "task id": w.task("eggs") });
  w.ok(out);
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null }, { place: 3, words: "tea", note: null, doneBy: null }]);
});

test("given ana has the list home, home holds milk and eggs and milk is done, when ana calls delete task on home with milk, then it answers ok and home reads 2 eggs", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.done("milk");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "delete task", session, { "list id": w.list("home"), "task id": w.task("milk") });
  w.ok(out);
  assert.deepEqual(await w.reads("home"), [{ place: 2, words: "eggs", note: null, doneBy: null }]);
});

test("given ana has the list home and home holds milk and eggs, when ana calls delete task on home with a task no one added, then it answers not-known and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "delete task", session, { "list id": w.list("home"), "task id": "no such task" });
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and bo is on home, when bo calls delete task on home with milk, then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "delete task", session, { "list id": w.list("home"), "task id": w.task("milk") });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and bo is signed in, when bo calls delete task on home with milk, then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "delete task", session, { "list id": w.list("home"), "task id": w.task("milk") });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when no one calls delete task on home with milk, then it answers invalid and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = null;
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "delete task", session, { "list id": w.list("home"), "task id": w.task("milk") });
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and home is deleted, when ana calls delete task on home with milk, then it answers not-known and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.removes("home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "delete task", session, { "list id": w.list("home"), "task id": w.task("milk") });
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk, eggs and tea and eggs is removed, when ana calls restore task on home with eggs, then it answers ok and home reads 1 milk, 2 eggs, 3 tea", async () => {
  // rules: Bonds Key 33, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs", "tea"]);
  await w.takesOut("eggs");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "restore task", session, { "list id": w.list("home"), "task id": w.task("eggs") });
  w.ok(out);
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null }, { place: 2, words: "eggs", note: null, doneBy: null }, { place: 3, words: "tea", note: null, doneBy: null }]);
});

test("given ana has the list home, home holds milk and eggs, milk is done, milk is removed and a week and a second have passed, when ana calls restore task on home with milk, then it answers ok and home reads 2 eggs", async () => {
  // rules: Bonds Key 33, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.done("milk");
  await w.takesOut("milk");
  w.passes();
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "restore task", session, { "list id": w.list("home"), "task id": w.task("milk") });
  w.ok(out);
  assert.deepEqual(await w.reads("home"), [{ place: 2, words: "eggs", note: null, doneBy: null }]);
});

test("given ana has the list home and home holds milk and eggs, when ana calls restore task on home with a task no one added, then it answers not-known and nothing changes", async () => {
  // rules: Bonds Key 33, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "restore task", session, { "list id": w.list("home"), "task id": "no such task" });
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls restore task on home with milk, then it answers not-removed and nothing changes", async () => {
  // rules: Bonds Key 33, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "restore task", session, { "list id": w.list("home"), "task id": w.task("milk") });
  assert.equal(w.refused(out), "notRemoved");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk, milk is removed and another milk is added, when ana calls restore task on home with the first milk, then it answers duplicate-active and nothing changes", async () => {
  // rules: Bonds Key 33, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.takesOut("milk");
  await w.again("milk");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "restore task", session, { "list id": w.list("home"), "task id": w.task("the first milk") });
  assert.equal(w.refused(out), "duplicateActive");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk, milk is removed and bo is on home, when bo calls restore task on home with milk, then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 33, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.takesOut("milk");
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "restore task", session, { "list id": w.list("home"), "task id": w.task("milk") });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk, milk is removed and bo is signed in, when bo calls restore task on home with milk, then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 33, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.takesOut("milk");
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "restore task", session, { "list id": w.list("home"), "task id": w.task("milk") });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and milk is removed, when no one calls restore task on home with milk, then it answers invalid and nothing changes", async () => {
  // rules: Bonds Key 33, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.takesOut("milk");
  const session = null;
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "restore task", session, { "list id": w.list("home"), "task id": w.task("milk") });
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk, milk is removed and home is deleted, when ana calls restore task on home with milk, then it answers not-known and nothing changes", async () => {
  // rules: Bonds Key 33, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.takesOut("milk");
  await w.removes("home");
  const session = await w.session("ana");
  const before = await w.everything();
  const out = await act(w.s, w.deps(), "restore task", session, { "list id": w.list("home"), "task id": w.task("milk") });
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});
