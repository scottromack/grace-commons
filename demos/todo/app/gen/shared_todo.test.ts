// Note: this is an automatically generated file. Do not edit.
// Generated from library/apps/shared-todo/index.md by tools/grace/gen_tests.py: one test for each row of the tables of runs
// under its Example section, named in plain words, given what stands before, when the call is made, then its answer
// and what stands after. The rules a row rests on are in the comment under its name.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { act, ATOMS, TABLES, openAgentSession } from "../app.js";
import { type Deps, runApp } from "../../store/runner.js";
import { type Store } from "../../store/store.js";
import { end, shared } from "../../store/fixtures.js";

after(end);
const DAY = 86_400_000;
type Read = { place: number; words: string; note: string | null; doneBy: string | null; heldBy: string | null; due: string | null;
  mark: string | null; reaction: string | null };

/** The store a run starts from, made by the app's own actions: a person signs up from the mailed link, makes a list, adds
 *  tasks, invites another and is accepted. Each person, list and task is named by its words. */
class Stand {
  s!: Store;
  clock = Date.parse("2026-11-30T12:00:00Z");
  n = 0;
  people = new Map<string, { email: string; password: string; first: string; actor: string }>();
  sessions = new Map<string, { token: string; at: number }>();
  lists = new Map<string, { id: string; author: string }>();
  tasks = new Map<string, { list: string; id: string }>();
  invs = new Map<string, { token: string; id: string }>();
  agents = new Map<string, { keeper: string; actor: string; keys: string[] }>();
  named_ = new Map<string, string>();
  links = new Map<string, { token: string; actorId: string }>();   // a person's mailed link, by `<name>|<kind>`
  held = new Map<string, string[]>();      // every session token the stand has had issued to a person, earliest first
  answered = new Map<string, string>();    // the session a call's own answer carried, by the person it signed in
  deleted = new Set<string>();
  mails: any[] = [];   // the mail a story's call of invite handed the transport: the link it carried is kept by `keeps`
  deps = (): Deps => ({ clock: () => new Date(this.clock).toISOString(), id: () => `id${++this.n}` });
  static async make(): Promise<Stand> {
    const w = new Stand(); w.s = await shared(TABLES);   // one set of tables for the process, emptied before each run (store/fixtures.ts)
    return w;
  }
  ok(o: any): any { assert.equal(o.tag, "right", JSON.stringify(o)); return o.value.answer; }
  refused(o: any): string { assert.equal(o.tag, "left", JSON.stringify(o)); return o.value.tag; }
  async person(name: string): Promise<void> {
    if (this.agents.has(name)) { await this.session(name); return; }
    if (this.people.has(name)) return;
    const email = `${name}@example.org`, password = `${name} pass phrase long`;
    const sent: any[] = [];
    this.ok(await act(this.s, this.deps(), "request sign up", null, { email }, (m) => sent.push(m)));
    const link = sent.pop();
    const issued = this.ok(await act(this.s, this.deps(), "finish sign up", null,
      { "actor id": link.actorId, "link token": link.token, email, password, "user name": name }));
    this.people.set(name, { email, password, first: password, actor: link.actorId });
    this.links.set(`${name}|sign-up link`, link);
    this.sessions.set(name, { token: issued.value.sessionTokenDigest, at: this.clock });
    this.held.set(name, [issued.value.sessionTokenDigest]);
  }
  /** a session of the person: the one held, from sign up on, while the clock stands where it was issued; once the clock has
   *  moved it may have ended, and the person signs in again. A sign in is a password's slow hash, so none is made twice */
  async session(name: string): Promise<string> {
    const held = this.sessions.get(name);
    if (held?.at === this.clock) return held.token;
    let token: string;
    if (this.agents.has(name)) {
      // an agent's session is opened by its latest key, as the connector opens it (App permission 49)
      token = (await openAgentSession(this.s, this.deps(), this.agents.get(name)!.keys.at(-1)!)) as string;
      assert.equal(typeof token, "string", `${name}'s key opens no session`);
    } else {
      const p = this.people.get(name)!;
      token = this.ok(await act(this.s, this.deps(), "sign in", null, { email: p.email, password: p.password })).value.sessionTokenDigest;
    }
    this.sessions.set(name, { token, at: this.clock });
    if (!this.held.has(name)) this.held.set(name, []);
    this.held.get(name)!.push(token);
    return token;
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
      // the words of a task of another list that already hold the name are named `<list>'s <words>`
      this.tasks.set(this.tasks.has(w) && this.tasks.get(w)!.list !== list ? `${list}'s ${w}` : w, { list, id });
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
    if (this.agents.has(name)) return this.addsAgent(name, list);
    await this.person(name);
    await this.invites(name, list);
    this.ok(await act(this.s, this.deps(), "accept", await this.session(name), { "invitation token": this.inv(name, list).token }));
  }
  /** the author invites the person, whose email is `<name>@example.org`: the link the mail carries and the invitation's id are kept */
  async invites(name: string, list: string, account = true): Promise<void> {
    if (account) await this.person(name);
    const l = this.lists.get(list)!, author = await this.session(l.author), email = this.people.get(name)?.email ?? `${name}@example.org`;
    this.ok(await act(this.s, this.deps(), "invite", author, { "list id": l.id, email }, (m) => this.mails.push(m)));
    await this.keeps(name, list);
  }
  /** the link the mail of an invitation just made carries, and the invitation's id: kept for the person, as `invites` keeps them */
  async keeps(name: string, list: string): Promise<void> {
    const l = this.lists.get(list)!, author = await this.session(l.author), email = this.people.get(name)?.email ?? `${name}@example.org`;
    const pending = this.ok(await act(this.s, this.deps(), "read invitations", author, { "list id": l.id }));
    this.invs.set(`${name}|${list}`, { token: this.mails.pop().token, id: pending.find((i: any) => i.invitedEmail === email)?.invitationId ?? "" });
    this.clock += 1000;   // a second between two invitations: read invitations answers them in the order they were made
  }
  inv(name: string, list: string): { token: string; id: string } { return this.invs.get(`${name}|${list}`)!; }
  async declines(name: string, list: string): Promise<void> {
    this.ok(await act(this.s, this.deps(), "decline", await this.session(name), { "invitation token": this.inv(name, list).token }));
  }
  async cancels(name: string, list: string): Promise<void> {
    const l = this.lists.get(list)!;
    this.ok(await act(this.s, this.deps(), "cancel invitation", await this.session(l.author), { "list id": l.id, "invitation id": this.inv(name, list).id }));
  }
  async takes(words: string, name: string): Promise<void> {
    const t = this.tasks.get(words)!;
    this.ok(await act(this.s, this.deps(), "take", await this.session(name), { "list id": this.list(t.list), "task id": t.id }));
  }
  async dueOn(words: string, day: string): Promise<void> {
    const t = this.tasks.get(words)!;
    this.ok(await act(this.s, this.deps(), "set due date", await this.session(this.lists.get(t.list)!.author), { "list id": this.list(t.list), "task id": t.id, "due day": day }));
  }
  async reacts(words: string, name: string, reaction: string): Promise<void> {
    const t = this.tasks.get(words)!;
    this.ok(await act(this.s, this.deps(), "set reaction", await this.session(name), { "list id": this.list(t.list), "task id": t.id, "reaction name": reaction }));
  }
  /** the author moves the task to the list, where it then stands */
  async moves(words: string, list: string): Promise<void> {
    const t = this.tasks.get(words)!, l = this.lists.get(t.list)!;
    this.ok(await act(this.s, this.deps(), "move to list", await this.session(l.author), { "list id": l.id, "task id": t.id, "new list id": this.list(list) }));
    t.list = list;
  }
  /** the person asked for a link of the kind, `sign-up link` (an email no person holds) or `reset link`; a link asked for again
   *  leaves the first as `first <kind>` */
  async asks(name: string, kind: "sign-up link" | "reset link"): Promise<void> {
    if (kind === "reset link") await this.person(name);
    const sent: any[] = [], key = `${name}|${kind}`;
    this.ok(await act(this.s, this.deps(), kind === "reset link" ? "request reset" : "request sign up", null, { email: `${name}@example.org` }, (m) => sent.push(m)));
    if (this.links.has(key)) this.links.set(`${name}|first ${kind}`, this.links.get(key)!);
    this.links.set(key, sent.pop());
  }
  link(name: string, kind: string): { token: string; actorId: string } { return this.links.get(`${name}|${kind}`)!; }
  /** the person reset the password by a mailed link: the old sessions are ended with it */
  async resetsTo(name: string, password: string): Promise<void> {
    await this.asks(name, "reset link");
    this.ok(await act(this.s, this.deps(), "finish reset", null, { "link token": this.link(name, "reset link").token, email: `${name}@example.org`, "new password": password }));
    this.people.get(name)!.password = password;
    this.sessions.delete(name);
  }
  async deletes(name: string): Promise<void> {
    this.ok(await act(this.s, this.deps(), "delete account", await this.session(name), {}));
    this.deleted.add(name);
  }
  /** a person who has no password: the provider signed the person up, by the person's email `<name>@example.org` */
  async providerPerson(name: string, provider: string, id: string): Promise<void> {
    const email = `${name}@example.org`;
    await this.took(name, email, null, this.ok(await act(this.s, this.deps(), "sign in with a provider", null,
      { provider, email, "provider id": id, "provider name": name })));
  }
  /** a call answered a session for the person: the person is known to the stand from then on, by the email and the password it was given */
  async took(name: string, email: string | null, password: string | null, issued: any): Promise<void> {
    assert.equal(issued.tag, "issued");
    const token: string = issued.value.sessionTokenDigest;
    const me = this.ok(await act(this.s, this.deps(), "who am I", token, {}));
    name = [...this.people].find(([, q]) => q.actor === me.actorId)?.[0] ?? name;   // a person found by the id the provider holds is the one already known
    let p = this.people.get(name);
    if (!p) { p = { email: email!, password: password ?? "", first: password ?? "", actor: me.actorId }; this.people.set(name, p); }
    else if (password !== null) p.password = password;
    this.sessions.set(name, { token, at: this.clock });
    this.answered.set(name, token);
    if (!this.held.has(name)) this.held.set(name, []);
  }
  async canSignIn(name: string, password: string): Promise<void> {
    const out = await act(this.s, this.deps(), "sign in", null, { email: this.people.get(name)!.email, password });
    assert.equal(this.ok(out).tag, "issued");
  }
  async cannotSignIn(name: string, password: string): Promise<void> {
    assert.equal(this.refused(await act(this.s, this.deps(), "sign in", null, { email: this.people.get(name)!.email, password })), "failedVerification");
  }
  /** every session the stand had issued to the person, before the call, answers invalid now */
  async ended(name: string): Promise<void> {
    for (const t of this.held.get(name) ?? []) assert.equal(this.refused(await act(this.s, this.deps(), "read my email", t, {})), "invalid");
  }
  /** the sessions the stand had issued to the person, before the call, stand */
  async stands(name: string): Promise<void> {
    for (const t of this.held.get(name) ?? []) this.ok(await act(this.s, this.deps(), "read my email", t, {}));
  }
  async holdsSession(name: string): Promise<void> { this.ok(await act(this.s, this.deps(), "read my email", this.answered.get(name)!, {})); }
  async emailReads(name: string, email: string): Promise<void> {
    assert.equal(this.ok(await act(this.s, this.deps(), "read my email", await this.session(name), {})), email);
  }
  /** the account is gone: its sessions end, its password signs in no more, and its email asks to sign up again */
  async accountGone(name: string): Promise<void> {
    await this.ended(name);
    await this.cannotSignIn(name, this.people.get(name)!.password);
    const sent: any[] = [];
    this.ok(await act(this.s, this.deps(), "request sign up", null, { email: this.people.get(name)!.email }, (m) => sent.push(m)));
    assert.equal(sent.length, 1);
  }
  /** Deletion Record's own read of the profile the person's id names answers a record, not none */
  async deletionRecordStands(name: string): Promise<void> {
    const actor = this.people.get(name)!.actor;
    const out: any = await runApp(this.s, this.deps(), async (call) => call(ATOMS["Deletion Record"], "readDeletionRecord", ["profile", actor]), []);
    assert.equal(out.tag, "right");
    assert.equal(out.value.answer.tag, "deletionRecord", `${name}'s deletion record does not stand`);
    assert.equal(out.value.answer.value.destroyedId, actor);
  }
  async credentials(name: string, provider: string): Promise<number> {
    const out: any = await runApp(this.s, this.deps(), async (call) => call(ATOMS.Credential, "read", [{ principalRef: this.people.get(name)!.actor, credentialType: provider }]), []);
    return out.value.answer.length;
  }
  async makesAgent(person: string, name: string): Promise<void> {
    await this.person(person);
    const actor = this.ok(await act(this.s, this.deps(), "make agent", await this.session(person), { "user name": name }));
    this.agents.set(name, { keeper: person, actor, keys: [] });
  }
  first: any;   // the answer of the call `called` made, for an Answer that is the first call's; the refusal's tag where it was refused
  /** a call the person made before the Run, its answer kept: a list or an agent it made stands under its name, as `has` and `makesAgent` leave one */
  async called(person: string, action: string, input: Record<string, unknown>): Promise<void> {
    await this.person(person);
    const out = await act(this.s, this.deps(), action, await this.session(person), input, (m) => this.mails.push(m));
    this.first = out.tag === "right" ? out.value.answer : out.value.tag;
    if (out.tag !== "right") return;
    if (action === "make list") this.lists.set(String(input.name), { id: this.first, author: person });
    if (action === "make agent") this.agents.set(String(input["user name"]), { keeper: person, actor: this.first, keys: [] });
  }
  async keys(name: string): Promise<void> {
    const a = this.agents.get(name)!;
    a.keys.push(this.ok(await act(this.s, this.deps(), "issue agent key", await this.session(a.keeper), { agent: a.actor })));
    this.sessions.delete(name);
  }
  async addsAgent(name: string, list: string): Promise<void> {
    const l = this.lists.get(list)!;
    this.ok(await act(this.s, this.deps(), "add agent", await this.session(l.author), { "list id": l.id, agent: this.agents.get(name)!.actor }));
  }
  /** the person or agent a name stands for, as an action takes it */
  actorOf(name: string): string { return (this.agents.get(name) ?? this.people.get(name)!).actor; }
  /** an agent's key, the latest or an earlier one; the connector's sign in by it answers a session or none */
  async opens(name: string, key: string): Promise<boolean> {
    return typeof (await openAgentSession(this.s, this.deps(), key)) === "string";
  }
  /** the agents a person reads from read my lists: each by its name, whether it holds a key, and the lists it is on */
  async agentsOf(person: string): Promise<string[]> {
    const out = this.ok(await act(this.s, this.deps(), "read my lists", await this.session(person), {}));
    const name = (id: string) => [...this.lists].find(([, l]) => l.id === id)?.[0] ?? id;
    return out.agents.map((a: any) => `${a.displayName} (${a.keyActive ? "key" : "no key"}, ${a.listIds.length ? a.listIds.map(name).join(", ") : "no lists"})`);
  }
  /** the actor type Actor Identity's Read Actor answers for a person or an agent of the run (Actor Identity Invariant 11.1) */
  async actorTypeOf(name: string): Promise<string> {
    const actor = (this.agents.get(name) ?? this.people.get(name))!.actor;
    const out: any = await runApp(this.s, this.deps(), async (call) => call(ATOMS["Actor Identity"], "readActor", [actor]), []);
    assert.equal(out.tag, "right");
    return out.value.answer.actorType;
  }
  /** the clock reads the instant, in UTC */
  at(instant: string): void { this.clock = Date.parse(instant); }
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
  passes(ms = 7 * DAY): void { this.clock += ms + 1000; }
  list(name: string): string { return this.lists.get(name)!.id; }
  task(words: string): string { return this.tasks.get(words)!.id; }
  async everything(): Promise<unknown> {
    const snap = await this.s.snapshot(); return Promise.all(TABLES.map((t) => this.s.readSet(snap, t, [])));
  }
  /** a list's author as read my lists shows the name: an agent's name, for its keeper's */
  shown(actor: string): string {
    const agent = [...this.agents].find(([, a]) => a.actor === actor);
    return agent ? `${agent[0]}, for ${agent[1].keeper}` : this.who(actor);
  }
  who(actor: string): string {
    const agent = [...this.agents].find(([, a]) => a.actor === actor);
    if (agent) return agent[0];
    const name = [...this.people].find(([, p]) => p.actor === actor)![0];
    return this.deleted.has(name) ? "a former member" : this.named_.get(name) ?? name;
  }
  /** a person's user name set to the words, which may hold a comma and `for` (Term shown name: the words are the name) */
  async named(name: string, words: string): Promise<void> {
    this.ok(await act(this.s, this.deps(), "set user name", await this.session(name), { "user name": words }));
    this.named_.set(name, words);
  }
  /** the tasks of a read list's answer: each with its place, its words, its note and who checked it off, whose shown name
   *  is the person's own, and a pending task carries none */
  shape(out: any): Read[] {
    return out.tasks.map((t: any) => {
      const done = t.state.tag === "done";
      assert.equal("completedByShownName" in t, done);
      if (done) assert.equal(t.completedByShownName, this.shown(t.completedBy.value));
      const held = t.assignment ? this.who(t.assignment.assigneeRef) : null;
      if (t.assignment) { assert.equal(t.assignment.assigneeShownName, this.shown(t.assignment.assigneeRef)); assert.equal(t.assignment.status.tag, "active"); }
      assert.equal("overdue" in t, t.dueDay !== null && !done);
      assert.equal("dueToday" in t, t.dueDay !== null && !done);
      if (t.reaction) assert.equal(t.reaction.setterShownName, this.shown(t.reaction.setter));
      return { place: t.place, words: t.description, note: t.note.tag === "given" ? t.note.value : null,
        doneBy: done ? this.who(t.completedBy.value) : null, heldBy: held, due: t.dueDay,
        mark: t.overdue ? "overdue" : t.dueToday ? "due today" : null,
        reaction: t.reaction ? `${t.reaction.reactionName} by ${t.reaction.setterShownName}` : null };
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
      assert.equal(l.authorShownName, this.shown(l.author));
      const known = this.lists.get(l.name);   // a list read by a name the stand knows is the list made under it (a renamed one is read by its new name), where one list holds the name
      if (known && out.filter((x: any) => x.name === l.name).length === 1) assert.equal(l.listId, known.id);
      return `${l.name} (by ${this.who(l.author)}, ${l.pendingTaskCount} pending)`;
    });
  }
  /** the invited emails of a list's pending invitations, as the person reads them, each with an invitation id */
  shapeInvitations(out: any): string[] {
    return out.map((i: any) => { assert.equal(typeof i.invitationId, "string"); return i.invitedEmail; });
  }
  async invitationsOf(person: string, list: string): Promise<string[]> {
    return this.shapeInvitations(this.ok(await act(this.s, this.deps(), "read invitations", await this.session(person), { "list id": this.list(list) })));
  }
  /** every claim on the task, earliest first, each by its holder's shown name and its status, as the author of the list reads it */
  async claimsOf(list: string, words: string): Promise<string[]> {
    const l = this.lists.get(list)!;
    const out = this.ok(await act(this.s, this.deps(), "read list", await this.session(l.author), { "list id": l.id }));
    const row = out.tasks.find((t: any) => t.taskId === this.tasks.get(words)!.id);
    return row.history.map((h: any) => `${h.assigneeShownName} ${h.status.tag}`);
  }
  /** the persons read list answers for the list, the author first, each by shown name */
  async peopleOf(list: string): Promise<string[]> {
    const l = this.lists.get(list)!;
    const out = this.ok(await act(this.s, this.deps(), "read list", await this.session(l.author), { "list id": l.id }));
    return out.persons.map((p: any) => {
      // a person has no agent's parts beside the shown name, and an agent its own name and its keeper's (Term shown name)
      const agent = [...this.agents].find(([, a]) => a.actor === p.actorId);
      assert.equal(p.shownName, this.shown(p.actorId));
      assert.equal(p.agentName, agent ? agent[0] : undefined);
      assert.equal(p.keeperShownName, agent ? this.who(this.people.get(agent[1].keeper)!.actor) : undefined);
      return agent ? agent[0] : p.shownName;
    });
  }
  async listsOf(person: string): Promise<string[]> {
    return this.shapeLists(this.ok(await act(this.s, this.deps(), "read my lists", await this.session(person), {})));
  }
  /** the mark `author` read my lists carries on a list for the person who reads it: true where the person is its author */
  async marked(person: string, list: string): Promise<boolean> {
    const mine = this.ok(await act(this.s, this.deps(), "read my lists", await this.session(person), {}));
    const l = mine.find((x: any) => x.listId === this.list(list));
    assert.ok(l, `${person} reads no list ${list}`);
    assert.equal(typeof l.authorMark, "boolean");
    return l.authorMark;
  }
  /** nothing of the list stands: read list does not know it, and no record of the tasks, their order or the list names it */
  async gone(list: string): Promise<void> {
    const l = this.lists.get(list)!;
    if (!this.deleted.has(l.author)) assert.equal(this.refused(await act(this.s, this.deps(), "read list", await this.session(l.author), { "list id": l.id })), "notKnown");
    const ids = [l.id, ...[...this.tasks.values()].filter((t) => t.list === list).map((t) => t.id)];
    const text = JSON.stringify(await this.everything());
    for (const id of ids) assert.ok(!text.includes(`"${id}"`), `${id} still stands`);
  }
  /** the person holds the list's two scopes, author and member, from two grants */
  async authors(person: string, list: string): Promise<void> {
    const rows = (await this.s.readSet(await this.s.snapshot(), ATOMS.Permissions.table, [])).map((g: any) => g.record);
    const actor = (this.people.get(person) ?? this.agents.get(person))!.actor;
    const mine = rows.filter((g: any) => g.subjectRef === actor && g.actionScope.startsWith(`${this.list(list)}:`))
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
  const input: any = { "list id": w.list("home"), description: "milk" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add task", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.tasks.values()].some((t) => t.id === id));
  w.tasks.set("milk", { list: "home", id });
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana made the agent bot, bot has a key and bot has the list home, when ana calls add task on home with \"milk\", then it answers the new task's id and home reads 1 milk", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.has("bot", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), description: "milk" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add task", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.tasks.values()].some((t) => t.id === id));
  w.tasks.set("milk", { list: "home", id });
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home and home holds milk, when ana calls add task on home with \"eggs\", then it answers the new task's id and home reads 1 milk, 2 eggs", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), description: "eggs" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add task", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.tasks.values()].some((t) => t.id === id));
  w.tasks.set("eggs", { list: "home", id });
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, when ana calls add task on home with \"milk\" and \"  the oat kind \", then it answers the new task's id and home reads 1 milk (note: the oat kind)", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), description: "milk", note: "  the oat kind " };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add task", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.tasks.values()].some((t) => t.id === id));
  w.tasks.set("milk", { list: "home", id });
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: "the oat kind", doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home and home holds milk, when ana calls add task on home with \"milk\", then it answers the id of milk and home reads 1 milk", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), description: "milk" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add task", session, input, (m) => sent.push(m));
  assert.equal(w.ok(out), w.task("milk"));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, when ana calls add task on home with \" \", then it answers invalid-description and nothing changes", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), description: " " };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add task", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidDescription");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when ana calls add task on home with a description one over the cap, then it answers invalid-description and nothing changes", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), description: "x".repeat(1025) };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add task", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidDescription");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when ana calls add task on home with \"milk\" and a note one over the cap, then it answers invalid-note and nothing changes", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), description: "milk", note: "x".repeat(4097) };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add task", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidNote");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is on home, when bo calls add task on home with \"eggs\", then it answers the new task's id and home reads 1 eggs", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), description: "eggs" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add task", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.tasks.values()].some((t) => t.id === id));
  w.tasks.set("eggs", { list: "home", id });
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, home holds milk and bo is on home, when bo calls add task on home with \"eggs\", then it answers the new task's id and home reads 1 milk, 2 eggs", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), description: "eggs" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add task", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.tasks.values()].some((t) => t.id === id));
  w.tasks.set("eggs", { list: "home", id });
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, ana made the agent bot, bot has a key and bot is on home, when bot calls add task on home with \"eggs\", then it answers the new task's id and home reads 1 eggs", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.joins("bot", "home");
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), description: "eggs" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add task", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.tasks.values()].some((t) => t.id === id));
  w.tasks.set("eggs", { list: "home", id });
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, ana made the agent bot and bot has a key, when bot calls add task on home with \"eggs\", then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), description: "eggs" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), description: "eggs" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add task", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when no one calls add task on home with \"milk\", then it answers invalid and nothing changes", async () => {
  // rules: Bonds Key 22, Description 5, Description 9, Key 24, Operation 4, Operation 60, Operation 78, Operation 79, Ordering 2, Ordering Operation 9, Task Description 4
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), description: "milk" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), description: "milk" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "complete", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: "ana", heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, home holds milk and eggs and bo is on home, when bo calls complete on home with milk, then it answers ok and home reads 1 milk (done by bo), 2 eggs", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "complete", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: "bo", heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "complete", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "complete", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": "no such task" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "complete", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "complete", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "complete", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "complete", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when ana calls make list with \"home\", then it answers the new list's id and ana's lists read: home (by ana, 0 pending); ana is author and member of home", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { name: "home" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make list", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.lists.values()].some((l) => l.id === id));
  w.lists.set("home", { id, author: "ana" });
  assert.deepEqual(await w.listsOf("ana"), ["home (by ana, 0 pending)"]);
  await w.authors("ana", "home");
});

test("given ana made the agent bot and bot has a key, when bot calls make list with \"home\", then it answers the new list's id and ana's lists read: home (by bot, 0 pending); bot is author and member of home; ana is author and member of home; ana's lists mark home as authored", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { name: "home" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make list", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.lists.values()].some((l) => l.id === id));
  w.lists.set("home", { id, author: "bot" });
  assert.deepEqual(await w.listsOf("ana"), ["home (by bot, 0 pending)"]);
  await w.authors("bot", "home");
  await w.authors("ana", "home");
  assert.equal(await w.marked("ana", "home"), true);
});

test("given ana has the list work, when ana calls make list with \"home\", then it answers the new list's id and ana's lists read: work (by ana, 0 pending), home (by ana, 0 pending)", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.has("ana", "work");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { name: "home" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make list", session, input, (m) => sent.push(m));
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
  const input: any = { name: " " };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidName");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when ana calls make list with a name one over the cap, then it answers invalid-name and nothing changes", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { name: "x".repeat(1025) };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidName");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when ana calls make list with 7, then it answers invalid-request and nothing changes", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { name: 7 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidRequest");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when no one calls make list with \"home\", then it answers invalid and nothing changes", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.person("ana");
  const session = null;
  const before = await w.everything();
  const input: any = { name: "home" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana called make list(\"home\", \"k1\"), when ana calls make list with \"home\" with \"k1\", then it answers the first call's and ana's lists read: home (by ana, 0 pending)", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.called("ana", "make list", { name: "home", "request key": "k1" });
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { name: "home", "request key": "k1" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.ok(out), w.first);
  assert.deepEqual(await w.listsOf("ana"), ["home (by ana, 0 pending)"]);
});

test("given ana called make list(\"home\", \"k1\"), when ana calls make list with \"work\" with \"k1\", then it answers mismatch and nothing changes", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.called("ana", "make list", { name: "home", "request key": "k1" });
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { name: "work", "request key": "k1" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "mismatch");
  assert.deepEqual(await w.everything(), before);
});

test("given ana called make list(\"home\", \"k1\") and bo is signed in, when bo calls make list with \"home\" with \"k1\", then it answers the new list's id and bo's lists read: home (by bo, 0 pending)", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.called("ana", "make list", { name: "home", "request key": "k1" });
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { name: "home", "request key": "k1" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make list", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.lists.values()].some((l) => l.id === id));
  w.lists.set("home", { id, author: "bo" });
  assert.deepEqual(await w.listsOf("bo"), ["home (by bo, 0 pending)"]);
});

test("given ana called make list(\"home\"), when ana calls make list with \"home\", then it answers the new list's id and ana's lists read: home (by ana, 0 pending), home (by ana, 0 pending)", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.called("ana", "make list", { name: "home" });
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { name: "home" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make list", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.lists.values()].some((l) => l.id === id));
  w.lists.set("home", { id, author: "ana" });
  assert.deepEqual(await w.listsOf("ana"), ["home (by ana, 0 pending)", "home (by ana, 0 pending)"]);
});

test("given ana called make list(\"home\", \"k1\"), when ana calls make list with \"work\" with \" \", then it answers the new list's id and ana's lists read: home (by ana, 0 pending), work (by ana, 0 pending)", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.called("ana", "make list", { name: "home", "request key": "k1" });
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { name: "work", "request key": " " };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make list", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.lists.values()].some((l) => l.id === id));
  w.lists.set("work", { id, author: "ana" });
  assert.deepEqual(await w.listsOf("ana"), ["home (by ana, 0 pending)", "work (by ana, 0 pending)"]);
});

test("given ana called make list(\" \", \"k1\"), when ana calls make list with \"home\" with \"k1\", then it answers the new list's id and ana's lists read: home (by ana, 0 pending)", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.called("ana", "make list", { name: " ", "request key": "k1" });
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { name: "home", "request key": "k1" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make list", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.lists.values()].some((l) => l.id === id));
  w.lists.set("home", { id, author: "ana" });
  assert.deepEqual(await w.listsOf("ana"), ["home (by ana, 0 pending)"]);
});

test("given ana made the agent bot, bot has a key and bot called make list(\"home\", \"k1\"), when bot calls make list with \"home\" with \"k1\", then it answers the first call's and ana's lists read: home (by bot, 0 pending); bot is author and member of home; ana is author and member of home", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.called("bot", "make list", { name: "home", "request key": "k1" });
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { name: "home", "request key": "k1" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.ok(out), w.first);
  assert.deepEqual(await w.listsOf("ana"), ["home (by bot, 0 pending)"]);
  await w.authors("bot", "home");
  await w.authors("ana", "home");
});

test("given ana has the list home, when ana calls rename list on home with \"house\", then it answers ok and ana's lists read: house (by ana, 0 pending)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), name: "house" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "rename list", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.listsOf("ana"), ["house (by ana, 0 pending)"]);
});

test("given ana made the agent bot, bot has a key and bot has the list home, when ana calls rename list on home with \"house\", then it answers ok and ana's lists read: house (by bot, 0 pending)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.has("bot", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), name: "house" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "rename list", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.listsOf("ana"), ["house (by bot, 0 pending)"]);
});

test("given ana has the list home and ana has the list work, when ana calls rename list on home with \"house\", then it answers ok and ana's lists read: house (by ana, 0 pending), work (by ana, 0 pending)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("ana", "work");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), name: "house" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "rename list", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.listsOf("ana"), ["house (by ana, 0 pending)", "work (by ana, 0 pending)"]);
});

test("given ana has the list home, when ana calls rename list on home with \" \", then it answers invalid-name and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), name: " " };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "rename list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidName");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when ana calls rename list on home with a name one over the cap, then it answers invalid-name and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), name: "x".repeat(1025) };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "rename list", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), name: "mine" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "rename list", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), name: "mine" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "rename list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when no one calls rename list on home with \"mine\", then it answers invalid and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), name: "mine" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "rename list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when no one calls rename list on home with 7, then it answers invalid and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), name: 7 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "rename list", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), name: 7 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "rename list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when ana calls rename list on home with 7, then it answers invalid-request and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), name: 7 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "rename list", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), name: "house" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "rename list", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete list", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.listsOf("ana"), []);
  await w.gone("home");
});

test("given ana has the list home, when ana calls delete list on home, then it answers ok and ana's lists read: none; home is gone", async () => {
  // rules: List Operation 8, Operation 9
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete list", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.listsOf("ana"), []);
  await w.gone("home");
});

test("given ana made the agent bot, bot has a key and bot has the list home, when ana calls delete list on home, then it answers ok and ana's lists read: none; home is gone", async () => {
  // rules: List Operation 8, Operation 9
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.has("bot", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete list", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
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
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete list", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is on home, when bo calls delete list on home, then it answers denied and nothing changes", async () => {
  // rules: List Operation 8, Operation 9
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana made the agent bot, bot has a key and bot has the list home, when bot calls delete list on home, then it answers ok and home is gone", async () => {
  // rules: List Operation 8, Operation 9
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.has("bot", "home");
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete list", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  await w.gone("home");
});

test("given ana has the list home, ana made the agent bot, bot has a key and bot is on home, when bot calls delete list on home, then it answers denied and nothing changes", async () => {
  // rules: List Operation 8, Operation 9
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.joins("bot", "home");
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete list", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when no one calls delete list on home, then it answers invalid and nothing changes", async () => {
  // rules: List Operation 8, Operation 9
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete list", session, input, (m) => sent.push(m));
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
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read my lists", session, input, (m) => sent.push(m));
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
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read my lists", session, input, (m) => sent.push(m));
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
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read my lists", session, input, (m) => sent.push(m));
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
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read my lists", session, input, (m) => sent.push(m));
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
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read my lists", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shapeLists(w.ok(out)), ["home (by ana, 2 pending)"]);
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when ana calls read my lists, then it answers no lists and nothing changes", async () => {
  // rules: Credential Operation 52, List Operation 10, Permissions Operation 26, Permissions Operation 40, Task Operation 28, Task Operation 68
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read my lists", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shapeLists(w.ok(out)), []);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when ana calls read my lists, then it answers the lists: home (by ana, 0 pending) and ana's lists mark home as authored", async () => {
  // rules: Credential Operation 52, List Operation 10, Permissions Operation 26, Permissions Operation 40, Task Operation 28, Task Operation 68
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read my lists", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shapeLists(w.ok(out)), ["home (by ana, 0 pending)"]);
  assert.equal(await w.marked("ana", "home"), true);
});

test("given ana has the list home and bo is on home, when bo calls read my lists, then it answers the lists: home (by ana, 0 pending) and bo's lists mark home as not authored", async () => {
  // rules: Credential Operation 52, List Operation 10, Permissions Operation 26, Permissions Operation 40, Task Operation 28, Task Operation 68
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read my lists", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shapeLists(w.ok(out)), ["home (by ana, 0 pending)"]);
  assert.equal(await w.marked("bo", "home"), false);
});

test("given ana made the agent bot, bot has a key and bot has the list home, when ana calls read my lists, then it answers the lists: home (by bot, 0 pending) and ana's lists mark home as authored", async () => {
  // rules: Credential Operation 52, List Operation 10, Permissions Operation 26, Permissions Operation 40, Task Operation 28, Task Operation 68
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.has("bot", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read my lists", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shapeLists(w.ok(out)), ["home (by bot, 0 pending)"]);
  assert.equal(await w.marked("ana", "home"), true);
});

test("given ana made the agent bot, bot has a key and bot has the list home, when bot calls read my lists, then it answers the lists: home (by bot, 0 pending) and bot's lists mark home as authored", async () => {
  // rules: Credential Operation 52, List Operation 10, Permissions Operation 26, Permissions Operation 40, Task Operation 28, Task Operation 68
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.has("bot", "home");
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read my lists", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shapeLists(w.ok(out)), ["home (by bot, 0 pending)"]);
  assert.equal(await w.marked("bot", "home"), true);
});

test("given ana has the list home and home is deleted, when ana calls read my lists, then it answers no lists and nothing changes", async () => {
  // rules: Credential Operation 52, List Operation 10, Permissions Operation 26, Permissions Operation 40, Task Operation 28, Task Operation 68
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.removes("home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read my lists", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shapeLists(w.ok(out)), []);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when no one calls read my lists, then it answers invalid and nothing changes", async () => {
  // rules: Credential Operation 52, List Operation 10, Permissions Operation 26, Permissions Operation 40, Task Operation 28, Task Operation 68
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = null;
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read my lists", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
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
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 3, words: "tea", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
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
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: null, doneBy: "ana", heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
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
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk (note: the oat kind) and eggs, when ana calls read list on home, then it answers the tasks: 1 milk (note: the oat kind), 2 eggs and nothing changes", async () => {
  // rules: Assignment Operation 25, Bonds Key 21, Due Date Operation 13, Key 24, List Operation 10, Operation 27, Ordering Operation 6, Permissions Operation 26, Permissions Operation 40, Task Operation 28
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk (note: the oat kind)", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: "the oat kind", doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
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
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk, ana made the agent bot, bot has a key and bot is on home, when ana calls read list on home, then it answers the tasks: 1 milk and home's people read: ana, bot", async () => {
  // rules: Assignment Operation 25, Bonds Key 21, Due Date Operation 13, Key 24, List Operation 10, Operation 27, Ordering Operation 6, Permissions Operation 26, Permissions Operation 40, Task Operation 28
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.joins("bot", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.peopleOf("home"), ["ana", "bot"]);
});

test("given ana has the list home and bo is signed in, when bo calls read list on home, then it answers denied and nothing changes", async () => {
  // rules: Assignment Operation 25, Bonds Key 21, Due Date Operation 13, Key 24, List Operation 10, Operation 27, Ordering Operation 6, Permissions Operation 26, Permissions Operation 40, Task Operation 28
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when no one calls read list on home, then it answers invalid and nothing changes", async () => {
  // rules: Assignment Operation 25, Bonds Key 21, Due Date Operation 13, Key 24, List Operation 10, Operation 27, Ordering Operation 6, Permissions Operation 26, Permissions Operation 40, Task Operation 28
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new description": "oat milk" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "edit task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "oat milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home and home holds milk (note: the oat kind), when ana calls edit task on home with milk and \"milk\" and \"two litres\", then it answers ok and home reads 1 milk (note: two litres)", async () => {
  // rules: Task Operation 80
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk (note: the oat kind)"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new description": "milk", "new note": "two litres" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "edit task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: "two litres", doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home and home holds milk (note: the oat kind), when ana calls edit task on home with milk and \"milk\" and \"  \", then it answers ok and home reads 1 milk", async () => {
  // rules: Task Operation 80
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk (note: the oat kind)"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new description": "milk", "new note": "  " };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "edit task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home and home holds milk (note: the oat kind), when ana calls edit task on home with milk and \"oat milk\", then it answers ok and home reads 1 oat milk", async () => {
  // rules: Task Operation 80
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk (note: the oat kind)"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new description": "oat milk" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "edit task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "oat milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home and home holds milk, when ana calls edit task on home with milk and \" \", then it answers invalid-description and nothing changes", async () => {
  // rules: Task Operation 80
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new description": " " };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "edit task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new description": "x".repeat(1025) };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "edit task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new description": "milk", "new note": "x".repeat(4097) };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "edit task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new description": "eggs" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "edit task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": "no such task", "new description": "x" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "edit task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new description": "oat milk" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "edit task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new description": "oat milk" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "edit task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new description": "oat milk" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "edit task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new description": "oat milk" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "edit task", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk, ana made the agent bot, bot has a key and bot is on home, when bot calls edit task on home with milk and \"oat milk\", then it answers denied and nothing changes", async () => {
  // rules: Task Operation 80
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.joins("bot", "home");
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new description": "oat milk" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "edit task", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana made the agent bot, bot has a key, bot has the list home and home holds milk, when bot calls edit task on home with milk and \"oat milk\", then it answers ok and home reads 1 oat milk", async () => {
  // rules: Task Operation 80
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.has("bot", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new description": "oat milk" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "edit task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "oat milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home and home holds milk, eggs and bread, when ana calls move task on home with bread and 1, then it answers the place 1 and home reads 1 bread, 2 milk, 3 eggs", async () => {
  // rules: Ordering Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs", "bread"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("bread"), place: 1 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move task", session, input, (m) => sent.push(m));
  assert.equal(w.ok(out), 1);
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "bread", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 3, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home and home holds milk, eggs and bread, when ana calls move task on home with milk and 3, then it answers the place 3 and home reads 1 eggs, 2 bread, 3 milk", async () => {
  // rules: Ordering Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs", "bread"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), place: 3 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move task", session, input, (m) => sent.push(m));
  assert.equal(w.ok(out), 3);
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "bread", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 3, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, home holds milk, eggs and tea and eggs is removed, when ana calls move task on home with milk and 3, then it answers the place 3 and home reads 2 tea, 3 milk", async () => {
  // rules: Ordering Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs", "tea"]);
  await w.takesOut("eggs");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), place: 3 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move task", session, input, (m) => sent.push(m));
  assert.equal(w.ok(out), 3);
  assert.deepEqual(await w.reads("home"), [{ place: 2, words: "tea", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 3, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home and home holds milk and eggs, when ana calls move task on home with milk and 3, then it answers invalid-place and nothing changes", async () => {
  // rules: Ordering Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), place: 3 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("eggs"), place: 0 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), place: 1 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), place: 1 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": "no such task", place: 1 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), place: 1 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), place: 1 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), place: 1 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), place: 1 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move task", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana made the agent bot, bot has a key, bot has the list home and home holds milk and eggs, when bot calls move task on home with eggs and 1, then it answers the place 1 and home reads 1 eggs, 2 milk", async () => {
  // rules: Ordering Operation 4
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.has("bot", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("eggs"), place: 1 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move task", session, input, (m) => sent.push(m));
  assert.equal(w.ok(out), 1);
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, home holds milk and eggs and milk is done, when ana calls reopen task on home with milk, then it answers ok and home reads 1 milk, 2 eggs", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.done("milk");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reopen task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reopen task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reopen task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home and home holds milk and eggs, when ana calls reopen task on home with milk, then it answers not-done and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reopen task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("the first milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reopen task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reopen task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": "no such task" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reopen task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reopen task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reopen task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reopen task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("eggs") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 3, words: "tea", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, home holds milk and eggs and milk is done, when ana calls delete task on home with milk, then it answers ok and home reads 2 eggs", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.done("milk");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home and home holds milk and eggs, when ana calls delete task on home with a task no one added, then it answers not-known and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": "no such task" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete task", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and eggs and bo is on home, when bo calls delete task on home with milk, then it answers ok and home reads 2 eggs", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, bo is on home, home holds milk and eggs and milk is held by ana, when bo calls delete task on home with milk, then it answers ok and home reads 2 eggs", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.takes("milk", "ana");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, home holds milk and bo is signed in, when bo calls delete task on home with milk, then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete task", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana made the agent bot, bot has a key, bot has the list home and home holds milk and eggs, when bot calls delete task on home with eggs, then it answers ok and home reads 1 milk", async () => {
  // rules: 
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.has("bot", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("eggs") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, home holds milk and eggs, ana made the agent bot, bot has a key and bot is on home, when bot calls delete task on home with eggs, then it answers ok and home reads 1 milk", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.joins("bot", "home");
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("eggs") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, home holds milk, ana made the agent bot and bot has a key, when bot calls delete task on home with milk, then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete task", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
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
  const input: any = { "list id": w.list("home"), "task id": w.task("eggs") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "restore task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 3, words: "tea", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "restore task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home and home holds milk and eggs, when ana calls restore task on home with a task no one added, then it answers not-known and nothing changes", async () => {
  // rules: Bonds Key 33, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": "no such task" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "restore task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "restore task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("the first milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "restore task", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "duplicateActive");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk, milk is removed and bo is on home, when bo calls restore task on home with milk, then it answers ok and home reads 1 milk", async () => {
  // rules: Bonds Key 33, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.takesOut("milk");
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "restore task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, bo is on home, home holds milk, milk is held by ana and milk is removed, when bo calls restore task on home with milk, then it answers ok and home reads 1 milk (held by ana)", async () => {
  // rules: Bonds Key 33, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.takes("milk", "ana");
  await w.takesOut("milk");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "restore task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: "ana", due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, home holds milk, milk is removed, ana made the agent bot, bot has a key and bot is on home, when bot calls restore task on home with milk, then it answers ok and home reads 1 milk", async () => {
  // rules: Bonds Key 33, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.takesOut("milk");
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.joins("bot", "home");
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "restore task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "restore task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "restore task", session, input, (m) => sent.push(m));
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
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "restore task", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is signed in, when ana calls invite on home with \"bo@example.org\", then it answers ok and ana's invitations to home read: bo@example.org", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.person("bo");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "bo@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.invitationsOf("ana", "home"), ["bo@example.org"]);
});

test("given ana has the list home, when ana calls invite on home with \"dee@example.org\", then it answers ok and ana's invitations to home read: dee@example.org", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "dee@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.invitationsOf("ana", "home"), ["dee@example.org"]);
});

test("given ana has the list home and bo is signed in, when ana calls invite on home with \" Bo@Example.Org \", then it answers ok and ana's invitations to home read: bo@example.org", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.person("bo");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: " Bo@Example.Org " };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.invitationsOf("ana", "home"), ["bo@example.org"]);
});

test("given ana has the list home, bo is signed in, cy is signed in and bo is invited to home, when ana calls invite on home with \"cy@example.org\", then it answers ok and ana's invitations to home read: bo@example.org, cy@example.org", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.person("bo");
  await w.person("cy");
  await w.invites("bo", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "cy@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.invitationsOf("ana", "home"), ["bo@example.org", "cy@example.org"]);
});

test("given ana has the list home and bo is on home, when ana calls invite on home with \"bo@example.org\", then it answers ok and ana's invitations to home read: none", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "bo@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.invitationsOf("ana", "home"), []);
});

test("given ana has the list home, when ana calls invite on home with \"not an email\", then it answers invalid-email and nothing changes", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "not an email" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidEmail");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when ana calls invite on home with \"x@agent.invalid\", then it answers invalid-email and nothing changes", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "x@agent.invalid" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidEmail");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is on home, when bo calls invite on home with \"cy@example.org\", then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "cy@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is signed in, when bo calls invite on home with \"cy@example.org\", then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "cy@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when no one calls invite on home with \"bo@example.org\", then it answers invalid and nothing changes", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "bo@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when ana calls invite on a list no one made with \"bo@example.org\", then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": "no-such-list", email: "bo@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home is deleted, when ana calls invite on home with \"bo@example.org\", then it answers not-known and nothing changes", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.removes("home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "bo@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana made the agent bot, bot has a key, bot has the list home and bo is signed in, when bot calls invite on home with \"bo@example.org\", then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.has("bot", "home");
  await w.person("bo");
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "bo@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and ana called invite(home, \"bo@example.org\", \"k1\"), when ana calls invite on home with \"bo@example.org\" and \"k1\", then it answers the first call's and ana's invitations to home read: bo@example.org; no mail was sent", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.called("ana", "invite", { "list id": w.list("home"), email: "bo@example.org", "request key": "k1" });
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "bo@example.org", "request key": "k1" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => sent.push(m));
  assert.deepEqual(w.ok(out), w.first);
  assert.deepEqual(await w.invitationsOf("ana", "home"), ["bo@example.org"]);
  assert.equal(sent.length, 0);
});

test("given ana has the list home and ana called invite(home, \"bo@example.org\", \"k1\"), when ana calls invite on home with \"cy@example.org\" and \"k1\", then it answers mismatch and nothing changes", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.called("ana", "invite", { "list id": w.list("home"), email: "bo@example.org", "request key": "k1" });
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "cy@example.org", "request key": "k1" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "mismatch");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo has the list work and ana called invite(home, \"cy@example.org\", \"k1\"), when bo calls invite on work with \"cy@example.org\" and \"k1\", then it answers ok and bo's invitations to work read: cy@example.org", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("bo", "work");
  await w.called("ana", "invite", { "list id": w.list("home"), email: "cy@example.org", "request key": "k1" });
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("work"), email: "cy@example.org", "request key": "k1" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.invitationsOf("bo", "work"), ["cy@example.org"]);
});

test("given ana has the list home and ana called invite(home, \"bo@example.org\"), when ana calls invite on home with \"bo@example.org\", then it answers ok and ana's invitations to home read: bo@example.org, bo@example.org", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.called("ana", "invite", { "list id": w.list("home"), email: "bo@example.org" });
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "bo@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.invitationsOf("ana", "home"), ["bo@example.org", "bo@example.org"]);
});

test("given ana has the list home and ana called invite(home, \"not an email\", \"k1\"), when ana calls invite on home with \"bo@example.org\" and \"k1\", then it answers ok and ana's invitations to home read: bo@example.org", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.called("ana", "invite", { "list id": w.list("home"), email: "not an email", "request key": "k1" });
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "bo@example.org", "request key": "k1" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.invitationsOf("ana", "home"), ["bo@example.org"]);
});

test("given ana has the list home, ana called invite(home, \"bo@example.org\", \"k1\") and home is deleted, when ana calls invite on home with \"bo@example.org\" and \"k1\", then it answers not-known and nothing changes", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.called("ana", "invite", { "list id": w.list("home"), email: "bo@example.org", "request key": "k1" });
  await w.removes("home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "bo@example.org", "request key": "k1" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is invited to home, when bo calls accept with bo's link to home, then it answers accepted and bo's lists read: home (by ana, 0 pending); home's people read: ana, bo; ana's invitations to home read: none", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("bo", "home").token };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.equal(answer?.tag ?? answer, "accepted");
  assert.deepEqual(await w.listsOf("bo"), ["home (by ana, 0 pending)"]);
  assert.deepEqual(await w.peopleOf("home"), ["ana", "bo"]);
  assert.deepEqual(await w.invitationsOf("ana", "home"), []);
});

test("given ana has the list home, bo is signed in, bo is named \"Cake, for Ana\" and bo is invited to home, when bo calls accept with bo's link to home, then it answers accepted and home's people read: ana, \"Cake, for Ana\"", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.person("bo");
  await w.named("bo", "Cake, for Ana");
  await w.invites("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("bo", "home").token };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.equal(answer?.tag ?? answer, "accepted");
  assert.deepEqual(await w.peopleOf("home"), ["ana", "Cake, for Ana"]);
});

test("given ana has the list home, bo has the list work and bo is invited to home, when bo calls accept with bo's link to home, then it answers accepted and bo's lists read: work (by bo, 0 pending), home (by ana, 0 pending)", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("bo", "work");
  await w.invites("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("bo", "home").token };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.equal(answer?.tag ?? answer, "accepted");
  assert.deepEqual(await w.listsOf("bo"), ["work (by bo, 0 pending)", "home (by ana, 0 pending)"]);
});

test("given ana has the list home and bo is on home, when bo calls accept with bo's link to home, then it answers already-resolved and nothing changes", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("bo", "home").token };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "alreadyResolved");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is invited to home and bo declined the invitation to home, when bo calls accept with bo's link to home, then it answers already-resolved and bo's lists read: none", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("bo", "home");
  await w.declines("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("bo", "home").token };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "alreadyResolved");
  assert.deepEqual(await w.listsOf("bo"), []);
});

test("given ana has the list home, bo is invited to home and the invitation to bo to home is cancelled, when bo calls accept with bo's link to home, then it answers already-resolved and bo's lists read: none", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("bo", "home");
  await w.cancels("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("bo", "home").token };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "alreadyResolved");
  assert.deepEqual(await w.listsOf("bo"), []);
});

test("given ana has the list home and bo is signed in, when bo calls accept with a link no one sent, then it answers not-known and nothing changes", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "invitation token": "no-such-token-at-all-xx" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is invited to home, when no one calls accept with bo's link to home, then it answers invalid and nothing changes", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("bo", "home");
  const session = null;
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("bo", "home").token };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is invited to home and cy is signed in, when cy calls accept with bo's link to home, then it answers accepted and cy's lists read: home (by ana, 0 pending)", async () => {
  // rules: Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("bo", "home");
  await w.person("cy");
  const session = await w.session("cy");
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("bo", "home").token };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.equal(answer?.tag ?? answer, "accepted");
  assert.deepEqual(await w.listsOf("cy"), ["home (by ana, 0 pending)"]);
});

test("given ana has the list home and bo is invited to home, when bo calls decline with bo's link to home, then it answers declined and bo's lists read: none; ana's invitations to home read: none", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("bo", "home").token };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "decline", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.equal(answer?.tag ?? answer, "declined");
  assert.deepEqual(await w.listsOf("bo"), []);
  assert.deepEqual(await w.invitationsOf("ana", "home"), []);
});

test("given ana has the list home, bo is invited to home and bo declined the invitation to home, when bo calls decline with bo's link to home, then it answers already-resolved and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("bo", "home");
  await w.declines("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("bo", "home").token };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "decline", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "alreadyResolved");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is on home, when bo calls decline with bo's link to home, then it answers already-resolved and bo's lists read: home (by ana, 0 pending)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("bo", "home").token };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "decline", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "alreadyResolved");
  assert.deepEqual(await w.listsOf("bo"), ["home (by ana, 0 pending)"]);
});

test("given ana has the list home, bo is invited to home and the invitation to bo to home is cancelled, when bo calls decline with bo's link to home, then it answers already-resolved and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("bo", "home");
  await w.cancels("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("bo", "home").token };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "decline", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "alreadyResolved");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is signed in, when bo calls decline with a link no one sent, then it answers not-known and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "invitation token": "no-such-token-at-all-xx" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "decline", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is invited to home, when no one calls decline with bo's link to home, then it answers invalid and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("bo", "home");
  const session = null;
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("bo", "home").token };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "decline", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is invited to home and cy is invited to home, when ana calls cancel invitation on home with bo's invitation to home, then it answers ok and ana's invitations to home read: cy@example.org", async () => {
  // rules: Bonds Key 21, Bonds Key 33, Invitation Operation 16, Key 24, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("bo", "home");
  await w.invites("cy", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "invitation id": w.inv("bo", "home").id };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "cancel invitation", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.invitationsOf("ana", "home"), ["cy@example.org"]);
});

test("given ana has the list home, bo is on home and cy is invited to home, when bo calls cancel invitation on home with cy's invitation to home, then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 21, Bonds Key 33, Invitation Operation 16, Key 24, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.invites("cy", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "invitation id": w.inv("cy", "home").id };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "cancel invitation", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is signed in and cy is invited to home, when bo calls cancel invitation on home with cy's invitation to home, then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 21, Bonds Key 33, Invitation Operation 16, Key 24, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.person("bo");
  await w.invites("cy", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "invitation id": w.inv("cy", "home").id };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "cancel invitation", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and cy is invited to home, when no one calls cancel invitation on home with cy's invitation to home, then it answers invalid and nothing changes", async () => {
  // rules: Bonds Key 21, Bonds Key 33, Invitation Operation 16, Key 24, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("cy", "home");
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "invitation id": w.inv("cy", "home").id };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "cancel invitation", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, ana has the list work and bo is invited to home, when ana calls cancel invitation on work with bo's invitation to home, then it answers not-known and nothing changes", async () => {
  // rules: Bonds Key 21, Bonds Key 33, Invitation Operation 16, Key 24, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("ana", "work");
  await w.invites("bo", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("work"), "invitation id": w.inv("bo", "home").id };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "cancel invitation", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is invited to home and the invitation to bo to home is cancelled, when ana calls cancel invitation on home with bo's invitation to home, then it answers already-resolved and nothing changes", async () => {
  // rules: Bonds Key 21, Bonds Key 33, Invitation Operation 16, Key 24, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("bo", "home");
  await w.cancels("bo", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "invitation id": w.inv("bo", "home").id };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "cancel invitation", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "alreadyResolved");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is on home, when ana calls cancel invitation on home with bo's invitation to home, then it answers already-resolved and nothing changes", async () => {
  // rules: Bonds Key 21, Bonds Key 33, Invitation Operation 16, Key 24, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "invitation id": w.inv("bo", "home").id };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "cancel invitation", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "alreadyResolved");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is invited to home and bo declined the invitation to home, when ana calls cancel invitation on home with bo's invitation to home, then it answers already-resolved and nothing changes", async () => {
  // rules: Bonds Key 21, Bonds Key 33, Invitation Operation 16, Key 24, Key 34
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("bo", "home");
  await w.declines("bo", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "invitation id": w.inv("bo", "home").id };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "cancel invitation", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "alreadyResolved");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is invited to home and cy is invited to home, when ana calls read invitations on home, then it answers the invitations: bo@example.org, cy@example.org and nothing changes", async () => {
  // rules: Bonds Key 21, Invitation Operation 66, Key 24, Operation 67
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("bo", "home");
  await w.invites("cy", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read invitations", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shapeInvitations(w.ok(out)), ["bo@example.org", "cy@example.org"]);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home and cy is invited to home, when ana calls read invitations on home, then it answers the invitations: cy@example.org and nothing changes", async () => {
  // rules: Bonds Key 21, Invitation Operation 66, Key 24, Operation 67
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.invites("cy", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read invitations", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shapeInvitations(w.ok(out)), ["cy@example.org"]);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when ana calls read invitations on home, then it answers no invitations and nothing changes", async () => {
  // rules: Bonds Key 21, Invitation Operation 66, Key 24, Operation 67
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read invitations", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shapeInvitations(w.ok(out)), []);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is on home, when ana calls read invitations on home, then it answers no invitations and nothing changes", async () => {
  // rules: Bonds Key 21, Invitation Operation 66, Key 24, Operation 67
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read invitations", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shapeInvitations(w.ok(out)), []);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is invited to home and bo declined the invitation to home, when ana calls read invitations on home, then it answers no invitations and nothing changes", async () => {
  // rules: Bonds Key 21, Invitation Operation 66, Key 24, Operation 67
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("bo", "home");
  await w.declines("bo", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read invitations", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shapeInvitations(w.ok(out)), []);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is invited to home and the invitation to bo to home is cancelled, when ana calls read invitations on home, then it answers no invitations and nothing changes", async () => {
  // rules: Bonds Key 21, Invitation Operation 66, Key 24, Operation 67
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("bo", "home");
  await w.cancels("bo", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read invitations", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shapeInvitations(w.ok(out)), []);
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home and cy is invited to home, when bo calls read invitations on home, then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 21, Invitation Operation 66, Key 24, Operation 67
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.invites("cy", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read invitations", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is signed in, when bo calls read invitations on home, then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 21, Invitation Operation 66, Key 24, Operation 67
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read invitations", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when no one calls read invitations on home, then it answers invalid and nothing changes", async () => {
  // rules: Bonds Key 21, Invitation Operation 66, Key 24, Operation 67
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read invitations", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home is deleted, when ana calls read invitations on home, then it answers not-known and nothing changes", async () => {
  // rules: Bonds Key 21, Invitation Operation 66, Key 24, Operation 67
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.removes("home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read invitations", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is on home, when bo calls leave list on home, then it answers ok and bo's lists read: none; home's people read: ana", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "leave list", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.listsOf("bo"), []);
  assert.deepEqual(await w.peopleOf("home"), ["ana"]);
});

test("given ana has the list home, bo is on home, home holds milk and eggs and milk is held by bo, when bo calls leave list on home, then it answers ok and home reads 1 milk, 2 eggs", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.takes("milk", "bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "leave list", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, bo is on home, home holds milk and eggs, milk is held by bo and milk is done by bo, when bo calls leave list on home, then it answers ok and home reads 1 milk (done by bo) (held by bo), 2 eggs", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.takes("milk", "bo");
  await w.done("milk", "bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "leave list", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: "bo", heldBy: "bo", due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, bo is on home, ana has the list work and bo is on work, when bo calls leave list on home, then it answers ok and bo's lists read: work (by ana, 0 pending)", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.has("ana", "work");
  await w.joins("bo", "work");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "leave list", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.listsOf("bo"), ["work (by ana, 0 pending)"]);
});

test("given ana has the list home, when ana calls leave list on home, then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "leave list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is signed in, when bo calls leave list on home, then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "leave list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is on home, when bo calls leave list on a list no one made, then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": "no-such-list" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "leave list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is on home, when no one calls leave list on home, then it answers invalid and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "leave list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk and eggs, when ana calls take on home with milk, then it answers the assignment's id and home reads 1 milk (held by ana), 2 eggs; home's milk claims read: ana active", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "take", session, input, (m) => sent.push(m));
  assert.equal(typeof w.ok(out), "string");
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: "ana", due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.claimsOf("home", "milk"), ["ana active"]);
});

test("given ana has the list home, bo is on home and home holds milk and eggs, when bo calls take on home with milk, then it answers the assignment's id and home reads 1 milk (held by bo), 2 eggs", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "take", session, input, (m) => sent.push(m));
  assert.equal(typeof w.ok(out), "string");
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: "bo", due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, bo is on home, home holds milk and milk is held by bo, when ana calls take on home with milk, then it answers already-assigned and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.takes("milk", "bo");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "take", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "alreadyAssigned");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, home holds milk and milk is held by bo, when bo calls take on home with milk, then it answers already-assigned and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.takes("milk", "bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "take", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "alreadyAssigned");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and milk is done, when ana calls take on home with milk, then it answers not-known and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.done("milk");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "take", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and milk is removed, when ana calls take on home with milk, then it answers not-known and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.takesOut("milk");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "take", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls take on home with a task no one added, then it answers not-known and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": "no such task" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "take", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and bo is signed in, when bo calls take on home with milk, then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "take", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when no one calls take on home with milk, then it answers invalid and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "take", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and home is deleted, when ana calls take on home with milk, then it answers not-known and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.removes("home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "take", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, home holds milk and eggs and milk is held by bo, when bo calls drop on home with milk, then it answers ok and home reads 1 milk, 2 eggs; home's milk claims read: bo recalled", async () => {
  // rules: Assignment Operation 66, Operation 70
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.takes("milk", "bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "drop", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.claimsOf("home", "milk"), ["bo recalled"]);
});

test("given ana has the list home, bo is on home, home holds milk, cy is on home and milk is held by bo, when cy calls drop on home with milk, then it answers not-held and nothing changes", async () => {
  // rules: Assignment Operation 66, Operation 70
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.joins("cy", "home");
  await w.takes("milk", "bo");
  const session = await w.session("cy");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "drop", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notHeld");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, home holds milk and milk is held by bo, when ana calls drop on home with milk, then it answers not-held and nothing changes", async () => {
  // rules: Assignment Operation 66, Operation 70
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.takes("milk", "bo");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "drop", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notHeld");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home and home holds milk, when bo calls drop on home with milk, then it answers ok and nothing changes", async () => {
  // rules: Assignment Operation 66, Operation 70
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "drop", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and milk is done, when ana calls drop on home with milk, then it answers not-known and nothing changes", async () => {
  // rules: Assignment Operation 66, Operation 70
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.done("milk");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "drop", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls drop on home with a task no one added, then it answers not-known and nothing changes", async () => {
  // rules: Assignment Operation 66, Operation 70
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": "no such task" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "drop", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and bo is signed in, when bo calls drop on home with milk, then it answers denied and nothing changes", async () => {
  // rules: Assignment Operation 66, Operation 70
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "drop", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when no one calls drop on home with milk, then it answers invalid and nothing changes", async () => {
  // rules: Assignment Operation 66, Operation 70
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "drop", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and home is deleted, when ana calls drop on home with milk, then it answers not-known and nothing changes", async () => {
  // rules: Assignment Operation 66, Operation 70
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.removes("home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "drop", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, home holds milk and eggs and milk is held by bo, when ana calls unassign on home with milk, then it answers ok and home reads 1 milk, 2 eggs; home's milk claims read: bo recalled", async () => {
  // rules: Assignment Operation 49, Operation 52
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.takes("milk", "bo");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "unassign", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.claimsOf("home", "milk"), ["bo recalled"]);
});

test("given ana has the list home and home holds milk, when ana calls unassign on home with milk, then it answers ok and nothing changes", async () => {
  // rules: Assignment Operation 49, Operation 52
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "unassign", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, home holds milk and milk is held by bo, when bo calls unassign on home with milk, then it answers denied and nothing changes", async () => {
  // rules: Assignment Operation 49, Operation 52
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.takes("milk", "bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "unassign", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and bo is signed in, when bo calls unassign on home with milk, then it answers denied and nothing changes", async () => {
  // rules: Assignment Operation 49, Operation 52
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "unassign", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when no one calls unassign on home with milk, then it answers invalid and nothing changes", async () => {
  // rules: Assignment Operation 49, Operation 52
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "unassign", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls unassign on home with a task no one added, then it answers not-known and nothing changes", async () => {
  // rules: Assignment Operation 49, Operation 52
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": "no such task" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "unassign", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and milk is done, when ana calls unassign on home with milk, then it answers not-known and nothing changes", async () => {
  // rules: Assignment Operation 49, Operation 52
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.done("milk");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "unassign", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and home is deleted, when ana calls unassign on home with milk, then it answers not-known and nothing changes", async () => {
  // rules: Assignment Operation 49, Operation 52
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.removes("home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "unassign", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, cy is on home, home holds milk and milk is held by bo, when ana calls reassign on home with milk and cy, then it answers ok and home reads 1 milk (held by cy); home's milk claims read: bo transferred, cy active", async () => {
  // rules: Assignment Operation 26
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.joins("cy", "home");
  await w.holds("home", ["milk"]);
  await w.takes("milk", "bo");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new assignee": w.people.get("cy")!.actor };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reassign", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: "cy", due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.claimsOf("home", "milk"), ["bo transferred", "cy active"]);
});

test("given ana has the list home, bo is on home, home holds milk and milk is held by bo, when ana calls reassign on home with milk and ana, then it answers ok and home reads 1 milk (held by ana)", async () => {
  // rules: Assignment Operation 26
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.takes("milk", "bo");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new assignee": w.people.get("ana")!.actor };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reassign", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: "ana", due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, bo is on home and home holds milk, when ana calls reassign on home with milk and bo, then it answers ok and home reads 1 milk (held by bo); home's milk claims read: bo active", async () => {
  // rules: Assignment Operation 26
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new assignee": w.people.get("bo")!.actor };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reassign", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: "bo", due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.claimsOf("home", "milk"), ["bo active"]);
});

test("given ana has the list home, bo is on home, cy is signed in and home holds milk, when ana calls reassign on home with milk and cy, then it answers denied and nothing changes", async () => {
  // rules: Assignment Operation 26
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.person("cy");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new assignee": w.people.get("cy")!.actor };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reassign", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, cy is signed in, home holds milk and milk is held by bo, when ana calls reassign on home with milk and cy, then it answers denied and nothing changes", async () => {
  // rules: Assignment Operation 26
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.person("cy");
  await w.holds("home", ["milk"]);
  await w.takes("milk", "bo");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new assignee": w.people.get("cy")!.actor };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reassign", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, home holds milk and milk is held by bo, when bo calls reassign on home with milk and ana, then it answers denied and nothing changes", async () => {
  // rules: Assignment Operation 26
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.takes("milk", "bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new assignee": w.people.get("ana")!.actor };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reassign", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and bo is signed in, when bo calls reassign on home with milk and ana, then it answers denied and nothing changes", async () => {
  // rules: Assignment Operation 26
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new assignee": w.people.get("ana")!.actor };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reassign", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, home holds milk and milk is held by bo, when no one calls reassign on home with milk and ana, then it answers invalid and nothing changes", async () => {
  // rules: Assignment Operation 26
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.takes("milk", "bo");
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new assignee": w.people.get("ana")!.actor };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reassign", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, home holds milk and milk is held by bo, when ana calls reassign on home with a task no one added and ana, then it answers not-known and nothing changes", async () => {
  // rules: Assignment Operation 26
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.takes("milk", "bo");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": "no such task", "new assignee": w.people.get("ana")!.actor };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reassign", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, home holds milk, milk is held by bo and milk is done, when ana calls reassign on home with milk and ana, then it answers not-known and nothing changes", async () => {
  // rules: Assignment Operation 26
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.takes("milk", "bo");
  await w.done("milk");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new assignee": w.people.get("ana")!.actor };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reassign", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, ana has the list work, home holds milk and eggs and work holds invoice, when ana calls move to list on home with milk and work, then it answers ok and home reads 1 eggs; work reads 1 invoice, 2 milk", async () => {
  // rules: Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("ana", "work");
  await w.holds("home", ["milk", "eggs"]);
  await w.holds("work", ["invoice"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new list id": w.list("work") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.reads("work"), [{ place: 1, words: "invoice", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, ana has the list work, home holds milk (note: the oat kind) and milk is due 2026-12-12, when ana calls move to list on home with milk and work, then it answers ok and home reads none; work reads 1 milk (note: the oat kind) (due 2026-12-12)", async () => {
  // rules: Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("ana", "work");
  await w.holds("home", ["milk (note: the oat kind)"]);
  await w.dueOn("milk", "2026-12-12");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new list id": w.list("work") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), []);
  assert.deepEqual(await w.reads("work"), [{ place: 1, words: "milk", note: "the oat kind", doneBy: null, heldBy: null, due: "2026-12-12", mark: null, reaction: null }]);
});

test("given ana has the list home, bo is on home, ana has the list work, bo is on work, home holds milk, milk is held by bo and milk carries heart from bo, when ana calls move to list on home with milk and work, then it answers ok and work reads 1 milk (held by bo) (heart by bo); work's milk claims read: bo active", async () => {
  // rules: Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.has("ana", "work");
  await w.joins("bo", "work");
  await w.holds("home", ["milk"]);
  await w.takes("milk", "bo");
  await w.reacts("milk", "bo", "heart");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new list id": w.list("work") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("work"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: "bo", due: null, mark: null, reaction: "heart by bo" }]);
  assert.deepEqual(await w.claimsOf("work", "milk"), ["bo active"]);
});

test("given ana has the list home, bo is on home, ana has the list work, home holds milk, milk is held by bo and milk carries fire from bo, when ana calls move to list on home with milk and work, then it answers ok and work reads 1 milk; work's milk claims read: bo recalled", async () => {
  // rules: Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.has("ana", "work");
  await w.holds("home", ["milk"]);
  await w.takes("milk", "bo");
  await w.reacts("milk", "bo", "fire");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new list id": w.list("work") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("work"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.claimsOf("work", "milk"), ["bo recalled"]);
});

test("given ana has the list home, ana has the list work, home holds milk and milk is moved to work, when ana calls move to list on home with milk and work, then it answers not-known and nothing changes", async () => {
  // rules: Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("ana", "work");
  await w.holds("home", ["milk"]);
  await w.moves("milk", "work");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new list id": w.list("work") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, ana has the list work, home holds milk and milk is moved to work, when ana calls move to list on work with milk and home, then it answers ok and home reads 1 milk; work reads none", async () => {
  // rules: Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("ana", "work");
  await w.holds("home", ["milk"]);
  await w.moves("milk", "work");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("work"), "task id": w.task("milk"), "new list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.reads("work"), []);
});

test("given ana has the list home, bo has the list bos and home holds milk, when ana calls move to list on home with milk and bos, then it answers denied and nothing changes", async () => {
  // rules: Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("bo", "bos");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new list id": w.list("bos") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo has the list bos, bo is on home and home holds milk, when bo calls move to list on home with milk and bos, then it answers denied and nothing changes", async () => {
  // rules: Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("bo", "bos");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new list id": w.list("bos") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo has the list bos, ana is on bos and home holds milk, when ana calls move to list on home with milk and bos, then it answers denied and nothing changes", async () => {
  // rules: Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("bo", "bos");
  await w.joins("ana", "bos");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new list id": w.list("bos") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, ana has the list work, bo is on work and home holds milk, when bo calls move to list on home with milk and work, then it answers denied and nothing changes", async () => {
  // rules: Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.has("ana", "work");
  await w.joins("bo", "work");
  await w.holds("home", ["milk"]);
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new list id": w.list("work") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, ana has the list work, home holds milk and work holds milk, when ana calls move to list on home with milk and work, then it answers duplicate-active and nothing changes", async () => {
  // rules: Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("ana", "work");
  await w.holds("home", ["milk"]);
  await w.holds("work", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new list id": w.list("work") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "duplicateActive");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls move to list on home with milk and home, then it answers invalid-request and nothing changes", async () => {
  // rules: Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidRequest");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, ana has the list old, old is deleted and home holds milk, when ana calls move to list on home with milk and old, then it answers not-known and nothing changes", async () => {
  // rules: Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("ana", "old");
  await w.removes("old");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new list id": w.list("old") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls move to list on home with milk and a list no one made, then it answers denied and nothing changes", async () => {
  // rules: Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new list id": "no-such-list" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, ana has the list work, home holds milk and milk is done, when ana calls move to list on home with milk and work, then it answers not-known and nothing changes", async () => {
  // rules: Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("ana", "work");
  await w.holds("home", ["milk"]);
  await w.done("milk");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new list id": w.list("work") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, ana has the list work and home holds milk, when ana calls move to list on home with a task no one added and work, then it answers not-known and nothing changes", async () => {
  // rules: Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("ana", "work");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": "no such task", "new list id": w.list("work") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, ana has the list work, home holds milk and bo is signed in, when bo calls move to list on home with milk and work, then it answers denied and nothing changes", async () => {
  // rules: Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("ana", "work");
  await w.holds("home", ["milk"]);
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new list id": w.list("work") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, ana has the list work and home holds milk, when no one calls move to list on home with milk and work, then it answers invalid and nothing changes", async () => {
  // rules: Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("ana", "work");
  await w.holds("home", ["milk"]);
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new list id": w.list("work") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk and eggs, when ana calls set due date on home with milk and \"2026-12-12\", then it answers ok and home reads 1 milk (due 2026-12-12), 2 eggs", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-12-12" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: "2026-12-12", mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, home holds milk and milk is due 2026-12-12, when ana calls set due date on home with milk and \"2026-12-10\", then it answers ok and home reads 1 milk (due 2026-12-10)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.dueOn("milk", "2026-12-12");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-12-10" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: "2026-12-10", mark: null, reaction: null }]);
});

test("given ana has the list home, home holds milk and the clock reads 2026-12-09T15:00:00Z, when ana calls set due date on home with milk and \"2026-12-12\", then it answers ok and home reads 1 milk (due 2026-12-12)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  w.at("2026-12-09T15:00:00Z");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-12-12" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: "2026-12-12", mark: null, reaction: null }]);
});

test("given ana has the list home, home holds milk and the clock reads 2026-12-09T23:30:00Z, when ana calls set due date on home with milk and \"2026-12-08\", then it answers ok and home reads 1 milk (due 2026-12-08, overdue)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  w.at("2026-12-09T23:30:00Z");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-12-08" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: "2026-12-08", mark: "overdue", reaction: null }]);
});

test("given ana has the list home, home holds milk and the clock reads 2026-12-09T23:30:00Z, when ana calls set due date on home with milk and \"2026-12-09\", then it answers ok and home reads 1 milk (due 2026-12-09, due today)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  w.at("2026-12-09T23:30:00Z");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-12-09" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: "2026-12-09", mark: "due today", reaction: null }]);
});

test("given ana has the list home, home holds milk and the clock reads 2026-12-10T00:00:00Z, when ana calls set due date on home with milk and \"2026-12-09\", then it answers ok and home reads 1 milk (due 2026-12-09, overdue)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  w.at("2026-12-10T00:00:00Z");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-12-09" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: "2026-12-09", mark: "overdue", reaction: null }]);
});

test("given ana has the list home, home holds milk and the clock reads 2026-12-10T00:00:00Z, when ana calls set due date on home with milk and \"2026-12-10\", then it answers ok and home reads 1 milk (due 2026-12-10, due today)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  w.at("2026-12-10T00:00:00Z");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-12-10" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: "2026-12-10", mark: "due today", reaction: null }]);
});

test("given ana has the list home, home holds milk and the clock reads 2026-12-10T03:00:00Z, when ana calls set due date on home with milk and \"2026-12-09\", then it answers ok and home reads 1 milk (due 2026-12-09, overdue)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  w.at("2026-12-10T03:00:00Z");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-12-09" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: "2026-12-09", mark: "overdue", reaction: null }]);
});

test("given ana has the list home and home holds milk, when ana calls set due date on home with milk and \"2028-02-29\", then it answers ok and home reads 1 milk (due 2028-02-29)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2028-02-29" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: "2028-02-29", mark: null, reaction: null }]);
});

test("given ana has the list home and home holds milk, when ana calls set due date on home with milk and \"2026-02-29\", then it answers invalid-date and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-02-29" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidDate");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls set due date on home with milk and \"2026-13-01\", then it answers invalid-date and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-13-01" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidDate");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls set due date on home with milk and \"December 9\", then it answers invalid-date and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "December 9" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidDate");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls set due date on home with milk and \"2026-12-00\", then it answers invalid-date and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-12-00" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidDate");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls set due date on home with milk and \"\", then it answers invalid-date and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidDate");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls set due date on home with milk and \"  \", then it answers invalid-date and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "  " };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidDate");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls set due date on home with milk and \"0000-12-31\", then it answers invalid-date and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "0000-12-31" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidDate");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls set due date on home with milk and \"10000-01-01\", then it answers invalid-date and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "10000-01-01" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidDate");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls set due date on home with milk and 20261209, then it answers invalid-date and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": 20261209 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidDate");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk, milk is due 2026-12-01, milk is done and the clock reads 2026-12-03T00:00:00Z, when ana calls set due date on home with milk and \"2026-12-13\", then it answers not-known and home reads 1 milk (done by ana) (due 2026-12-01)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.dueOn("milk", "2026-12-01");
  await w.done("milk");
  w.at("2026-12-03T00:00:00Z");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-12-13" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: "ana", heldBy: null, due: "2026-12-01", mark: null, reaction: null }]);
});

test("given ana has the list home and home holds milk, when ana calls set due date on home with a task no one added and \"2026-12-12\", then it answers not-known and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": "no such task", "due day": "2026-12-12" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls set due date on home with a task no one added and \"2026-02-29\", then it answers not-known and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": "no such task", "due day": "2026-02-29" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home and home holds milk, when bo calls set due date on home with milk and \"2026-12-12\", then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-12-12" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and bo is signed in, when bo calls set due date on home with milk and \"2026-12-12\", then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-12-12" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when no one calls set due date on home with milk and \"2026-12-12\", then it answers invalid and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-12-12" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk, ana made the agent bot, bot has a key and bot is on home, when bot calls set due date on home with milk and \"2026-12-12\", then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.joins("bot", "home");
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-12-12" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana made the agent bot, bot has a key, bot has the list home and home holds milk, when bot calls set due date on home with milk and \"2026-12-12\", then it answers ok and home reads 1 milk (due 2026-12-12)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.has("bot", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-12-12" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: "2026-12-12", mark: null, reaction: null }]);
});

test("given ana has the list home, home holds milk and eggs and milk is due 2026-12-12, when ana calls clear due date on home with milk, then it answers ok and home reads 1 milk, 2 eggs", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.dueOn("milk", "2026-12-12");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear due date", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home and home holds milk, when ana calls clear due date on home with milk, then it answers ok and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear due date", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, home holds milk and milk is due 2026-12-12, when bo calls clear due date on home with milk, then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.dueOn("milk", "2026-12-12");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and bo is signed in, when bo calls clear due date on home with milk, then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when no one calls clear due date on home with milk, then it answers invalid and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and milk is done, when ana calls clear due date on home with milk, then it answers not-known and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.done("milk");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls clear due date on home with a task no one added, then it answers not-known and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": "no such task" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home and home holds milk, when bo calls set reaction on home with milk and \"fire\", then it answers ok and home reads 1 milk (fire by bo)", async () => {
  // rules: Reaction Operation 36, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "fire" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: "fire by bo" }]);
});

test("given ana has the list home, bo is on home, home holds milk and milk carries fire from bo, when bo calls set reaction on home with milk and \"fire\", then it answers ok and nothing changes", async () => {
  // rules: Reaction Operation 36, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.reacts("milk", "bo", "fire");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "fire" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, cy is on home, home holds milk and milk carries heart from bo, when cy calls set reaction on home with milk and \"ice\", then it answers already-reacted and nothing changes", async () => {
  // rules: Reaction Operation 36, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.joins("cy", "home");
  await w.holds("home", ["milk"]);
  await w.reacts("milk", "bo", "heart");
  const session = await w.session("cy");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "ice" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "alreadyReacted");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, cy is on home, home holds milk and milk carries heart from bo, when cy calls set reaction on home with milk and \"heart\", then it answers already-reacted and nothing changes", async () => {
  // rules: Reaction Operation 36, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.joins("cy", "home");
  await w.holds("home", ["milk"]);
  await w.reacts("milk", "bo", "heart");
  const session = await w.session("cy");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "heart" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "alreadyReacted");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, home holds milk and milk carries heart from bo, when bo calls set reaction on home with milk and \"ice\", then it answers already-reacted and nothing changes", async () => {
  // rules: Reaction Operation 36, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.reacts("milk", "bo", "heart");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "ice" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "alreadyReacted");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, home holds milk and milk carries heart from bo, when ana calls set reaction on home with milk and \"thumbs-down\", then it answers already-reacted and nothing changes", async () => {
  // rules: Reaction Operation 36, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.reacts("milk", "bo", "heart");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "thumbs-down" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "alreadyReacted");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home and home holds milk, when bo calls set reaction on home with milk and \"heart\", then it answers ok and home reads 1 milk (heart by bo)", async () => {
  // rules: Reaction Operation 36, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "heart" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: "heart by bo" }]);
});

test("given ana has the list home, bo is on home and home holds milk, when bo calls set reaction on home with milk and \"ice\", then it answers ok and home reads 1 milk (ice by bo)", async () => {
  // rules: Reaction Operation 36, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "ice" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: "ice by bo" }]);
});

test("given ana has the list home, bo is on home and home holds milk, when bo calls set reaction on home with milk and \"thumbs-up\", then it answers ok and home reads 1 milk (thumbs-up by bo)", async () => {
  // rules: Reaction Operation 36, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "thumbs-up" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: "thumbs-up by bo" }]);
});

test("given ana has the list home, bo is on home and home holds milk, when bo calls set reaction on home with milk and \"thumbs-down\", then it answers ok and home reads 1 milk (thumbs-down by bo)", async () => {
  // rules: Reaction Operation 36, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "thumbs-down" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: "thumbs-down by bo" }]);
});

test("given ana has the list home, bo is on home and home holds milk, when bo calls set reaction on home with milk and \"eyes\", then it answers ok and home reads 1 milk (eyes by bo)", async () => {
  // rules: Reaction Operation 36, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "eyes" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: "eyes by bo" }]);
});

test("given ana has the list home, bo is on home, home holds milk and milk is done, when bo calls set reaction on home with milk and \"eyes\", then it answers ok and home reads 1 milk (done by ana) (eyes by bo)", async () => {
  // rules: Reaction Operation 36, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.done("milk");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "eyes" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: "ana", heldBy: null, due: null, mark: null, reaction: "eyes by bo" }]);
});

test("given ana has the list home, bo is on home and home holds milk, when bo calls set reaction on home with milk and \"wow\", then it answers invalid-reaction-name and nothing changes", async () => {
  // rules: Reaction Operation 36, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "wow" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidReactionName");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home and home holds milk, when bo calls set reaction on home with milk and \"Heart\", then it answers invalid-reaction-name and nothing changes", async () => {
  // rules: Reaction Operation 36, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "Heart" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidReactionName");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home and home holds milk, when bo calls set reaction on home with milk and 7, then it answers invalid-reaction-name and nothing changes", async () => {
  // rules: Reaction Operation 36, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": 7 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidReactionName");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home and home holds milk, when bo calls set reaction on home with a task no one added and \"heart\", then it answers not-known and nothing changes", async () => {
  // rules: Reaction Operation 36, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": "no such task", "reaction name": "heart" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and bo is signed in, when bo calls set reaction on home with milk and \"ice\", then it answers denied and nothing changes", async () => {
  // rules: Reaction Operation 36, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "ice" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when no one calls set reaction on home with milk and \"ice\", then it answers invalid and nothing changes", async () => {
  // rules: Reaction Operation 36, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "ice" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, home holds milk and milk carries heart from bo, when ana calls replace reaction on home with milk and \"thumbs-down\", then it answers ok and home reads 1 milk (thumbs-down by ana)", async () => {
  // rules: Operation 32, Reaction Operation 31, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.reacts("milk", "bo", "heart");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "thumbs-down" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "replace reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: "thumbs-down by ana" }]);
});

test("given ana has the list home and home holds milk, when ana calls replace reaction on home with milk and \"fire\", then it answers ok and home reads 1 milk (fire by ana)", async () => {
  // rules: Operation 32, Reaction Operation 31, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "fire" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "replace reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: "fire by ana" }]);
});

test("given ana has the list home, home holds milk and milk carries heart from ana, when ana calls replace reaction on home with milk and \"heart\", then it answers ok and home reads 1 milk (heart by ana)", async () => {
  // rules: Operation 32, Reaction Operation 31, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.reacts("milk", "ana", "heart");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "heart" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "replace reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: "heart by ana" }]);
});

test("given ana has the list home and home holds milk, when ana calls replace reaction on home with milk and \"wow\", then it answers invalid-reaction-name and nothing changes", async () => {
  // rules: Operation 32, Reaction Operation 31, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "wow" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "replace reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidReactionName");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls replace reaction on home with a task no one added and \"fire\", then it answers not-known and nothing changes", async () => {
  // rules: Operation 32, Reaction Operation 31, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": "no such task", "reaction name": "fire" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "replace reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home and home holds milk, when bo calls replace reaction on home with milk and \"ice\", then it answers denied and nothing changes", async () => {
  // rules: Operation 32, Reaction Operation 31, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "ice" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "replace reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and bo is signed in, when bo calls replace reaction on home with milk and \"ice\", then it answers denied and nothing changes", async () => {
  // rules: Operation 32, Reaction Operation 31, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "ice" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "replace reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when no one calls replace reaction on home with milk and \"ice\", then it answers invalid and nothing changes", async () => {
  // rules: Operation 32, Reaction Operation 31, Reaction Operation 4
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "ice" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "replace reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, home holds milk and milk carries heart from bo, when bo calls clear reaction on home with milk, then it answers ok and home reads 1 milk", async () => {
  // rules: Operation 17, Operation 18, Reaction Operation 13
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.reacts("milk", "bo", "heart");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, bo is on home, cy is on home, home holds milk and milk carries heart from bo, when cy calls clear reaction on home with milk, then it answers ok and nothing changes", async () => {
  // rules: Operation 17, Operation 18, Reaction Operation 13
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.joins("cy", "home");
  await w.holds("home", ["milk"]);
  await w.reacts("milk", "bo", "heart");
  const session = await w.session("cy");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home and home holds milk, when bo calls clear reaction on home with milk, then it answers ok and nothing changes", async () => {
  // rules: Operation 17, Operation 18, Reaction Operation 13
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and milk carries heart from ana, when ana calls clear reaction on home with milk, then it answers ok and home reads 1 milk", async () => {
  // rules: Operation 17, Operation 18, Reaction Operation 13
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.reacts("milk", "ana", "heart");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, bo is on home and home holds milk, when bo calls clear reaction on home with a task no one added, then it answers not-known and nothing changes", async () => {
  // rules: Operation 17, Operation 18, Reaction Operation 13
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": "no such task" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and bo is signed in, when bo calls clear reaction on home with milk, then it answers denied and nothing changes", async () => {
  // rules: Operation 17, Operation 18, Reaction Operation 13
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when no one calls clear reaction on home with milk, then it answers invalid and nothing changes", async () => {
  // rules: Operation 17, Operation 18, Reaction Operation 13
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, home holds milk and milk carries eyes from bo, when ana calls clear any reaction on home with milk, then it answers ok and home reads 1 milk", async () => {
  // rules: Operation 32, Reaction Operation 31
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.reacts("milk", "bo", "eyes");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear any reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home and home holds milk, when ana calls clear any reaction on home with milk, then it answers ok and nothing changes", async () => {
  // rules: Operation 32, Reaction Operation 31
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear any reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo is on home, home holds milk and milk carries eyes from bo, when bo calls clear any reaction on home with milk, then it answers denied and nothing changes", async () => {
  // rules: Operation 32, Reaction Operation 31
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk"]);
  await w.reacts("milk", "bo", "eyes");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear any reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk and bo is signed in, when bo calls clear any reaction on home with milk, then it answers denied and nothing changes", async () => {
  // rules: Operation 32, Reaction Operation 31
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear any reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when no one calls clear any reaction on home with milk, then it answers invalid and nothing changes", async () => {
  // rules: Operation 32, Reaction Operation 31
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear any reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and home holds milk, when ana calls clear any reaction on home with a task no one added, then it answers not-known and nothing changes", async () => {
  // rules: Operation 32, Reaction Operation 31
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": "no such task" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear any reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given no one has an account, when no one calls request sign up with \"dee@example.org\", then it answers ok and a sign-up link was mailed to dee@example.org", async () => {
  // rules: 
  const w = await Stand.make();
  // no person stands
  const session = null;
  const before = await w.everything();
  const input: any = { email: "dee@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "request sign up", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(sent.map((m) => [m.kind, m.email]), [["sign-up link", "dee@example.org"]]);
});

test("given no one has an account, when no one calls request sign up with \" Dee@Example.Org \", then it answers ok and a sign-up link was mailed to dee@example.org", async () => {
  // rules: 
  const w = await Stand.make();
  // no person stands
  const session = null;
  const before = await w.everything();
  const input: any = { email: " Dee@Example.Org " };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "request sign up", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(sent.map((m) => [m.kind, m.email]), [["sign-up link", "dee@example.org"]]);
});

test("given ana is signed in, when no one calls request sign up with \"ana@example.org\", then it answers ok and no mail was sent; unchanged", async () => {
  // rules: 
  const w = await Stand.make();
  await w.person("ana");
  const session = null;
  const before = await w.everything();
  const input: any = { email: "ana@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "request sign up", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.equal(sent.length, 0);
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when no one calls request sign up with \" Ana@example.org \", then it answers ok and no mail was sent; unchanged", async () => {
  // rules: 
  const w = await Stand.make();
  await w.person("ana");
  const session = null;
  const before = await w.everything();
  const input: any = { email: " Ana@example.org " };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "request sign up", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.equal(sent.length, 0);
  assert.deepEqual(await w.everything(), before);
});

test("given no one has an account, when no one calls request sign up with \"not an email\", then it answers invalid-email and no mail was sent; unchanged", async () => {
  // rules: 
  const w = await Stand.make();
  // no person stands
  const session = null;
  const before = await w.everything();
  const input: any = { email: "not an email" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "request sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidEmail");
  assert.equal(sent.length, 0);
  assert.deepEqual(await w.everything(), before);
});

test("given no one has an account, when no one calls request sign up with \" \", then it answers invalid-email and no mail was sent; unchanged", async () => {
  // rules: 
  const w = await Stand.make();
  // no person stands
  const session = null;
  const before = await w.everything();
  const input: any = { email: " " };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "request sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidEmail");
  assert.equal(sent.length, 0);
  assert.deepEqual(await w.everything(), before);
});

test("given no one has an account, when no one calls request sign up with \"x@agent.invalid\", then it answers invalid-email and no mail was sent; unchanged", async () => {
  // rules: 
  const w = await Stand.make();
  // no person stands
  const session = null;
  const before = await w.everything();
  const input: any = { email: "x@agent.invalid" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "request sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidEmail");
  assert.equal(sent.length, 0);
  assert.deepEqual(await w.everything(), before);
});

test("given no one has an account, when no one calls request sign up with an email one over the cap, then it answers invalid-email and no mail was sent; unchanged", async () => {
  // rules: 
  const w = await Stand.make();
  // no person stands
  const session = null;
  const before = await w.everything();
  const input: any = { email: "a".repeat(254) + "@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "request sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidEmail");
  assert.equal(sent.length, 0);
  assert.deepEqual(await w.everything(), before);
});

test("given dee asked to sign up, when no one calls finish sign up with dee's sign-up link with \"dee@example.org\" and dee's password and \"Dee\", then it answers a session and dee holds the session the call answered; dee can sign in with dee's password; dee's email reads dee@example.org; dee's actor type reads human", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24
  const w = await Stand.make();
  await w.asks("dee", "sign-up link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("dee", "sign-up link").token, email: "dee@example.org", password: "dee pass phrase long", "user name": "Dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish sign up", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took(String(input.email).trim().toLowerCase().split("@")[0], String(input.email).trim().toLowerCase(), input.password, issued);
  await w.holdsSession("dee");
  await w.canSignIn("dee", "dee pass phrase long");
  await w.emailReads("dee", "dee@example.org");
  assert.equal(await w.actorTypeOf("dee"), "human");
});

test("given dee asked to sign up, when no one calls finish sign up with dee's sign-up link with \"dee@example.org\" and dee's password and no user name, then it answers a session and dee holds the session the call answered; dee can sign in with dee's password", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24
  const w = await Stand.make();
  await w.asks("dee", "sign-up link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("dee", "sign-up link").token, email: "dee@example.org", password: "dee pass phrase long" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish sign up", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took(String(input.email).trim().toLowerCase().split("@")[0], String(input.email).trim().toLowerCase(), input.password, issued);
  await w.holdsSession("dee");
  await w.canSignIn("dee", "dee pass phrase long");
});

test("given dee asked to sign up, when no one calls finish sign up with dee's sign-up link with \"dee@example.org\" and \"fifteen chars!!\" and \"Dee\", then it answers a session and dee can sign in with \"fifteen chars!!\"", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24
  const w = await Stand.make();
  await w.asks("dee", "sign-up link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("dee", "sign-up link").token, email: "dee@example.org", password: "fifteen chars!!", "user name": "Dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish sign up", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took(String(input.email).trim().toLowerCase().split("@")[0], String(input.email).trim().toLowerCase(), input.password, issued);
  await w.canSignIn("dee", "fifteen chars!!");
});

test("given dee asked to sign up, when no one calls finish sign up with dee's sign-up link with \"dee@example.org\" and a password of 15 emoji and \"Dee\", then it answers a session and dee can sign in with a password of 15 emoji", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24
  const w = await Stand.make();
  await w.asks("dee", "sign-up link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("dee", "sign-up link").token, email: "dee@example.org", password: "\u{1F600}".repeat(15), "user name": "Dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish sign up", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took(String(input.email).trim().toLowerCase().split("@")[0], String(input.email).trim().toLowerCase(), input.password, issued);
  await w.canSignIn("dee", "\u{1F600}".repeat(15));
});

test("given dee asked to sign up, when no one calls finish sign up with dee's sign-up link with \"eve@example.org\" and dee's password and \"Dee\", then it answers invalid (not-known) and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24
  const w = await Stand.make();
  await w.asks("dee", "sign-up link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("dee", "sign-up link").token, email: "eve@example.org", password: "dee pass phrase long", "user name": "Dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.equal(out.value.value?.tag, "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in and ana asked to reset, when no one calls finish sign up with ana's reset link with \"ana@example.org\" and ana's password and \"Ana\", then it answers invalid (not-known) and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24
  const w = await Stand.make();
  await w.person("ana");
  await w.asks("ana", "reset link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("ana", "reset link").token, email: "ana@example.org", password: "ana pass phrase long", "user name": "Ana" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.equal(out.value.value?.tag, "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given dee is signed in, when no one calls finish sign up with dee's sign-up link with \"dee@example.org\" and dee's password and \"Dee\", then it answers invalid (exhausted) and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24
  const w = await Stand.make();
  await w.person("dee");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("dee", "sign-up link").token, email: "dee@example.org", password: "dee pass phrase long", "user name": "Dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.equal(out.value.value?.tag, "exhausted");
  assert.deepEqual(await w.everything(), before);
});

test("given dee asked to sign up and a week and a second have passed, when no one calls finish sign up with dee's sign-up link with \"dee@example.org\" and dee's password and \"Dee\", then it answers invalid (expired) and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24
  const w = await Stand.make();
  await w.asks("dee", "sign-up link");
  w.passes();
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("dee", "sign-up link").token, email: "dee@example.org", password: "dee pass phrase long", "user name": "Dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.equal(out.value.value?.tag, "expired");
  assert.deepEqual(await w.everything(), before);
});

test("given no one has an account, when no one calls finish sign up with a link no one sent with \"dee@example.org\" and \"dee pass phrase long\" and \"Dee\", then it answers invalid (not-known) and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24
  const w = await Stand.make();
  // no person stands
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": "no-such-link-token-at-all-xx", email: "dee@example.org", password: "dee pass phrase long", "user name": "Dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.equal(out.value.value?.tag, "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given dee asked to sign up, when no one calls finish sign up with dee's sign-up link with \"dee@example.org\" and \"fourteen chars\" and \"Dee\", then it answers password-too-short and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24
  const w = await Stand.make();
  await w.asks("dee", "sign-up link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("dee", "sign-up link").token, email: "dee@example.org", password: "fourteen chars", "user name": "Dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "passwordTooShort");
  assert.deepEqual(await w.everything(), before);
});

test("given dee asked to sign up, when no one calls finish sign up with dee's sign-up link with \"dee@example.org\" and a password of 14 emoji and \"Dee\", then it answers password-too-short and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24
  const w = await Stand.make();
  await w.asks("dee", "sign-up link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("dee", "sign-up link").token, email: "dee@example.org", password: "\u{1F600}".repeat(14), "user name": "Dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "passwordTooShort");
  assert.deepEqual(await w.everything(), before);
});

test("given dee asked to sign up, when no one calls finish sign up with dee's sign-up link with \"dee@example.org\" and \"\" and \"Dee\", then it answers password-too-short and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24
  const w = await Stand.make();
  await w.asks("dee", "sign-up link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("dee", "sign-up link").token, email: "dee@example.org", password: "", "user name": "Dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "passwordTooShort");
  assert.deepEqual(await w.everything(), before);
});

test("given dee asked to sign up, when no one calls finish sign up with dee's sign-up link with \"dee@example.org\" and not a string and \"Dee\", then it answers invalid-request and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24
  const w = await Stand.make();
  await w.asks("dee", "sign-up link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("dee", "sign-up link").token, email: "dee@example.org", password: 7, "user name": "Dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidRequest");
  assert.deepEqual(await w.everything(), before);
});

test("given dee asked to sign up, when no one calls finish sign up with dee's sign-up link with \"dee@example.org\" and dee's password and a user name one over the cap, then it answers invalid-user-name and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24
  const w = await Stand.make();
  await w.asks("dee", "sign-up link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("dee", "sign-up link").token, email: "dee@example.org", password: "dee pass phrase long", "user name": "x".repeat(65) };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidUserName");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and dee is invited to home without an account, when no one calls accept and sign up with dee's link to home with dee's password and \"dee\", then it answers a session and dee holds the session the call answered; dee can sign in with dee's password; dee's lists read: home (by ana, 0 pending); home's people read: ana, dee; ana's invitations to home read: none", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Invitation Operation 16, Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("dee", "home", false);
  const session = null;
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("dee", "home").token, password: "dee pass phrase long", "user name": "dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept and sign up", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took("dee", "dee@example.org", input.password, issued);
  await w.holdsSession("dee");
  await w.canSignIn("dee", "dee pass phrase long");
  assert.deepEqual(await w.listsOf("dee"), ["home (by ana, 0 pending)"]);
  assert.deepEqual(await w.peopleOf("home"), ["ana", "dee"]);
  assert.deepEqual(await w.invitationsOf("ana", "home"), []);
});

test("given ana has the list home and dee is invited to home without an account, when no one calls accept and sign up with dee's link to home with dee's password and no user name, then it answers a session and dee holds the session the call answered; dee's lists read: home (by ana, 0 pending)", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Invitation Operation 16, Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("dee", "home", false);
  const session = null;
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("dee", "home").token, password: "dee pass phrase long" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept and sign up", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took("dee", "dee@example.org", input.password, issued);
  await w.holdsSession("dee");
  assert.deepEqual(await w.listsOf("dee"), ["home (by ana, 0 pending)"]);
});

test("given ana has the list home and dee is invited to home without an account, when no one calls accept and sign up with dee's link to home with \"fourteen chars\" and \"Dee\", then it answers password-too-short and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Invitation Operation 16, Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("dee", "home", false);
  const session = null;
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("dee", "home").token, password: "fourteen chars", "user name": "Dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept and sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "passwordTooShort");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and dee is invited to home without an account, when no one calls accept and sign up with dee's link to home with not a string and \"Dee\", then it answers invalid-request and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Invitation Operation 16, Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("dee", "home", false);
  const session = null;
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("dee", "home").token, password: 7, "user name": "Dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept and sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidRequest");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and dee is invited to home without an account, when no one calls accept and sign up with dee's link to home with dee's password and a user name one over the cap, then it answers invalid-user-name and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Invitation Operation 16, Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("dee", "home", false);
  const session = null;
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("dee", "home").token, password: "dee pass phrase long", "user name": "x".repeat(65) };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept and sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidUserName");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and dee is invited to home without an account, when no one calls accept and sign up with a link no one sent with dee's password and \"Dee\", then it answers not-known and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Invitation Operation 16, Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("dee", "home", false);
  const session = null;
  const before = await w.everything();
  const input: any = { "invitation token": "no-such-token-at-all-xx", password: "dee pass phrase long", "user name": "Dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept and sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, dee is invited to home without an account and the invitation to dee to home is cancelled, when no one calls accept and sign up with dee's link to home with dee's password and \"dee\", then it answers already-resolved and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Invitation Operation 16, Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("dee", "home", false);
  await w.cancels("dee", "home");
  const session = null;
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("dee", "home").token, password: "dee pass phrase long", "user name": "dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept and sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "alreadyResolved");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is invited to home, when no one calls accept and sign up with bo's link to home with bo's password and \"Bo\", then it answers email-taken and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Invitation Operation 16, Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("bo", "home");
  const session = null;
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("bo", "home").token, password: "bo pass phrase long", "user name": "Bo" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept and sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "emailTaken");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is on home, when no one calls accept and sign up with bo's link to home with bo's password and \"Bo\", then it answers already-resolved and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Invitation Operation 16, Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  const session = null;
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("bo", "home").token, password: "bo pass phrase long", "user name": "Bo" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept and sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "alreadyResolved");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, dee is invited to home without an account and a week and a second have passed, when no one calls accept and sign up with dee's link to home with dee's password and \"dee\", then it answers expired and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Invitation Operation 16, Key 24, Ordering 2
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("dee", "home", false);
  w.passes();
  const session = null;
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("dee", "home").token, password: "dee pass phrase long", "user name": "dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept and sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "expired");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when no one calls sign in with \"ana@example.org\" with ana's password, then it answers a session and ana holds the session the call answered", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.person("ana");
  const session = null;
  const before = await w.everything();
  const input: any = { email: "ana@example.org", password: "ana pass phrase long" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took(String(input.email).trim().toLowerCase().split("@")[0], String(input.email).trim().toLowerCase(), null, issued);
  await w.holdsSession("ana");
});

test("given ana is signed in, when no one calls sign in with \" Ana@Example.Org \" with ana's password, then it answers a session and ana holds the session the call answered", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.person("ana");
  const session = null;
  const before = await w.everything();
  const input: any = { email: " Ana@Example.Org ", password: "ana pass phrase long" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took(String(input.email).trim().toLowerCase().split("@")[0], String(input.email).trim().toLowerCase(), null, issued);
  await w.holdsSession("ana");
});

test("given ana is signed in, when no one calls sign in with \"ana@example.org\" with \"battery\", then it answers failed-verification and nothing changes", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.person("ana");
  const session = null;
  const before = await w.everything();
  const input: any = { email: "ana@example.org", password: "battery" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "failedVerification");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when no one calls sign in with \"bo@example.org\" with \"battery\", then it answers failed-verification and nothing changes", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.person("ana");
  const session = null;
  const before = await w.everything();
  const input: any = { email: "bo@example.org", password: "battery" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "failedVerification");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when no one calls sign in with an email one over the cap with \"battery\", then it answers invalid-request and nothing changes", async () => {
  // rules: Bonds Key 22, Key 24
  const w = await Stand.make();
  await w.person("ana");
  const session = null;
  const before = await w.everything();
  const input: any = { email: "a".repeat(254) + "@example.org", password: "battery" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidRequest");
  assert.deepEqual(await w.everything(), before);
});

test("given no one has an account, when no one calls sign in with a provider with \"google\" with \"dee@example.org\" and \"g-1\" and \"Dee\", then it answers a session and dee holds the session the call answered; dee's email reads dee@example.org; dee holds 1 google credential", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24, Operation 11, Operation 3
  const w = await Stand.make();
  // no person stands
  const session = null;
  const before = await w.everything();
  const input: any = { provider: "google", email: "dee@example.org", "provider id": "g-1", "provider name": "Dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in with a provider", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took(String(input.email).trim().toLowerCase().split("@")[0], String(input.email).trim().toLowerCase(), null, issued);
  await w.holdsSession("dee");
  await w.emailReads("dee", "dee@example.org");
  assert.equal(await w.credentials("dee", "google"), 1);
});

test("given dee signed in with google as g-1, when no one calls sign in with a provider with \"google\" with \"dee@example.org\" and \"g-1\" and \"Dee\", then it answers a session and dee holds the session the call answered; dee holds 1 google credential", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24, Operation 11, Operation 3
  const w = await Stand.make();
  await w.providerPerson("dee", "google", "g-1");
  const session = null;
  const before = await w.everything();
  const input: any = { provider: "google", email: "dee@example.org", "provider id": "g-1", "provider name": "Dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in with a provider", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took(String(input.email).trim().toLowerCase().split("@")[0], String(input.email).trim().toLowerCase(), null, issued);
  await w.holdsSession("dee");
  assert.equal(await w.credentials("dee", "google"), 1);
});

test("given dee signed in with google as g-1, when no one calls sign in with a provider with \"google\" with \"dee.new@example.org\" and \"g-1\" and \"Dee\", then it answers a session and dee holds the session the call answered; dee's email reads dee@example.org; dee holds 1 google credential", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24, Operation 11, Operation 3
  const w = await Stand.make();
  await w.providerPerson("dee", "google", "g-1");
  const session = null;
  const before = await w.everything();
  const input: any = { provider: "google", email: "dee.new@example.org", "provider id": "g-1", "provider name": "Dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in with a provider", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took(String(input.email).trim().toLowerCase().split("@")[0], String(input.email).trim().toLowerCase(), null, issued);
  await w.holdsSession("dee");
  await w.emailReads("dee", "dee@example.org");
  assert.equal(await w.credentials("dee", "google"), 1);
});

test("given ana has the list home, when no one calls sign in with a provider with \"github\" with \"ana@example.org\" and \"gh-9\" and \"Ana\", then it answers a session and ana holds the session the call answered; ana holds 1 github credential; ana can sign in with ana's password; ana's lists read: home (by ana, 0 pending)", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24, Operation 11, Operation 3
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = null;
  const before = await w.everything();
  const input: any = { provider: "github", email: "ana@example.org", "provider id": "gh-9", "provider name": "Ana" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in with a provider", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took(String(input.email).trim().toLowerCase().split("@")[0], String(input.email).trim().toLowerCase(), null, issued);
  await w.holdsSession("ana");
  assert.equal(await w.credentials("ana", "github"), 1);
  await w.canSignIn("ana", "ana pass phrase long");
  assert.deepEqual(await w.listsOf("ana"), ["home (by ana, 0 pending)"]);
});

test("given dee signed in with google as g-1, when no one calls sign in with a provider with \"google\" with \"dee@example.org\" and \"g-2\" and \"Dee\", then it answers failed-verification and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24, Operation 11, Operation 3
  const w = await Stand.make();
  await w.providerPerson("dee", "google", "g-1");
  const session = null;
  const before = await w.everything();
  const input: any = { provider: "google", email: "dee@example.org", "provider id": "g-2", "provider name": "Dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in with a provider", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "failedVerification");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when no one calls sign in with a provider with \"facebook\" with \"ana@example.org\" and \"fb-1\" and \"Ana\", then it answers invalid-request and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24, Operation 11, Operation 3
  const w = await Stand.make();
  await w.person("ana");
  const session = null;
  const before = await w.everything();
  const input: any = { provider: "facebook", email: "ana@example.org", "provider id": "fb-1", "provider name": "Ana" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in with a provider", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidRequest");
  assert.deepEqual(await w.everything(), before);
});

test("given no one has an account, when no one calls sign in with a provider with \"google\" with \"x@agent.invalid\" and \"g-1\" and \"X\", then it answers invalid-email and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24, Operation 11, Operation 3
  const w = await Stand.make();
  // no person stands
  const session = null;
  const before = await w.everything();
  const input: any = { provider: "google", email: "x@agent.invalid", "provider id": "g-1", "provider name": "X" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in with a provider", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidEmail");
  assert.deepEqual(await w.everything(), before);
});

test("given no one has an account, when no one calls sign in with a provider with \"google\" with \"dee@example.org\" and \"g-1\" and a user name one over the cap, then it answers a session and dee holds the session the call answered; dee holds 1 google credential", async () => {
  // rules: Bonds Key 22, Credential Operation 85, Key 24, Operation 11, Operation 3
  const w = await Stand.make();
  // no person stands
  const session = null;
  const before = await w.everything();
  const input: any = { provider: "google", email: "dee@example.org", "provider id": "g-1", "provider name": "x".repeat(65) };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in with a provider", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took(String(input.email).trim().toLowerCase().split("@")[0], String(input.email).trim().toLowerCase(), null, issued);
  await w.holdsSession("dee");
  assert.equal(await w.credentials("dee", "google"), 1);
});

test("given ana is signed in, when no one calls request reset with \"ana@example.org\", then it answers ok and a reset link was mailed to ana@example.org", async () => {
  // rules: Capability Operation 82, Operation 89
  const w = await Stand.make();
  await w.person("ana");
  const session = null;
  const before = await w.everything();
  const input: any = { email: "ana@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "request reset", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(sent.map((m) => [m.kind, m.email]), [["reset link", "ana@example.org"]]);
});

test("given ana is signed in, when no one calls request reset with \" Ana@Example.Org \", then it answers ok and a reset link was mailed to ana@example.org", async () => {
  // rules: Capability Operation 82, Operation 89
  const w = await Stand.make();
  await w.person("ana");
  const session = null;
  const before = await w.everything();
  const input: any = { email: " Ana@Example.Org " };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "request reset", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(sent.map((m) => [m.kind, m.email]), [["reset link", "ana@example.org"]]);
});

test("given ana asked to reset, when no one calls request reset with \"ana@example.org\", then it answers ok and a reset link was mailed to ana@example.org", async () => {
  // rules: Capability Operation 82, Operation 89
  const w = await Stand.make();
  await w.asks("ana", "reset link");
  const session = null;
  const before = await w.everything();
  const input: any = { email: "ana@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "request reset", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(sent.map((m) => [m.kind, m.email]), [["reset link", "ana@example.org"]]);
});

test("given no one has an account, when no one calls request reset with \"dee@example.org\", then it answers ok and no mail was sent; unchanged", async () => {
  // rules: Capability Operation 82, Operation 89
  const w = await Stand.make();
  // no person stands
  const session = null;
  const before = await w.everything();
  const input: any = { email: "dee@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "request reset", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.equal(sent.length, 0);
  assert.deepEqual(await w.everything(), before);
});

test("given no one has an account, when no one calls request reset with \"not an email\", then it answers ok and no mail was sent; unchanged", async () => {
  // rules: Capability Operation 82, Operation 89
  const w = await Stand.make();
  // no person stands
  const session = null;
  const before = await w.everything();
  const input: any = { email: "not an email" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "request reset", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.equal(sent.length, 0);
  assert.deepEqual(await w.everything(), before);
});

test("given no one has an account, when no one calls request reset with \"x@agent.invalid\", then it answers invalid-email and no mail was sent; unchanged", async () => {
  // rules: Capability Operation 82, Operation 89
  const w = await Stand.make();
  // no person stands
  const session = null;
  const before = await w.everything();
  const input: any = { email: "x@agent.invalid" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "request reset", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidEmail");
  assert.equal(sent.length, 0);
  assert.deepEqual(await w.everything(), before);
});

test("given no one has an account, when no one calls request reset with an email one over the cap, then it answers invalid-request and no mail was sent; unchanged", async () => {
  // rules: Capability Operation 82, Operation 89
  const w = await Stand.make();
  // no person stands
  const session = null;
  const before = await w.everything();
  const input: any = { email: "a".repeat(254) + "@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "request reset", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidRequest");
  assert.equal(sent.length, 0);
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in and ana asked to reset, when no one calls finish reset with ana's reset link with \"ana@example.org\" and \"a new pass phrase long\", then it answers ok and ana can sign in with \"a new pass phrase long\"; ana cannot sign in with ana's password; ana's sessions ended", async () => {
  // rules: Credential Operation 85, Credential Operation 86
  const w = await Stand.make();
  await w.person("ana");
  await w.asks("ana", "reset link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("ana", "reset link").token, email: "ana@example.org", "new password": "a new pass phrase long" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish reset", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  await w.canSignIn("ana", "a new pass phrase long");
  await w.cannotSignIn("ana", "ana pass phrase long");
  await w.ended("ana");
});

test("given ana is signed in and ana asked to reset, when no one calls finish reset with ana's reset link with \"ana@example.org\" and \"fifteen chars!!\", then it answers ok and ana can sign in with \"fifteen chars!!\"", async () => {
  // rules: Credential Operation 85, Credential Operation 86
  const w = await Stand.make();
  await w.person("ana");
  await w.asks("ana", "reset link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("ana", "reset link").token, email: "ana@example.org", "new password": "fifteen chars!!" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish reset", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  await w.canSignIn("ana", "fifteen chars!!");
});

test("given dee signed in with google as g-1 and dee asked to reset, when no one calls finish reset with dee's reset link with \"dee@example.org\" and dee's password, then it answers ok and dee can sign in with dee's password", async () => {
  // rules: Credential Operation 85, Credential Operation 86
  const w = await Stand.make();
  await w.providerPerson("dee", "google", "g-1");
  await w.asks("dee", "reset link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("dee", "reset link").token, email: "dee@example.org", "new password": "dee pass phrase long" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish reset", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  await w.canSignIn("dee", "dee pass phrase long");
});

test("given ana is signed in, ana asked to reset and ana asked to reset again, when no one calls finish reset with ana's first reset link with \"ana@example.org\" and \"a new pass phrase long\", then it answers invalid (revoked) and nothing changes", async () => {
  // rules: Credential Operation 85, Credential Operation 86
  const w = await Stand.make();
  await w.person("ana");
  await w.asks("ana", "reset link");
  await w.asks("ana", "reset link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("ana", "first reset link").token, email: "ana@example.org", "new password": "a new pass phrase long" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish reset", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.equal(out.value.value?.tag, "revoked");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in and ana reset the password to \"a new pass phrase long\", when no one calls finish reset with ana's reset link with \"ana@example.org\" and \"another pass phrase long\", then it answers invalid (exhausted) and nothing changes", async () => {
  // rules: Credential Operation 85, Credential Operation 86
  const w = await Stand.make();
  await w.person("ana");
  await w.resetsTo("ana", "a new pass phrase long");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("ana", "reset link").token, email: "ana@example.org", "new password": "another pass phrase long" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish reset", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.equal(out.value.value?.tag, "exhausted");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in and ana asked to reset, when no one calls finish reset with ana's reset link with \"bo@example.org\" and \"a new pass phrase long\", then it answers invalid (not-known) and nothing changes", async () => {
  // rules: Credential Operation 85, Credential Operation 86
  const w = await Stand.make();
  await w.person("ana");
  await w.asks("ana", "reset link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("ana", "reset link").token, email: "bo@example.org", "new password": "a new pass phrase long" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish reset", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.equal(out.value.value?.tag, "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in and dee asked to sign up, when no one calls finish reset with dee's sign-up link with \"dee@example.org\" and \"a new pass phrase long\", then it answers invalid (not-known) and nothing changes", async () => {
  // rules: Credential Operation 85, Credential Operation 86
  const w = await Stand.make();
  await w.person("ana");
  await w.asks("dee", "sign-up link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("dee", "sign-up link").token, email: "dee@example.org", "new password": "a new pass phrase long" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish reset", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.equal(out.value.value?.tag, "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, ana asked to reset and an hour and a second pass, when no one calls finish reset with ana's reset link with \"ana@example.org\" and \"a new pass phrase long\", then it answers invalid (expired) and nothing changes", async () => {
  // rules: Credential Operation 85, Credential Operation 86
  const w = await Stand.make();
  await w.person("ana");
  await w.asks("ana", "reset link");
  w.passes(3_600_000);
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("ana", "reset link").token, email: "ana@example.org", "new password": "a new pass phrase long" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish reset", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.equal(out.value.value?.tag, "expired");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, ana asked to reset and ana deleted the account, when no one calls finish reset with ana's reset link with \"ana@example.org\" and \"a new pass phrase long\", then it answers invalid (revoked) and nothing changes", async () => {
  // rules: Credential Operation 85, Credential Operation 86
  const w = await Stand.make();
  await w.person("ana");
  await w.asks("ana", "reset link");
  await w.deletes("ana");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("ana", "reset link").token, email: "ana@example.org", "new password": "a new pass phrase long" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish reset", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.equal(out.value.value?.tag, "revoked");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when no one calls finish reset with a link no one sent with \"ana@example.org\" and \"a new pass phrase long\", then it answers invalid (not-known) and nothing changes", async () => {
  // rules: Credential Operation 85, Credential Operation 86
  const w = await Stand.make();
  await w.person("ana");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": "no-such-link-token-at-all-xx", email: "ana@example.org", "new password": "a new pass phrase long" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish reset", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.equal(out.value.value?.tag, "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in and ana asked to reset, when no one calls finish reset with ana's reset link with \"ana@example.org\" and \"short\", then it answers password-too-short and nothing changes", async () => {
  // rules: Credential Operation 85, Credential Operation 86
  const w = await Stand.make();
  await w.person("ana");
  await w.asks("ana", "reset link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("ana", "reset link").token, email: "ana@example.org", "new password": "short" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish reset", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "passwordTooShort");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in and ana asked to reset, when no one calls finish reset with ana's reset link with \"ana@example.org\" and \"fourteen chars\", then it answers password-too-short and nothing changes", async () => {
  // rules: Credential Operation 85, Credential Operation 86
  const w = await Stand.make();
  await w.person("ana");
  await w.asks("ana", "reset link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("ana", "reset link").token, email: "ana@example.org", "new password": "fourteen chars" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish reset", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "passwordTooShort");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in and ana reset the password to \"a new pass phrase long\", when no one calls finish reset with ana's reset link with \"ana@example.org\" and \"short\", then it answers password-too-short and nothing changes", async () => {
  // rules: Credential Operation 85, Credential Operation 86
  const w = await Stand.make();
  await w.person("ana");
  await w.resetsTo("ana", "a new pass phrase long");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("ana", "reset link").token, email: "ana@example.org", "new password": "short" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish reset", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "passwordTooShort");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in and ana asked to reset, when no one calls finish reset with ana's reset link with \"ana@example.org\" and not a string, then it answers invalid-request and nothing changes", async () => {
  // rules: Credential Operation 85, Credential Operation 86
  const w = await Stand.make();
  await w.person("ana");
  await w.asks("ana", "reset link");
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("ana", "reset link").token, email: "ana@example.org", "new password": 7 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish reset", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidRequest");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when ana calls change password with ana's password with \"a brand new pass phrase\", then it answers a session and ana holds the session the call answered; ana's sessions ended; ana can sign in with \"a brand new pass phrase\"; ana cannot sign in with ana's password", async () => {
  // rules: Bonds Key 22, Credential Operation 86, Key 24
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "current password": "ana pass phrase long", "new password": "a brand new pass phrase" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "change password", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took("ana", null, input["new password"], issued);
  await w.holdsSession("ana");
  await w.ended("ana");
  await w.canSignIn("ana", "a brand new pass phrase");
  await w.cannotSignIn("ana", "ana pass phrase long");
});

test("given ana is signed in and bo is signed in, when ana calls change password with ana's password with \"a brand new pass phrase\", then it answers a session and bo's sessions stand", async () => {
  // rules: Bonds Key 22, Credential Operation 86, Key 24
  const w = await Stand.make();
  await w.person("ana");
  await w.person("bo");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "current password": "ana pass phrase long", "new password": "a brand new pass phrase" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "change password", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took("ana", null, input["new password"], issued);
  await w.stands("bo");
});

test("given ana is signed in, when ana calls change password with ana's password with \"fifteen chars!!\", then it answers a session and ana can sign in with \"fifteen chars!!\"", async () => {
  // rules: Bonds Key 22, Credential Operation 86, Key 24
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "current password": "ana pass phrase long", "new password": "fifteen chars!!" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "change password", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took("ana", null, input["new password"], issued);
  await w.canSignIn("ana", "fifteen chars!!");
});

test("given ana is signed in, when ana calls change password with \"nope nope nope nope\" with \"a brand new pass phrase\", then it answers failed-verification and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 86, Key 24
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "current password": "nope nope nope nope", "new password": "a brand new pass phrase" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "change password", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "failedVerification");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when ana calls change password with \"x\" with \"short\", then it answers password-too-short and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 86, Key 24
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "current password": "x", "new password": "short" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "change password", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "passwordTooShort");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when ana calls change password with ana's password with \"fourteen chars\", then it answers password-too-short and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 86, Key 24
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "current password": "ana pass phrase long", "new password": "fourteen chars" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "change password", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "passwordTooShort");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when ana calls change password with ana's password with not a string, then it answers invalid-request and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 86, Key 24
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "current password": "ana pass phrase long", "new password": 7 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "change password", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidRequest");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when no one calls change password with ana's password with \"a brand new pass phrase\", then it answers invalid and nothing changes", async () => {
  // rules: Bonds Key 22, Credential Operation 86, Key 24
  const w = await Stand.make();
  await w.person("ana");
  const session = null;
  const before = await w.everything();
  const input: any = { "current password": "ana pass phrase long", "new password": "a brand new pass phrase" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "change password", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when ana calls delete account, then it answers ok and ana's account is gone; home is gone; ana's deletion record stands", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete account", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  w.deleted.add("ana");
  await w.accountGone("ana");
  await w.gone("home");
  await w.deletionRecordStands("ana");
});

test("given ana has the list home and bo is signed in, when ana calls delete account, then it answers ok and bo's sessions stand; ana's account is gone", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.person("bo");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete account", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  w.deleted.add("ana");
  await w.stands("bo");
  await w.accountGone("ana");
});

test("given bo has the list work and ana is on work, when ana calls delete account, then it answers ok and ana's account is gone; bo's lists read: work (by bo, 0 pending); work's people read: bo", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("bo", "work");
  await w.joins("ana", "work");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete account", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  w.deleted.add("ana");
  await w.accountGone("ana");
  assert.deepEqual(await w.listsOf("bo"), ["work (by bo, 0 pending)"]);
  assert.deepEqual(await w.peopleOf("work"), ["bo"]);
});

test("given bo has the list work, work holds milk, ana is on work and milk is held by ana, when ana calls delete account, then it answers ok and work reads 1 milk", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("bo", "work");
  await w.holds("work", ["milk"]);
  await w.joins("ana", "work");
  await w.takes("milk", "ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete account", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  w.deleted.add("ana");
  assert.deepEqual(await w.reads("work"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given bo has the list work, work holds milk, ana is on work, milk is held by ana and milk is done by ana, when ana calls delete account, then it answers ok and work reads 1 milk (done by a former member) (held by a former member)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("bo", "work");
  await w.holds("work", ["milk"]);
  await w.joins("ana", "work");
  await w.takes("milk", "ana");
  await w.done("milk", "ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete account", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  w.deleted.add("ana");
  assert.deepEqual(await w.reads("work"), [{ place: 1, words: "milk", note: null, doneBy: "a former member", heldBy: "a former member", due: null, mark: null, reaction: null }]);
});

test("given ana has the list home and bo is invited to home, when ana calls delete account, then it answers ok and ana's account is gone; bo's lists read: none", async () => {
  // rules: 
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.invites("bo", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete account", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  w.deleted.add("ana");
  await w.accountGone("ana");
  assert.deepEqual(await w.listsOf("bo"), []);
});

test("given ana made the agent bot, bot has a key and bot is signed in, when ana calls delete account, then it answers ok and ana's account is gone; bot's sessions ended; bot's key opens no session", async () => {
  // rules: 
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.person("bot");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete account", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  w.deleted.add("ana");
  await w.accountGone("ana");
  await w.ended("bot");
  assert.equal(await w.opens("bot", w.agents.get("bot")!.keys.at(-1)!), false);
});

test("given ana is signed in, when no one calls delete account, then it answers invalid and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.person("ana");
  const session = null;
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete account", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana made the agent bot and bot has a key, when bot calls delete account, then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete account", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when ana calls make agent with \"bot\", then it answers the new agent's id and ana's agents read: bot (no key, no lists); bot's actor type reads ai; ana's actor type reads human", async () => {
  // rules: 
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "user name": "bot" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make agent", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  w.agents.set("bot", { keeper: "ana", actor: id, keys: [] });
  assert.deepEqual(await w.agentsOf("ana"), ["bot (no key, no lists)"]);
  assert.equal(await w.actorTypeOf("bot"), "ai");
  assert.equal(await w.actorTypeOf("ana"), "human");
});

test("given ana is signed in and bo is signed in, when ana calls make agent with \"bot\", then it answers the new agent's id and ana's agents read: bot (no key, no lists); bo's agents read: none", async () => {
  // rules: 
  const w = await Stand.make();
  await w.person("ana");
  await w.person("bo");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "user name": "bot" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make agent", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  w.agents.set("bot", { keeper: "ana", actor: id, keys: [] });
  assert.deepEqual(await w.agentsOf("ana"), ["bot (no key, no lists)"]);
  assert.deepEqual(await w.agentsOf("bo"), []);
});

test("given ana is signed in, when ana calls make agent with \"  bot  \", then it answers the new agent's id and ana's agents read: bot (no key, no lists)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "user name": "  bot  " };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make agent", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  w.agents.set("bot", { keeper: "ana", actor: id, keys: [] });
  assert.deepEqual(await w.agentsOf("ana"), ["bot (no key, no lists)"]);
});

test("given ana is signed in, when ana calls make agent with \"  \", then it answers invalid-user-name and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "user name": "  " };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make agent", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidUserName");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when ana calls make agent with a user name one over the cap, then it answers invalid-user-name and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "user name": "x".repeat(65) };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make agent", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidUserName");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when no one calls make agent with \"bot\", then it answers invalid and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.person("ana");
  const session = null;
  const before = await w.everything();
  const input: any = { "user name": "bot" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make agent", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana made the agent bot and bot has a key, when bot calls make agent with \"claude\", then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { "user name": "claude" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make agent", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana called make agent(\"bot\", \"k1\"), when ana calls make agent with \"bot\" with \"k1\", then it answers the first call's and ana's agents read: bot (no key, no lists)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.called("ana", "make agent", { "user name": "bot", "request key": "k1" });
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "user name": "bot", "request key": "k1" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make agent", session, input, (m) => sent.push(m));
  assert.deepEqual(w.ok(out), w.first);
  assert.deepEqual(await w.agentsOf("ana"), ["bot (no key, no lists)"]);
});

test("given ana called make agent(\"bot\", \"k1\"), when ana calls make agent with \"claude\" with \"k1\", then it answers mismatch and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.called("ana", "make agent", { "user name": "bot", "request key": "k1" });
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "user name": "claude", "request key": "k1" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make agent", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "mismatch");
  assert.deepEqual(await w.everything(), before);
});

test("given ana called make agent(\"bot\", \"k1\") and bo is signed in, when bo calls make agent with \"bot\" with \"k1\", then it answers the new agent's id and bo's agents read: bot (no key, no lists); ana's agents read: bot (no key, no lists)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.called("ana", "make agent", { "user name": "bot", "request key": "k1" });
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "user name": "bot", "request key": "k1" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make agent", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  w.agents.set("bot", { keeper: "bo", actor: id, keys: [] });
  assert.deepEqual(await w.agentsOf("bo"), ["bot (no key, no lists)"]);
  assert.deepEqual(await w.agentsOf("ana"), ["bot (no key, no lists)"]);
});

test("given ana called make agent(\"bot\"), when ana calls make agent with \"bot\", then it answers the new agent's id and ana's agents read: bot (no key, no lists), bot (no key, no lists)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.called("ana", "make agent", { "user name": "bot" });
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "user name": "bot" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make agent", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  w.agents.set("bot", { keeper: "ana", actor: id, keys: [] });
  assert.deepEqual(await w.agentsOf("ana"), ["bot (no key, no lists)", "bot (no key, no lists)"]);
});

test("given ana called make agent(\"  \", \"k1\"), when ana calls make agent with \"bot\" with \"k1\", then it answers the new agent's id and ana's agents read: bot (no key, no lists)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.called("ana", "make agent", { "user name": "  ", "request key": "k1" });
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "user name": "bot", "request key": "k1" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make agent", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  w.agents.set("bot", { keeper: "ana", actor: id, keys: [] });
  assert.deepEqual(await w.agentsOf("ana"), ["bot (no key, no lists)"]);
});

test("given ana made the agent bot, when ana calls issue agent key with bot, then it answers the bearer key and bot's key opens a session; ana's agents read: bot (key, no lists)", async () => {
  // rules: Credential Operation 85
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "issue agent key", session, input, (m) => sent.push(m));
  const key = w.ok(out);
  const agent = w.agents.get("bot")!;
  assert.equal(key.slice(0, agent.actor.length + 1), `${agent.actor}.`);
  assert.equal(key.length, agent.actor.length + 1 + 22);
  assert.ok(!agent.keys.includes(key));
  agent.keys.push(key);
  w.sessions.delete("bot");
  assert.equal(await w.opens("bot", w.agents.get("bot")!.keys.at(-1)!), true);
  assert.deepEqual(await w.agentsOf("ana"), ["bot (key, no lists)"]);
});

test("given ana made the agent bot and bot has a key, when ana calls issue agent key with bot, then it answers the bearer key and bot's key opens a session; bot's first key opens no session", async () => {
  // rules: Credential Operation 85
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "issue agent key", session, input, (m) => sent.push(m));
  const key = w.ok(out);
  const agent = w.agents.get("bot")!;
  assert.equal(key.slice(0, agent.actor.length + 1), `${agent.actor}.`);
  assert.equal(key.length, agent.actor.length + 1 + 22);
  assert.ok(!agent.keys.includes(key));
  agent.keys.push(key);
  w.sessions.delete("bot");
  assert.equal(await w.opens("bot", w.agents.get("bot")!.keys.at(-1)!), true);
  assert.equal(await w.opens("bot", w.agents.get("bot")!.keys[0]), false);
});

test("given ana made the agent bot, bot has a key and bot is signed in, when ana calls issue agent key with bot, then it answers the bearer key and bot's sessions ended", async () => {
  // rules: Credential Operation 85
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.person("bot");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "issue agent key", session, input, (m) => sent.push(m));
  const key = w.ok(out);
  const agent = w.agents.get("bot")!;
  assert.equal(key.slice(0, agent.actor.length + 1), `${agent.actor}.`);
  assert.equal(key.length, agent.actor.length + 1 + 22);
  assert.ok(!agent.keys.includes(key));
  agent.keys.push(key);
  w.sessions.delete("bot");
  await w.ended("bot");
});

test("given ana made the agent bot and bo is signed in, when bo calls issue agent key with bot, then it answers denied and nothing changes", async () => {
  // rules: Credential Operation 85
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "issue agent key", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in and bo is signed in, when ana calls issue agent key with bo, then it answers denied and nothing changes", async () => {
  // rules: Credential Operation 85
  const w = await Stand.make();
  await w.person("ana");
  await w.person("bo");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { agent: w.actorOf("bo") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "issue agent key", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when ana calls issue agent key with an agent no one made, then it answers denied and nothing changes", async () => {
  // rules: Credential Operation 85
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { agent: "no-such-agent" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "issue agent key", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana made the agent bot, when no one calls issue agent key with bot, then it answers invalid and nothing changes", async () => {
  // rules: Credential Operation 85
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  const session = null;
  const before = await w.everything();
  const input: any = { agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "issue agent key", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana made the agent bot and bot has a key, when bot calls issue agent key with bot, then it answers denied and nothing changes", async () => {
  // rules: Credential Operation 85
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "issue agent key", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana made the agent bot and bot has a key, when ana calls revoke agent key with bot, then it answers ok and bot's key opens no session; ana's agents read: bot (no key, no lists)", async () => {
  // rules: 
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "revoke agent key", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.equal(await w.opens("bot", w.agents.get("bot")!.keys.at(-1)!), false);
  assert.deepEqual(await w.agentsOf("ana"), ["bot (no key, no lists)"]);
});

test("given ana made the agent bot, bot has a key and bot is signed in, when ana calls revoke agent key with bot, then it answers ok and bot's sessions ended; bot's key opens no session", async () => {
  // rules: 
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.person("bot");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "revoke agent key", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  await w.ended("bot");
  assert.equal(await w.opens("bot", w.agents.get("bot")!.keys.at(-1)!), false);
});

test("given ana made the agent bot, when ana calls revoke agent key with bot, then it answers ok and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "revoke agent key", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.everything(), before);
});

test("given ana made the agent bot, bot has a key and bo is signed in, when bo calls revoke agent key with bot, then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.person("bo");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "revoke agent key", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana is signed in, when ana calls revoke agent key with an agent no one made, then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.person("ana");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { agent: "no-such-agent" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "revoke agent key", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana made the agent bot and bot has a key, when no one calls revoke agent key with bot, then it answers invalid and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  const session = null;
  const before = await w.everything();
  const input: any = { agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "revoke agent key", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana made the agent bot and bot has a key, when bot calls revoke agent key with bot, then it answers denied and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "revoke agent key", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, ana made the agent bot and bot has a key, when ana calls add agent on home with bot, then it answers ok and ana's agents read: bot (key, home); bot's lists read: home (by ana, 0 pending)", async () => {
  // rules: Bonds Key 21, Key 24, Operation 34, Ordering 2, Ordering Operation 9, Permissions Operation 33
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add agent", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.agentsOf("ana"), ["bot (key, home)"]);
  assert.deepEqual(await w.listsOf("bot"), ["home (by ana, 0 pending)"]);
});

test("given ana has the list home, ana made the agent bot and bot is on home, when ana calls add agent on home with bot, then it answers ok and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Operation 34, Ordering 2, Ordering Operation 9, Permissions Operation 33
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.makesAgent("ana", "bot");
  await w.joins("bot", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add agent", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, ana made the agent bot and bo is on home, when bo calls add agent on home with bot, then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Operation 34, Ordering 2, Ordering Operation 9, Permissions Operation 33
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.makesAgent("ana", "bot");
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add agent", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo has the list work and ana made the agent bot, when bo calls add agent on work with bot, then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Operation 34, Ordering 2, Ordering Operation 9, Permissions Operation 33
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("bo", "work");
  await w.makesAgent("ana", "bot");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("work"), agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add agent", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, ana made the agent bot and home is deleted, when ana calls add agent on home with bot, then it answers not-known and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Operation 34, Ordering 2, Ordering Operation 9, Permissions Operation 33
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.makesAgent("ana", "bot");
  await w.removes("home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add agent", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and ana made the agent bot, when ana calls add agent on a list no one made with bot, then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Operation 34, Ordering 2, Ordering Operation 9, Permissions Operation 33
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.makesAgent("ana", "bot");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": "no-such-list", agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add agent", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, when ana calls add agent on home with an agent no one made, then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Operation 34, Ordering 2, Ordering Operation 9, Permissions Operation 33
  const w = await Stand.make();
  await w.has("ana", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), agent: "no-such-agent" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add agent", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is signed in, when ana calls add agent on home with bo, then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Operation 34, Ordering 2, Ordering Operation 9, Permissions Operation 33
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.person("bo");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), agent: w.actorOf("bo") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add agent", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and ana made the agent bot, when no one calls add agent on home with bot, then it answers invalid and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Operation 34, Ordering 2, Ordering Operation 9, Permissions Operation 33
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.makesAgent("ana", "bot");
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add agent", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, ana made the agent bot, bot has a key and bot is on home, when ana calls remove agent on home with bot, then it answers ok and ana's agents read: bot (key, no lists); bot's lists read: none", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.joins("bot", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "remove agent", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.agentsOf("ana"), ["bot (key, no lists)"]);
  assert.deepEqual(await w.listsOf("bot"), []);
});

test("given ana has the list home and ana made the agent bot, when ana calls remove agent on home with bot, then it answers ok and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.makesAgent("ana", "bot");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "remove agent", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk, ana made the agent bot, bot has a key, bot is on home and milk is held by bot, when ana calls remove agent on home with bot, then it answers ok and home reads 1 milk", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.joins("bot", "home");
  await w.takes("milk", "bot");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "remove agent", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, ana made the agent bot, bot is on home and bo is on home, when bo calls remove agent on home with bot, then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.makesAgent("ana", "bot");
  await w.joins("bot", "home");
  await w.joins("bo", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "remove agent", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, bo has the list work, ana made the agent bot and bot is on home, when bo calls remove agent on work with bot, then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("bo", "work");
  await w.makesAgent("ana", "bot");
  await w.joins("bot", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("work"), agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "remove agent", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, ana made the agent bot and bot is on home, when no one calls remove agent on home with bot, then it answers invalid and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.makesAgent("ana", "bot");
  await w.joins("bot", "home");
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "remove agent", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is on home, when ana calls remove person on home with bo, then it answers ok and bo's lists read: none; home's people read: ana", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), person: w.actorOf("bo") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "remove person", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.listsOf("bo"), []);
  assert.deepEqual(await w.peopleOf("home"), ["ana"]);
});

test("given ana has the list home, bo is on home, home holds milk and eggs and milk is held by bo, when ana calls remove person on home with bo, then it answers ok and home reads 1 milk, 2 eggs", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.takes("milk", "bo");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), person: w.actorOf("bo") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "remove person", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, bo is on home, home holds milk and eggs, milk is held by bo and milk is done by bo, when ana calls remove person on home with bo, then it answers ok and home reads 1 milk (done by bo) (held by bo), 2 eggs", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.takes("milk", "bo");
  await w.done("milk", "bo");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), person: w.actorOf("bo") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "remove person", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: "bo", heldBy: "bo", due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
});

test("given ana has the list home, bo is on home and cy is on home, when bo calls remove person on home with cy, then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  await w.joins("cy", "home");
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), person: w.actorOf("cy") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "remove person", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is on home, when ana calls remove person on home with ana, then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), person: w.actorOf("ana") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "remove person", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is signed in, when ana calls remove person on home with bo, then it answers ok and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.person("bo");
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), person: w.actorOf("bo") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "remove person", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, ana made the agent bot, bot has a key, bot is on home and bo is on home, when bot calls remove person on home with bo, then it answers denied and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.joins("bot", "home");
  await w.joins("bo", "home");
  const session = await w.session("bot");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), person: w.actorOf("bo") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "remove person", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home and bo is on home, when no one calls remove person on home with bo, then it answers invalid and nothing changes", async () => {
  // rules: Bonds Key 21, Key 24, Ordering Operation 11
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.joins("bo", "home");
  const session = null;
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), person: w.actorOf("bo") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "remove person", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
});

test("given ana made the agent bot and bot has a key, when the connector calls agent sign in with bot's key, then it answers a session and bot's lists read: none", async () => {
  // rules: 
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  const before = await w.everything();
  const opened = await openAgentSession(w.s, w.deps(), w.agents.get("bot")!.keys.at(-1)!);
  assert.equal(typeof opened, "string");
  assert.deepEqual(await w.listsOf("bot"), []);
});

test("given ana made the agent bot and bot has a key, when the connector calls agent sign in with a wrong key for bot, then it answers no session and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  const before = await w.everything();
  const opened = await openAgentSession(w.s, w.deps(), `${w.agents.get("bot")!.actor}.not-the-key-at-all-xx`);
  assert.equal(typeof opened, "undefined");
  assert.deepEqual(await w.everything(), before);
});

test("given ana made the agent bot and bot has a key, when the connector calls agent sign in with a key with no dot, then it answers no session and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  const before = await w.everything();
  const opened = await openAgentSession(w.s, w.deps(), "nodots");
  assert.equal(typeof opened, "undefined");
  assert.deepEqual(await w.everything(), before);
});

test("given ana made the agent bot, bot has a key and bot has a key, when the connector calls agent sign in with bot's first key, then it answers no session and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.keys("bot");
  const before = await w.everything();
  const opened = await openAgentSession(w.s, w.deps(), w.agents.get("bot")!.keys[0]);
  assert.equal(typeof opened, "undefined");
  assert.deepEqual(await w.everything(), before);
});

test("given ana made the agent bot, bot has a key and ana deleted the account, when the connector calls agent sign in with bot's key, then it answers no session and nothing changes", async () => {
  // rules: 
  const w = await Stand.make();
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.deletes("ana");
  const before = await w.everything();
  const opened = await openAgentSession(w.s, w.deps(), w.agents.get("bot")!.keys.at(-1)!);
  assert.equal(typeof opened, "undefined");
  assert.deepEqual(await w.everything(), before);
});

test("given ana has the list home, home holds milk, eggs, bread and bo is on home, when ana: move task(home, bread, 1) answers the place 1, then ana: move task(home, milk, 3) answers the place 3, then bo: read list(home) answers the tasks: 1 bread, 2 eggs, 3 milk, then bo: add task(home, \"tea\") answers the new task's id, then ana: read list(home) answers the tasks: 1 bread, 2 eggs, 3 milk, 4 tea, then ana: delete task(home, eggs) answers ok, then bo: read list(home) answers the tasks: 1 bread, 3 milk, 4 tea, then bo: restore task(home, eggs) answers ok, then bo: read list(home) answers the tasks: 1 bread, 2 eggs, 3 milk, 4 tea (the story of Job 1, Hand out work in priority order)", async () => {
  // Job 1's story, the page's own table, one run after another on one store
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs", "bread"]);
  await w.joins("bo", "home");
  { // row 1: ana: move task(home, bread, 1)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("bread"), place: 1 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move task", session, input, (m) => sent.push(m));
  assert.equal(w.ok(out), 1);
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "bread", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 3, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  }
  { // row 2: ana: move task(home, milk, 3)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), place: 3 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move task", session, input, (m) => sent.push(m));
  assert.equal(w.ok(out), 3);
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "bread", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 3, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  }
  { // row 3: bo: read list(home)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "bread", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 3, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.everything(), before);
  }
  { // row 4: bo: add task(home, "tea")
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), description: "tea" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add task", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.tasks.values()].some((t) => t.id === id));
  w.tasks.set("tea", { list: "home", id });
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "bread", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 3, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 4, words: "tea", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  }
  { // row 5: ana: read list(home)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "bread", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 3, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 4, words: "tea", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.everything(), before);
  }
  { // row 6: ana: delete task(home, eggs)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("eggs") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "bread", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 3, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 4, words: "tea", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  }
  { // row 7: bo: read list(home)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "bread", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 3, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 4, words: "tea", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.everything(), before);
  }
  { // row 8: bo: restore task(home, eggs)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("eggs") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "restore task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "bread", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 3, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 4, words: "tea", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  }
  { // row 9: bo: read list(home)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "bread", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 3, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 4, words: "tea", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.everything(), before);
  }
});

test("given ana has the list home, home holds milk, bo is on home and cy is signed in, when bo: read list(home) answers the tasks: 1 milk, then bo: take(home, milk) answers the assignment's id, then ana: read list(home) answers the tasks: 1 milk (held by bo), then ana: take(home, milk) answers already-assigned, then cy: drop(home, milk) answers denied, then ana: drop(home, milk) answers not-held, then bo: drop(home, milk) answers ok, then bo: take(home, milk) answers the assignment's id, then ana: unassign(home, milk) answers ok, then ana: reassign(home, milk, bo) answers ok, then ana: reassign(home, milk, cy) answers denied, then ana: reassign(home, milk, ana) answers ok, then bo: read list(home) answers the tasks: 1 milk (held by ana), then ana: complete(home, milk) answers ok, then bo: take(home, milk) answers not-known, then ana: drop(home, milk) answers not-known, then ana: reassign(home, milk, bo) answers not-known (the story of Job 2, Know who is on what)", async () => {
  // Job 2's story, the page's own table, one run after another on one store
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.joins("bo", "home");
  await w.person("cy");
  { // row 1: bo: read list(home)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.peopleOf("home"), ["ana", "bo"]);
  }
  { // row 2: bo: take(home, milk)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "take", session, input, (m) => sent.push(m));
  assert.equal(typeof w.ok(out), "string");
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: "bo", due: null, mark: null, reaction: null }]);
  }
  { // row 3: ana: read list(home)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: "bo", due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.everything(), before);
  }
  { // row 4: ana: take(home, milk)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "take", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "alreadyAssigned");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 5: cy: drop(home, milk)
  const session = await w.session("cy");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "drop", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 6: ana: drop(home, milk)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "drop", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notHeld");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 7: bo: drop(home, milk)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "drop", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  }
  { // row 8: bo: take(home, milk)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "take", session, input, (m) => sent.push(m));
  assert.equal(typeof w.ok(out), "string");
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: "bo", due: null, mark: null, reaction: null }]);
  }
  { // row 9: ana: unassign(home, milk)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "unassign", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  }
  { // row 10: ana: reassign(home, milk, bo)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new assignee": w.people.get("bo")!.actor };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reassign", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: "bo", due: null, mark: null, reaction: null }]);
  }
  { // row 11: ana: reassign(home, milk, cy)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new assignee": w.people.get("cy")!.actor };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reassign", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 12: ana: reassign(home, milk, ana)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new assignee": w.people.get("ana")!.actor };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reassign", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: "ana", due: null, mark: null, reaction: null }]);
  }
  { // row 13: bo: read list(home)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: "ana", due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.everything(), before);
  }
  { // row 14: ana: complete(home, milk)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "complete", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: "ana", heldBy: "ana", due: null, mark: null, reaction: null }]);
  }
  { // row 15: bo: take(home, milk)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "take", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 16: ana: drop(home, milk)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "drop", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 17: ana: reassign(home, milk, bo)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new assignee": w.people.get("bo")!.actor };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reassign", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notKnown");
  assert.deepEqual(await w.everything(), before);
  }
});

test("given ana has the list home, home holds milk and bo is on home, when bo: complete(home, milk) answers ok, then ana: complete(home, milk) answers not-pending, then ana: read list(home) answers the tasks: 1 milk (done by bo), then bo: read list(home) answers the tasks: 1 milk (done by bo), then ana: reopen task(home, milk) answers ok (the story of Job 3, Know what is done and by whom)", async () => {
  // Job 3's story, the page's own table, one run after another on one store
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.joins("bo", "home");
  { // row 1: bo: complete(home, milk)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "complete", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: "bo", heldBy: null, due: null, mark: null, reaction: null }]);
  }
  { // row 2: ana: complete(home, milk)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "complete", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notPending");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 3: ana: read list(home)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: null, doneBy: "bo", heldBy: null, due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.everything(), before);
  }
  { // row 4: bo: read list(home)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: null, doneBy: "bo", heldBy: null, due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.everything(), before);
  }
  { // row 5: ana: reopen task(home, milk)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reopen task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  }
});

test("given ana has the list home, ana has the list work, home holds milk, bo is on home, dee is on home, cy is invited to home, ana made the agent bot, bot has a key, milk is held by ana and milk carries fire from ana, when bo: rename list(home, \"mine\") answers denied, then bo: delete list(home) answers denied, then bo: edit task(home, milk, \"oat milk\") answers denied, then bo: move task(home, milk, 1) answers denied, then bo: reassign(home, milk, bo) answers denied, then bo: invite(home, \"dee@example.org\") answers denied, then bo: cancel invitation(home, cy's invitation to home) answers denied, then bo: read invitations(home) answers denied, then bo: add agent(home, bot) answers denied, then bo: remove agent(home, bot) answers denied, then bo: remove person(home, ana) answers denied, then bo: move to list(home, milk, work) answers denied, then bo: set due date(home, milk, \"2026-12-01\") answers denied, then bo: clear due date(home, milk) answers denied, then bo: unassign(home, milk) answers denied, then bo: drop(home, milk) answers not-held, then bo: replace reaction(home, milk, \"ice\") answers denied, then bo: clear any reaction(home, milk) answers denied, then bo: clear reaction(home, milk) answers ok, then bo: issue agent key(bot) answers denied, then bo: revoke agent key(bot) answers denied, then bo: add task(home, \"eggs\") answers the new task's id, then ana: remove person(home, dee) answers ok, then dee: read list(home) answers denied, then dee: take(home, milk) answers denied, then ana: read invitations(home) answers the invitations: cy@example.org (the story of Job 4, Keep it the author's list)", async () => {
  // Job 4's story, the page's own table, one run after another on one store
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("ana", "work");
  await w.holds("home", ["milk"]);
  await w.joins("bo", "home");
  await w.joins("dee", "home");
  await w.invites("cy", "home");
  await w.makesAgent("ana", "bot");
  await w.keys("bot");
  await w.takes("milk", "ana");
  await w.reacts("milk", "ana", "fire");
  { // row 1: bo: rename list(home, "mine")
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), name: "mine" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "rename list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 2: bo: delete list(home)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 3: bo: edit task(home, milk, "oat milk")
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new description": "oat milk" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "edit task", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 4: bo: move task(home, milk, 1)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), place: 1 };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move task", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 5: bo: reassign(home, milk, bo)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new assignee": w.people.get("bo")!.actor };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "reassign", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 6: bo: invite(home, "dee@example.org")
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "dee@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => { sent.push(m); w.mails.push(m); });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 7: bo: cancel invitation(home, cy's invitation to home)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "invitation id": w.inv("cy", "home").id };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "cancel invitation", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 8: bo: read invitations(home)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read invitations", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 9: bo: add agent(home, bot)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add agent", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 10: bo: remove agent(home, bot)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "remove agent", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 11: bo: remove person(home, ana)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), person: w.actorOf("ana") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "remove person", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 12: bo: move to list(home, milk, work)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "new list id": w.list("work") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 13: bo: set due date(home, milk, "2026-12-01")
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-12-01" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 14: bo: clear due date(home, milk)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 15: bo: unassign(home, milk)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "unassign", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 16: bo: drop(home, milk)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "drop", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "notHeld");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 17: bo: replace reaction(home, milk, "ice")
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "ice" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "replace reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 18: bo: clear any reaction(home, milk)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear any reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 19: bo: clear reaction(home, milk)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.everything(), before);
  }
  { // row 20: bo: issue agent key(bot)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "issue agent key", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 21: bo: revoke agent key(bot)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { agent: w.actorOf("bot") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "revoke agent key", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 22: bo: add task(home, "eggs")
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), description: "eggs" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add task", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.tasks.values()].some((t) => t.id === id));
  w.tasks.set("eggs", { list: "home", id });
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: "ana", due: null, mark: null, reaction: "fire by ana" }, { place: 2, words: "eggs", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  }
  { // row 23: ana: remove person(home, dee)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), person: w.actorOf("dee") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "remove person", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.listsOf("dee"), []);
  assert.deepEqual(await w.peopleOf("home"), ["ana", "bo"]);
  }
  { // row 24: dee: read list(home)
  const session = await w.session("dee");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 25: dee: take(home, milk)
  const session = await w.session("dee");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "take", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 26: ana: read invitations(home)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read invitations", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shapeInvitations(w.ok(out)), ["cy@example.org"]);
  assert.deepEqual(await w.everything(), before);
  }
});

test("given ana has the list home, home holds milk, eggs, milk is done, bo has the list mine, bo is on home and cy has the list cys, when bo: make list(\"later\") answers the new list's id, then bo: read my lists() answers the lists: mine (by bo, 0 pending), home (by ana, 1 pending), later (by bo, 0 pending), then ana: read my lists() answers the lists: home (by ana, 1 pending), then cy: read my lists() answers the lists: cys (by cy, 0 pending) (the story of Job 5, See my lists)", async () => {
  // Job 5's story, the page's own table, one run after another on one store
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk", "eggs"]);
  await w.done("milk");
  await w.has("bo", "mine");
  await w.joins("bo", "home");
  await w.has("cy", "cys");
  { // row 1: bo: make list("later")
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { name: "later" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "make list", session, input, (m) => sent.push(m));
  const id = w.ok(out);
  assert.equal(typeof id, "string");
  assert.ok(![...w.lists.values()].some((l) => l.id === id));
  w.lists.set("later", { id, author: "bo" });
  assert.deepEqual(await w.listsOf("bo"), ["mine (by bo, 0 pending)", "home (by ana, 1 pending)", "later (by bo, 0 pending)"]);
  }
  { // row 2: bo: read my lists()
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read my lists", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shapeLists(w.ok(out)), ["mine (by bo, 0 pending)", "home (by ana, 1 pending)", "later (by bo, 0 pending)"]);
  assert.equal(await w.marked("bo", "home"), false);
  }
  { // row 3: ana: read my lists()
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read my lists", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shapeLists(w.ok(out)), ["home (by ana, 1 pending)"]);
  assert.equal(await w.marked("ana", "home"), true);
  }
  { // row 4: cy: read my lists()
  const session = await w.session("cy");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read my lists", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shapeLists(w.ok(out)), ["cys (by cy, 0 pending)"]);
  assert.deepEqual(await w.everything(), before);
  }
});

test("given ana has the list home, home holds milk, ana has the list work, work holds invoice, bo is on home, bo is on work, milk is held by bo, eve asked to sign up and ana asked to reset, when no session: sign in(\"ana@example.org\", ana's password) answers a session, then no session: sign in(\"ana@example.org\", \"battery\") answers failed-verification, then no session: sign in(\"nobody@example.org\", \"battery\") answers failed-verification, then no session: finish sign up(eve's sign-up link, \"eve@example.org\", \"fourteen chars\", \"Eve\") answers password-too-short, then no session: sign in with a provider(\"google\", \"dee@example.org\", \"g-1\", \"Dee\") answers a session, then no session: sign in with a provider(\"google\", \"ana@example.org\", \"g-ana\", \"Ana\") answers a session, then no session: sign in with a provider(\"google\", \"ana@example.org\", \"g-other\", \"Ana\") answers failed-verification, then ana: invite(home, \"fay@example.org\") answers ok, then no session: accept and sign up(fay's link to home, fay's password, \"fay\") answers a session, then ana: leave list(home) answers denied, then bo: leave list(home) answers ok, then bo: read list(home) answers denied, then bo: complete(work, invoice) answers ok, then bo: delete account() answers ok, then bo: read my lists() answers invalid, then no session: request sign up(\"bo@example.org\") answers ok, then no session: finish reset(ana's reset link, \"ana@example.org\", \"short one\") answers password-too-short, then no session: finish reset(ana's reset link, \"ana@example.org\", \"a brand new pass phrase\") answers ok, then ana: read my lists() answers invalid, then no session: sign in(\"ana@example.org\", ana's password) answers failed-verification (the story of Job 6, Join, come back and leave)", async () => {
  // Job 6's story, the page's own table, one run after another on one store
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.has("ana", "work");
  await w.holds("work", ["invoice"]);
  await w.joins("bo", "home");
  await w.joins("bo", "work");
  await w.takes("milk", "bo");
  await w.asks("eve", "sign-up link");
  await w.asks("ana", "reset link");
  { // row 1: no session: sign in("ana@example.org", ana's password)
  const session = null;
  const before = await w.everything();
  const input: any = { email: "ana@example.org", password: "ana pass phrase long" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took(String(input.email).trim().toLowerCase().split("@")[0], String(input.email).trim().toLowerCase(), null, issued);
  await w.holdsSession("ana");
  }
  { // row 2: no session: sign in("ana@example.org", "battery")
  const session = null;
  const before = await w.everything();
  const input: any = { email: "ana@example.org", password: "battery" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "failedVerification");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 3: no session: sign in("nobody@example.org", "battery")
  const session = null;
  const before = await w.everything();
  const input: any = { email: "nobody@example.org", password: "battery" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "failedVerification");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 4: no session: finish sign up(eve's sign-up link, "eve@example.org", "fourteen chars", "Eve")
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("eve", "sign-up link").token, email: "eve@example.org", password: "fourteen chars", "user name": "Eve" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish sign up", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "passwordTooShort");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 5: no session: sign in with a provider("google", "dee@example.org", "g-1", "Dee")
  const session = null;
  const before = await w.everything();
  const input: any = { provider: "google", email: "dee@example.org", "provider id": "g-1", "provider name": "Dee" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in with a provider", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took(String(input.email).trim().toLowerCase().split("@")[0], String(input.email).trim().toLowerCase(), null, issued);
  await w.holdsSession("dee");
  await w.emailReads("dee", "dee@example.org");
  assert.equal(await w.credentials("dee", "google"), 1);
  }
  { // row 6: no session: sign in with a provider("google", "ana@example.org", "g-ana", "Ana")
  const session = null;
  const before = await w.everything();
  const input: any = { provider: "google", email: "ana@example.org", "provider id": "g-ana", "provider name": "Ana" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in with a provider", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took(String(input.email).trim().toLowerCase().split("@")[0], String(input.email).trim().toLowerCase(), null, issued);
  await w.holdsSession("ana");
  assert.equal(await w.credentials("ana", "google"), 1);
  await w.canSignIn("ana", "ana pass phrase long");
  }
  { // row 7: no session: sign in with a provider("google", "ana@example.org", "g-other", "Ana")
  const session = null;
  const before = await w.everything();
  const input: any = { provider: "google", email: "ana@example.org", "provider id": "g-other", "provider name": "Ana" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in with a provider", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "failedVerification");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 8: ana: invite(home, "fay@example.org")
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "fay@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => { sent.push(m); w.mails.push(m); });
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  await w.keeps("fay", "home");
  assert.deepEqual(await w.invitationsOf("ana", "home"), ["fay@example.org"]);
  }
  { // row 9: no session: accept and sign up(fay's link to home, fay's password, "fay")
  const session = null;
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("fay", "home").token, password: "fay pass phrase long", "user name": "fay" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept and sign up", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took("fay", "fay@example.org", input.password, issued);
  await w.holdsSession("fay");
  assert.deepEqual(await w.peopleOf("home"), ["ana", "bo", "fay"]);
  }
  { // row 10: ana: leave list(home)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "leave list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 11: bo: leave list(home)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "leave list", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.listsOf("bo"), ["work (by ana, 1 pending)"]);
  assert.deepEqual(await w.peopleOf("home"), ["ana", "fay"]);
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  }
  { // row 12: bo: read list(home)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 13: bo: complete(work, invoice)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("work"), "task id": w.task("invoice") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "complete", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("work"), [{ place: 1, words: "invoice", note: null, doneBy: "bo", heldBy: null, due: null, mark: null, reaction: null }]);
  }
  { // row 14: bo: delete account()
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete account", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  w.deleted.add("bo");
  await w.accountGone("bo");
  assert.deepEqual(await w.reads("work"), [{ place: 1, words: "invoice", note: null, doneBy: "a former member", heldBy: null, due: null, mark: null, reaction: null }]);
  }
  { // row 15: bo: read my lists()
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read my lists", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 16: no session: request sign up("bo@example.org")
  const session = null;
  const before = await w.everything();
  const input: any = { email: "bo@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "request sign up", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(sent.map((m) => [m.kind, m.email]), [["sign-up link", "bo@example.org"]]);
  }
  { // row 17: no session: finish reset(ana's reset link, "ana@example.org", "short one")
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("ana", "reset link").token, email: "ana@example.org", "new password": "short one" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish reset", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "passwordTooShort");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 18: no session: finish reset(ana's reset link, "ana@example.org", "a brand new pass phrase")
  const session = null;
  const before = await w.everything();
  const input: any = { "link token": w.link("ana", "reset link").token, email: "ana@example.org", "new password": "a brand new pass phrase" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "finish reset", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  await w.canSignIn("ana", "a brand new pass phrase");
  await w.cannotSignIn("ana", "ana pass phrase long");
  await w.ended("ana");
  }
  { // row 19: ana: read my lists()
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read my lists", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 20: no session: sign in("ana@example.org", ana's password)
  const session = null;
  const before = await w.everything();
  const input: any = { email: "ana@example.org", password: "ana pass phrase long" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "sign in", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "failedVerification");
  assert.deepEqual(await w.everything(), before);
  }
});

test("given ana has the list home and home holds milk, when ana: invite(home, \"bo@example.org\") answers ok, then no session: accept and sign up(bo's link to home, bo's password, \"bo\") answers a session, then bo: read my lists() answers the lists: home (by ana, 1 pending), then bo: read list(home) answers the tasks: 1 milk, then bo: take(home, milk) answers the assignment's id, then bo: complete(home, milk) answers ok, then bo: rename list(home, \"mine\") answers denied (the story of Job 7, Share a list)", async () => {
  // Job 7's story, the page's own table, one run after another on one store
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  { // row 1: ana: invite(home, "bo@example.org")
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "bo@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => { sent.push(m); w.mails.push(m); });
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  await w.keeps("bo", "home");
  assert.deepEqual(await w.invitationsOf("ana", "home"), ["bo@example.org"]);
  }
  { // row 2: no session: accept and sign up(bo's link to home, bo's password, "bo")
  const session = null;
  const before = await w.everything();
  const input: any = { "invitation token": w.inv("bo", "home").token, password: "bo pass phrase long", "user name": "bo" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "accept and sign up", session, input, (m) => sent.push(m));
  const issued = w.ok(out);
  await w.took("bo", "bo@example.org", input.password, issued);
  await w.holdsSession("bo");
  assert.deepEqual(await w.invitationsOf("ana", "home"), []);
  assert.deepEqual(await w.peopleOf("home"), ["ana", "bo"]);
  }
  { // row 3: bo: read my lists()
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read my lists", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shapeLists(w.ok(out)), ["home (by ana, 1 pending)"]);
  assert.deepEqual(await w.everything(), before);
  }
  { // row 4: bo: read list(home)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.everything(), before);
  }
  { // row 5: bo: take(home, milk)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "take", session, input, (m) => sent.push(m));
  assert.equal(typeof w.ok(out), "string");
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: "bo", due: null, mark: null, reaction: null }]);
  }
  { // row 6: bo: complete(home, milk)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "complete", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: "bo", heldBy: "bo", due: null, mark: null, reaction: null }]);
  }
  { // row 7: bo: rename list(home, "mine")
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), name: "mine" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "rename list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
});

test("given ana has the list home, home holds milk, bo is on home and the clock reads 2026-11-30T12:00:00Z, when ana: set due date(home, milk, \"2026-11-30\") answers ok, then bo: set due date(home, milk, \"2026-12-01\") answers denied, then ana: set due date(home, milk, \"2026-02-29\") answers invalid-date, then bo: read list(home) answers the tasks: 1 milk (due 2026-11-30, due today), then ana: read list(home) answers the tasks: 1 milk (due 2026-11-30, due today) (the story of Job 8, Know what is due, each in their own day)", async () => {
  // Job 8's story, the page's own table, one run after another on one store
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.joins("bo", "home");
  w.at("2026-11-30T12:00:00Z");
  { // row 1: ana: set due date(home, milk, "2026-11-30")
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-11-30" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: "2026-11-30", mark: "due today", reaction: null }]);
  }
  { // row 2: bo: set due date(home, milk, "2026-12-01")
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-12-01" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 3: ana: set due date(home, milk, "2026-02-29")
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "due day": "2026-02-29" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set due date", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalidDate");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 4: bo: read list(home)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: "2026-11-30", mark: "due today", reaction: null }]);
  assert.deepEqual(await w.everything(), before);
  }
  { // row 5: ana: read list(home)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: "2026-11-30", mark: "due today", reaction: null }]);
  assert.deepEqual(await w.everything(), before);
  }
});

test("given ana has the list home, home holds milk, bo is on home and cy is on home, when bo: set reaction(home, milk, \"fire\") answers ok, then cy: read list(home) answers the tasks: 1 milk (fire by bo), then cy: set reaction(home, milk, \"heart\") answers already-reacted, then bo: set reaction(home, milk, \"fire\") answers ok, then ana: replace reaction(home, milk, \"ice\") answers ok, then bo: clear reaction(home, milk) answers ok, then ana: clear reaction(home, milk) answers ok, then cy: set reaction(home, milk, \"eyes\") answers ok, then bo: clear reaction(home, milk) answers ok, then ana: clear any reaction(home, milk) answers ok, then bo: set reaction(home, milk, \"heart\") answers ok (the story of Job 9, Mark a task with an emoji)", async () => {
  // Job 9's story, the page's own table, one run after another on one store
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["milk"]);
  await w.joins("bo", "home");
  await w.joins("cy", "home");
  { // row 1: bo: set reaction(home, milk, "fire")
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "fire" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: "fire by bo" }]);
  }
  { // row 2: cy: read list(home)
  const session = await w.session("cy");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: "fire by bo" }]);
  assert.deepEqual(await w.everything(), before);
  }
  { // row 3: cy: set reaction(home, milk, "heart")
  const session = await w.session("cy");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "heart" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "alreadyReacted");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 4: bo: set reaction(home, milk, "fire")
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "fire" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.everything(), before);
  }
  { // row 5: ana: replace reaction(home, milk, "ice")
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "ice" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "replace reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: "ice by ana" }]);
  }
  { // row 6: bo: clear reaction(home, milk)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.everything(), before);
  }
  { // row 7: ana: clear reaction(home, milk)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  }
  { // row 8: cy: set reaction(home, milk, "eyes")
  const session = await w.session("cy");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "eyes" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: "eyes by cy" }]);
  }
  { // row 9: bo: clear reaction(home, milk)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.everything(), before);
  }
  { // row 10: ana: clear any reaction(home, milk)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "clear any reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  }
  { // row 11: bo: set reaction(home, milk, "heart")
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("milk"), "reaction name": "heart" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "set reaction", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "milk", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: "heart by bo" }]);
  }
});

test("given ana has the list home, ana has the list work, home holds bank (note: before noon), sweep, work holds invoice, sweep, bo is on home, bo is on work, cy is on home, bank is due 2026-12-12, bank carries heart from bo and bank is held by cy, when bo: move to list(home, bank, work) answers denied, then ana: move to list(home, sweep, work) answers duplicate-active, then ana: move to list(home, bank, work) answers ok, then bo: read list(work) answers the tasks: 1 invoice, 2 sweep, 3 bank (note: before noon) (due 2026-12-12) (heart by bo) (the story of Job 10, Move a task to another list)", async () => {
  // Job 10's story, the page's own table, one run after another on one store
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.has("ana", "work");
  await w.holds("home", ["bank (note: before noon)", "sweep"]);
  await w.holds("work", ["invoice", "sweep"]);
  await w.joins("bo", "home");
  await w.joins("bo", "work");
  await w.joins("cy", "home");
  await w.dueOn("bank", "2026-12-12");
  await w.reacts("bank", "bo", "heart");
  await w.takes("bank", "cy");
  { // row 1: bo: move to list(home, bank, work)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("bank"), "new list id": w.list("work") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 2: ana: move to list(home, sweep, work)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("sweep"), "new list id": w.list("work") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "duplicateActive");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 3: ana: move to list(home, bank, work)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("bank"), "new list id": w.list("work") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "move to list", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "sweep", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.reads("work"), [{ place: 1, words: "invoice", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "sweep", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 3, words: "bank", note: "before noon", doneBy: null, heldBy: null, due: "2026-12-12", mark: null, reaction: "heart by bo" }]);
  assert.deepEqual(await w.claimsOf("work", "bank"), ["cy recalled"]);
  }
  { // row 4: bo: read list(work)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("work") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "invoice", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 2, words: "sweep", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }, { place: 3, words: "bank", note: "before noon", doneBy: null, heldBy: null, due: "2026-12-12", mark: null, reaction: "heart by bo" }]);
  assert.deepEqual(await w.everything(), before);
  }
});

test("given ana has the list home, home holds dog, bo is on home and ana made the agent claude, when ana: issue agent key(claude) answers the bearer key, then ana: add agent(home, claude) answers ok, then the connector: agent sign in(claude's key) answers a session, then claude: read list(home) answers the tasks: 1 dog, then claude: take(home, dog) answers the assignment's id, then claude: complete(home, dog) answers ok, then bo: read list(home) answers the tasks: 1 dog (done by claude) (held by claude), then claude: delete task(home, dog) answers ok, then claude: restore task(home, dog) answers ok, then claude: delete list(home) answers denied, then claude: rename list(home, \"mine\") answers denied, then claude: invite(home, \"cy@example.org\") answers denied, then ana: remove agent(home, claude) answers ok, then claude: read list(home) answers denied, then ana: revoke agent key(claude) answers ok, then the connector: agent sign in(claude's key) answers no session, then claude: read my lists() answers invalid (the story of Job 12, Let an agent help)", async () => {
  // Job 12's story, the page's own table, one run after another on one store
  const w = await Stand.make();
  await w.has("ana", "home");
  await w.holds("home", ["dog"]);
  await w.joins("bo", "home");
  await w.makesAgent("ana", "claude");
  { // row 1: ana: issue agent key(claude)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { agent: w.actorOf("claude") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "issue agent key", session, input, (m) => sent.push(m));
  const key = w.ok(out);
  const agent = w.agents.get("claude")!;
  assert.equal(key.slice(0, agent.actor.length + 1), `${agent.actor}.`);
  assert.equal(key.length, agent.actor.length + 1 + 22);
  assert.ok(!agent.keys.includes(key));
  agent.keys.push(key);
  w.sessions.delete("claude");
  assert.equal(await w.opens("claude", w.agents.get("claude")!.keys.at(-1)!), true);
  assert.deepEqual(await w.agentsOf("ana"), ["claude (key, no lists)"]);
  }
  { // row 2: ana: add agent(home, claude)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), agent: w.actorOf("claude") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "add agent", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.agentsOf("ana"), ["claude (key, home)"]);
  assert.deepEqual(await w.listsOf("claude"), ["home (by ana, 1 pending)"]);
  }
  { // row 3: the connector: agent sign in(claude's key)
  const before = await w.everything();
  const opened = await openAgentSession(w.s, w.deps(), w.agents.get("claude")!.keys.at(-1)!);
  assert.equal(typeof opened, "string");
  assert.deepEqual(await w.listsOf("claude"), ["home (by ana, 1 pending)"]);
  }
  { // row 4: claude: read list(home)
  const session = await w.session("claude");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "dog", note: null, doneBy: null, heldBy: null, due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.everything(), before);
  }
  { // row 5: claude: take(home, dog)
  const session = await w.session("claude");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("dog") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "take", session, input, (m) => sent.push(m));
  assert.equal(typeof w.ok(out), "string");
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "dog", note: null, doneBy: null, heldBy: "claude", due: null, mark: null, reaction: null }]);
  }
  { // row 6: claude: complete(home, dog)
  const session = await w.session("claude");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("dog") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "complete", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "dog", note: null, doneBy: "claude", heldBy: "claude", due: null, mark: null, reaction: null }]);
  }
  { // row 7: bo: read list(home)
  const session = await w.session("bo");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.deepEqual(w.shape(w.ok(out)), [{ place: 1, words: "dog", note: null, doneBy: "claude", heldBy: "claude", due: null, mark: null, reaction: null }]);
  assert.deepEqual(await w.everything(), before);
  }
  { // row 8: claude: delete task(home, dog)
  const session = await w.session("claude");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("dog") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), []);
  }
  { // row 9: claude: restore task(home, dog)
  const session = await w.session("claude");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), "task id": w.task("dog") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "restore task", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.reads("home"), [{ place: 1, words: "dog", note: null, doneBy: "claude", heldBy: "claude", due: null, mark: null, reaction: null }]);
  }
  { // row 10: claude: delete list(home)
  const session = await w.session("claude");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "delete list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 11: claude: rename list(home, "mine")
  const session = await w.session("claude");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), name: "mine" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "rename list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 12: claude: invite(home, "cy@example.org")
  const session = await w.session("claude");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), email: "cy@example.org" };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "invite", session, input, (m) => { sent.push(m); w.mails.push(m); });
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 13: ana: remove agent(home, claude)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { "list id": w.list("home"), agent: w.actorOf("claude") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "remove agent", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.deepEqual(await w.agentsOf("ana"), ["claude (key, no lists)"]);
  assert.deepEqual(await w.listsOf("claude"), []);
  }
  { // row 14: claude: read list(home)
  const session = await w.session("claude");
  const before = await w.everything();
  const input: any = { "list id": w.list("home") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read list", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "denied");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 15: ana: revoke agent key(claude)
  const session = await w.session("ana");
  const before = await w.everything();
  const input: any = { agent: w.actorOf("claude") };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "revoke agent key", session, input, (m) => sent.push(m));
  const answer = w.ok(out);
  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));
  assert.equal(await w.opens("claude", w.agents.get("claude")!.keys.at(-1)!), false);
  assert.deepEqual(await w.agentsOf("ana"), ["claude (no key, no lists)"]);
  }
  { // row 16: the connector: agent sign in(claude's key)
  const before = await w.everything();
  const opened = await openAgentSession(w.s, w.deps(), w.agents.get("claude")!.keys.at(-1)!);
  assert.equal(typeof opened, "undefined");
  assert.deepEqual(await w.everything(), before);
  }
  { // row 17: claude: read my lists()
  const session = await w.session("claude");
  const before = await w.everything();
  const input: any = {  };
  const sent: any[] = [];
  const out = await act(w.s, w.deps(), "read my lists", session, input, (m) => sent.push(m));
  assert.equal(w.refused(out), "invalid");
  assert.deepEqual(await w.everything(), before);
  }
});
