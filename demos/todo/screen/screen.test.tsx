// ai-built: the list page's tests (screen.sdd), run on the memory store through the runner: the whole page and its
// piece, the pessimistic reply, the refusal Scott named, the confirm, and the wrapper-div rule.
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
const items = (html: string) => [...html.matchAll(/<li[^>]*><span[^>]*>([^<]*)</g)].map((m) => m[1]);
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

test("delete asks first in a dialog of its own, opened and closed with no script, then the piece read again", async () => {
  const { app, L, bread } = await seeded();
  const page = await (await app.request(`/lists/${L}`)).text();
  assert.match(page, new RegExp(`commandfor="confirm-delete-${bread}" command="show-modal"`));
  assert.match(page, new RegExp(`<dialog id="confirm-delete-${bread}"`));
  assert.match(page, new RegExp(`commandfor="confirm-delete-${bread}" command="close"`));
  const html = await (await post(app, `/tasks/${bread}/delete?list=${L}`)).text();
  assert.deepEqual(items(html), ["Milk"]);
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
