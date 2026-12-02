// ai-built: the list page in a browser (screen.sdd): a row's change morphs the tasks piece in (paxi) and the person
// keeps their place, and a confirm is open because the server rendered it so. Driven in headless Chrome over the
// DevTools protocol (browser.ts) by keyboard, on the memory store: (a) focus stays on the checkbox a key checked;
// (b) words typed in the add field and not yet sent survive another row's redraw; (c) an open confirm stays open,
// keeping focus, across a redraw behind it, and Cancel gives focus back to its X; (d) with script off, every action
// works by a full page load, the confirm's too; (e) opening a confirm costs one round trip, timed. With SCREEN_SHOTS
// naming a folder, each state is pictured light and dark.
import { test, before, after } from "node:test";
import assert from "node:assert/strict";
import { writeFileSync } from "node:fs";
import { join } from "node:path";
import { MemoryStore } from "../store/memory.js";
import { run, type Deps } from "../store/runner.js";
import { screen, task, list, PERSON } from "./screen.js";
import { Browser, hasChrome, serve, CHROME } from "./browser.js";

const skip = hasChrome ? false : `no Chrome at ${CHROME} (CHROME names another)`;
const FILES: Record<string, [string, string]> = {
  "/screen.css": ["./screen.built.css", "text/css"],
  "/guard.js": ["./guard.js", "text/javascript"],
  "/fixi.js": ["../node_modules/fixi-js/fixi.js", "text/javascript"],
  "/paxi.js": ["../node_modules/@bigskysoftware/paxi-js/paxi.js", "text/javascript"],
};

let ids = 0;
const deps = (): Deps => ({ clock: () => new Date(Date.UTC(2026, 11, 2, 0, 0, ids)).toISOString(), id: () => `id${++ids}` });
async function page() {
  const store = new MemoryStore();
  await store.declare(task.table); await store.declare(list.table);
  const L: string = ((await run(store, list, deps(), "makeList", ["Groceries", PERSON])) as any).value.answer;
  const add = async (d: string) => ((await run(store, task, deps(), "add", [L, d])) as any).value.answer as string;
  const t = { milk: await add("Milk"), bread: await add("Bread"), coffee: await add("Coffee beans") };
  const srv = await serve(screen({ store, deps }), FILES);
  await b.go(`${srv.url}/lists/${L}`);
  return { L, t, srv };
}

let b: Browser;
before(async () => { if (hasChrome) b = await Browser.start(); });
after(async () => { if (hasChrome) await b.close(); });

const focused = () => b.eval<string>("document.activeElement?.id || document.activeElement?.localName");
const checked = (id: string) => `document.getElementById('check-${id}')?.getAttribute('aria-checked') === 'true'`;
async function pictures(name: string) {
  const dir = process.env.SCREEN_SHOTS;
  if (!dir) return;
  await b.until("document.getAnimations().length === 0", 3000);   // fixi's view transition has finished
  for (const dark of [false, true]) {
    await b.scheme(dark);
    await b.until("document.getAnimations().length === 0", 3000);  // the controls' colour transitions, too
    writeFileSync(join(dir, `${name}-${dark ? "dark" : "light"}.png`), await b.shot());
  }
  await b.scheme(false);
}

test("(a) after a box is checked by keyboard, focus is on the same task's checkbox, the same node", { skip }, async () => {
  const { t, srv } = await page();
  try {
    await b.key("Tab"); await b.key("Tab"); await b.key("Tab");
    assert.equal(await focused(), `check-${t.milk}`);
    await b.eval(`document.getElementById('check-${t.milk}').kept = true`);
    await b.key(" ");
    await b.until(checked(t.milk));
    assert.equal(await focused(), `check-${t.milk}`);
    assert.equal(await b.eval(`document.getElementById('check-${t.milk}').kept`), true, "the morph kept the node");
    assert.equal(await b.eval(`document.activeElement.getAttribute('aria-label')`), "Reopen: Milk");
    assert.equal(await b.eval(`document.activeElement.matches(':focus-visible')`), true);
    await pictures("a-focus-after-check");
    await b.key(" ");                                    // and back: Reopen, by the same key, focus still there
    await b.until(`!(${checked(t.milk)})`);
    assert.equal(await focused(), `check-${t.milk}`);
  } finally { await srv.close(); }
});

test("(b) words typed in the add field and not yet sent are still there after another row's redraw", { skip }, async () => {
  const { L, t, srv } = await page();
  try {
    await b.eval(`document.getElementById('add-${L}').focus()`);
    await b.type("Eggs");
    await b.eval(`document.getElementById('check-${t.bread}').focus()`);
    await b.key(" ");
    await b.until(checked(t.bread));
    assert.equal(await b.eval(`document.getElementById('add-${L}').value`), "Eggs");
    await pictures("b-typed-words-kept");
    // sending them: the add's reply replaces the piece, so the field empties, and focus comes back to it
    await b.eval(`document.getElementById('add-${L}').focus()`);
    await b.key("Enter");
    await b.until(`[...document.querySelectorAll('li > span')].some((s) => s.textContent === 'Eggs')`);
    assert.equal(await b.eval(`document.getElementById('add-${L}').value`), "");
    await b.until(`document.activeElement?.id === 'add-${L}'`);   // once fixi's view transition has finished
  } finally { await srv.close(); }
});

const confirmOf = (id: string) => `document.getElementById('confirm-delete-${id}')`;

test("(c) an open confirm stays open and keeps focus across a redraw behind it, and Cancel gives focus back to its X", { skip }, async () => {
  const { L, t, srv } = await page();
  try {
    const dialog = confirmOf(t.milk);
    assert.equal(await b.eval(`${dialog} === null`), true, "a page loaded fresh shows no dialog");
    await b.eval(`document.getElementById('delete-${t.milk}').focus()`);
    await b.key(" ");                                     // the X asks the server for the piece with Milk's confirm open
    await b.until(`${dialog}?.open`);
    await b.until(`document.activeElement?.id === 'confirm-delete-${t.milk}-cancel'`);
    assert.equal(await b.eval(`document.getElementById('check-${t.coffee}').closest('[inert]') !== null`), true, "nothing behind it takes a key");
    await b.key("Tab");
    assert.equal(await focused(), `confirm-delete-${t.milk}-yes`);
    // The redraw behind it. Nothing on the page can ask for the piece while a confirm is open (the guard holds one call
    // at a time and the rest of the piece is inert), so Coffee beans is completed elsewhere, as in a second tab, and the
    // piece is asked for again through fixi, naming the open confirm, as anything that redraws it must.
    await b.eval(`${dialog}.kept = true`);
    await b.eval(`fetch('/tasks/${t.coffee}/complete?list=${L}', { method: 'POST' }).then((r) => r.ok)`);
    await b.eval(`(() => { const x = document.createElement('button'); x.id = 'redraw'; x.setAttribute('fx-action', '/lists/${L}/tasks?confirm=${t.milk}');
      x.setAttribute('fx-target', '#tasks-${L}'); x.setAttribute('fx-swap', 'morph'); document.body.append(x); })()`);
    await b.until(`document.getElementById('redraw').__fixi`);
    await b.eval(`document.getElementById('redraw').click()`);
    await b.until(checked(t.coffee));
    await b.until(`!document.getElementById('redraw').disabled`);
    assert.equal(await b.eval(`${dialog}.open && ${dialog}.kept === true`), true, "the same dialog, still open");
    assert.equal(await focused(), `confirm-delete-${t.milk}-yes`);
    assert.equal(await b.eval(`document.getElementById('confirm-delete-${t.milk}-yes').disabled`), false);
    await b.eval(`document.getElementById('redraw').remove()`);
    await pictures("c-dialog-kept-open");
    await b.key("Tab", true);
    assert.equal(await focused(), `confirm-delete-${t.milk}-cancel`);
    await b.key("Enter");                                 // Cancel asks for the piece with no confirm open
    await b.until(`${dialog} === null`);
    await b.until(`document.activeElement?.id === 'delete-${t.milk}'`);
    assert.equal(await b.eval(`document.getElementById('check-${t.coffee}').closest('[inert]') === null`), true);
    assert.deepEqual(await b.eval(`[...document.querySelectorAll('li > span')].map((s) => s.textContent)`), ["Milk", "Bread", "Coffee beans"]);
  } finally { await srv.close(); }
});

test("(d) with script off, every action still works by a full page load", { skip }, async () => {
  const { L, t, srv } = await page();
  try {
    await b.scriptOff(true);
    await b.go(`${srv.url}/lists/${L}`);
    const rows = () => b.eval<string[]>(`[...document.querySelectorAll('li > span')].map((s) => s.textContent)`);
    await b.eval(`document.getElementById('add-${L}').focus()`);
    await b.type("Eggs");
    await b.loadOf(() => b.key("Enter"));
    assert.deepEqual(await rows(), ["Milk", "Bread", "Coffee beans", "Eggs"]);
    await b.eval(`document.getElementById('check-${t.milk}').focus()`);
    await b.loadOf(() => b.key(" "));
    assert.equal(await b.eval(checked(t.milk)), true, "Complete");
    await b.eval(`document.getElementById('check-${t.milk}').focus()`);
    await b.loadOf(() => b.key(" "));
    assert.equal(await b.eval(checked(t.milk)), false, "Reopen");
    await b.eval(`document.getElementById('delete-${t.bread}').focus()`);
    await b.loadOf(() => b.key(" "));                     // the X loads the page with Bread's confirm open
    assert.equal(await b.eval(`${confirmOf(t.bread)}?.open`), true);
    assert.equal(await focused(), `confirm-delete-${t.bread}-cancel`, "the browser's own autofocus, on load");
    await b.loadOf(() => b.key(" "));                     // Cancel
    assert.equal(await b.eval(`${confirmOf(t.bread)} === null`), true);
    assert.equal(await focused(), `delete-${t.bread}`, "focus back on the X");
    await b.loadOf(() => b.key(" "));
    await b.key("Tab");
    assert.equal(await focused(), `confirm-delete-${t.bread}-yes`);
    await b.loadOf(() => b.key(" "));                     // Delete
    assert.deepEqual(await rows(), ["Milk", "Coffee beans", "Eggs"]);
  } finally { await b.scriptOff(false); await srv.close(); }
});

test("(e) opening a confirm costs one round trip, timed on the local server", { skip }, async (ctx) => {
  const { t, srv } = await page();
  try {
    const trips: number[] = []; const shown: number[] = [];
    for (let i = 0; i < 7; i++) {
      await b.eval(`performance.clearResourceTimings()`);
      await b.eval(`document.getElementById('delete-${t.bread}').focus()`);
      await b.eval(`window.__t0 = performance.now(); new MutationObserver((_, o) => { const d = document.getElementById('confirm-delete-${t.bread}');
        if (d?.open) { window.__shown = performance.now() - window.__t0; o.disconnect(); } }).observe(document.body, { subtree: true, childList: true, attributes: true })`);
      await b.key(" ");
      await b.until(`${confirmOf(t.bread)}?.open && document.activeElement?.id === 'confirm-delete-${t.bread}-cancel'`);
      const asked = await b.eval<[string, number][]>(`performance.getEntriesByType('resource').filter((e) => e.initiatorType === 'fetch').map((e) => [e.name, e.duration])`);
      assert.equal(asked.length, 1, "one request");
      assert.match(asked[0][0], new RegExp(`/tasks\\?confirm=${t.bread}$`));
      trips.push(asked[0][1]); shown.push(await b.eval<number>("window.__shown"));
      await b.key("Enter");                               // Cancel, to open it again
      await b.until(`${confirmOf(t.bread)} === null && document.activeElement?.id === 'delete-${t.bread}'`);
    }
    const mid = (xs: number[]) => [...xs].sort((x, y) => x - y)[xs.length >> 1].toFixed(1);
    ctx.diagnostic(`opening a confirm, 7 times: one request each; the round trip ${mid(trips)} ms (median; ${trips.map((x) => x.toFixed(1)).join(", ")}); key to dialog shown ${mid(shown)} ms (median; ${shown.map((x) => x.toFixed(1)).join(", ")})`);
  } finally { await srv.close(); }
});
