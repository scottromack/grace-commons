// ai-built: the list page's tests (screen.sdd), run on the memory store through the runner: the whole page and its
// piece, the pessimistic reply, the refusal Scott named, the X that removes at once and the Undo only its reply shows, a
// task's row (a checkbox and an X), the wrapper-div rule, and an id on every island and every row in it. What a browser
// keeps across a redraw is morph.test.tsx's.
import { test } from "node:test";
import assert from "node:assert/strict";
import { MemoryStore } from "../store/memory.js";
import { run, type Deps } from "../store/runner.js";
import { NoAnswer, type Store } from "../store/store.js";
import { screen, stripWhy, task, list, PERSON } from "./screen.js";

let ids = 0;
const deps = (): Deps => ({ clock: () => new Date(Date.UTC(2026, 11, 2, 0, 0, ids)).toISOString(), id: () => `id${++ids}` });
async function seeded(store: Store = new MemoryStore()) {
  await store.declare(task.table); await store.declare(list.table);
  const made: any = await run(store, list, deps(), "makeList", ["Groceries", PERSON]);
  const L: string = made.value.answer;
  const add = async (d: string, note = "") => ((await run(store, task, deps(), "add", [L, d, note])) as any).value.answer as string;
  return { store, L, milk: await add("Milk"), bread: await add("Bread"), app: screen({ store, deps }) };
}
const FX = { "FX-Request": "true" };
const post = (app: any, path: string, body: Record<string, string> = {}, headers: Record<string, string> = FX) =>
  app.request(path, { method: "POST", body: new URLSearchParams(body), headers });
const items = (html: string) => [...html.matchAll(/<li[^>]*>.*?<\/form><span[^>]*>([^<]*)</gs)].map((m) => m[1]);
/** A task's row as the eye meets it: the li's content. */
const row = (html: string, id: string) =>
  new RegExp(`<li[^>]*data-task="${id}">(.*?)</li>`, "s").exec(html)![1];
const status = (html: string) => /role="status"[^>]*>([^<]*)</.exec(html)?.[1];

test("the whole page: the list's name, its tasks in the read's order, installable, no React, no div", async () => {
  const { app, L } = await seeded();
  const res = await app.request(`/lists/${L}`);
  const html = await res.text();
  assert.equal(res.status, 200);
  assert.ok(html.startsWith("<!doctype html>"));
  assert.match(html, /<h1[^>]*>Groceries<\/h1>/);
  assert.deepEqual(items(html), ["Milk", "Bread"]);
  assert.match(html, /<link rel="manifest" href="\/manifest.webmanifest"\/>/);
  assert.doesNotMatch(html, /react/i);
  assert.doesNotMatch(html, /<div/);
  assert.match(html, new RegExp(`<section id="tasks-${L}" data-list="${L}"`));
});

test("a task's note shows under its words, in the same part of the row; a done task's note is not struck through", async () => {
  const { app, L, store, milk } = await seeded();
  const coffee = ((await run(store, task, deps(), "add", [L, "Coffee beans", "whole beans, not ground"])) as any).value.answer as string;
  const html = await (await app.request(`/lists/${L}`)).text();
  const r = row(html, coffee);
  assert.match(r, new RegExp(`</form><span class="flex-1 min-w-0 break-words"><span class="">Coffee beans</span>` +
    `<span id="note-${coffee}" class="block text-sm text-muted-foreground">whole beans, not ground</span></span><form`));
  assert.doesNotMatch(row(html, milk), /note-/);   // a task with no note shows none, its row as before
  await post(app, `/tasks/${coffee}/complete`);
  const done = row(await (await app.request(`/lists/${L}`)).text(), coffee);
  assert.match(done, new RegExp(`<span class="line-through text-muted-foreground">Coffee beans</span>` +
    `<span id="note-${coffee}" class="block text-sm text-muted-foreground">whole beans, not ground</span>`));
});

test("the piece answers alone at its own address, and the whole page otherwise", async () => {
  const { app, L } = await seeded();
  const alone = await (await app.request(`/lists/${L}/tasks`, { headers: FX })).text();
  assert.ok(alone.startsWith(`<section id="tasks-${L}"`));
  assert.doesNotMatch(alone, /<html/);
  const plain = await app.request(`/lists/${L}/tasks`);
  assert.equal(plain.status, 303);
  assert.equal(plain.headers.get("location"), `/lists/${L}`);
});

test("add answers the piece read again after the commit, and nothing of the page around it", async () => {
  const { app, L } = await seeded();
  const html = await (await post(app, `/lists/${L}/tasks`, { description: "Eggs" })).text();
  assert.doesNotMatch(html, /<html/);
  assert.deepEqual(items(html), ["Milk", "Bread", "Eggs"]);
  assert.equal(status(html), "");
});

test("Complete answered not-pending shows Task already completed, in the piece read again", async () => {
  const { app, L, milk } = await seeded();
  await post(app, `/tasks/${milk}/complete?list=${L}`);
  const html = await (await post(app, `/tasks/${milk}/complete?list=${L}`)).text();
  assert.equal(status(html), "Task already completed");
  assert.match(html, /line-through[^>]*>Milk</);
});

test("a refusal's reply is the same piece read again; with no script the page loads again and says it", async () => {
  const { app, L } = await seeded();
  const html = await (await post(app, `/lists/${L}/tasks`, { description: "   " })).text();
  assert.deepEqual(items(html), ["Milk", "Bread"]);
  assert.match(status(html)!, /A task needs a few words/);
  const plain = await post(app, `/lists/${L}/tasks`, { description: "   " }, {});
  assert.equal(plain.status, 303);
  assert.equal(plain.headers.get("location"), `/lists/${L}?said=invalidDescription`);
  assert.match(status(await (await app.request(plain.headers.get("location"))).text())!, /A task needs a few words/);
});

test("the X removes at once; its reply says Task removed with an Undo, and Undo brings the same task back in its place", async () => {
  const { app, L, milk, bread } = await seeded();
  const fresh = await (await app.request(`/lists/${L}`)).text();
  assert.doesNotMatch(fresh, /<dialog|removed-|undo-/, "a page loaded fresh shows no notice");
  const gone = await (await post(app, `/tasks/${milk}/delete?list=${L}`)).text();
  assert.deepEqual(items(gone), ["Bread"]);
  assert.equal(status(gone), "Task removed");
  assert.match(gone, new RegExp(`<form id="removed-${milk}"[^>]*method="post" action="/tasks/${milk}/restore\\?list=${L}"[^>]*fx-swap="morph"[^>]*>` +
    `<span aria-hidden="true">Task removed</span><button id="undo-${milk}"[^>]*aria-label="Undo remove: Milk" autofocus="">Undo</button></form>`));
  assert.equal([...gone.matchAll(/autofocus=""/g)].length, 1);
  const back = await (await post(app, `/tasks/${milk}/restore?list=${L}`)).text();
  assert.deepEqual(items(back), ["Milk", "Bread"], "back in its place");
  assert.equal(status(back), "");
  assert.doesNotMatch(back, /removed-|undo-/);
  assert.match(back, new RegExp(`<button id="check-${milk}"[^>]*autofocus=""`), "the restored task's checkbox takes focus");
  assert.equal([...back.matchAll(/autofocus=""/g)].length, 1);
  void bread;
});

test("a done task removed and brought back is done still, in its place", async () => {
  const { app, L, milk } = await seeded();
  await post(app, `/tasks/${milk}/complete?list=${L}`);
  await post(app, `/tasks/${milk}/delete?list=${L}`);
  const back = await (await post(app, `/tasks/${milk}/restore?list=${L}`)).text();
  assert.deepEqual(items(back), ["Milk", "Bread"]);
  assert.match(row(back, milk), /aria-checked="true" aria-label="Reopen: Milk"/);
  assert.match(row(back, milk), /line-through[^>]*>Milk</);
});

test("the Undo shows in the delete's reply alone: any next action's reply leaves it out", async () => {
  const { app, L, milk, bread } = await seeded();
  for (const next of [
    () => post(app, `/tasks/${bread}/complete?list=${L}`),
    () => post(app, `/lists/${L}/tasks`, { description: "Eggs" }),
    () => app.request(`/lists/${L}/tasks`, { headers: FX }),
    () => app.request(`/lists/${L}`),
  ]) {
    const gone = await (await post(app, `/tasks/${milk}/delete?list=${L}`)).text();
    assert.match(gone, new RegExp(`id="undo-${milk}"`));
    const html = await (await next()).text();
    assert.doesNotMatch(html, /removed-|undo-|Task removed/);
    await post(app, `/tasks/${milk}/restore?list=${L}`);
  }
  // removing another takes the first's Undo away: the reply names only the task it removed
  await post(app, `/tasks/${milk}/delete?list=${L}`);
  const second = await (await post(app, `/tasks/${bread}/delete?list=${L}`)).text();
  assert.deepEqual([...second.matchAll(/id="undo-([^"]+)"/g)].map((m) => m[1]), [bread]);
});

test("with no script, the delete's redirect names the task, and the page shows its Undo only while it is removed", async () => {
  const { app, L, milk, store } = await seeded();
  const del = await post(app, `/tasks/${milk}/delete?list=${L}`, {}, {});
  assert.equal(del.status, 303);
  assert.equal(del.headers.get("location"), `/lists/${L}?removed=${milk}`);
  const page = await (await app.request(del.headers.get("location")!)).text();
  assert.match(page, new RegExp(`<button id="undo-${milk}"[^>]*autofocus=""`));
  const res = await post(app, `/tasks/${milk}/restore?list=${L}`, {}, {});
  assert.equal(res.headers.get("location"), `/lists/${L}?restored=${milk}`);
  const back = await (await app.request(res.headers.get("location")!)).text();
  assert.deepEqual(items(back), ["Milk", "Bread"]);
  assert.match(back, new RegExp(`<button id="check-${milk}"[^>]*autofocus=""`));
  // a name that is stale (the task is back), unknown or another list's shows nothing
  for (const q of [`removed=${milk}`, "removed=nothing"]) assert.doesNotMatch(await (await app.request(`/lists/${L}?${q}`)).text(), /undo-|Task removed/);
  await post(app, `/tasks/${milk}/delete?list=${L}`);
  const other: string = ((await run(store, list, deps(), "makeList", ["Other", PERSON])) as any).value.answer;
  assert.match(await (await app.request(`/lists/${L}?removed=${milk}`)).text(), /undo-/);
  assert.doesNotMatch(await (await app.request(`/lists/${other}?removed=${milk}`)).text(), /undo-|Task removed/);
});

test("Undo refused says why, and shows no notice", async () => {
  const { app, L, milk } = await seeded();
  const html = await (await post(app, `/tasks/${milk}/restore?list=${L}`)).text();
  assert.equal(status(html), "That task is already back.");
  await post(app, `/tasks/${milk}/delete?list=${L}`);
  await post(app, `/lists/${L}/tasks`, { description: "Milk" });
  const dup = await (await post(app, `/tasks/${milk}/restore?list=${L}`)).text();
  assert.equal(status(dup), "Another open task already says that.");
  assert.doesNotMatch(dup, /undo-/);
});

test("a task's row is a checkbox, the task's words and an X, in that order, and nothing else", async () => {
  const { app, L, milk } = await seeded();
  const r = row(await (await app.request(`/lists/${L}`)).text(), milk);
  assert.match(r, new RegExp(
    `^<form method="post" action="/tasks/${milk}/complete\\?list=${L}"[^>]*>` +
    `<button id="check-[^"]+" role="checkbox" aria-checked="false" aria-label="Complete: Milk"[^>]*>.*?</button></form>` +
    `<span[^>]*>Milk</span>` +
    `<form method="post" action="/tasks/${milk}/delete\\?list=${L}"[^>]*><button id="delete-${milk}"[^>]*aria-label="Delete: Milk"[^>]*>` +
    `<svg[^>]*aria-hidden="true">.*?</svg></button></form>$`, "s"));
  assert.doesNotMatch(r, />Done<|>Complete<|>Delete</);
});

test("the checkbox posts Complete with no script, and a done task's box is checked and posts Reopen", async () => {
  const { app, L, milk, bread } = await seeded();
  const before = await (await app.request(`/lists/${L}`)).text();
  assert.doesNotMatch(row(before, milk), /<button id="check-[^"]+" role="checkbox"[^>]*type=/);
  assert.doesNotMatch(row(before, milk), /<button id="check-[^"]+" role="checkbox"[^>]*disabled=""/);
  const plain = await post(app, `/tasks/${milk}/complete?list=${L}`, {}, {});
  assert.equal(plain.status, 303);
  assert.equal(plain.headers.get("location"), `/lists/${L}`);
  const after = await (await app.request(`/lists/${L}`)).text();
  assert.match(row(after, milk), new RegExp(`^<form method="post" action="/tasks/${milk}/reopen\\?list=${L}"`));
  assert.match(row(after, milk), /<button id="check-[^"]+" role="checkbox" aria-checked="true" aria-label="Reopen: Milk"[^>]*><span data-state="checked"/);
  assert.doesNotMatch(row(after, milk), /disabled=""/);
  assert.match(row(after, milk), /line-through[^>]*>Milk</);
  assert.match(row(after, bread), /<button id="check-[^"]+" role="checkbox" aria-checked="false"[^>]*><span data-state="unchecked"/);
});

test("where the device hovers, the X shows while its row is hovered or holds focus, and always where it does not", async () => {
  const { app, L, milk } = await seeded();
  const r = row(await (await app.request(`/lists/${L}`)).text(), milk);
  assert.match(await (await app.request(`/lists/${L}`)).text(), new RegExp(`<li id="task-${milk}" class="[^"]*\\bgroup/row\\b`));
  const x = new RegExp(`<button id="delete-${milk}" class="([^"]*)"`).exec(r)![1].split(" ");
  for (const c of ["[@media(hover:hover)]:opacity-0", "group-hover/row:opacity-100", "group-focus-within/row:opacity-100"]) assert.ok(x.includes(c), c);
});

test("a call that gets no answer says so and shows the list as read", async () => {
  const inner = new MemoryStore();
  const lost = Object.assign(Object.create(Object.getPrototypeOf(inner)), inner,
    { commit: async () => { throw new NoAnswer("lost"); } }) as Store;
  const { app, L } = await seeded(inner);
  const app2 = screen({ store: lost, deps });
  const html = await (await post(app2, `/lists/${L}/tasks`, { description: "Eggs" })).text();
  assert.equal(status(html), "No connection. That was not saved.");
  assert.deepEqual(items(html), ["Milk", "Bread"]);
  void app;
});

test("a wrapper div's reason is in the source and left out of what the browser is sent", () => {
  assert.equal(stripWhy(`<div why="the dialog's backdrop needs a box" class="x">a</div>`), `<div class="x">a</div>`);
  assert.equal(stripWhy(`<section why="kept">a</section>`), `<section why="kept">a</section>`);
});

test("unchecking a done task posts Reopen: the task is open again, its box unchecked", async () => {
  const { app, L, milk } = await seeded();
  await post(app, `/tasks/${milk}/complete?list=${L}`);
  const html = await (await post(app, `/tasks/${milk}/reopen?list=${L}`)).text();
  assert.equal(status(html), "");
  assert.match(row(html, milk), /<button id="check-[^"]+" role="checkbox" aria-checked="false" aria-label="Complete: Milk"[^>]*><span data-state="unchecked"/);
  assert.doesNotMatch(row(html, milk), /line-through/);
});

test("Reopen answered not-done shows Task already open; duplicate-active shows Another open task already says that.", async () => {
  const { app, L, milk } = await seeded();
  const open = await (await post(app, `/tasks/${milk}/reopen?list=${L}`)).text();
  assert.equal(status(open), "Task already open");
  await post(app, `/tasks/${milk}/complete?list=${L}`);
  await post(app, `/lists/${L}/tasks`, { description: "Milk" });
  const twice = await (await post(app, `/tasks/${milk}/reopen?list=${L}`)).text();
  assert.equal(status(twice), "Another open task already says that.");
  assert.match(row(twice, milk), /line-through[^>]*>Milk</);
});

test("every island carries an id, and every row in it, each built from its record and the same at every render", async () => {
  const { app, L, milk, bread } = await seeded();
  const get = async () => (await (await app.request(`/lists/${L}/tasks`, { headers: FX })).text());
  const idsOf = (html: string) => [...html.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]);
  const first = await get();
  const want = [`tasks-${L}`, `add-${L}`];
  for (const t of [milk, bread]) want.push(`task-${t}`, `check-${t}`, `delete-${t}`);
  assert.deepEqual(idsOf(first).sort(), want.sort());
  assert.deepEqual(idsOf(await get()), idsOf(first), "the server writes the same ids every time");
  for (const t of [milk, bread]) assert.match(first, new RegExp(`<li id="task-${t}"[^>]*data-task="${t}"`));
  // a change keeps every id the change does not take away: Complete keeps the row's and its checkbox's
  const done = await (await post(app, `/tasks/${milk}/complete?list=${L}`)).text();
  assert.deepEqual(idsOf(done), idsOf(first));
  assert.match(done, new RegExp(`<button id="check-${milk}" role="checkbox" aria-checked="true"`));
  // a delete's reply adds the notice's ids, built from its task's; a row's change and Undo are morphed in; an add's
  // reply replaces the piece, so its field empties
  const gone = await (await post(app, `/tasks/${bread}/delete?list=${L}`)).text();
  assert.deepEqual(idsOf(gone).sort(), [`tasks-${L}`, `add-${L}`, `task-${milk}`, `check-${milk}`, `delete-${milk}`, `removed-${bread}`, `undo-${bread}`].sort());
  assert.equal((first.match(/fx-swap="morph"/g) ?? []).length, 4);
  assert.equal((gone.match(/fx-swap="morph"/g) ?? []).length, 3);
  assert.doesNotMatch(/<form[^>]*fx-action="\/lists\/[^"]*\/tasks"[^>]*>/.exec(first)![0], /fx-swap/);
});

test("the page loads the morph (paxi) after fixi, and the guard", async () => {
  const { app, L } = await seeded();
  const html = await (await app.request(`/lists/${L}`)).text();
  const scripts = [...html.matchAll(/<script src="([^"]+)"/g)].map((m) => m[1]);
  assert.deepEqual(scripts, ["/fixi.js", "/paxi.js", "/guard.js"]);
});
