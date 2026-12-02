// ai-built: the list page's tests (screen.sdd), run on the memory store through the runner: the whole page and its
// piece, the pessimistic reply, the refusal Scott named, the confirm (open only where the request names it), a task's
// row (a checkbox and an X), the wrapper-div rule, and an id on every island and every row in it. What a browser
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
  const add = async (d: string) => ((await run(store, task, deps(), "add", [L, d])) as any).value.answer as string;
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

test("delete asks first in a dialog of its own, open only where the request names it, then the piece read again", async () => {
  const { app, L, milk, bread } = await seeded();
  const fresh = await (await app.request(`/lists/${L}`)).text();
  assert.doesNotMatch(fresh, /<dialog/, "a page loaded fresh shows no dialog");
  assert.doesNotMatch(fresh, /\sinert=/);
  // with no script, the X asks for the whole page with its confirm open; the page's own request asks for the piece
  for (const html of [await (await app.request(`/lists/${L}?confirm=${bread}`)).text(),
                      await (await app.request(`/lists/${L}/tasks?confirm=${bread}`, { headers: FX })).text()]) {
    const dialogs = [...html.matchAll(/<dialog id="([^"]+)" open="" aria-modal="true"/g)].map((m) => m[1]);
    assert.deepEqual(dialogs, [`confirm-delete-${bread}`]);
    assert.match(html, new RegExp(`<button id="confirm-delete-${bread}-cancel" name="closed" value="${bread}"[^>]*autofocus=""[^>]*>Cancel</button>`));
    assert.match(html, new RegExp(`<form method="post" action="/tasks/${bread}/delete\\?list=${L}"[^>]*><button id="confirm-delete-${bread}-yes"[^>]*>Delete</button>`));
    assert.match(html, /<form [^>]*inert=""[^>]*><label[^>]*>New task/, "the add field is inert behind it");
    assert.match(html, /<ol [^>]*inert="">/, "the rows are inert behind it");
  }
  const plain = await app.request(`/lists/${L}/tasks?confirm=${bread}`);
  assert.equal(plain.status, 303);
  assert.equal(plain.headers.get("location"), `/lists/${L}?confirm=${bread}`);
  // Cancel asks again with none open, and the X it came from takes focus back
  const cancelled = await (await app.request(`/lists/${L}/tasks?closed=${bread}`, { headers: FX })).text();
  assert.doesNotMatch(cancelled, /<dialog|\sinert=/);
  assert.match(cancelled, new RegExp(`<button id="delete-${bread}"[^>]*autofocus=""`));
  assert.equal([...cancelled.matchAll(/autofocus=""/g)].length, 1);
  // a confirm naming no task of this list opens nothing
  assert.doesNotMatch(await (await app.request(`/lists/${L}/tasks?confirm=nothing`, { headers: FX })).text(), /<dialog|\sinert=/);
  const html = await (await post(app, `/tasks/${bread}/delete?list=${L}`)).text();
  assert.deepEqual(items(html), ["Milk"]);
  assert.doesNotMatch(html, /<dialog/);
  void milk;
});

test("a task's row is a checkbox, the task's words and an X, in that order, and nothing else", async () => {
  const { app, L, milk } = await seeded();
  const r = row(await (await app.request(`/lists/${L}`)).text(), milk);
  assert.match(r, new RegExp(
    `^<form method="post" action="/tasks/${milk}/complete\\?list=${L}"[^>]*>` +
    `<button id="check-[^"]+" role="checkbox" aria-checked="false" aria-label="Complete: Milk"[^>]*>.*?</button></form>` +
    `<span[^>]*>Milk</span>` +
    `<form method="get" action="/lists/${L}"[^>]*><button id="delete-${milk}" name="confirm" value="${milk}"[^>]*aria-label="Delete: Milk"[^>]*>` +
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

test("the X posts nothing: it asks for its confirm, and only the confirm's Delete posts the delete", async () => {
  const { app, L, milk } = await seeded();
  const page = await (await app.request(`/lists/${L}`)).text();
  const r = row(page, milk);
  assert.equal([...r.matchAll(/<form /g)].length, 2);
  assert.match(r, /<form method="get"[^>]*fx-method="get"[^>]*><button id="delete-/);
  assert.doesNotMatch(page, /\/delete/);
  const open = await (await app.request(`/lists/${L}?confirm=${milk}`)).text();
  const posts = [...open.matchAll(new RegExp(`<dialog id="confirm-delete-${milk}".*?</dialog>`, "gs"))].map((m) => m[0]);
  assert.equal(posts.length, 1);
  assert.match(posts[0], new RegExp(`<form[^>]*action="/tasks/${milk}/delete\\?list=${L}"`));
  assert.equal([...open.matchAll(new RegExp(`/tasks/${milk}/delete`, "g"))].length, 2);
  assert.deepEqual(items(await (await app.request(`/lists/${L}`)).text()), ["Milk", "Bread"]);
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
  // an open confirm adds its own ids, built from its task's
  const open = await (await app.request(`/lists/${L}/tasks?confirm=${bread}`, { headers: FX })).text();
  assert.deepEqual(idsOf(open).sort(), [...want, ...["", "-title", "-cancel", "-yes"].map((x) => `confirm-delete-${bread}${x}`)].sort());
  // a row's change and a confirm's opening and closing are morphed in; an add's reply replaces the piece, so its field
  // empties
  assert.equal((first.match(/fx-swap="morph"/g) ?? []).length, 4);
  assert.equal((open.match(/fx-swap="morph"/g) ?? []).length, 6);
  assert.doesNotMatch(/<form[^>]*fx-action="\/lists\/[^"]*\/tasks"[^>]*>/.exec(first)![0], /fx-swap/);
});

test("the page loads the morph (paxi) after fixi, and the guard", async () => {
  const { app, L } = await seeded();
  const html = await (await app.request(`/lists/${L}`)).text();
  const scripts = [...html.matchAll(/<script src="([^"]+)"/g)].map((m) => m[1]);
  assert.deepEqual(scripts, ["/fixi.js", "/paxi.js", "/guard.js"]);
});
