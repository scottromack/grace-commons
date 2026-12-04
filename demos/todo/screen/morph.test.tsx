// ai-built: the list page in a browser (screen.sdd): a row's change morphs the tasks piece in (paxi) and the person
// keeps their place. Driven in headless Chrome over the DevTools protocol (browser.ts) by keyboard, on the memory
// store: (a) focus stays on the checkbox a key checked; (b) words typed in the add field and not yet sent survive
// another row's redraw; (c) the X removes at once, Undo takes focus and brings the same task back in its place, done or
// not, its checkbox taking focus; (c2) the Undo is gone after any other action; (d) with script off, every action
// works by a full page load, the Undo's too; (e) removing a task costs one round trip, timed; (f) the X shows on hover
// or focus where the device hovers, always where it does not. With SCREEN_SHOTS naming a folder, each state is
// pictured light and dark.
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
  const add = async (d: string, note = "") => ((await run(store, task, deps(), "add", [L, d, note])) as any).value.answer as string;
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

const rowsOf = () => b.eval<string[]>(`[...document.querySelectorAll('li > span')].map((s) => s.textContent)`);
const undoOf = (id: string) => `document.getElementById('undo-${id}')`;

test("(c) the X removes at once, Undo takes focus and brings the same task back in its place, done or not", { skip }, async () => {
  const { L, t, srv } = await page();
  try {
    await b.eval(`document.getElementById('delete-${t.milk}').focus()`);
    await b.key(" ");                                     // the X posts Delete: no confirm
    await b.until(`document.getElementById('task-${t.milk}') === null`);
    assert.equal(await b.eval(`document.querySelector('dialog') === null`), true, "no confirm");
    await b.until(`document.activeElement?.id === 'undo-${t.milk}'`);
    assert.equal(await b.eval(`document.getElementById('removed-${t.milk}').textContent`), "Task removedUndo");
    assert.equal(await b.eval(`${undoOf(t.milk)}.getAttribute('aria-label')`), "Undo remove: Milk");
    assert.deepEqual(await rowsOf(), ["Bread", "Coffee beans"]);
    await pictures("c-task-removed");
    await b.key("Enter");                                 // Undo posts Restore
    await b.until(`document.getElementById('task-${t.milk}') !== null`);
    await b.until(`document.activeElement?.id === 'check-${t.milk}'`);
    assert.equal(await b.eval(`${undoOf(t.milk)} === null`), true);
    assert.deepEqual(await rowsOf(), ["Milk", "Bread", "Coffee beans"], "back in its place");
    await pictures("c-task-back");
    // a done task: checked, removed, back checked
    await b.eval(`document.getElementById('check-${t.bread}').focus()`);
    await b.key(" ");
    await b.until(checked(t.bread));
    await b.key("Tab");
    assert.equal(await focused(), `delete-${t.bread}`);
    await b.key(" ");
    await b.until(`document.activeElement?.id === 'undo-${t.bread}'`);
    await b.key(" ");
    await b.until(`document.activeElement?.id === 'check-${t.bread}'`);
    assert.equal(await b.eval(checked(t.bread)), true, "done still");
    assert.deepEqual(await rowsOf(), ["Milk", "Bread", "Coffee beans"]);
    void L;
  } finally { await srv.close(); }
});

test("(c2) the Undo is gone after any other action", { skip }, async () => {
  const { t, srv } = await page();
  try {
    await b.eval(`document.getElementById('delete-${t.milk}').focus()`);
    await b.key(" ");
    await b.until(`document.activeElement?.id === 'undo-${t.milk}'`);
    await b.eval(`document.getElementById('check-${t.coffee}').focus()`);
    await b.key(" ");
    await b.until(checked(t.coffee));
    assert.equal(await b.eval(`${undoOf(t.milk)} === null && document.getElementById('removed-${t.milk}') === null`), true);
    await b.until(`document.activeElement?.id === 'check-${t.coffee}'`);   // once fixi's view transition has finished
    assert.deepEqual(await rowsOf(), ["Bread", "Coffee beans"]);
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
    await b.loadOf(() => b.key(" "));                     // the X posts Delete; the page loads with Bread's Undo
    assert.deepEqual(await rows(), ["Milk", "Coffee beans", "Eggs"]);
    assert.equal(await focused(), `undo-${t.bread}`, "the browser's own autofocus, on load");
    await b.loadOf(() => b.key(" "));                     // Undo
    assert.deepEqual(await rows(), ["Milk", "Bread", "Coffee beans", "Eggs"]);
    assert.equal(await focused(), `check-${t.bread}`, "focus on the task brought back");
    assert.equal(await b.eval(`${undoOf(t.bread)} === null`), true);
    await b.eval(`document.getElementById('delete-${t.bread}').focus()`);
    await b.loadOf(() => b.key(" "));
    await b.eval(`document.getElementById('check-${t.milk}').focus()`);
    await b.loadOf(() => b.key(" "));                     // any other action: the Undo is gone
    assert.equal(await b.eval(`${undoOf(t.bread)} === null`), true);
    assert.deepEqual(await rows(), ["Milk", "Coffee beans", "Eggs"]);
  } finally { await b.scriptOff(false); await srv.close(); }
});

test("(e) removing a task costs one round trip, timed on the local server", { skip }, async (ctx) => {
  const { t, srv } = await page();
  try {
    const trips: number[] = []; const shown: number[] = [];
    for (let i = 0; i < 7; i++) {
      await b.eval(`performance.clearResourceTimings()`);
      await b.eval(`document.getElementById('delete-${t.bread}').focus()`);
      await b.eval(`window.__t0 = performance.now(); new MutationObserver((_, o) => { if (document.getElementById('undo-${t.bread}')) {
        window.__shown = performance.now() - window.__t0; o.disconnect(); } }).observe(document.body, { subtree: true, childList: true })`);
      await b.key(" ");
      await b.until(`document.activeElement?.id === 'undo-${t.bread}'`);
      const asked = await b.eval<[string, number][]>(`performance.getEntriesByType('resource').filter((e) => e.initiatorType === 'fetch').map((e) => [e.name, e.duration])`);
      assert.equal(asked.length, 1, "one request");
      assert.match(asked[0][0], new RegExp(`/tasks/${t.bread}/delete\\?list=`));
      trips.push(asked[0][1]); shown.push(await b.eval<number>("window.__shown"));
      await b.key("Enter");                               // Undo, to remove it again
      await b.until(`document.activeElement?.id === 'check-${t.bread}'`);
    }
    const mid = (xs: number[]) => [...xs].sort((x, y) => x - y)[xs.length >> 1].toFixed(1);
    ctx.diagnostic(`removing a task, 7 times: one request each; the round trip ${mid(trips)} ms (median; ${trips.map((x) => x.toFixed(1)).join(", ")}); key to Undo shown ${mid(shown)} ms (median; ${shown.map((x) => x.toFixed(1)).join(", ")})`);
  } finally { await srv.close(); }
});

test("(f) where the device hovers the X shows on its row's hover or focus; where it does not, always", { skip }, async () => {
  const { t, srv } = await page();
  const opacity = (id: string) => `getComputedStyle(document.getElementById('delete-${id}')).opacity`;
  try {
    await b.hover(true);
    await b.mouse(0, 0);
    await b.until(`${opacity(t.milk)} === '0' && ${opacity(t.bread)} === '0'`);
    const r = await b.eval<{ x: number; y: number }>(`(() => { const r = document.getElementById('task-${t.bread}').getBoundingClientRect(); return { x: r.x + r.width / 2, y: r.y + r.height / 2 }; })()`);
    await b.mouse(r.x, r.y);
    await b.until(`${opacity(t.bread)} === '1' && ${opacity(t.milk)} === '0'`);
    await pictures("f-x-on-hover");
    await b.hover(true); await b.mouse(0, 0);
    await b.eval(`document.getElementById('check-${t.milk}').focus()`);  // focus in the row shows its X
    await b.until(`${opacity(t.milk)} === '1' && ${opacity(t.bread)} === '0'`);
    await b.key("Tab");
    assert.equal(await focused(), `delete-${t.milk}`, "a hidden X still takes focus in the row's order");
    await b.until(`${opacity(t.milk)} === '1'`);
    await b.eval(`document.activeElement.blur()`);
    await b.hover(false);                                 // a touch screen
    await b.until(`${opacity(t.milk)} === '1' && ${opacity(t.bread)} === '1' && ${opacity(t.coffee)} === '1'`);
  } finally { await b.hover(true); await srv.close(); }
});
