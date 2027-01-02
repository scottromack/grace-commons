// ai-built: the 1.0 pages in a browser (screen.sdd): a change redraws its piece (fixi, paxi's morph) and the person
// keeps their place. Driven in headless Chrome over the DevTools protocol (browser.ts) by keyboard and mouse, on the
// memory store, a person signed up through the app's own actions: (a) focus stays on the checkbox a key checked; (b)
// words typed in an add field and not yet sent survive another row's redraw, and an add empties its field and keeps
// focus there; (c) the X removes at once, Undo takes focus and brings the same task back in its place, done or not; (c2)
// the Undo is gone after any other action; (d) with script off, a page shows only the notice "Javascript Required"
//(e) removing a task costs one round trip, timed; (f) the X shows on hover or focus where the device hovers,
// always where it does not; (g) a list the person closed stays closed through a redraw (the card has no +, comp rule 9);
// (h) New list's add field takes focus; (i) editing a task from its words; (j) delete list asks first, Cancel
// keeps it; (k) the gateway with script: a refusal redraws its card alone, the eye shows the password, a sign-in goes
// to the lists; (m) set password: a password under 15 characters is said beside its field, then 15 sign you in and
// the you menu shows your email; (n) a menu (a list's ⋯, the you menu) closes on a tap outside it and on Escape, focus
// back on its button (Contact Layer Operation 98 to 100); (w) the second pass at 1280 px; (x) the third pass, Sharing a
// popover and rule 23's look; (z) the design round's pass 2: the confirms modal, Esc their Cancel; the due day's solid
// fill and today's tint; the date picker within a short window; (aa) the design round's pass 3: every popover placed by
// the browser (CSS anchor positioning), on screen from a row at the window's top or foot; (ac) Add AI asks nothing, one press. With SCREEN_SHOTS naming a folder, states are pictured in
// dark mode.
import { test, before, after } from "node:test";
import assert from "node:assert/strict";
import { writeFileSync } from "node:fs";
import { join } from "node:path";
import { MemoryStore } from "../store/memory.js";
import type { Deps } from "../store/runner.js";
import { act, ATOMS, openAgentSession, TABLES } from "../app/app.js";
import type { Mail } from "../app/host.js";
import { COOKIE, screen } from "./screen.js";
import { Browser, hasChrome, serve, CHROME } from "./browser.js";

const skip = hasChrome ? false : `no Chrome at ${CHROME} (CHROME names another)`;
const FILES: Record<string, [string, string]> = {
  "/screen.css": ["./screen.built.css", "text/css"],
  "/guard.js": ["./guard.js", "text/javascript"],
  "/fixi.js": ["../node_modules/fixi-js/fixi.js", "text/javascript"],
  "/paxi.js": ["../node_modules/@bigskysoftware/paxi-js/paxi.js", "text/javascript"],
  "/dates.js": ["./dates.js", "text/javascript"],
  "/temporal.js": ["../node_modules/temporal-polyfill/global.js", "text/javascript"],
};

let ids = 0;
const deps = (): Deps => ({ clock: () => new Date(Date.UTC(2026, 11, 4, 0, 0, ids)).toISOString(), id: () => `id${++ids}` });
const answer = (o: any) => { assert.equal(o.tag, "right", JSON.stringify(o)); return o.value.answer; };

/** A person signed up through the app's actions, with Groceries (Milk, Bread, Coffee beans) and Work (Invoice), the
 *  page open on their lists and their session's cookie set, as signing in sets it. */
async function page({ signedIn = true, replyWindow }: { signedIn?: boolean; replyWindow?: number } = {}) {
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
  const srv = await serve(screen({ store, deps, replyWindow }), FILES);
  await b.send("Network.clearBrowserCookies");
  if (signedIn) await b.send("Network.setCookie", { name: COOKIE, value: session, url: srv.url, httpOnly: true, sameSite: "Lax" });
  await b.go(`${srv.url}/${signedIn ? "lists" : "signin"}`);
  // the page calls set my place on load and redraws the lists from it (the set my place row): wait for that to land
  if (signedIn) await placed();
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
const rowsOf = (L: string) => b.eval<string[]>(`[...document.querySelectorAll('#tasks-${L} [id^=words-]:not(input)')].map((s) => s.textContent)`);
/** The load's set my place has landed and its redraw settled: the call made, no control held off. */
async function placed() {
  await b.until(`performance.getEntriesByType('resource').some((e) => e.name.endsWith('/place')) && !document.querySelector('[data-guarded]')`, 5000);
  await new Promise((r) => setTimeout(r, 250));          // fixi swaps after its call ends, in a view transition
  await settled();
}
/** A list's card opened by its arrow, as a person opens one (the others close: the lists bullet). */
const openCard = async (id: string) => { await b.eval(`document.getElementById('arrow-${id}').click()`); await b.until(`document.getElementById('open-${id}').open`); };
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
    await openCard(W);                                    // the other list, the other island (Groceries closes)
    await focusOn(`add-${W}`); await b.type("Call Bo");
    await focusOn(`check-${t.invoice}`); await b.key(" "); await b.until(checked(t.invoice));
    assert.equal(await b.eval(`document.getElementById('add-${W}').value`), "Call Bo");
    assert.equal(await b.eval(`document.getElementById('add-${L}').value`), "Eggs", "a closed list keeps its typed words");
    await openCard(L);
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
    assert.equal(await b.eval(`document.querySelector('#count-${L} > span[aria-hidden]').textContent`), "4");
    // an empty New task… sends nothing and says nothing (the comp's rule 21)
    await b.eval(`performance.clearResourceTimings()`);
    await b.key("Enter");
    await new Promise((r) => setTimeout(r, 300));
    assert.equal(await b.eval(`performance.getEntriesByType('resource').length`), 0);
    assert.equal(await b.eval(`document.getElementById('said-${L}').textContent`), "");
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
    // a done task's words are plain, and its completer's circle takes no focus: on to its emoji's ☺, then its X
    await b.key("Tab");
    assert.equal(await focused(), `emoji-${t.bread}`);
    await b.key("Tab");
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

test("(d) with script off, a page shows only the notice \"Javascript Required\"", { skip }, async () => {
  const { srv } = await page();
  const shown = () => b.eval<string>("document.body.innerText.trim()");
  try {
    await b.scriptOff(true);
    for (const path of ["/lists", "/signin", "/signup", "/reset", "/no/such/page"]) {
      if (path === "/signin") await b.send("Network.clearBrowserCookies");
      await b.go(`${srv.url}${path}`);
      assert.equal(await shown(), "Javascript Required", path);
      assert.equal(await b.eval(`[...document.body.querySelectorAll('*')].filter((e) => e.getClientRects().length).map((e) => e.localName).join()`),
                   "noscript,p", `${path}: one p in its noscript, and nothing else drawn`);
      await pictures(`d-script-off${path.replaceAll("/", "-")}`);
    }
    await b.scriptOff(false);
    await b.go(`${srv.url}/signin`);
    assert.equal(await b.eval(`document.getElementById('script-notice')`), null, "with script, the notice is not drawn");
    assert.match(await shown(), /Sign in/);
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

test("(f) the X shows always, a phone's too (comp rule 8); the ☺ on its row's hover or focus where the device hovers, always where not; the row lights on hover (rule 15); the row's order by Tab (rule 1)", { skip }, async () => {
  const { t, srv } = await page();
  const opacity = (id: string) => `getComputedStyle(document.getElementById('${id}')).opacity`;
  const bg = (id: string) => b.eval<string>(`getComputedStyle(document.getElementById('task-${id}')).backgroundColor`);
  try {
    await b.hover(true);
    await b.mouse(0, 0);
    // the X always shown, at 30% until its row is hovered (the task row comp's rule 23c)
    await b.until(`${opacity(`emoji-${t.milk}`)} === '0' && ${opacity(`delete-${t.milk}`)} === '0.3' && ${opacity(`delete-${t.bread}`)} === '0.3'`);
    const still = await bg(t.bread);
    const r = await b.eval<{ x: number; y: number }>(`(() => { const r = document.getElementById('task-${t.bread}').getBoundingClientRect(); return { x: r.x + r.width / 2, y: r.y + r.height / 2 }; })()`);
    await b.mouse(r.x, r.y);
    await b.until(`${opacity(`emoji-${t.bread}`)} === '1' && ${opacity(`emoji-${t.milk}`)} === '0' && ${opacity(`delete-${t.bread}`)} === '1'`);
    await b.until(`getComputedStyle(document.getElementById('task-${t.bread}')).backgroundColor !== ${JSON.stringify(still)}`);   // the row lights
    await b.mouse(0, 0);
    await focusOn(`check-${t.milk}`);                     // focus in the row shows its ☺
    await b.until(`${opacity(`emoji-${t.milk}`)} === '1' && ${opacity(`emoji-${t.bread}`)} === '0'`);
    // the row's order: the checkbox, the words, the date, the ☺, the X (no Take: no one else is on the list)
    for (const id of [`words-${t.milk}`, `date-${t.milk}`, `emoji-${t.milk}`, `delete-${t.milk}`]) { await b.key("Tab"); assert.equal(await focused(), id); }
    await b.eval(`document.activeElement.blur()`);
    await b.hover(false);                                 // a touch screen: the ☺ always, and nothing lights
    await b.until(`${opacity(`emoji-${t.milk}`)} === '1' && ${opacity(`emoji-${t.bread}`)} === '1' && ${opacity(`emoji-${t.coffee}`)} === '1'`);
    await b.until(`${opacity(`delete-${t.milk}`)} === '1' && ${opacity(`delete-${t.bread}`)} === '1'`);   // and the X whole
  } finally { await b.hover(true); await srv.close(); }
});

test("(g) one list open at a time (comp rule 19): opening one closes the other, the one opened last opens on the next load; a list the person closed stays closed through a redraw", { skip }, async () => {
  const { L, W, srv } = await page();
  const open = (id: string) => b.eval<boolean>(`document.getElementById('open-${id}').open`);
  try {
    assert.deepEqual([await open(L), await open(W)], [true, false]);
    await openCard(W);
    assert.deepEqual([await open(L), await open(W)], [false, true], "the browser closed the other");
    await b.go(`${srv.url}/lists`); await placed();
    assert.deepEqual([await open(L), await open(W)], [false, true], "the list opened last opens on load");
    await b.eval(`document.getElementById('arrow-${W}').click()`);   // close it: none open
    await b.until(`!document.getElementById('open-${W}').open`);
    await b.eval(`document.getElementById('place').requestSubmit()`);   // a redraw of every list
    await b.until(`!document.querySelector('[data-guarded]')`); await settled();
    assert.deepEqual([await open(L), await open(W)], [false, false], "closed still");
    await pictures("g-lists-closed");
    assert.equal(await b.eval(`document.getElementById('jump-${W}')`), null, "no + at the card's top right");
    // rule 20: the top menu's items wrap on a phone, with no hamburger: every item inside the 480 px window, and no
    // tagline on a phone (rule 22c: on a wide screen)
    assert.ok(await b.eval<boolean>(`[...document.querySelectorAll('header a, header button')].every((e) => e.getBoundingClientRect().right <= innerWidth)`));
    assert.equal(await b.eval(`getComputedStyle(document.getElementById('tagline')).display`), "none");
    assert.equal(await b.eval(`document.documentElement.scrollWidth <= innerWidth`), true, "no sideways scroll");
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
    assert.equal(await b.eval(`document.querySelector('#count-${id} > span[aria-hidden]').textContent`), "0");
    await pictures("h-new-list");
  } finally { await srv.close(); }
});

test("(i) a task's words edit in place (comp rules 5, 6): a tap puts the cursor in the same words, nothing on the row moves; Enter saves, the note kept; Esc puts the old words back", { skip }, async () => {
  const { L, t, srv, session, store } = await page();
  try {
    await act(store, deps(), "edit task", session, { "list id": L, "task id": t.coffee, "new description": "Coffee beans", "new note": "whole, not ground" });
    await b.go(`${srv.url}/lists`); await placed();
    const box = (id: string) => b.eval<number[]>(`(() => { const r = document.getElementById('${id}').getBoundingClientRect(); return [r.x, r.y, r.width, r.height].map(Math.round); })()`);
    const before = [await box(`words-${t.coffee}`), await box(`date-${t.coffee}`), await box(`delete-${t.coffee}`)];
    await b.eval(`document.getElementById('words-${t.coffee}').focus()`);
    assert.equal(await focused(), `words-${t.coffee}`);
    assert.deepEqual([await box(`words-${t.coffee}`), await box(`date-${t.coffee}`), await box(`delete-${t.coffee}`)], before, "nothing moves");
    assert.equal(await b.eval(`getComputedStyle(document.getElementById('words-${t.coffee}')).borderTopWidth`), "0px", "no box drawn round them");
    await b.eval(`(() => { const w = document.getElementById('words-${t.coffee}'); const r = document.createRange(); r.selectNodeContents(w); r.collapse(false); const s = getSelection(); s.removeAllRanges(); s.addRange(r); })()`);
    await b.type(", dark");
    await pictures("i-words-in-place");
    await b.key("Enter");
    await b.until(`document.getElementById('words-${t.coffee}').dataset.was === 'Coffee beans, dark'`);
    assert.deepEqual(await rowsOf(L), ["Milk", "Bread", "Coffee beans, dark"]);
    const row = answer(await act(store, deps(), "read list", session, { "list id": L })).tasks.find((x: any) => x.taskId === t.coffee);
    assert.deepEqual(row.note, { tag: "given", value: "whole, not ground" }, "the note stays");
    // Esc puts the old words back and calls nothing
    await b.eval(`performance.clearResourceTimings()`);
    await b.eval(`document.getElementById('words-${t.milk}').focus()`);
    await b.type("Oat ");
    await b.key("Escape");
    assert.deepEqual(await rowsOf(L), ["Milk", "Bread", "Coffee beans, dark"]);
    assert.equal(await b.eval(`performance.getEntriesByType('resource').length`), 0);
    // a tap outside the row saves (a blur)
    await b.eval(`document.getElementById('words-${t.bread}').focus()`);
    await b.type("Rye ");
    await b.eval(`document.getElementById('words-${t.bread}').blur()`);
    await b.until(`document.getElementById('words-${t.bread}').dataset.was === 'Rye Bread'`);
  } finally { await srv.close(); }
});

test("(j) delete list asks first: Cancel keeps the list and takes focus back; Delete list removes it", { skip }, async () => {
  const { W, srv } = await page();
  try {
    await b.eval(`document.getElementById('menu-${W}').showPopover()`);
    await b.eval(`document.getElementById('delete-${W}').click()`);
    await b.until(`document.getElementById('confirm-${W}')?.open`);
    await settled();
    await b.until(`document.activeElement?.id === 'confirm-cancel-${W}'`);
    assert.equal(await b.eval(`document.getElementById('list-${W}').inert`), true);
    await pictures("j-delete-list-confirm");
    await b.key("Enter");
    await b.until(`document.getElementById('confirm-${W}') === null`);
    assert.equal(await b.eval(`document.getElementById('list-${W}') !== null`), true);
    await b.eval(`document.getElementById('menu-${W}').showPopover()`);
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

test("(m) set password: under 15 characters is said beside the field; 15 land you signed in, your email in the you menu", { skip }, async () => {
  const { srv, store } = await page({ signedIn: false });
  try {
    const email = "eve@example.com";
    let link: Mail | undefined;
    answer(await act(store, deps(), "request sign up", null, { email }, (m) => { link = m; }));
    await b.go(`${srv.url}/signup/finish?${new URLSearchParams({ a: link!.actorId, t: link!.token, e: email })}`);
    await focusOn("password");   // autofocus on load is (k)'s to test; here the field is focused by hand
    await b.type("fourteen chars");
    await b.eval(`document.getElementById('signup-finish-go').click()`);
    await b.until(`document.getElementById('password-said')?.textContent === 'At least 15 characters.'`);
    await settled();
    assert.equal(await b.eval(`document.getElementById('password').value`), "", "the password blanks");
    assert.equal(await b.eval(`document.getElementById('password').getAttribute('aria-describedby')`), "password-said");
    await pictures("m-set-password-short");
    await focusOn("password"); await b.type("fifteen chars!!");
    await b.loadOf(() => b.eval(`document.getElementById('signup-finish-go').click()`));
    assert.equal(await b.eval("location.pathname"), "/lists");
    await b.eval(`document.getElementById('you').open = true`);
    assert.equal(await b.eval(`document.getElementById('you-email').textContent`), email);
    await pictures("m-you-menu");
    await b.send("Network.clearBrowserCookies");
  } finally { await srv.close(); }
});

test("(n) a menu closes on a tap outside it and on Escape, focus back on its button; a tap of its item takes it away", { skip }, async () => {
  const { L, srv } = await page();
  try {
    const open = (id: string) => `document.getElementById('${id}').matches(':popover-open')`;
    const click = async (x: number, y: number) => {
      for (const type of ["mousePressed", "mouseReleased"])
        await b.send("Input.dispatchMouseEvent", { type, x, y, button: "left", clickCount: 1 });
    };
    // the list's ⋯: open by its button, placed under it, then a tap outside takes it away and focus goes back
    await focusOn(`menu-button-${L}`); await b.key(" ");
    await b.until(open(`menu-${L}`));
    await settled();                                      // its motion in (Vega's, the design round's pass 4)
    const [top, bottom] = await b.eval<number[]>(`[document.getElementById('menu-${L}').getBoundingClientRect().top, document.getElementById('menu-button-${L}').getBoundingClientRect().bottom]`);
    assert.ok(top >= bottom, "the menu sits under its button");
    await pictures("n-list-menu-open");
    await click(5, 5);
    await b.until(`!(${open(`menu-${L}`)})`);
    await b.until(`document.activeElement?.id === 'menu-button-${L}'`);   // a tap outside: focus on the menu's button
    // Escape
    await b.key(" ");
    await b.until(open(`menu-${L}`));
    await b.key("Escape");
    await b.until(`!(${open(`menu-${L}`)})`);
    await b.until(`document.activeElement?.id === 'menu-button-${L}'`);   // Escape: focus on the menu's button
    // the you menu, the same
    await focusOn("you-button"); await b.key(" ");
    await b.until(open("you"));
    await b.until(`document.getElementById('you-email')?.textContent === 'ana@example.com'`);
    await b.key("Escape");
    await b.until(`!(${open("you")})`);
    await b.until(`document.activeElement?.id === 'you-button'`);
    // a tap of an item: Sharing opens Sharing's popover and the menu goes
    await focusOn(`menu-button-${L}`); await b.key(" ");
    await b.until(open(`menu-${L}`));
    await b.eval(`document.getElementById('sharing-${L}-go').click()`);
    await b.until(open(`sharing-${L}`));
    assert.equal(await b.eval(open(`menu-${L}`)), false);
    await pictures("n-sharing-open");
  } finally { await srv.close(); }
});


// The due-dates module and the task row in a browser (units `build: the live app takes due dates and the completed
// view` and `build: the live app takes the task row`): (o) the emoji; (p) the date's words and its picker; (q) the
// toast; (s) a list's name in place; (u) set my place on load ((r), Today and Completed, left with the unit `build:
// the live app drops Today and Completed`). The server's clock reads 2026-12-04 00:00Z; the browser's date words read
// the browser's own clock, as a person's do.
const today = () => b.eval<string>(`todoDates.today()`);
test("(o) the emoji (comp rule 18): ☺ opens the six, one tap sets it; the setter's tap clears it; focus stays on the same node", { skip }, async () => {
  const { t, srv } = await page();
  try {
    await focusOn(`emoji-${t.milk}`);
    await b.key(" ");
    await b.until(`document.getElementById('emoji-pop-${t.milk}').matches(':popover-open')`);
    assert.deepEqual(await b.eval(`[...document.querySelectorAll('#emoji-pop-${t.milk} button[name]')].map((x) => x.textContent)`), ["♥️", "🔥", "🧊", "👍", "👎", "👀"]);
    await pictures("o-emoji-popover");
    await b.eval(`document.getElementById('emoji-fire-${t.milk}').click()`);
    await b.until(`document.getElementById('emoji-${t.milk}')?.textContent === '🔥'`);
    await settled();
    // who set it: shadcn/ui's Tooltip beside the button (global rule 13), no title of the browser's
    assert.equal(await b.eval(`document.getElementById('emoji-${t.milk}').nextElementSibling?.textContent`), "Set by Ana");
    assert.equal(await b.eval(`document.getElementById('emoji-${t.milk}').title`), "");
    await b.until(`document.activeElement?.id === 'emoji-${t.milk}'`);
    await b.key(" ");                                     // the setter's tap clears it
    await b.until(`!!document.getElementById('emoji-${t.milk}')?.querySelector('[data-add-reaction]')`);
  } finally { await srv.close(); }
});

test("(p) the date (comp rules 2, 3, 4): its words in the reader's day; a tap opens the picker, today picked, the shortcuts over the month; Tomorrow sets it; No date clears it", { skip }, async () => {
  const { L, t, srv, session, store } = await page();
  try {
    const now = await today();
    const plus = (n: number) => b.eval<string>(`Temporal.PlainDate.from('${now}').add({ days: ${n} }).toString()`);
    await act(store, deps(), "set due date", session, { "list id": L, "task id": t.milk, "due day": await plus(-1) });
    await act(store, deps(), "set due date", session, { "list id": L, "task id": t.coffee, "due day": await plus(4) });
    await b.go(`${srv.url}/lists`); await placed();
    const words = (id: string) => b.eval<string>(`document.getElementById('date-${id}').textContent`);
    assert.equal(await words(t.milk), "Yesterday");
    assert.equal(await words(t.bread), "Due?");
    // the row's parts are the li's direct children at one gap: the date beside the words
    assert.ok(await b.eval<boolean>(`document.getElementById('date-${t.milk}').getBoundingClientRect().left >= document.getElementById('words-${t.milk}').getBoundingClientRect().left + 12 && document.getElementById('date-${t.milk}').getBoundingClientRect().top < document.getElementById('words-${t.milk}').getBoundingClientRect().bottom`),
              "the date beside the words");
    assert.match(await words(t.coffee), /^(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)$/);
    await b.eval(`document.getElementById('date-${t.bread}').click()`);
    await b.until(`document.getElementById('date-pop-${t.bread}').matches(':popover-open')`);
    assert.deepEqual(await b.eval(`[...document.querySelectorAll('#date-pop-${t.bread} [data-pick]')].map((x) => x.textContent)`),
                     ["Today", "Tomorrow", "This week", "Next week", "This month", "Next month"]);
    assert.equal(await b.eval(`document.querySelector('#date-pop-${t.bread} [data-picked]').value`), now, "today already picked");
    assert.equal(await b.eval(`document.getElementById('date-clear-${t.bread}')`), null, "No date only where it has one");
    await pictures("p-date-picker");
    await b.eval(`document.querySelector('#date-pop-${t.bread} [data-pick="Tomorrow"]').click()`);
    await b.until(`document.getElementById('date-${t.bread}')?.textContent === 'Tomorrow'`);
    await settled();
    assert.equal(await b.eval(`document.getElementById('date-pop-${t.bread}').matches(':popover-open')`), false, "the popover closes");
    // No date takes it off
    await b.eval(`document.getElementById('date-${t.bread}').click()`);
    await b.until(`document.getElementById('date-clear-${t.bread}') !== null && document.getElementById('date-pop-${t.bread}').matches(':popover-open')`);
    await b.eval(`document.getElementById('date-clear-${t.bread}').click()`);
    await b.until(`document.getElementById('date-${t.bread}')?.textContent === 'Due?'`);
  } finally { await srv.close(); }
});

test("(q) the toast (comp rule 13): it fades in, stays 6 seconds, holds while the pointer is on it, fades out; its X closes it at once; a newer takes the older's place", { skip }, async () => {
  const { W, t, srv } = await page();
  const click = async (id: string) => {
    const r = await b.eval<{ x: number; y: number }>(`(() => { const r = document.getElementById('${id}').getBoundingClientRect(); return { x: r.x + r.width / 2, y: r.y + r.height / 2 }; })()`);
    for (const type of ["mousePressed", "mouseReleased"]) await b.send("Input.dispatchMouseEvent", { type, x: r.x, y: r.y, button: "left", clickCount: 1 });
    return r;
  };
  const there = (id: string) => `document.getElementById('removed-${id}') !== null`;
  try {
    await b.hover(true);
    await click(`delete-${t.milk}`);
    await b.until(there(t.milk));
    assert.equal(await b.eval(`getComputedStyle(document.getElementById('removed-${t.milk}')).animationName`), "toast-in", "it fades in");
    const t0 = Date.now();
    await b.until(`!(${there(t.milk)})`, 9000);
    const lived = Date.now() - t0;
    assert.ok(lived >= 5500 && lived < 8000, `gone after ${lived} ms`);
    // held while the pointer is on it
    await click(`delete-${t.bread}`);
    await b.until(there(t.bread));
    await settled();
    const r = await b.eval<{ x: number; y: number }>(`(() => { const r = document.getElementById('removed-${t.bread}').getBoundingClientRect(); return { x: r.x + 8, y: r.y + r.height / 2 }; })()`);
    await b.mouse(r.x, r.y);
    await new Promise((ok) => setTimeout(ok, 7000));
    assert.equal(await b.eval(there(t.bread)), true, "held under the pointer");
    await b.mouse(0, 0);
    await b.until(`!(${there(t.bread)})`, 9000);
    // a newer takes the older's place
    await settled();
    // a newer takes the older's place: coffee's toast, then invoice's from the other list (a click here on invoice's X,
    // hidden in its closed list, is gone: it pressed wherever the hidden X's last box lay, which since the design round's
    // taller rows is New list)
    await click(`delete-${t.coffee}`);
    await b.until(there(t.coffee));
    await settled();
    await openCard(W);
    await settled();
    await click(`delete-${t.invoice}`);
    await b.until(`document.getElementById('removed-${t.invoice}') !== null`);
    await b.until(`!(${there(t.coffee)})`, 1000);
    assert.equal(await b.eval(`document.querySelectorAll('[data-toast]').length`), 1);
    await settled();
    // its X closes it at once, with the same fade
    await click(`removed-${t.invoice}-close`);
    await b.until(`document.getElementById('removed-${t.invoice}')?.hasAttribute('data-fading') || document.getElementById('removed-${t.invoice}') === null`, 500);
    await b.until(`document.getElementById('removed-${t.invoice}') === null`, 1000);
  } finally { await srv.close(); }
});

test("(s) a list's name edits in place (comp rule 7): a tap on it opens and closes nothing; Enter renames; ⋯ holds Share and Delete list", { skip }, async () => {
  const { L, srv } = await page();
  try {
    await b.eval(`document.getElementById('name-${L}').click()`);
    assert.equal(await b.eval(`document.getElementById('open-${L}').open`), true, "the tap opened or closed nothing");
    await b.eval(`document.getElementById('name-${L}').focus()`);
    await b.type("Big ");
    await b.key("Enter");
    await b.until(`document.getElementById('name-${L}').dataset.was === 'Big Groceries'`);
    assert.deepEqual(await b.eval(`[...document.querySelectorAll('#menu-${L} li > :is(a, button)')].map((x) => x.textContent)`), ["Share", "Delete list"]);
  } finally { await srv.close(); }
});

test("(u) set my place on load (comp rule 16): the person's own place, the browser's time zone by Temporal, kept under their actor id; no place of the app's own (Term caller's place; App permission 61, 62 deleted)", { skip }, async () => {
  const { store, srv } = await page();
  try {
    const zone = await b.eval<string>(`Temporal.Now.timeZoneId()`);
    const snap = await store.snapshot();
    const places = (await store.readSet(snap, ATOMS["Calendar Time"].table, [])).map((p: any) => p.record.timeZone);
    assert.deepEqual(places, [zone]);
  } finally { await srv.close(); }
});

test("(v) a browser with no Temporal (Safari on iOS): the page loads temporal-polyfill, draws the date's words and sets the place (comp rule 16)", { skip }, async () => {
  const { L, t, srv, session, store } = await page();
  const { identifier } = await b.send("Page.addScriptToEvaluateOnNewDocument", { source: "delete globalThis.Temporal;" });
  try {
    await act(store, deps(), "set due date", session, { "list id": L, "task id": t.milk, "due day": "2026-12-01" });
    await b.eval(`performance.clearResourceTimings()`);
    await b.go(`${srv.url}/lists`);
    await placed();
    assert.ok(await b.eval<boolean>(`performance.getEntriesByType('resource').some((e) => e.name.endsWith('/temporal.js'))`), "the polyfill loaded");
    assert.equal(await b.eval(`typeof Temporal`), "object");
    assert.equal(await b.eval(`document.getElementById('date-${t.milk}').querySelector('time').textContent`), await b.eval(`todoDates.words('2026-12-01', todoDates.today())`));
  } finally { await b.send("Page.removeScriptToEvaluateOnNewDocument", { identifier }); await srv.close(); }
});

// The second pass (unit `build: the live app takes the task row, second pass`; the page at 386f4ca4 and the task row
// comp's rule 22 a to e): (w) on a computer's screen, 1280 px wide.
test("(w) at 1280 px wide (comp rule 22): the top menu spans the window with a line under it, its items at the lists' edges; the lists a page's width; TOTO 🐕 and its tagline; the ⋯ on the open list's top row, Share in its menu; ☺ hidden until hover or focus", { skip }, async () => {
  await b.size(1280);
  const { L, W, t, srv, session, store } = await page();
  const rect = (sel: string) => b.eval<{ left: number; right: number; top: number; bottom: number; width: number }>(
    `(() => { const r = document.querySelector(${JSON.stringify(sel)}).getBoundingClientRect(); return { left: Math.round(r.left), right: Math.round(r.right), top: Math.round(r.top), bottom: Math.round(r.bottom), width: Math.round(r.width) }; })()`);
  try {
    const width = await b.eval<number>(`document.documentElement.clientWidth`);
    assert.equal(width, 1280);
    // (a) the bar spans the window, a line under it and no other edge, no card's corner or shadow, no moving background
    const header = await rect("header");
    assert.deepEqual([header.left, header.width], [0, width], "the top menu spans the window");
    assert.deepEqual(await b.eval(`(() => { const s = getComputedStyle(document.querySelector('header')); return [s.borderBottomWidth, s.borderBottomStyle, s.borderTopWidth, s.borderLeftWidth, s.borderRightWidth, s.borderTopLeftRadius, s.boxShadow, s.backgroundImage, s.animationName]; })()`),
                     ["1px", "solid", "0px", "0px", "0px", "0px", "none", "none", "none"]);
    assert.notEqual(await b.eval(`getComputedStyle(document.querySelector('header')).borderBottomColor`),
                    await b.eval(`getComputedStyle(document.body).backgroundColor`), "the line shows against the page");
    // (b) the lists at the page's width (max-w-5xl less its padding), far wider than a phone's column, and the top
    // menu's items keep to the lists' edges: the title at the left one, the you menu at the right one
    const lists = await rect("#lists");
    assert.equal(lists.width, 1024 - 96, "the lists at the page's width, less the third pass's p-12");
    assert.equal(lists.left, (width - 1024) / 2 + 48);
    const h1 = await rect("header h1"), you = await rect("#you-button");
    assert.equal(h1.left, lists.left, "the title at the lists' left edge");
    assert.equal(you.right, lists.right, "the you menu at the lists' right edge");
    assert.ok(header.bottom <= lists.top, "the lists below the bar");
    // (c) the title, its tagline beside it on a wide screen; no Today and no Completed, the you menu alone at the right
    assert.equal(await b.eval(`document.querySelector('header h1').textContent`), "TOTO 🐕");
    const tagline = await rect("#tagline");
    assert.equal(await b.eval(`document.getElementById('tagline').textContent`), "your AI native everything list");
    assert.ok(tagline.width > 0 && tagline.left > h1.right && tagline.top < h1.bottom, "the tagline beside the title");
    assert.equal(await b.eval(`document.querySelectorAll('#today-go, #completed-go, header a[href$="/today"], header a[href$="/completed"]').length`), 0, "no Today, no Completed");
    assert.ok(tagline.right < you.left - 200, "the you menu alone at the right");
    // (d) the open list's ⋯ sits on its top row at the right, floated in the flow (no overlay), the name not under it; its
    // menu's Share opens Sharing, which names the people; a closed list shows no ⋯
    const menu = await rect(`#menu-button-${L}`), name = await rect(`#name-${L}`), summary = await rect(`#open-${L} > summary`);
    assert.ok(menu.right <= summary.right && summary.right - menu.right <= 16, "⋯ at the header's right");
    assert.ok(menu.top >= summary.top - 1 && menu.bottom <= summary.bottom + 1, "⋯ on the top row");
    assert.ok(name.right < menu.left, "the name is not under ⋯");
    assert.equal(await b.eval(`getComputedStyle(document.getElementById('menu-button-${L}')).float`), "right");
    assert.equal(await b.eval(`getComputedStyle(document.getElementById('menu-button-${L}')).position`), "static", "no absolute position");
    assert.equal(await b.eval(`getComputedStyle(document.getElementById('menu-button-${W}')).display`), "none", "a closed list shows no ⋯");
    await pictures("w-wide-share");
    await b.eval(`document.getElementById('menu-button-${L}').click()`);
    await b.until(`document.getElementById('menu-${L}').matches(':popover-open')`);
    await b.eval(`document.getElementById('sharing-${L}-go').click()`);
    await b.until(`document.getElementById('sharing-${L}').matches(':popover-open')`);
    await b.key("Escape");
    // once the author invites, Sharing names the invited, a dashed circle beside the email
    answer(await act(store, deps(), "invite", session, { "list id": L, email: "bo@example.com" }, () => {}));
    await b.go(`${srv.url}/lists`); await placed();
    assert.equal(await b.eval(`document.querySelector('#sharing-${L} .avatar').textContent`), "B");
    assert.equal(await b.eval(`document.querySelector('#sharing-${L} li .wrap-anywhere').textContent`), "bo@example.com");
    assert.equal(await b.eval(`getComputedStyle(document.querySelector('#sharing-${L} .avatar')).borderTopStyle`), "dashed");
    // (e) ☺ hidden until its row's hover or focus where the device hovers (rule 18)
    await b.hover(true);
    await b.mouse(0, 0);
    const opacity = (id: string) => `getComputedStyle(document.getElementById('${id}')).opacity`;
    await b.until(`${opacity(`emoji-${t.milk}`)} === '0' && ${opacity(`emoji-${t.bread}`)} === '0'`);
    const row = await rect(`#task-${t.bread}`);
    await b.mouse((row.left + row.right) / 2, (row.top + row.bottom) / 2);
    await b.until(`${opacity(`emoji-${t.bread}`)} === '1' && ${opacity(`emoji-${t.milk}`)} === '0'`);
    await b.mouse(0, 0);
    await focusOn(`check-${t.milk}`);
    await b.until(`${opacity(`emoji-${t.milk}`)} === '1' && ${opacity(`emoji-${t.bread}`)} === '0'`);
    await pictures("w-wide-shared");
  } finally { await b.size(); await srv.close(); }
});

// The third pass (unit `app: Shared Todo's screen, third pass`; the task row comp's rule 23 a to i): (x) at 1280 px
// wide and on a phone's width.
test("(x) rule 23 a to i: p-12; the X at 30% until hovered; the dashed border; Sharing a popover from ⋯'s Share, kept open through its calls, closed under the confirm; the top row's hover; the Tooltip", { skip }, async () => {
  await b.size(1280);
  const { L, W, t, srv, session, store } = await page();
  const rect = (sel: string) => b.eval<{ left: number; right: number; top: number; bottom: number; width: number }>(
    `(() => { const r = document.querySelector(${JSON.stringify(sel)}).getBoundingClientRect(); return { left: Math.round(r.left), right: Math.round(r.right), top: Math.round(r.top), bottom: Math.round(r.bottom), width: Math.round(r.width) }; })()`);
  const style = (sel: string, prop: string) => b.eval<string>(`getComputedStyle(document.querySelector(${JSON.stringify(sel)}))[${JSON.stringify(prop)}]`);
  const open = (id: string) => `document.getElementById('${id}').matches(':popover-open')`;
  try {
    await b.hover(true);
    // (a) the top menu's items keep a padding of 12, and (b) the lists the same, their edges still meeting
    assert.equal(await style("#top > div", "padding"), "48px");
    assert.equal(await style("main", "paddingLeft"), "48px");
    assert.equal(await style("main", "paddingTop"), "48px");
    assert.equal((await rect("header h1")).left, (await rect("#lists")).left);
    // (c) the X at 30% until its row is hovered, then whole
    await b.mouse(0, 0);
    await b.until(`getComputedStyle(document.getElementById('delete-${t.milk}')).opacity === '0.3'`);
    const row = await rect(`#task-${t.milk}`);
    await b.mouse((row.left + row.right) / 2, (row.top + row.bottom) / 2);
    await b.until(`getComputedStyle(document.getElementById('delete-${t.milk}')).opacity === '1' && getComputedStyle(document.getElementById('delete-${t.bread}')).opacity === '0.3'`);
    // (g) a list's top row lights on hover as a task's row does (the summary's own hover: nothing sits over it now)
    const lit = await style(`#task-${t.milk}`, "backgroundColor");
    await b.mouse(0, 0);
    await b.until(`getComputedStyle(document.querySelector('#open-${L} > summary')).backgroundColor === 'rgba(0, 0, 0, 0)'`);
    const name = await rect(`#name-${L}`);
    await b.mouse(name.left + 4, (name.top + name.bottom) / 2);
    await b.until(`getComputedStyle(document.querySelector('#open-${L} > summary')).backgroundColor === ${JSON.stringify(lit)}`);
    await b.mouse(0, 0);
    // (e) ⋯'s Share opens Sharing as a popover under ⋯, in the list's details after the summary and over the page; no warning line
    const openSharing = async (id: string) => {
      await b.eval(`document.getElementById('menu-button-${id}').click()`);
      await b.until(open(`menu-${id}`));
      await b.eval(`document.getElementById('sharing-${id}-go').click()`);
      await b.until(open(`sharing-${id}`));
    };
    await openSharing(L);
    await settled();
    const share = await rect(`#menu-button-${L}`), pop = await rect(`#sharing-${L}`);
    // centred on ⋯, PopoverContent's own align (the design round's pass 4), kept 8px inside the window
    assert.ok(pop.top >= share.bottom && pop.top - share.bottom <= 8 && (Math.abs((pop.left + pop.right) - (share.left + share.right)) <= 2 || pop.right <= 1280 - 8), "under ⋯, centred on it");
    assert.equal(await b.eval(`document.getElementById('sharing-${L}').closest('details') === document.getElementById('open-${L}')`), true);
    assert.equal(await b.eval(`document.body.textContent.includes("can't be unsent")`), false);
    await pictures("x-sharing-popover");
    // Send invite calls invite at once, no warning and no confirm step (App answer 21 narrowed: cancel invitation undoes
    // it): Sharing left open, the invitation's line in it, placed under ⋯ again, and no line says it was sent
    await b.eval(`document.getElementById('invite-email-${L}').value = 'bo@example.com'`);
    await b.eval(`document.getElementById('invite-send-${L}').click()`);
    await b.until(`${open(`sharing-${L}`)} && document.querySelector('#sharing-${L} [id^=invitation-]') !== null`);
    assert.equal(await b.eval(`document.querySelector('dialog') === null && !document.body.textContent.includes('Invitation sent')`), true, "no confirm, no sent line");
    await settled();
    const circles = await rect(`#menu-button-${L}`), again = await rect(`#sharing-${L}`);
    assert.ok(again.top >= circles.bottom && (Math.abs((again.left + again.right) - (circles.left + circles.right)) <= 2 || again.right === 1280 - 8), "placed again under ⋯, centred on it");
    // (d) the dashed circle takes New list's dashed border
    const edge = (sel: string) => b.eval<string[]>(`(() => { const s = getComputedStyle(document.querySelector(${JSON.stringify(sel)})); return [s.borderTopStyle, s.borderTopWidth, s.borderTopColor]; })()`);
    assert.deepEqual(await edge(`#sharing-${L} .avatar`), await edge("#new-list"));
    // Cancel beside the invitation: Sharing stays open, the line gone
    await b.eval(`document.querySelector('#sharing-${L} [id^=cancel-]').click()`);
    await b.until(`document.querySelector('#sharing-${L} [id^=invitation-]') === null`);
    await settled();
    assert.equal(await b.eval(open(`sharing-${L}`)), true);
    await b.key("Escape");
    await b.until(`!(${open(`sharing-${L}`)})`);
    // (e) a closed list: Work stands closed and shows no ⋯; opening it shows its ⋯, whose Share opens its Sharing
    assert.equal(await b.eval(`document.getElementById('open-${W}').open`), false);
    assert.equal(await style(`#menu-button-${W}`, "display"), "none");
    await b.eval(`document.querySelector('#open-${W} > summary').click()`);
    await b.until(`document.getElementById('open-${W}').open && getComputedStyle(document.getElementById('menu-button-${W}')).display !== 'none'`);
    await openSharing(W);
    assert.ok((await rect(`#sharing-${W}`)).width > 0);
    await b.key("Escape");
    // (h) the person's circle says who in shadcn/ui's Tooltip, on hover
    answer(await act(store, deps(), "complete", session, { "list id": L, "task id": t.bread }));
    await b.go(`${srv.url}/lists`); await placed();
    await b.eval(`document.getElementById('open-${L}').open || document.querySelector('#open-${L} > summary').click()`);
    await b.until(`document.getElementById('open-${L}').open`);
    const tip = `#who-${t.bread} .tip`;
    assert.equal(await style(tip, "opacity"), "0");
    const who = await rect(`#who-${t.bread}`);
    await b.mouse((who.left + who.right) / 2, (who.top + who.bottom) / 2);
    await b.until(`getComputedStyle(document.querySelector(${JSON.stringify(tip)})).opacity === '1'`);
    assert.equal(await b.eval(`document.querySelector(${JSON.stringify(tip)}).textContent`), "Done by Ana");
    assert.equal(await style(tip, "backgroundColor"), await style("body", "color"), "the Tooltip's foreground colour");
    // its arrow, the Tooltip's (a square turned 45 degrees, the same colour, under its foot)
    assert.equal(await b.eval(`getComputedStyle(document.querySelector(${JSON.stringify(tip)}), '::after').rotate`), "45deg");
    assert.equal(await b.eval(`document.getElementById('who-${t.bread}').hasAttribute('title')`), false);
    await b.mouse(0, 0);
    // on a phone's width: the bar and the lists keep the second pass's padding, and Sharing stays inside the window
    await b.size();
    await b.go(`${srv.url}/lists`); await placed();
    assert.equal(await style("main", "paddingLeft"), "24px");
    await b.eval(`document.querySelector('#open-${W} > summary').click()`);
    await b.until(`document.getElementById('open-${W}').open && getComputedStyle(document.getElementById('menu-button-${W}')).display !== 'none'`);
    await openSharing(W);
    await settled();
    const narrow = await rect(`#sharing-${W}`), vw = await b.eval<number>(`document.documentElement.clientWidth`);
    assert.ok(narrow.left >= 8 && narrow.right <= vw - 8, JSON.stringify(narrow));
    assert.equal(await b.eval(`document.documentElement.scrollWidth`), vw, "no sideways scroll");
  } finally { await b.size(); await srv.close(); }
});

// ---- the read pages (unit `app: Shared Todo's screen, third pass, the read pages`; the comp's rule 23j): Your
// account wears the lists page's top menu and main (Today and Completed
// left with the unit `build: the live app drops Today and Completed`).
test("(y) rule 23j at 1280 px and a phone's 390: Your account draws the lists page's top menu, its items and the main where the lists page draws them", { skip }, async () => {
  const { srv } = await page();
  const box = (sel: string) => b.eval<number[]>(
    `(() => { const r = document.querySelector(${JSON.stringify(sel)}).getBoundingClientRect(); return [r.left, r.right, r.top, r.bottom].map(Math.round); })()`);
  const pad = () => b.eval<string>(`(() => { const s = getComputedStyle(document.querySelector('main')); return [s.paddingLeft, s.paddingRight, s.paddingTop].join(' '); })()`);
  try {
    for (const width of [1280, 390]) {
      await b.size(width);
      await b.go(`${srv.url}/lists`); await placed();
      const top = await box("#top"), title = await box("#top > div > div > :first-child"), you = await box("#you-button"),
            main = await pad(), lists = await box("#lists");
      await pictures(`y-lists-${width}`);
      for (const [path, name, h1] of [["/account", "account", "Your account"]]) {
        await b.go(`${srv.url}${path}`);
        await b.until(`document.querySelector('main h1')?.textContent === ${JSON.stringify(h1)}`);
        assert.deepEqual(await box("#top"), top, `${path} at ${width}: the top menu where the lists page draws it`);
        assert.deepEqual(await box("#top > div > div > :first-child"), title, `${path} at ${width}: the title`);
        assert.deepEqual(await box("#you-button"), you, `${path} at ${width}: the you menu`);
        assert.equal(await pad(), main, `${path} at ${width}: the main's padding`);
        const head = await box("main h1");
        assert.equal(head[0], lists[0], `${path} at ${width}: its heading at the lists' left edge`);
        assert.ok(head[2] >= top[3], `${path} at ${width}: its heading below the bar`);
        assert.equal(await b.eval(`document.documentElement.scrollWidth`), width, `${path} at ${width}: no sideways scroll`);
        assert.equal(await b.eval(`document.getElementById('tagline').offsetParent !== null`), width >= 640, "the tagline on a wide screen alone");
        await pictures(`y-${name}-${width}`);
      }
    }
  } finally { await b.size(); await srv.close(); }
});

// ---- the design round's pass 2 (unit `app: Shared Todo's screen, design round pass 2`; Turtleneck's findings on pass 1
// as picked, 2026-12-18): look only.
test("(z) pass 2: the confirms are modal, Esc their Cancel and focus kept in them; the due day solid, today tinted; the date picker within a 390x667 window", { skip }, async () => {
  const { L, W, t, srv, session, store } = await page();
  const solid = (sel: string) => b.eval<string>(`getComputedStyle(document.querySelector(${JSON.stringify(sel)})).backgroundColor`);
  try {
    // delete list's confirm: modal, Tab stays in it, Esc is Cancel (the list kept, the dialog gone)
    await b.eval(`document.querySelector('#open-${W} > summary').click()`);
    await b.until(`document.getElementById('open-${W}').open && getComputedStyle(document.getElementById('menu-button-${W}')).display !== 'none'`);
    await b.eval(`document.getElementById('menu-${W}').showPopover()`);
    await b.eval(`document.getElementById('delete-${W}').click()`);
    await b.until(`document.getElementById('confirm-${W}')?.matches(':modal')`);
    await b.until(`document.activeElement?.id === 'confirm-cancel-${W}'`);
    assert.equal(await b.eval(`getComputedStyle(document.getElementById('confirm-${W}'), '::backdrop').backgroundColor`), "rgba(0, 0, 0, 0.1)", "AlertDialog's overlay");
    for (let i = 0; i < 4; i++) {
      await b.key("Tab");
      assert.ok(await b.eval<boolean>(`document.getElementById('confirm-${W}').contains(document.activeElement) || document.activeElement === document.body`), "focus stays in the dialog");
    }
    await b.key("Escape");
    await b.until(`document.getElementById('confirm-${W}') === null`);
    assert.equal(await b.eval(`document.getElementById('list-${W}') !== null && !document.getElementById('list-${W}').inert`), true, "Esc kept the list");
    await settled();
    // the calendar: a task due 3 days off, in this month, opens with that day solid and today only tinted
    const now = await today();
    const due = await b.eval<string>(`Temporal.PlainDate.from('${now}').add({ days: ${Number(now.slice(8)) >= 15 ? -3 : 3} }).toString()`);
    await act(store, deps(), "set due date", session, { "list id": L, "task id": t.milk, "due day": due });
    await b.go(`${srv.url}/lists`); await placed();
    await b.eval(`document.getElementById('date-${t.milk}').click()`);
    await b.until(`document.getElementById('date-pop-${t.milk}').matches(':popover-open')`);
    const pop = `#date-pop-${t.milk}`;
    assert.equal(await b.eval(`document.querySelector('${pop} [data-picked]').value`), due, "the due day picked");
    assert.equal(await b.eval(`document.querySelector('${pop} [data-picked]').getAttribute('aria-pressed')`), "true");
    const primary = await b.eval<string>(`(() => { const p = document.createElement('i'); p.className = 'bg-primary'; document.body.append(p); const c = getComputedStyle(p).backgroundColor; p.remove(); return c; })()`);
    assert.equal(await solid(`${pop} [data-picked]`), primary, "the due day the solid primary");
    assert.notEqual(await solid(`${pop} [aria-current="date"]`), primary, "today not solid");
    // today on the muted fill, shadcn/ui Calendar's (the design round's pass 4)
    assert.match(await b.eval<string>(`document.querySelector('${pop} [aria-current="date"]').className`), /\bbg-muted\b/, "today tinted");
    assert.equal(await b.eval(`document.querySelector('${pop} [aria-current="date"]').hasAttribute('data-picked')`), false);
    await pictures("z-due-day-solid");
    await b.key("Escape");
    // a task with no due day: today is the picked one, as before
    await b.eval(`document.getElementById('date-${t.bread}').click()`);
    await b.until(`document.getElementById('date-pop-${t.bread}').matches(':popover-open')`);
    assert.equal(await b.eval(`document.querySelector('#date-pop-${t.bread} [data-picked]').value`), now);
    await b.key("Escape");
    // a short window, 390 by 667: the picker from the lowest row stays on screen, No date within reach
    await b.size(390, 667);
    await b.go(`${srv.url}/lists`); await placed();
    await b.eval(`document.getElementById('date-${t.milk}').scrollIntoView({ block: 'end' })`);
    await b.eval(`document.getElementById('date-${t.milk}').click()`);
    await b.until(`document.getElementById('date-pop-${t.milk}').matches(':popover-open')`);
    await settled();
    const r = await b.eval<number[]>(`(() => { const r = document.querySelector('${pop}').getBoundingClientRect(); return [r.top, r.bottom]; })()`);
    assert.ok(r[0] >= 0 && r[1] <= 667, `the picker on screen: ${r}`);
    await b.eval(`document.getElementById('date-clear-${t.milk}').scrollIntoView({ block: 'nearest' })`);
    const c = await b.eval<number[]>(`(() => { const r = document.getElementById('date-clear-${t.milk}').getBoundingClientRect(); return [r.top, r.bottom]; })()`);
    assert.ok(c[0] >= 0 && c[1] <= 667, `No date within reach: ${c}`);
  } finally { await b.size(); await srv.close(); }
});

// ---- the design round's pass 3 (unit `app: Shared Todo's screen, design round pass 3`): look only.
test("(aa) pass 3: every popover placed by the browser (CSS anchor positioning), whole on screen from a row at the window's top or foot, at 1280x800 and 390x667", { skip }, async () => {
  const { L, W, t, srv, session, store } = await page();
  await act(store, deps(), "set due date", session, { "list id": L, "task id": t.milk, "due day": await today() });
  const box = (id: string) => b.eval<number[]>(`(() => { const r = document.getElementById('${id}').getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom].map(Math.round); })()`);
  const open = (id: string) => `document.getElementById('${id}').matches(':popover-open')`;
  try {
    for (const [w, h] of [[1280, 800], [390, 667]]) {
      await b.size(w, h);
      await b.go(`${srv.url}/lists`); await placed();
      for (const [button, pop] of [[`date-${t.milk}`, `date-pop-${t.milk}`], [`date-${t.coffee}`, `date-pop-${t.coffee}`],
        [`emoji-${t.coffee}`, `emoji-pop-${t.coffee}`], [`menu-button-${L}`, `menu-${L}`], [`menu-button-${L}`, `sharing-${L}`], ["you-button", "you"]]) {
        for (const block of ["start", "end"]) {
          await b.eval(`document.getElementById('${button}').scrollIntoView({ block: '${block}' })`);
          await b.eval(`document.getElementById('${button}').click()`);
          // Sharing opens from Share in ⋯'s menu, anchored to ⋯
          if (pop.startsWith("sharing-")) { await b.until(open(`menu-${L}`)); await b.eval(`document.getElementById('${pop}-go').click()`); }
          await b.until(open(pop));
          await settled();
          const [bl, bt, br, bb] = await box(button), [pl, pt, pr, pb] = await box(pop);
          assert.ok(pl >= 0 && pt >= 0 && pr <= w && pb <= h, `${pop} at ${w}x${h}, its button at the window's ${block}: whole on screen (${[pl, pt, pr, pb]})`);
          // no script placed it: no inline top or right
          assert.equal(await b.eval(`document.getElementById('${pop}').getAttribute('style')`), null, `${pop}: no style of the script's`);
          // where it fits under its button, it stands there, 4px below, an edge on one of its button's or 8px off the window's
          if (pb - pt + bb + 4 <= h && pt > bt) assert.ok(pt === bb + 4 && (pr === br || pl === bl || pl === 8 || pr === w - 8 || Math.abs((pl + pr) - (bl + br)) <= 1), `${pop} under its button: ${[pl, pt, pr, pb]} ${[bl, bt, br, bb]}`);
          await b.key("Escape");
          await b.until(`!(${open(pop)})`);
        }
      }
      // the 390x667 picker from the lowest row: No date within reach (pass 2's (z), now by the browser's placing)
      if (w === 390) {
        await b.eval(`document.getElementById('date-${t.milk}').scrollIntoView({ block: 'end' })`);
        await b.eval(`document.getElementById('date-${t.milk}').click()`);
        await b.until(open(`date-pop-${t.milk}`));
        await b.eval(`document.getElementById('date-clear-${t.milk}').scrollIntoView({ block: 'nearest' })`);
        const c = await box(`date-clear-${t.milk}`);
        assert.ok(c[1] >= 0 && c[3] <= 667, `No date within reach: ${c}`);
        await b.key("Escape");
      }
    }
  } finally { await b.size(); await srv.close(); }
});

// ---- the design round's pass 4 (unit `app: Shared Todo's screen, design round pass 4`): look only.
/** The contrast of two colours as the page paints them (WCAG's ratio): each read by a canvas, so oklch and a colour's
 *  alpha come out as the screen's sRGB, the first laid over the second where it is see-through. */
const CONTRAST = `((fg, bg) => {
  const px = (c) => { const x = document.createElement('canvas').getContext('2d'); x.fillStyle = '#000'; x.fillStyle = c; x.fillRect(0, 0, 1, 1); return [...x.getImageData(0, 0, 1, 1).data]; };
  const b = px(bg), f = px(fg), a = f[3] / 255;
  const lay = [0, 1, 2].map((i) => a * f[i] + (1 - a) * b[i]);
  const lum = (c) => c.map((v) => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }).reduce((s, v, i) => s + v * [0.2126, 0.7152, 0.0722][i], 0);
  const [h, l] = [lum(lay), lum(b.slice(0, 3))].sort((x, y) => y - x);
  return (h + 0.05) / (l + 0.05);
})`;
/** The ring a control wears on keyboard focus: the colour of its 3px box-shadow. */
const RING = `((el) => /((?:oklch|oklab|lab|rgba?|color)\\([^)]*\\)) 0px 0px 0px 3px/.exec(getComputedStyle(el).boxShadow)?.[1] ?? 'none')`;

test("(ab) pass 4: the checkbox and the focus ring 3:1 in light and dark; the ring on keyboard focus alone, on words edited in place too; the circles and the count take no focus, their tips on hover alone; an empty Send invite does nothing; the toast's undo-2", { skip }, async () => {
  await b.size(1280);
  const { L, t, srv, session, store } = await page();
  const bg = (sel: string) => b.eval<string>(`getComputedStyle(document.querySelector(${JSON.stringify(sel)})).backgroundColor`);
  const contrast = (fg: string, back: string) => b.eval<number>(`${CONTRAST}(${JSON.stringify(fg)}, ${JSON.stringify(back)})`);
  const ring = (id: string) => b.eval<string>(`${RING}(document.getElementById('${id}'))`);
  try {
    await b.hover(true);
    for (const dark of [false, true]) {
      await b.scheme(dark);
      await b.go(`${srv.url}/lists`); await placed();
      const mode = dark ? "dark" : "light";
      const card = await bg(`#list-${L}`), body = await bg("body");
      // the checkbox's edge against its card (a control's floor, 3:1)
      const box = await b.eval<string>(`getComputedStyle(document.querySelector('#check-${t.milk} [data-state]')).borderTopColor`);
      assert.ok(await contrast(box, card) >= 3, `${mode}: the checkbox ${box} on ${card}, ${await contrast(box, card)}`);
      // the focus ring, on keyboard focus: the checkbox's box, a button on the card, New list on the page
      await focusOn(`check-${t.coffee}`);
      await b.key("Tab"); await b.key("Tab", true); await settled();   // keyboard focus, so :focus-visible; its shadow's transition run
      const boxRing = await b.eval<string>(`${RING}(document.querySelector('#check-${t.coffee} [data-state]'))`);
      assert.ok(await contrast(boxRing, card) >= 3, `${mode}: the checkbox's ring ${boxRing} on ${card}`);
      await focusOn(`delete-${t.milk}`); await b.key("Tab"); await b.key("Tab", true); await settled();
      const xRing = await ring(`delete-${t.milk}`);
      assert.ok(await contrast(xRing, card) >= 3, `${mode}: a button's ring ${xRing} on its card ${card}, ${await contrast(xRing, card)}`);
      await focusOn("you-button"); await b.key("Tab"); await b.key("Tab", true); await settled();
      const youRing = await ring("you-button");
      assert.ok(await contrast(youRing, body) >= 3, `${mode}: a button's ring ${youRing} on the page's ${body}, ${await contrast(youRing, body)}`);
      // a task's words and a list's name: the ring on keyboard focus (the same 3:1), none on a tap's
      await focusOn(`check-${t.milk}`); await b.key("Tab");
      assert.equal(await focused(), `words-${t.milk}`);
      assert.ok(await contrast(await ring(`words-${t.milk}`), card) >= 3, `${mode}: the words' ring on keyboard focus`);
      await b.key("Escape");
      const w = await b.eval<number[]>(`(() => { const r = document.getElementById('words-${t.milk}').getBoundingClientRect(); return [r.left + 8, (r.top + r.bottom) / 2]; })()`);
      await b.send("Input.dispatchMouseEvent", { type: "mousePressed", x: w[0], y: w[1], button: "left", clickCount: 1 });
      await b.send("Input.dispatchMouseEvent", { type: "mouseReleased", x: w[0], y: w[1], button: "left", clickCount: 1 });
      assert.equal(await focused(), `words-${t.milk}`);
      assert.equal(await ring(`words-${t.milk}`), "none", `${mode}: no box round words a tap edits (rules 5 and 7)`);
      await b.key("Escape");
      await b.eval(`document.querySelector('#open-${L} > summary').focus()`); await b.key("Tab");
      assert.equal(await focused(), `name-${L}`);
      assert.ok(await contrast(await ring(`name-${L}`), card) >= 3, `${mode}: the list name's ring on keyboard focus`);
      await b.key("Escape");
    }
    await b.scheme(true);
    // nothing takes focus that does nothing: no tabindex on the page, the done task's circle and the count skipped by Tab
    answer(await act(store, deps(), "complete", session, { "list id": L, "task id": t.bread }));
    await b.go(`${srv.url}/lists`); await placed();
    assert.equal(await b.eval(`document.querySelectorAll('[tabindex]').length`), 0);
    const stops: string[] = [];
    await b.eval(`document.querySelector('#open-${L} > summary').focus()`);
    for (let i = 0; i < 14; i++) { await b.key("Tab"); stops.push(await focused()); }
    assert.ok(!stops.some((x) => x.startsWith("who-") || x.startsWith("count-")), `no circle or count among the tab stops: ${stops}`);
    assert.deepEqual(stops.slice(stops.indexOf(`check-${t.bread}`), stops.indexOf(`check-${t.bread}`) + 3), [`check-${t.bread}`, `emoji-${t.bread}`, `delete-${t.bread}`]);
    // the tip shows on hover, and not on focus; its words stay in the page for a screen reader, never hidden from it
    const tip = `#who-${t.bread} .tip`;
    assert.equal(await b.eval(`document.querySelector(${JSON.stringify(tip)}).closest('[aria-hidden]')`), null);
    assert.equal(await b.eval(`getComputedStyle(document.querySelector(${JSON.stringify(tip)})).opacity`), "0");
    const who = await b.eval<number[]>(`(() => { const r = document.getElementById('who-${t.bread}').getBoundingClientRect(); return [(r.left + r.right) / 2, (r.top + r.bottom) / 2]; })()`);
    await b.mouse(who[0], who[1]);
    await b.until(`getComputedStyle(document.querySelector(${JSON.stringify(tip)})).opacity === '1'`);
    // above its circle, 4px off and more for its arrow, inside the window
    const [tb, cb] = await b.eval<number[]>(`[document.querySelector(${JSON.stringify(tip)}).getBoundingClientRect().bottom, document.getElementById('who-${t.bread}').getBoundingClientRect().top]`);
    assert.ok(cb - tb >= 4 && cb - tb <= 12, `the tip ${tb} over its circle ${cb}`);
    await b.mouse(0, 0);
    await b.until(`getComputedStyle(document.querySelector(${JSON.stringify(tip)})).opacity === '0'`);
    // the count's words, the same Tooltip
    assert.equal(await b.eval(`document.querySelector('#count-${L} .tip').textContent`), "2 open");
    // an empty Send invite does nothing: no call, no step, no words (as an empty New task…)
    await b.eval(`document.getElementById('menu-button-${L}').click()`);
    await b.eval(`document.getElementById('sharing-${L}-go').click()`);
    await b.until(`document.getElementById('sharing-${L}').matches(':popover-open')`);
    await b.eval(`performance.clearResourceTimings()`);
    await b.eval(`document.getElementById('invite-send-${L}').click()`);
    await new Promise((r) => setTimeout(r, 400));
    assert.equal(await b.eval(`performance.getEntriesByType('resource').length`), 0, "no call");
    assert.equal(await b.eval(`document.querySelector('dialog') === null && document.getElementById('invite-said-${L}') === null`), true);
    assert.equal(await b.eval(`document.getElementById('sharing-${L}').matches(':popover-open')`), true);
    // a bad email: Send invite calls invite, no confirm step, and the refusal is said under the field, the email kept
    await b.eval(`document.getElementById('invite-email-${L}').value = 'not an email'`);
    await b.eval(`document.getElementById('invite-send-${L}').click()`);
    await b.until(`document.getElementById('invite-said-${L}') !== null`);
    assert.equal(await b.eval(`document.querySelector('dialog') === null && document.getElementById('invite-email-${L}').value === 'not an email'`), true);
    // the toast: Lucide's undo-2 at its left, on the popover's surface (Sonner's)
    await b.eval(`document.getElementById('delete-${t.milk}').click()`);
    await b.until(`document.getElementById('removed-${t.milk}') !== null`);
    assert.equal(await b.eval(`document.querySelector('#removed-${t.milk} > svg').dataset.icon`), "undo-2");
    assert.equal(await bg(`#removed-${t.milk}`), await bg(`#list-${L}`), "the popover's surface, as the card's in Vega's neutral");
    await pictures("ab-pass4-toast");
  } finally { await b.size(); await b.scheme(true); await srv.close(); }
});

test("(ac) Add AI asks nothing (the Sharing bullet): an empty name sends nothing; a name and one press show the key once in Sharing, left open, focus where the key is copied, no dialog at any time; a second press while the first is out makes no second assistant; `?ai=` on the address draws none", { skip }, async () => {
  const { W, srv, session, store } = await page();
  const agents = async () => (answer(await act(store, deps(), "read my lists", session, {})) as any).agents.length;
  try {
    await openCard(W);
    await b.eval(`document.getElementById('sharing-${W}').showPopover()`);
    await b.eval(`document.getElementById('ai-key-details-${W}').open = true`);
    // a watch for any dialog drawn from here on
    await b.eval(`window.__dialogs = 0; new MutationObserver(() => { if (document.querySelector('dialog')) window.__dialogs++; }).observe(document.body, { childList: true, subtree: true })`);
    // an empty name: no call, no dialog, Sharing stays
    await b.eval(`document.getElementById('add-ai-send-${W}').click()`);
    await new Promise((r) => setTimeout(r, 300));
    assert.equal(await b.eval(`document.querySelector('dialog') === null && document.getElementById('sharing-${W}').matches(':popover-open')`), true, "no dialog");
    assert.equal(await agents(), 0);
    // a name, one press: the key shown once, Sharing open, no dialog
    await b.eval(`document.getElementById('ai-name-${W}').value = 'Claude'`);
    await pictures("ac-add-ai-before");
    await b.eval(`document.getElementById('add-ai-send-${W}').click()`);
    await b.until(`document.getElementById('ai-key-${W}') !== null`);
    await b.until(`document.getElementById('sharing-${W}').matches(':popover-open')`);
    await settled();
    assert.equal(await b.eval(`window.__dialogs`), 0, "a dialog was drawn");
    assert.equal(await agents(), 1);
    assert.equal(await b.eval(`document.querySelectorAll('[id^=ai-key-value-]').length`), 1, "the key shown once");
    await b.until(`document.activeElement?.id === 'ai-key-copy-${W}'`);                       // focus where the key is copied
    await pictures("ac-add-ai-after");
    // a second press while the first is out: fixi drops it, so one assistant more and no more
    await b.eval(`document.getElementById('ai-key-details-${W}').open = true`);
    await b.eval(`document.getElementById('ai-name-${W}').value = 'Gemini'`);
    await b.eval(`(() => { const x = document.getElementById('add-ai-send-${W}'); x.click(); x.click(); })()`);
    await b.until(`document.getElementById('ai-key-${W}')?.textContent.includes('Gemini')`);
    await settled();
    assert.equal(await agents(), 2, "a second press made a second assistant");
    assert.equal(await b.eval(`window.__dialogs`), 0, "a dialog was drawn");
    // the page's address with `?ai=` draws no dialog
    await b.go(`${srv.url}/lists?ai=${W}&name=Claude`);
    await placed();
    assert.equal(await b.eval(`document.querySelector('dialog') === null`), true, "?ai= drew a dialog");
    assert.equal(await agents(), 2);
  } finally { await srv.close(); }
});

// ---- Sharing fits its width (unit `app: the Sharing panel fits its width, so Copy and Add are always seen`).
test("(ad) Sharing fits its width: long names wrap, the panel is as wide as what it holds up to 24rem and never wider than the window less 1rem; Copy and each Add are within it, at 390 and 1280 px, as author and as member", { skip }, async () => {
  const { L, srv, session, store } = await page();
  try {
  const signUp = async (email: string, name: string) => {
    let link: Mail | undefined;
    answer(await act(store, deps(), "request sign up", null, { email }, (m) => { link = m; }));
    const issued = answer(await act(store, deps(), "finish sign up", null,
      { "actor id": link!.actorId, "link token": link!.token, email, password: "correct horse staple", "user name": name }));
    return issued.value.sessionTokenDigest as string;
  };
  const bo = await signUp("bo@example.com", "Bo, whose shown name is long and has to wrap in the panel");
  // four long-named lists the author's AIs are on; one AI kept on all four and not on Groceries, one AI on Groceries
  const longs: string[] = [];
  for (const n of ["The whole street party at the village hall on Saturday", "Everything for the allotment shed before the frost",
    "Presents for the cousins, the aunts and the neighbours", "Spring cleaning of the loft, the garage and the cellar"])
    longs.push(answer(await act(store, deps(), "make list", session, { name: n })) as string);
  const keep = async (name: string, lists: string[]) => {
    const agent = answer(await act(store, deps(), "make agent", session, { "user name": name })) as string;
    answer(await act(store, deps(), "issue agent key", session, { agent }));
    for (const l of lists) answer(await act(store, deps(), "add agent", session, { "list id": l, agent }));
    return agent;
  };
  await keep("Claude, the household assistant for the shopping and more", longs);
  await keep("A second assistant, its name long enough to need two lines", [L]);
  await keep("Third", longs.slice(0, 1));
  let mail: Mail | undefined;
  answer(await act(store, deps(), "invite", session, { "list id": L, email: "a.very.long.invited.address.with.no.place.to.break@example-organisation.example.com" }, () => {}));
  answer(await act(store, deps(), "invite", session, { "list id": L, email: "bo@example.com" }, (m) => { mail = m; }));
  answer(await act(store, deps(), "accept", bo, { "invitation token": mail!.token }));
  const dir = process.env.SCREEN_SHOTS;
  const open = (id: string) => `document.getElementById('${id}').matches(':popover-open')`;
  const rect = (id: string) => b.eval<number[]>(`(() => { const r = document.getElementById('${id}').getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom].map((v) => Math.round(v * 10) / 10); })()`);
    for (const [who, cookie] of [["author", session], ["member", bo]] as const) {
      await b.send("Network.setCookie", { name: COOKIE, value: cookie, url: srv.url, httpOnly: true, sameSite: "Lax" });
      for (const [w, h] of [[390, 844], [1280, 800]]) {
        await b.size(w, h);
        await b.go(`${srv.url}/lists`); await placed();
        await b.eval(`document.getElementById('menu-button-${L}').click()`);
        await b.until(open(`menu-${L}`)); await b.eval(`document.getElementById('sharing-${L}-go').click()`);
        await b.until(open(`sharing-${L}`)); await settled();
        if (dir) writeFileSync(join(dir, `ad-sharing-${who}-${w}-dark.png`), await b.shot());
        const [pl, pt, pr, pb] = await rect(`sharing-${L}`);
        assert.ok(pl >= 0 && pr <= w, `${who} at ${w}: the panel is within the window (${[pl, pr]})`);
        assert.ok(pr - pl <= 384 && pr - pl <= w - 16, `${who} at ${w}: the panel is at most 24rem and the window less 1rem (${pr - pl})`);
        assert.ok(await b.eval(`document.getElementById('sharing-${L}').scrollWidth <= document.getElementById('sharing-${L}').clientWidth`), `${who} at ${w}: nothing runs past the panel's edge`);
        // every row, badge and button of the panel lies within it
        const out = await b.eval<string[]>(`(() => { const p = document.getElementById('sharing-${L}').getBoundingClientRect();
          return [...document.querySelectorAll('#sharing-${L} li, #sharing-${L} li *, #sharing-${L} button, #sharing-${L} input')].filter((e) => !e.closest('.tip')).filter((e) => { const r = e.getBoundingClientRect();
            return r.width && (r.left < p.left - 0.5 || r.right > p.right + 0.5); }).map((e) => e.id || e.className || e.localName); })()`);
        assert.deepEqual(out, [], `${who} at ${w}: nothing of the panel past its edge`);
        // no row's text is cut: nothing is truncated or set to ellipsis
        assert.equal(await b.eval(`[...document.querySelectorAll('#sharing-${L} *')].filter((e) => getComputedStyle(e).textOverflow === 'ellipsis').length`), 0);
        if (who === "author") {
          for (const id of [`ai-address-copy-${L}`, ...(await b.eval<string[]>(`[...document.querySelectorAll('#sharing-${L} [id^=add-kept-ai-]')].map((e) => e.id)`))]) {
            // reached by the panel's own scroll, as a tall panel is (the popover's max height), then within it on both axes
            await b.eval(`document.getElementById('${id}').scrollIntoView({ block: 'nearest' })`);
            const [bl, bt, br, bb] = await rect(id), [ql, qt, qr, qb] = await rect(`sharing-${L}`);
            assert.ok(bl >= ql && br <= qr && bt >= qt && bb <= qb, `${who} at ${w}: ${id} is seen in the panel (${[bl, bt, br, bb]} in ${[ql, qt, qr, qb]})`);
          }
          assert.equal(await b.eval(`document.querySelectorAll('#sharing-${L} [id^=add-kept-ai-]').length`), 2);
          if (dir) writeFileSync(join(dir, `ad-sharing-author-${w}-scrolled-dark.png`), await b.shot());
        }
        await b.key("Escape");
        await b.until(`!(${open(`sharing-${L}`)})`);
      }
    }
  } finally { await b.size(); await srv.close(); }
});

// ---- the author's controls drawn from the grants (unit `app: a list an agent makes gives its keeper the author's controls, drawn from the grants`).
test("(ae) a keeper on a list an agent made sees the author's controls (Delete list, the name edited in place, Sharing's invite and Add AI, the task's X and Due?, and the add field every card shows) and a member one line of who can be asked, at 390 and 1280 px", { skip }, async () => {
  const { srv, session, store } = await page();
  try {
    const signUp = async (email: string, name: string) => {
      let link: Mail | undefined;
      answer(await act(store, deps(), "request sign up", null, { email }, (m) => { link = m; }));
      return answer(await act(store, deps(), "finish sign up", null,
        { "actor id": link!.actorId, "link token": link!.token, email, password: "correct horse staple", "user name": name })).value.sessionTokenDigest as string;
    };
    const bo = await signUp("bo@example.com", "Bo");
    const agent = answer(await act(store, deps(), "make agent", session, { "user name": "Claude" })) as string;
    const key = answer(await act(store, deps(), "issue agent key", session, { agent })) as string;
    const agentSession = (await openAgentSession(store, deps(), key)) as string;
    const A = answer(await act(store, deps(), "make list", agentSession, { name: "Prove List first" })) as string;
    answer(await act(store, deps(), "add task", session, { "list id": A, description: "Milk" }));
    let mail: Mail | undefined;
    answer(await act(store, deps(), "invite", session, { "list id": A, email: "bo@example.com" }, (m) => { mail = m; }));
    answer(await act(store, deps(), "accept", bo, { "invitation token": mail!.token }));
    const dir = process.env.SCREEN_SHOTS;
    const open = (id: string) => `document.getElementById('${id}').matches(':popover-open')`;
    const has = (sel: string) => b.eval<boolean>(`!!document.querySelector(${JSON.stringify(sel)})`);
    for (const [who, cookie] of [["keeper", session], ["member", bo]] as const) {
      await b.send("Network.setCookie", { name: COOKIE, value: cookie, url: srv.url, httpOnly: true, sameSite: "Lax" });
      for (const [w, h] of [[390, 844], [1280, 800]]) {
        await b.size(w, h);
        await b.go(`${srv.url}/lists`); await placed();
        if (!(await b.eval<boolean>(`document.getElementById('open-${A}').open`))) await openCard(A);   // the open list is kept across loads
        await settled();
        // the card: the author's controls where the reader is the author, which the keeper of an agent's list is
        assert.equal(await has(`#name-${A}[contenteditable]`), who === "keeper", `${who} at ${w}: the name edited in place`);
        assert.equal(await has(`#add-${A}`), true, `${who} at ${w}: the add field (add task is a member's)`);
        assert.equal(await has(`#list-${A} [id^=delete-]`), true, `${who} at ${w}: the task's X (delete task is a member's)`);
        assert.equal(await has(`#by-${A}`), who === "member", `${who} at ${w}: Shared by`);
        if (dir) writeFileSync(join(dir, `ae-${who}-${w}-card-dark.png`), await b.shot());
        await b.eval(`document.getElementById('menu-button-${A}').click()`); await b.until(open(`menu-${A}`)); await settled();
        assert.equal(await has(`#delete-${A}`), who === "keeper", `${who} at ${w}: Delete list in the menu`);
        assert.equal(await has(`#only-author-${A}`), who === "member", `${who} at ${w}: the line of who can be asked`);
        if (who === "member") assert.equal(await b.eval(`document.getElementById('only-author-${A}').textContent`), "Only Ana can rename or delete this list.");
        if (dir) writeFileSync(join(dir, `ae-${who}-${w}-menu-dark.png`), await b.shot());
        await b.eval(`document.getElementById('sharing-${A}-go').click()`); await b.until(open(`sharing-${A}`)); await settled();
        assert.equal(await has(`#invite-${A}`), who === "keeper", `${who} at ${w}: Sharing's invite`);
        assert.equal(await has(`#ai-${A}`), who === "keeper", `${who} at ${w}: Sharing's Add AI`);
        if (dir) writeFileSync(join(dir, `ae-${who}-${w}-sharing-dark.png`), await b.shot());
        await b.key("Escape");
      }
    }
  } finally { await b.size(); await srv.close(); }
});

test("(ag) the Assignee control (the Assignee bullet; the assignee comp): the word Assignee where no one is on a task, a circle where one is; a press opens its popover and a name calls its action, by keyboard too; the dates of a list stand in one line; a member's names are greyed on another's task; a person who left a moment before is refused in its own words", { skip }, async () => {
  const { srv, session, store, L, t } = await page();
  try {
    let mail: Mail | undefined;
    const bo = await (async () => {
      answer(await act(store, deps(), "request sign up", null, { email: "bo@example.com" }, (m) => { mail = m; }));
      const s = answer(await act(store, deps(), "finish sign up", null,
        { "actor id": mail!.actorId, "link token": mail!.token, email: "bo@example.com", password: "correct horse staple", "user name": "Bo" })).value.sessionTokenDigest as string;
      answer(await act(store, deps(), "invite", session, { "list id": L, email: "bo@example.com" }, (m) => { mail = m; }));
      answer(await act(store, deps(), "accept", s, { "invitation token": mail!.token }));
      return s;
    })();
    answer(await act(store, deps(), "set due date", session, { "list id": L, "task id": t.milk, "due day": "2026-12-05" }));
    answer(await act(store, deps(), "set due date", session, { "list id": L, "task id": t.bread, "due day": "2026-12-09" }));
    const open = (id: string) => `document.getElementById('${id}').matches(':popover-open')`;
    const items = (task: string) => b.eval<string[]>(`[...document.querySelectorAll('#assignee-pop-${task} [role=menuitemradio]')].map((e) => (e.getAttribute('aria-checked') === 'true' ? '● ' : e.getAttribute('aria-disabled') === 'true' ? '- ' : '○ ') + e.textContent)`);
    const look = async (cookie: string, w: number, h: number) => {
      await b.send("Network.setCookie", { name: COOKIE, value: cookie, url: srv.url, httpOnly: true, sameSite: "Lax" });
      await b.size(w, h);
      await b.go(`${srv.url}/lists`); await placed();
      if (!(await b.eval<boolean>(`document.getElementById('open-${L}').open`))) await openCard(L);
      await settled();
    };
    const press = async (id: string) => { await b.eval(`document.getElementById('${id}').click()`); };
    const pressItem = async (id: string) => { await b.eval(`document.querySelector('#${id} button').click()`); };   // a name's line has the id, its button none
    // the author, nobody on Milk: the word Assignee, its popover Nobody marked, at a phone's width and a desktop's
    for (const [w, h] of [[390, 844], [1280, 800]]) {
      await look(session, w, h);
      assert.equal(await b.eval<string>(`document.getElementById('assignee-${t.milk}').textContent.trim()`), "Assignee");
      assert.equal(await b.eval<string>(`document.getElementById('assignee-${t.milk}').getAttribute('aria-label')`), "Assignee: nobody: Milk");
      await press(`assignee-${t.milk}`); await b.until(open(`assignee-pop-${t.milk}`)); await settled();
      assert.deepEqual(await items(t.milk), ["● Nobody", "○ Ana (you)", "○ Bo"]);
      await pictures(`ag-author-nobody-${w}`);
      await b.key("Escape");
    }
    // the dates of the list stand in one line: the slot is one width on every row, the word's or a circle's
    await look(session, 1280, 800);
    const rightOf = (id: string) => b.eval<number>(`Math.round(document.getElementById('${id}').getBoundingClientRect().right)`);
    const slot = (id: string) => b.eval<number>(`Math.round(document.getElementById('${id}').closest('[data-col=assignee]').getBoundingClientRect().width)`);
    // Bread's Assignee is a circle once Bo is on it: one pick of Bo, by the press of his name
    await press(`assignee-${t.bread}`); await b.until(open(`assignee-pop-${t.bread}`));
    await pressItem(await b.eval<string>(`[...document.querySelectorAll('#assignee-pop-${t.bread} [role=menuitemradio]')].find((e) => /^\\s*Bo\\s*$/.test(e.textContent)).closest('li').id`));
    await b.until(`!!document.getElementById('who-${t.bread}')`, 4000); await settled();
    assert.match(await b.eval<string>(`document.querySelector('#who-${t.bread} .tip').textContent`), /^Bo is on it$/);
    assert.equal(await b.eval<string>(`document.getElementById('assignee-${t.bread}').getAttribute('aria-label')`), "Assignee: Bo: Bread");
    assert.equal(await rightOf(`date-${t.milk}`), await rightOf(`date-${t.bread}`), "the dates stand in one line");
    assert.equal(await slot(`assignee-${t.milk}`), await slot(`assignee-${t.bread}`), "the slot has one width on every row");
    await pictures("ag-author-circle-1280");
    // by keyboard: focus the control, Enter opens it, Tab goes down the names, Enter picks Nobody, which calls unassign
    await focusOn(`assignee-${t.bread}`); await b.key("Enter"); await b.until(open(`assignee-pop-${t.bread}`));
    assert.deepEqual(await items(t.bread), ["○ Nobody", "○ Ana (you)", "● Bo"]);
    await b.eval(`document.querySelector('#assignee-nobody-${t.bread} button').focus()`); await b.key("Enter");
    await b.until(`!document.getElementById('who-${t.bread}')`, 4000); await settled();
    assert.equal(await b.eval<string>(`document.getElementById('assignee-${t.bread}').textContent.trim()`), "Assignee");
    // the author picks themself on an open task: take
    await press(`assignee-${t.milk}`); await b.until(open(`assignee-pop-${t.milk}`));
    const self = await b.eval<string>(`[...document.querySelectorAll('#assignee-pop-${t.milk} [role=menuitemradio]')].find((e) => /\\(you\\)/.test(e.textContent)).closest('li').id`);
    await pressItem(self); await b.until(`!!document.getElementById('who-${t.milk}')`, 4000); await settled();
    assert.match(await b.eval<string>(`document.querySelector('#who-${t.milk} .tip').textContent`), /^Ana is on it$/);
    // a member (Bo) on Ana's task: every name greyed but the marked one, a popover that calls nothing; on an open task, themself
    for (const [w, h] of [[390, 844], [1280, 800]]) {
      await look(bo, w, h);
      await press(`assignee-${t.milk}`); await b.until(open(`assignee-pop-${t.milk}`)); await settled();
      assert.deepEqual(await items(t.milk), ["- Nobody", "● Ana", "- Bo (you)"]);
      await pictures(`ag-member-claimed-${w}`);
      await pressItem(`assignee-nobody-${t.milk}`);                                       // greyed: nothing happens
      assert.equal(await b.eval<boolean>(open(`assignee-pop-${t.milk}`)), true, "a greyed name posts nothing and closes nothing");
      await b.key("Escape");
      await press(`assignee-${t.coffee}`); await b.until(open(`assignee-pop-${t.coffee}`)); await settled();
      assert.deepEqual(await items(t.coffee), ["● Nobody", "- Ana", "○ Bo (you)"]);
      await pictures(`ag-member-open-${w}`);
      await b.key("Escape");
    }
    // the race: the author's popover is open on Coffee; Bo leaves the list; the author picks Bo: App check 22 refuses,
    // in its own words, and the list reads as it is
    await look(session, 1280, 800);
    await press(`assignee-${t.coffee}`); await b.until(open(`assignee-pop-${t.coffee}`));
    answer(await act(store, deps(), "leave list", bo, { "list id": L }));
    const boItem = await b.eval<string>(`[...document.querySelectorAll('#assignee-pop-${t.coffee} [role=menuitemradio]')].find((e) => /^\\s*Bo\\s*$/.test(e.textContent)).closest('li').id`);
    await pressItem(boItem);
    await b.until(`document.getElementById('said-${L}')?.textContent.includes('They are not on this list any more.')`, 4000);
    await settled();
    await pictures("ag-author-left-1280");
  } finally { await b.size(); await srv.close(); }
});

test("(af) the author takes a person off a list, a member leaves it (the Sharing bullet): Remove ends each person's line in the author's Sharing and one press takes the person off, Sharing left open; a member's Sharing has Leave, which asks once first, Cancel taking focus, and one more press leaves", { skip }, async () => {
  const { srv, session, store, L } = await page();
  try {
    let mail: Mail | undefined;
    const signUp = async (email: string, name: string) => {
      answer(await act(store, deps(), "request sign up", null, { email }, (m) => { mail = m; }));
      return answer(await act(store, deps(), "finish sign up", null,
        { "actor id": mail!.actorId, "link token": mail!.token, email, password: "correct horse staple", "user name": name })).value.sessionTokenDigest as string;
    };
    const join_ = async (email: string, name: string) => {
      const s = await signUp(email, name);
      answer(await act(store, deps(), "invite", session, { "list id": L, email }, (m) => { mail = m; }));
      answer(await act(store, deps(), "accept", s, { "invitation token": mail!.token }));
      return s;
    };
    const bo = await join_("bo@example.com", "Bo");
    const cy = await join_("cy@example.com", "Cy");
    const open = (id: string) => `document.getElementById('${id}').matches(':popover-open')`;
    const has = (sel: string) => b.eval<boolean>(`!!document.querySelector(${JSON.stringify(sel)})`);
    const sharing = async (cookie: string, w: number, h: number) => {
      await b.send("Network.setCookie", { name: COOKIE, value: cookie, url: srv.url, httpOnly: true, sameSite: "Lax" });
      await b.size(w, h);
      await b.go(`${srv.url}/lists`); await placed();
      if (!(await b.eval<boolean>(`document.getElementById('open-${L}').open`))) await openCard(L);
      await settled();
      await b.eval(`document.getElementById('sharing-${L}-go').click()`); await b.until(open(`sharing-${L}`)); await settled();
    };
    // the author's Sharing: each of the two people's lines ends in Remove; one press takes Bo off, Sharing stays open
    for (const [w, h] of [[390, 844], [1280, 800]]) {
      await sharing(session, w, h);
      assert.equal(await b.eval<number>(`document.querySelectorAll('#sharing-${L} [id^=remove-person-]').length`), 2, `author at ${w}: a Remove on each person's line`);
      assert.equal(await has(`#leave-${L}`), false, `author at ${w}: no Leave`);
      await pictures(`af-author-${w}-sharing`);
      await b.key("Escape");
    }
    await sharing(session, 1280, 800);
    const boName = await b.eval<string>(`document.querySelector('#sharing-${L} [id^=remove-person-]').closest('li').textContent`);
    assert.match(boName, /Bo|Cy/);
    await b.eval(`document.querySelector('#sharing-${L} [id^=remove-person-]').click()`);
    await b.until(`document.querySelectorAll('#sharing-${L} [id^=remove-person-]').length === 1 && ${open(`sharing-${L}`)}`, 4000);
    await settled();
    await pictures("af-author-removed");
    await b.key("Escape");
    // a member's Sharing: the names and Leave at the reader's own end, no Remove
    for (const [w, h] of [[390, 844], [1280, 800]]) {
      await sharing(cy, w, h);
      assert.equal(await has(`#sharing-${L} [id^=remove-person-]`), false, `member at ${w}: no Remove`);
      assert.equal(await has(`#leave-${L}`), true, `member at ${w}: Leave`);
      await pictures(`af-member-${w}-sharing`);
      await b.key("Escape");
    }
    // Leave asks once first: Cancel takes focus and keeps the list; the confirm's Leave list leaves
    await sharing(cy, 1280, 800);
    await b.eval(`document.getElementById('leave-${L}').click()`);
    await b.until(`document.getElementById('confirm-leave-${L}')`);
    await b.until(`document.activeElement?.id === 'confirm-leave-cancel-${L}'`);
    assert.match(await b.eval<string>(`document.getElementById('confirm-leave-words-${L}').textContent`), /You are on it again only if its author adds you\./);
    await settled();
    await pictures("af-member-leave-confirm");
    await b.key("Enter");
    await b.until(`!document.getElementById('confirm-leave-${L}')`);
    assert.equal(await has(`#list-${L}`), true, "Cancel keeps the list");
    await sharing(cy, 1280, 800);
    await b.eval(`document.getElementById('leave-${L}').click()`);
    await b.until(`document.getElementById('confirm-leave-go-${L}')`);
    await b.eval(`document.getElementById('confirm-leave-go-${L}').click()`);
    await b.until(`!document.getElementById('list-${L}') && !document.getElementById('confirm-leave-${L}')`, 4000);
    void bo;
  } finally { await b.size(); await srv.close(); }
});

/** The call is made with the server holding every post, so no answer comes: the window (`replyWindow`, one second here)
 *  ends it. */
const noAnswerStands = (L: string) => b.until(`!!document.querySelector('#no-answer') && !!document.querySelector('[role=status] [data-check-again]')`, 5000);
/** Every control that makes a call but Check again is off; Check again is on. */
const offButCheckAgain = () => b.eval<boolean>(`(() => {
  const calls = [...document.querySelectorAll("[fx-action] button, [fx-action] input, button[fx-action]")].filter((c) => !c.matches("[data-check-again]"));
  const again = document.querySelector("[data-check-again]");
  return calls.length > 5 && calls.every((c) => c.disabled) && !!again && !again.disabled;
})()`);
const controlsOn = () => b.eval<boolean>(`!document.querySelector("[data-guarded], [data-held], [data-check-again], [fx-action] button:disabled, [fx-action] input:disabled, button[fx-action]:disabled")`);
const statusWords = () => b.eval<string>(`[...document.querySelectorAll('[role=status]')].map((s) => s.querySelector('[data-check-again]') ? s.textContent : '').join('')`);
const WORDS = "No connection. That may not have gone through. Your words are still here. Tap Check again when you are back.Check again";
const offline = (off: boolean) => b.send("Network.emulateNetworkConditions", { offline: off, latency: 0, downloadThroughput: -1, uploadThroughput: -1 });

test("(ah) no answer (Dropped Connection; the settings table's reply window): a call with no answer inside the window says so beside its control, the words typed kept, every other control off and Check again on; the read answers and the message goes and the controls come on; a reply after the window is not drawn; a call that cannot leave the page says it at once", { skip }, async () => {
  const { L, t, srv } = await page({ replyWindow: 1 });
  try {
    await b.send("Network.enable");
    assert.equal(await b.eval(`document.querySelector('meta[name=reply-window]').content`), "1", "the window is the page's, handed to the guard");
    // a server that takes an add task and never answers: the message comes when the window ends
    await focusOn(`add-${L}`); await b.type("Eggs");
    srv.gate.hold = true;
    await b.key("Enter");
    await b.until(`document.querySelector('[data-guarded]')`, 1500);                // the tap turned every control off
    const started = Date.now();
    await noAnswerStands(L);
    assert.ok(Date.now() - started > 500, "not before the window ends");
    assert.equal(await statusWords(), WORDS);
    assert.equal(await b.eval(`document.getElementById('add-${L}').value`), "Eggs", "the words stand in the field");
    assert.ok(await offButCheckAgain(), "every other control is off, Check again is on");
    await settled();
    await pictures("ah-no-answer");
    if (process.env.SCREEN_SHOTS) {                                                  // and in light
      await b.scheme(false); await settled();
      writeFileSync(join(process.env.SCREEN_SHOTS, "ah-no-answer-light.png"), await b.shot());
      await b.scheme(true); await settled();
    }
    // the server answers again: Check again draws the page from its read, the typed words kept
    await b.eval(`document.querySelector('[data-check-again]').click()`);
    await b.until(`!document.querySelector('[data-check-again]')`, 4000);
    await settled();
    assert.ok(await controlsOn(), "the message is gone, the controls are on");
    assert.equal(await b.eval(`document.getElementById('add-${L}').value`), "Eggs", "a redraw keeps the typed words");
    assert.deepEqual(await rowsOf(L), ["Milk", "Bread", "Coffee beans"], "the add never landed");
    // the same with a reply that comes after the window: nothing of it is drawn before Check again
    await focusOn(`add-${L}`);
    await b.key("Enter");
    await noAnswerStands(L);
    srv.gate.release();                                                              // the add lands, its reply comes late
    await new Promise((r) => setTimeout(r, 700));
    assert.deepEqual(await rowsOf(L), ["Milk", "Bread", "Coffee beans"], "a late reply shows nothing");
    assert.equal(await statusWords(), WORDS, "the message stands");
    assert.ok(await offButCheckAgain());
    await b.until(`(() => { const a = document.querySelector('[data-check-again]'); if (a && !a.disabled) a.click(); return document.querySelectorAll('#tasks-${L} li').length === 4 && !document.querySelector('[data-check-again]'); })()`, 6000);
    await settled();
    assert.deepEqual(await rowsOf(L), ["Milk", "Bread", "Coffee beans", "Eggs"]);
    assert.ok(await controlsOn());
    // a call that cannot leave the page at all, with Check again: it meets no answer too while the page is offline
    await offline(true);
    await focusOn(`check-${t.milk}`); await b.key(" ");
    await noAnswerStands(L);
    assert.equal(await statusWords(), WORDS);
    assert.ok(await offButCheckAgain());
    await b.eval(`document.querySelector('[data-check-again]').click()`);
    await b.until(`!document.querySelector('[data-check-again]:disabled') && !document.querySelector('[data-guarded]')`, 5000);
    await new Promise((r) => setTimeout(r, 400));
    assert.equal(await statusWords(), WORDS, "Check again met no answer: the message stays and it takes a tap");
    assert.ok(await offButCheckAgain());
    await offline(false);
    await b.eval(`document.querySelector('[data-check-again]').click()`);
    await b.until(`!document.querySelector('[data-check-again]')`, 5000);
    await settled();
    assert.ok(await controlsOn());
  } finally { await offline(false); srv.gate.release(); await srv.close(); }
});

test("(ai) no answer on a page that has no read: the sign in card says the words alone, with no Check again, and its button is on at once", { skip }, async () => {
  const { srv } = await page({ signedIn: false, replyWindow: 1 });
  try {
    await b.send("Network.enable");
    await b.type("ana@example.com");
    await focusOn("password"); await b.type("battery");
    srv.gate.hold = true;
    await focusOn("signin-go"); await b.key(" ");
    await b.until(`document.getElementById('signin-said').textContent.startsWith('No connection.')`, 5000);
    assert.equal(await b.eval(`document.getElementById('signin-said').textContent`), "No connection. That may not have gone through. Your words are still here.");
    assert.equal(await b.eval(`!document.querySelector('[data-check-again]') && !document.getElementById('signin-go').disabled && !document.getElementById('email').disabled`), true, "no Check again; the controls are on at once");
    assert.equal(await b.eval(`document.getElementById('email').value`), "ana@example.com", "the words typed are kept");
    srv.gate.release();
    await offline(true);
    await b.eval(`document.getElementById('signin-go').click()`);
    await b.until(`document.getElementById('signin-said').textContent.startsWith('No connection.')`, 3000);
    assert.equal(await b.eval(`!document.querySelector('[data-check-again]') && !document.getElementById('signin-go').disabled`), true);
    await offline(false);
    await pictures("ai-signin-no-answer");
  } finally { await offline(false); srv.gate.release(); await srv.close(); }
});

test("(aj) no answer, on a list someone else is on: until Check again has read, the Assignee control's names are off with the other controls, and on again after", { skip }, async () => {
  const { srv, session, store, L, t } = await page({ replyWindow: 1 });
  try {
    let mail: Mail | undefined;
    answer(await act(store, deps(), "request sign up", null, { email: "bo@example.com" }, (m) => { mail = m; }));
    const bo = answer(await act(store, deps(), "finish sign up", null,
      { "actor id": mail!.actorId, "link token": mail!.token, email: "bo@example.com", password: "correct horse staple", "user name": "Bo" })).value.sessionTokenDigest as string;
    answer(await act(store, deps(), "invite", session, { "list id": L, email: "bo@example.com" }, (m) => { mail = m; }));
    answer(await act(store, deps(), "accept", bo, { "invitation token": mail!.token }));
    await b.go(`${srv.url}/lists`); await placed();
    if (!(await b.eval<boolean>(`document.getElementById('open-${L}').open`))) await openCard(L);
    const names = `#assignee-pop-${t.milk} [fx-action] button`;        // the names that call an action: a marked or greyed name calls none
    assert.equal(await b.eval<boolean>(`[...document.querySelectorAll('${names}')].length > 1 && [...document.querySelectorAll('${names}')].every((x) => !x.disabled)`), true, "on, before");
    await focusOn(`add-${L}`); await b.type("Eggs");
    srv.gate.hold = true;
    await b.key("Enter");
    await b.until(`!!document.querySelector('[role=status] [data-check-again]')`, 5000);
    assert.equal(await b.eval<boolean>(`[...document.querySelectorAll('${names}')].every((x) => x.disabled)`), true, "off until Check again has read");
    await b.eval(`document.querySelector('[data-check-again]').click()`);
    await b.until(`!document.querySelector('[data-check-again]')`, 4000);
    await settled();
    assert.equal(await b.eval<boolean>(`[...document.querySelectorAll('${names}')].every((x) => !x.disabled)`), true, "on again");
  } finally { srv.gate.release(); await srv.close(); }
});

test("(ak) a member removes a task and brings it back (the X bullet; Term need permission), at 390 and at 1280; a task's long words end in an ellipsis, whole in the element, and the author edits them to their end at 1280", { skip }, async () => {
  const { srv, session, store, L, t } = await page();
  try {
    let mail: Mail | undefined;
    answer(await act(store, deps(), "request sign up", null, { email: "bo@example.com" }, (m) => { mail = m; }));
    const bo = answer(await act(store, deps(), "finish sign up", null,
      { "actor id": mail!.actorId, "link token": mail!.token, email: "bo@example.com", password: "correct horse staple", "user name": "Bo" })).value.sessionTokenDigest as string;
    answer(await act(store, deps(), "invite", session, { "list id": L, email: "bo@example.com" }, (m) => { mail = m; }));
    answer(await act(store, deps(), "accept", bo, { "invitation token": mail!.token }));
    const long = "a very long title that goes on and on, past the width of any phone or window, and ends with the word LASTWORD";
    const added = answer(await act(store, deps(), "add task", session, { "list id": L, description: long })) as string;
    const has = (id: string) => b.eval<boolean>(`document.getElementById('${id}') !== null`);
    const dir = process.env.SCREEN_SHOTS;
    await b.send("Network.setCookie", { name: COOKIE, value: bo, url: srv.url, httpOnly: true, sameSite: "Lax" });
    for (const [w, h] of [[390, 844], [1280, 800]]) {
      await b.size(w, h);
      await b.go(`${srv.url}/lists`); await placed();
      if (!(await b.eval<boolean>(`document.getElementById('open-${L}').open`))) await openCard(L);
      await settled();
      assert.equal(await has(`delete-${t.milk}`), true, `at ${w}: the member's X`);
      await b.eval(`document.getElementById('delete-${t.milk}').click()`);
      await b.until(`document.getElementById('removed-${t.milk}') !== null`); await settled();
      assert.equal(await has(`words-${t.milk}`), false, `at ${w}: the task is gone from the member's card`);
      if (dir) writeFileSync(join(dir, `ak-member-${w}-removed-dark.png`), await b.shot());
      await b.eval(`document.getElementById('undo-${t.milk}').click()`);
      await b.until(`document.getElementById('words-${t.milk}') !== null`); await settled();
      assert.equal(await has(`removed-${t.milk}`), false, `at ${w}: the toast is gone after Undo`);
      // the long words: at a phone three lines, cut by an ellipsis; on a wide screen the whole title, none cut; the whole text in the element
      const cut = await b.eval<{ lines: number; clipped: boolean; clamp: string; whole: boolean }>(`(() => { const e = document.getElementById('words-${added}'); const cs = getComputedStyle(e);
        return { lines: Math.round(e.getBoundingClientRect().height / parseFloat(cs.lineHeight)), clipped: e.scrollHeight > e.clientHeight + 1, clamp: cs.webkitLineClamp, whole: e.textContent.endsWith('LASTWORD') }; })()`);
      if (w < 768) { assert.equal(cut.clamp, "3", `at ${w}: clamped to three lines`); assert.ok(cut.lines <= 4 && cut.lines >= 3, `at ${w}: three lines, not the old squish: ${cut.lines}`); assert.equal(cut.clipped, true, `at ${w}: the long words are cut`); }
      else { assert.equal(cut.clamp, "none", `at ${w}: no clamp`); assert.equal(cut.clipped, false, `at ${w}: the whole title shows`); }
      assert.equal(cut.whole, true, `at ${w}: the whole text in the element`);
    }
    // the author edits it to its end, at 1280: the caret put at the end, a character typed and Enter saves it; at 390 the title
    // takes three lines (Scott 2027-01-02, line-clamp-3)
    await b.send("Network.setCookie", { name: COOKIE, value: session, url: srv.url, httpOnly: true, sameSite: "Lax" });
    await b.size(1280, 800); await b.go(`${srv.url}/lists`); await placed();
    if (!(await b.eval<boolean>(`document.getElementById('open-${L}').open`))) await openCard(L);
    await settled();
    await focusOn(`words-${added}`);
    await b.eval(`(() => { const e = document.getElementById('words-${added}'); const r = document.createRange(); r.selectNodeContents(e); r.collapse(false); const g = getSelection(); g.removeAllRanges(); g.addRange(r); })()`);
    await b.type("!"); await b.key("Enter"); await settled();
    await b.until(`document.getElementById('words-${added}') && document.getElementById('words-${added}').textContent.endsWith('LASTWORD!')`, 4000);
    if (dir) writeFileSync(join(dir, "ak-author-1280-long-dark.png"), await b.shot());
  } finally { await b.size(); await srv.close(); }
});
