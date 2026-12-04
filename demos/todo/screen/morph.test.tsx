// ai-built: the 1.0 pages in a browser (screen.sdd): a change redraws its piece (fixi, paxi's morph) and the person
// keeps their place. Driven in headless Chrome over the DevTools protocol (browser.ts) by keyboard and mouse, on the
// memory store, a person signed up through the app's own actions: (a) focus stays on the checkbox a key checked; (b)
// words typed in an add field and not yet sent survive another row's redraw, and an add empties its field and keeps
// focus there; (c) the X removes at once, Undo takes focus and brings the same task back in its place, done or not; (c2)
// the Undo is gone after any other action; (d) with script off, every action of the main page works by a full page
// load; (e) removing a task costs one round trip, timed; (f) the X shows on hover or focus where the device hovers,
// always where it does not; (g) a list the person closed stays closed through a redraw, and its + opens it at its add
// field; (h) New list's add field takes focus; (i) editing a task from its words; (j) delete list asks first, Cancel
// keeps it; (k) the gateway with script: a refusal redraws its card alone, the eye shows the password, a sign-in goes
// to the lists; (l) with script off, sign in and sign out; (m) set password, script on and off: a password under 15
// characters is said beside its field, then 15 sign you in and the you menu shows your email. With SCREEN_SHOTS naming a folder, states are pictured in
// dark mode (Scott, 2026-12-04 1:50 PM Central: "darkmode SS only please").
import { test, before, after } from "node:test";
import assert from "node:assert/strict";
import { writeFileSync } from "node:fs";
import { join } from "node:path";
import { MemoryStore } from "../store/memory.js";
import type { Deps } from "../store/runner.js";
import { act, TABLES } from "../app/app.js";
import type { Mail } from "../app/host.js";
import { COOKIE, screen } from "./screen.js";
import { Browser, hasChrome, serve, CHROME } from "./browser.js";

const skip = hasChrome ? false : `no Chrome at ${CHROME} (CHROME names another)`;
const FILES: Record<string, [string, string]> = {
  "/screen.css": ["./screen.built.css", "text/css"],
  "/guard.js": ["./guard.js", "text/javascript"],
  "/fixi.js": ["../node_modules/fixi-js/fixi.js", "text/javascript"],
  "/paxi.js": ["../node_modules/@bigskysoftware/paxi-js/paxi.js", "text/javascript"],
};

let ids = 0;
const deps = (): Deps => ({ clock: () => new Date(Date.UTC(2026, 11, 4, 0, 0, ids)).toISOString(), id: () => `id${++ids}` });
const answer = (o: any) => { assert.equal(o.tag, "right", JSON.stringify(o)); return o.value.answer; };

/** A person signed up through the app's actions, with Groceries (Milk, Bread, Coffee beans) and Work (Invoice), the
 *  page open on their lists and their session's cookie set, as signing in sets it. */
async function page({ signedIn = true } = {}) {
  const store = new MemoryStore();
  for (const t of TABLES) await store.declare(t);
  let link: Mail | undefined;
  answer(await act(store, deps(), "request sign up", null, { email: "ana@example.com" }, (m) => { link = m; }));
  const issued = answer(await act(store, deps(), "finish sign up", null,
    { "actor id": link!.actorId, "link token": link!.token, email: "ana@example.com", password: "correct horse staple", "user name": "Ana" }));
  const session: string = issued.value.sessionTokenDigest;
  const L: string = answer(await act(store, deps(), "make list", session, { name: "Groceries" }));
  const W: string = answer(await act(store, deps(), "make list", session, { name: "Work" }));
  const add = async (l: string, d: string) => answer(await act(store, deps(), "add task", session, { "list id": l, description: d })) as string;
  const t = { milk: await add(L, "Milk"), bread: await add(L, "Bread"), coffee: await add(L, "Coffee beans"), invoice: await add(W, "Invoice") };
  const srv = await serve(screen({ store, deps }), FILES);
  await b.send("Network.clearBrowserCookies");
  if (signedIn) await b.send("Network.setCookie", { name: COOKIE, value: session, url: srv.url, httpOnly: true, sameSite: "Lax" });
  await b.go(`${srv.url}/${signedIn ? "lists" : "signin"}`);
  return { L, W, t, srv, session, store };
}

let b: Browser;
before(async () => { if (hasChrome) { b = await Browser.start(); await b.scheme(true); } });
after(async () => { if (hasChrome) await b.close(); });

const focused = () => b.eval<string>("document.activeElement?.id || document.activeElement?.localName");
const checked = (id: string) => `document.getElementById('check-${id}')?.getAttribute('aria-checked') === 'true'`;
const focusOn = (id: string) => b.eval(`document.getElementById('${id}').focus()`);
const settled = () => b.until("document.getAnimations().length === 0", 3000);   // fixi's view transition has finished
async function pictures(name: string) {
  const dir = process.env.SCREEN_SHOTS;
  if (!dir) return;
  await settled();
  writeFileSync(join(dir, `${name}-dark.png`), await b.shot());
}
const rowsOf = (L: string) => b.eval<string[]>(`[...document.querySelectorAll('#tasks-${L} a[id^=words-] > span:first-child')].map((s) => s.textContent)`);
const undoOf = (id: string) => `document.getElementById('undo-${id}')`;

test("(a) after a box is checked by keyboard, focus is on the same task's checkbox, the same node", { skip }, async () => {
  const { t, srv } = await page();
  try {
    await pictures("a-main-page");
    await focusOn(`check-${t.milk}`);
    await b.eval(`document.getElementById('check-${t.milk}').kept = true`);
    await b.key(" ");
    await b.until(checked(t.milk));
    await settled();
    assert.equal(await focused(), `check-${t.milk}`);
    assert.equal(await b.eval(`document.getElementById('check-${t.milk}').kept`), true, "the morph kept the node");
    assert.equal(await b.eval(`document.activeElement.getAttribute('aria-label')`), "Reopen: Milk");
    await b.key(" ");                                    // and back: Reopen, by the same key, focus still there
    await b.until(`!(${checked(t.milk)})`);
    assert.equal(await focused(), `check-${t.milk}`);
  } finally { await srv.close(); }
});

test("(b) typed words survive another row's redraw; an add empties its field and keeps focus there for the next", { skip }, async () => {
  const { L, W, t, srv } = await page();
  try {
    await focusOn(`add-${L}`);
    await b.type("Eggs");
    await focusOn(`check-${t.bread}`);
    await b.key(" ");
    await b.until(checked(t.bread));
    assert.equal(await b.eval(`document.getElementById('add-${L}').value`), "Eggs");
    await focusOn(`add-${W}`); await b.type("Call Bo");   // another list's field, the other island
    await focusOn(`check-${t.coffee}`); await b.key(" "); await b.until(checked(t.coffee));
    assert.equal(await b.eval(`document.getElementById('add-${W}').value`), "Call Bo");
    await focusOn(`add-${L}`);
    await b.key("Enter");
    await b.until(`document.getElementById('add-${L}').value === ''`);
    assert.deepEqual(await rowsOf(L), ["Milk", "Bread", "Coffee beans", "Eggs"]);
    await settled();
    await b.until(`document.activeElement?.id === 'add-${L}'`);
    await b.type("Tea"); await b.key("Enter");           // Enter adds, the cursor stays for the next
    await b.until(`document.querySelectorAll('#tasks-${L} li').length === 5`);
    await settled();
    await b.until(`document.activeElement?.id === 'add-${L}'`);
    assert.equal(await b.eval(`document.getElementById('count-${L}').textContent`), "3");
  } finally { await srv.close(); }
});

test("(c) the X removes at once, Undo takes focus and brings the same task back in its place, done or not", { skip }, async () => {
  const { L, t, srv } = await page();
  try {
    await focusOn(`delete-${t.milk}`);
    await b.key(" ");                                     // the X posts Delete: no confirm
    await b.until(`document.getElementById('task-${t.milk}') === null`);
    assert.equal(await b.eval(`document.querySelector('dialog') === null`), true, "no confirm");
    await b.until(`document.activeElement?.id === 'undo-${t.milk}'`);
    assert.equal(await b.eval(`document.getElementById('removed-${t.milk}').textContent`), "Task removed.Undo");
    assert.deepEqual(await rowsOf(L), ["Bread", "Coffee beans"]);
    await pictures("c-task-removed");
    await b.key("Enter");                                 // Undo posts Restore
    await b.until(`document.getElementById('task-${t.milk}') !== null`);
    await b.until(`document.activeElement?.id === 'check-${t.milk}'`);
    assert.equal(await b.eval(`${undoOf(t.milk)} === null`), true);
    assert.deepEqual(await rowsOf(L), ["Milk", "Bread", "Coffee beans"], "back in its place");
    // a done task: checked, removed, back checked
    await focusOn(`check-${t.bread}`);
    await b.key(" ");
    await b.until(checked(t.bread));
    await settled();
    await b.key("Tab"); await b.key("Tab");               // past its words to its X
    assert.equal(await focused(), `delete-${t.bread}`);
    await b.key(" ");
    await b.until(`document.activeElement?.id === 'undo-${t.bread}'`);
    await b.key(" ");
    await b.until(`document.activeElement?.id === 'check-${t.bread}'`);
    assert.equal(await b.eval(checked(t.bread)), true, "done still");
    assert.deepEqual(await rowsOf(L), ["Milk", "Bread", "Coffee beans"]);
  } finally { await srv.close(); }
});

test("(c2) the Undo is gone after any other action", { skip }, async () => {
  const { L, t, srv } = await page();
  try {
    await focusOn(`delete-${t.milk}`);
    await b.key(" ");
    await b.until(`document.activeElement?.id === 'undo-${t.milk}'`);
    await focusOn(`check-${t.coffee}`);
    await b.key(" ");
    await b.until(checked(t.coffee));
    assert.equal(await b.eval(`${undoOf(t.milk)} === null && document.getElementById('removed-${t.milk}') === null`), true);
    await settled();
    await b.until(`document.activeElement?.id === 'check-${t.coffee}'`);
    assert.deepEqual(await rowsOf(L), ["Bread", "Coffee beans"]);
  } finally { await srv.close(); }
});

test("(d) with script off, every action of the main page works by a full page load", { skip }, async () => {
  const { L, W, t, srv } = await page();
  try {
    await b.scriptOff(true);
    await b.go(`${srv.url}/lists`);
    await focusOn(`add-${L}`);
    await b.type("Eggs");
    await b.loadOf(() => b.key("Enter"));
    assert.deepEqual(await rowsOf(L), ["Milk", "Bread", "Coffee beans", "Eggs"]);
    assert.equal(await focused(), `add-${L}`, "the browser's own autofocus, on load");
    await focusOn(`check-${t.milk}`);
    await b.loadOf(() => b.key(" "));
    assert.equal(await b.eval(checked(t.milk)), true, "Complete");
    await focusOn(`check-${t.milk}`);
    await b.loadOf(() => b.key(" "));
    assert.equal(await b.eval(checked(t.milk)), false, "Reopen");
    await focusOn(`delete-${t.bread}`);
    await b.loadOf(() => b.key(" "));                     // the X posts Delete; the page loads with Bread's Undo
    assert.deepEqual(await rowsOf(L), ["Milk", "Coffee beans", "Eggs"]);
    assert.equal(await focused(), `undo-${t.bread}`);
    await b.loadOf(() => b.key(" "));                     // Undo
    assert.deepEqual(await rowsOf(L), ["Milk", "Bread", "Coffee beans", "Eggs"]);
    assert.equal(await focused(), `check-${t.bread}`, "focus on the task brought back");
    // edit from the words: a link, then the form's post
    await focusOn(`words-${t.coffee}`);
    await b.loadOf(() => b.key("Enter"));
    assert.equal(await focused(), `edit-words-${t.coffee}`);
    await focusOn(`edit-note-${t.coffee}`); await b.type("whole beans");
    await b.loadOf(() => b.key("Enter"));
    assert.equal(await b.eval(`document.getElementById('note-${t.coffee}').textContent`), "whole beans");
    // the list's menu, with no script: rename, then delete with its confirm
    await b.eval(`document.getElementById('menu-${W}').open = true`);
    await focusOn(`rename-${W}-go`);
    await b.loadOf(() => b.key("Enter"));
    assert.equal(await focused(), `name-input-${W}`);
    await b.eval(`document.getElementById('name-input-${W}').select()`); await b.type("Office");
    await b.loadOf(() => b.key("Enter"));
    assert.equal(await b.eval(`document.getElementById('name-${W}').textContent`), "Office");
    await b.eval(`document.getElementById('menu-${W}').open = true`);
    await focusOn(`delete-${W}`);
    await b.loadOf(() => b.key("Enter"));
    assert.equal(await focused(), `confirm-cancel-${W}`);
    await focusOn(`confirm-go-${W}`);
    await b.loadOf(() => b.key(" "));
    assert.equal(await b.eval(`document.getElementById('list-${W}') === null`), true);
    // New list
    await focusOn("new-list");
    await b.loadOf(() => b.key(" "));
    assert.equal(await b.eval(`[...document.querySelectorAll('h2')].map((h) => h.textContent).includes('List A')`), true);
  } finally { await b.scriptOff(false); await srv.close(); }
});

test("(e) removing a task costs one round trip, timed on the local server", { skip }, async (ctx) => {
  const { t, srv } = await page();
  try {
    const trips: number[] = []; const shown: number[] = [];
    for (let i = 0; i < 7; i++) {
      await b.eval(`performance.clearResourceTimings()`);
      await focusOn(`delete-${t.bread}`);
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
    await b.mouse(0, 0);
    await focusOn(`check-${t.milk}`);                     // focus in the row shows its X
    await b.until(`${opacity(t.milk)} === '1' && ${opacity(t.bread)} === '0'`);
    await b.key("Tab"); await b.key("Tab");
    assert.equal(await focused(), `delete-${t.milk}`, "a hidden X still takes focus in the row's order");
    await b.eval(`document.activeElement.blur()`);
    await b.hover(false);                                 // a touch screen
    await b.until(`${opacity(t.milk)} === '1' && ${opacity(t.bread)} === '1' && ${opacity(t.coffee)} === '1'`);
  } finally { await b.hover(true); await srv.close(); }
});

test("(g) a list the person closed stays closed through a redraw; its + opens it at its add field", { skip }, async () => {
  const { L, W, t, srv } = await page();
  try {
    await b.eval(`document.querySelector('#open-${W} > summary').click()`);
    await b.until(`!document.getElementById('open-${W}').open`);
    await focusOn(`check-${t.milk}`); await b.key(" "); await b.until(checked(t.milk));   // a redraw of the other list
    await focusOn("new-list"); await b.key(" ");          // a redraw of every list
    await b.until(`document.querySelectorAll('#lists > section').length === 3`);
    await settled();
    assert.equal(await b.eval(`document.getElementById('open-${W}').open`), false, "closed still");
    assert.equal(await b.eval(`document.getElementById('open-${L}').open`), true);
    await pictures("g-one-list-closed");
    await b.eval(`document.getElementById('jump-${W}').click()`);
    assert.equal(await b.eval(`document.getElementById('open-${W}').open`), true);
    assert.equal(await focused(), `add-${W}`);
  } finally { await srv.close(); }
});

test("(h) New list makes List A, open, its add field taking focus", { skip }, async () => {
  const { srv } = await page();
  try {
    await focusOn("new-list");
    await b.key(" ");
    await b.until(`[...document.querySelectorAll('h2')].some((h) => h.textContent === 'List A')`);
    await settled();
    const id = await b.eval<string>(`[...document.querySelectorAll('h2')].find((h) => h.textContent === 'List A').id.slice(5)`);
    await b.until(`document.activeElement?.id === 'add-${id}'`);
    assert.equal(await b.eval(`document.getElementById('count-${id}').textContent`), "0");
    await pictures("h-new-list");
  } finally { await srv.close(); }
});

test("(i) a task's words open it for editing; Save shows the change and gives focus to its checkbox", { skip }, async () => {
  const { L, t, srv } = await page();
  try {
    await b.eval(`document.getElementById('words-${t.coffee}').click()`);
    await b.until(`document.activeElement?.id === 'edit-words-${t.coffee}'`);
    await focusOn(`edit-note-${t.coffee}`); await b.type("whole, not ground");
    await pictures("i-edit-task");
    await b.key("Enter");
    await b.until(`document.getElementById('note-${t.coffee}')?.textContent === 'whole, not ground'`);
    await settled();
    await b.until(`document.activeElement?.id === 'check-${t.coffee}'`);
    assert.deepEqual(await rowsOf(L), ["Milk", "Bread", "Coffee beans"]);
  } finally { await srv.close(); }
});

test("(j) delete list asks first: Cancel keeps the list and takes focus back; Delete list removes it", { skip }, async () => {
  const { W, srv } = await page();
  try {
    await b.eval(`document.getElementById('menu-${W}').open = true`);
    await b.eval(`document.getElementById('delete-${W}').click()`);
    await b.until(`document.getElementById('confirm-${W}')?.open`);
    await settled();
    await b.until(`document.activeElement?.id === 'confirm-cancel-${W}'`);
    assert.equal(await b.eval(`document.getElementById('list-${W}').inert`), true);
    await pictures("j-delete-list-confirm");
    await b.key("Enter");
    await b.until(`document.getElementById('confirm-${W}') === null`);
    assert.equal(await b.eval(`document.getElementById('list-${W}') !== null`), true);
    await b.eval(`document.getElementById('menu-${W}').open = true`);
    await b.eval(`document.getElementById('delete-${W}').click()`);
    await b.until(`document.getElementById('confirm-go-${W}')`);
    await b.eval(`document.getElementById('confirm-go-${W}').click()`);
    await b.until(`document.getElementById('list-${W}') === null`);
  } finally { await srv.close(); }
});

test("(k) the gateway with script: a refusal redraws its card, the eye shows the password, sign in goes to the lists", { skip }, async () => {
  const { srv } = await page({ signedIn: false });
  try {
    await pictures("k-gateway");
    assert.equal(await focused(), "email");
    await b.type("ana@example.com");
    await focusOn("password"); await b.type("battery");
    await focusOn("signin-go"); await b.key(" ");
    await b.until(`document.getElementById('signin-said').textContent === 'Wrong email or password.'`);
    await settled();
    assert.equal(await b.eval(`document.getElementById('email').value`), "ana@example.com", "the email stays");
    assert.equal(await b.eval(`document.getElementById('password').value`), "", "the password blanks");
    assert.equal(await focused(), "password");
    await b.type("correct horse staple");
    await b.eval(`document.getElementById('password-eye').click()`);
    assert.equal(await b.eval(`document.getElementById('password').type`), "text");
    assert.equal(await b.eval(`document.getElementById('password-eye').getAttribute('aria-pressed')`), "true");
    await pictures("k-gateway-refused-eye");
    await b.loadOf(() => b.eval(`document.getElementById('signin-go').click()`));
    assert.equal(await b.eval("location.pathname"), "/lists");
    assert.equal(await b.eval(`document.querySelectorAll('#lists > section').length`), 2);
  } finally { await srv.close(); }
});

test("(l) with script off: the eye stays hidden, sign in by a full page load, sign out back to the gateway", { skip }, async () => {
  const { srv } = await page({ signedIn: false });
  try {
    await b.scriptOff(true);
    await b.go(`${srv.url}/lists`);                       // signed out, an address of the app shows the gateway
    assert.equal(await b.eval(`document.getElementById('password-eye').hidden`), true);
    await focusOn("email"); await b.type("ana@example.com");
    await focusOn("password"); await b.type("correct horse staple");
    await b.loadOf(() => b.key("Enter"));
    assert.equal(await b.eval("location.pathname"), "/lists");
    await b.eval(`document.getElementById('you').open = true`);
    await focusOn("you-signout");
    await b.loadOf(() => b.key(" "));
    assert.equal(await b.eval("location.pathname"), "/signin");
  } finally { await b.scriptOff(false); await srv.close(); }
});

test("(m) set password, script on and off: under 15 characters is said beside the field; 15 land you signed in, your email in the you menu", { skip }, async () => {
  const { srv, store } = await page({ signedIn: false });
  try {
    for (const off of [false, true]) {
      const email = off ? "gus@example.com" : "eve@example.com";
      let link: Mail | undefined;
      answer(await act(store, deps(), "request sign up", null, { email }, (m) => { link = m; }));
      await b.scriptOff(off);
      await b.go(`${srv.url}/signup/finish?${new URLSearchParams({ a: link!.actorId, t: link!.token, e: email })}`);
      await focusOn("password");   // autofocus on load is (k)'s to test; here the field is focused by hand
      await b.type("fourteen chars");
      if (off) await b.loadOf(() => b.key("Enter"));
      else await b.eval(`document.getElementById('signup-finish-go').click()`);
      await b.until(`document.getElementById('password-said')?.textContent === 'At least 15 characters.'`);
      await settled();
      assert.equal(await b.eval(`document.getElementById('password').value`), "", "the password blanks");
      assert.equal(await b.eval(`document.getElementById('password').getAttribute('aria-describedby')`), "password-said");
      if (!off) await pictures("m-set-password-short");
      await focusOn("password"); await b.type("fifteen chars!!");
      await b.loadOf(() => off ? b.key("Enter") : b.eval(`document.getElementById('signup-finish-go').click()`));
      assert.equal(await b.eval("location.pathname"), "/lists");
      await b.eval(`document.getElementById('you').open = true`);
      assert.equal(await b.eval(`document.getElementById('you-email').textContent`), email);
      if (!off) await pictures("m-you-menu");
      await b.send("Network.clearBrowserCookies");
    }
  } finally { await b.scriptOff(false); await srv.close(); }
});
