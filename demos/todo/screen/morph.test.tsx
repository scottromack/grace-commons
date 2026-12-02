// ai-built: the list page in a browser (screen.sdd): a row's change morphs the tasks piece in and the person keeps
// their place. Driven in headless Chrome over the DevTools protocol (browser.ts) by keyboard, on the memory store:
// (a) focus stays on the checkbox a key checked; (b) words typed in the add field and not yet sent survive another
// row's redraw; (c) an open confirm dialog stays open, keeping focus, across a redraw behind it; (d) with script off,
// every action works by a full page load. With SCREEN_SHOTS naming a folder, each state is pictured light and dark.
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
  "/morph.js": ["./morph.js", "text/javascript"],
  "/fixi.js": ["../node_modules/fixi-js/fixi.js", "text/javascript"],
  "/idiomorph.js": ["../node_modules/idiomorph/dist/idiomorph.min.js", "text/javascript"],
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

test("(c) an open confirm dialog stays open and keeps focus across a redraw behind it", { skip }, async () => {
  const { t, srv } = await page();
  try {
    srv.gate.hold = true;                                 // Complete: Coffee beans is held at the server
    await b.eval(`document.getElementById('check-${t.coffee}').focus()`);
    await b.key(" ");
    await b.until(`document.getElementById('check-${t.coffee}').disabled`);
    await b.eval(`document.getElementById('delete-${t.milk}').focus()`);   // the X makes no call, so it is on
    await b.key(" ");
    const dialog = `document.getElementById('confirm-delete-${t.milk}')`;
    await b.until(`${dialog}.open`);
    assert.equal(await b.eval(`${dialog}.contains(document.activeElement)`), true);
    const before = await focused();
    srv.gate.release();                                   // the reply comes, and the piece is redrawn behind it
    await b.until(checked(t.coffee));
    assert.equal(await b.eval(`${dialog}.open && ${dialog}.matches(':modal')`), true);
    assert.equal(await focused(), before);
    assert.equal(await b.eval(`${dialog}.querySelector('button.bg-destructive').disabled`), false);
    await pictures("c-dialog-kept-open");
    await b.key("Escape");
    await b.until(`!${dialog}.open`);
  } finally { srv.gate.release(); await srv.close(); }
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
    await b.key(" ");                                      // the dialog opens by the browser's own invoker command
    await b.until(`document.getElementById('confirm-delete-${t.bread}').open`);
    await b.eval(`document.querySelector('#confirm-delete-${t.bread} button.bg-destructive').focus()`);
    await b.loadOf(() => b.key(" "));
    assert.deepEqual(await rows(), ["Milk", "Coffee beans", "Eggs"]);
  } finally { await b.scriptOff(false); await srv.close(); }
});
