// ai-built: the 1.0 pages' tests (screen.sdd), run on the memory store through the app's actions, as the server
// answers them: a page's address loaded whole, and the page's own requests (FX-Request) for a piece or a call, script
// being required (Scott, 2026-12-06): with script off a page shows only the layout's notice. Each page, each Job of library/apps/todo/index.md the pages carry, the wrapper-div rule, an id on every island
// and every row in it. A person is made through the pages themselves (sign up from the mailed link), as the app's own
// tests make one through its actions; what a browser keeps across a redraw is morph.test.tsx's.
import { test } from "node:test";
import assert from "node:assert/strict";
import { MemoryStore } from "../store/memory.js";
import type { Deps } from "../store/runner.js";
import { act, TABLES, openAppPlace } from "../app/app.js";
import type { Mail } from "../app/host.js";
import { COOKIE, nextFreeName, screen } from "./screen.js";
import { providers, settingsOf } from "../app/provider.js";

let ids = 0;
const deps = (): Deps => ({ clock: () => new Date(Date.UTC(2026, 11, 4, 0, 0, ids)).toISOString(), id: () => `id${++ids}` });
const FX = { "FX-Request": "true" };

/** A fresh app on its own store, the mail it hands the transport kept. */
async function fresh() {
  const store = new MemoryStore();
  for (const t of TABLES) await store.declare(t);
  await openAppPlace(store, deps());
  const sent: { mail: Mail; link: string }[] = [];
  return { store, sent, app: screen({ store, deps, mail: (mail, link) => sent.push({ mail, link }) }) };
}
type App = Awaited<ReturnType<typeof fresh>>;
const cookieOf = (r: Response) => /todo_session=([^;]*)/.exec(r.headers.get("set-cookie") ?? "")?.[1];
/** A request as the page makes it: a form's post is the page's own request (fixi's), but sign out's (`fx: false`). */
const req = (a: App, path: string, { body, session, fx, method }: { body?: Record<string, string>; session?: string; fx?: boolean; method?: string } = {}) =>
  a.app.request(path, {
    method: method ?? (body ? "POST" : "GET"),
    body: body ? new URLSearchParams(body) : undefined,
    headers: { ...(body ? { "content-type": "application/x-www-form-urlencoded" } : {}), ...(session ? { cookie: `${COOKIE}=${session}` } : {}), ...((fx ?? !!body) ? FX : {}) },
  });
/** Where a success sends the browser: the page's own address, FX-Location for the page's request. */
const sentTo = (r: Response) => [r.status, r.headers.get("FX-Location")];
const text = async (r: Response | Promise<Response>) => (await r).text();
/** A person, signed up through the pages from the link the app mails: their session. */
async function person(a: App, email = "ana@example.com", password = "correct horse staple") {
  await req(a, "/signup", { body: { email } });
  const { link } = a.sent.pop()!;
  const u = new URL(link);
  const r = await req(a, "/signup/finish", { body: { a: u.searchParams.get("a")!, t: u.searchParams.get("t")!, e: u.searchParams.get("e")!, password } });
  assert.deepEqual(sentTo(r), [204, "/lists"]);
  return cookieOf(r)!;
}
/** A person with lists, made through the app's actions, as the pages would make them. */
async function withLists(a: App, session: string, lists: [string, string[]][]) {
  const made: Record<string, { id: string; tasks: string[] }> = {};
  for (const [name, tasks] of lists) {
    const id = ((await act(a.store, deps(), "make list", session, { name })) as any).value.answer;
    made[name] = { id, tasks: [] };
    for (const d of tasks) made[name].tasks.push(((await act(a.store, deps(), "add task", session, { "list id": id, description: d })) as any).value.answer);
  }
  return made;
}
const wordsIn = (html: string) => [...html.matchAll(/<(?:a|span) id="words-[^"]*"[^>]*><span[^>]*>([^<]*)</g)].map((m) => m[1]);
const words = (html: string, listId: string) => wordsIn(card(html, listId));
const card = (html: string, listId: string) => new RegExp(`<section id="list-${listId}"[^>]*>(.*?)</section>(?=<section id="list-|<dialog|</section>|$)`, "s").exec(html)?.[1] ?? "";
const said = (html: string, id: string) => new RegExp(`id="${id}" role="status"[^>]*>([^<]*)<`).exec(html)?.[1];

// ---- signed out, and the way in

test("/ goes to sign in for anyone signed out, and to the lists for a signed-in person", async () => {
  const a = await fresh();
  let r = await req(a, "/");
  assert.deepEqual([r.status, r.headers.get("location")], [303, "/signin"]);
  const s = await person(a);
  r = await req(a, "/", { session: s });
  assert.deepEqual([r.status, r.headers.get("location")], [303, "/lists"]);
});

test("the gateway: one card, email, password and its eye, Sign in; the links to reset and sign up; no social buttons", async () => {
  const a = await fresh();
  const html = await text(req(a, "/signin"));
  assert.ok(html.startsWith("<!doctype html>"));
  assert.match(html, /<h1 id="signin-title"[^>]*>Todo<\/h1>/);
  assert.match(html, /<input id="email" name="email" type="email"[^>]*autocomplete="username"/);
  assert.match(html, /<input id="password" name="password" type="password"[^>]*autocomplete="current-password"/);
  assert.match(html, /<button type="button" id="password-eye" data-eye="password" aria-pressed="false"/);
  assert.match(html, /href="\/reset">Forgot password\?<\/a>/);
  assert.match(html, /New here\? <a[^>]*href="\/signup">Sign up<\/a>/);
  assert.doesNotMatch(html, /Google|GitHub|Or continue with/);
  assert.doesNotMatch(html, /<div/);
  assert.doesNotMatch(html, / required/);   // the button stays enabled and the message says what is missing
});

test("signed out, an address of the app shows the gateway, and signing in goes back to it", async () => {
  const a = await fresh();
  const html = await text(req(a, "/lists"));
  assert.match(html, /<h1 id="signin-title"/);
  assert.match(html, /<input type="hidden" name="next" value="\/lists"\/>/);
});

test("Job 6: sign in by email and password; a wrong password and an unknown email say the same; the email stays, the password blanks", async () => {
  const a = await fresh(); await person(a);
  const ok = await req(a, "/signin", { body: { email: "Ana@Example.com", password: "correct horse staple", next: "/lists" } });
  assert.deepEqual(sentTo(ok), [204, "/lists"]);
  assert.ok(cookieOf(ok));
  assert.match(ok.headers.get("set-cookie")!, /HttpOnly/);
  assert.match(ok.headers.get("set-cookie")!, /SameSite=Lax/);
  for (const email of ["ana@example.com", "bob@example.com"]) {
    const r = await req(a, "/signin", { body: { email, password: "battery", next: "/lists" } });
    const html = await r.text();
    assert.equal(r.status, 200);
    assert.ok(html.startsWith('<section id="signin"'));   // the card alone, drawn again in place
    assert.equal(cookieOf(r), undefined);
    assert.equal(said(html, "signin-said"), "Wrong email or password.");
    assert.match(html, new RegExp(`id="email"[^>]*value="${email}"`));
    assert.match(html, /id="password"[^>]*value=""/);
  }
  assert.equal(said(await text(req(a, "/signin", { body: { email: "", password: "" } })), "signin-said"), "Enter your email and password.");
  assert.equal(said(await text(req(a, "/signin", { body: { email: "ana@example.com", password: "" } })), "signin-said"), "Enter your password.");
  // next is a path of this site only
  const away = await req(a, "/signin", { body: { email: "ana@example.com", password: "correct horse staple", next: "//evil.example" } });
  assert.deepEqual(sentTo(away), [204, "/lists"]);
});

test("Job 6: sign up by an email and the link mailed to it; the same words whether or not the email has an account", async () => {
  const a = await fresh();
  const html = await text(req(a, "/signup", { body: { email: "cy@example.com" } }));
  assert.equal(said(html, "signup-said"), "Check your email for a link.");
  assert.equal(a.sent.length, 1);
  assert.match(a.sent[0].link, /^http:\/\/localhost\/signup\/finish\?a=[^&]+&t=[A-Za-z0-9_-]{22}&e=cy%40example.com$/);
  assert.ok(!html.includes(a.sent[0].mail.token));
  const page = await text(req(a, a.sent[0].link.replace("http://localhost", "")));
  assert.match(page, />Set your password</);
  assert.doesNotMatch(page, /id="you"/);   // a page an email link opens stands alone, no menu
  const u = new URL(a.sent[0].link);
  const done = await req(a, "/signup/finish", { body: { a: u.searchParams.get("a")!, t: u.searchParams.get("t")!, e: "cy@example.com", password: "first pass phrase" } });
  assert.deepEqual(sentTo(done), [204, "/lists"]);   // you land signed in on the main page
  const lists = await text(req(a, "/lists", { session: cookieOf(done) }));
  assert.match(lists, /No lists yet/);
  // again for an email with an account: the same words, and no mail
  assert.equal(said(await text(req(a, "/signup", { body: { email: "cy@example.com" } })), "signup-said"), "Check your email for a link.");
  assert.equal(a.sent.length, 1);
  // the link is used: it has expired, and says where to get a new one
  const again = await text(req(a, "/signup/finish", { body: { a: u.searchParams.get("a")!, t: u.searchParams.get("t")!, e: "cy@example.com", password: "another pass phrase" } }));
  assert.match(again, /This link has expired\. <a[^>]*href="\/signup">Get a new one\.<\/a>/);
  assert.equal(said(await text(req(a, "/signup", { body: { email: "not an email" } })), "signup-said"), "Enter an email address, like name@example.com.");
});

test("Job 6: a forgotten password is set again from a mailed link, which signs you in and ends every other session", async () => {
  const a = await fresh(); const old = await person(a, "dee@example.com", "first pass phrase");
  assert.equal(said(await text(req(a, "/reset", { body: { email: "dee@example.com" } })), "reset-said"), "Check your email for a link.");
  assert.equal(said(await text(req(a, "/reset", { body: { email: "nobody@example.com" } })), "reset-said"), "Check your email for a link.");
  assert.equal(a.sent.length, 1);
  const u = new URL(a.sent[0].link);
  assert.equal(u.pathname, "/reset/finish");
  assert.match(await text(req(a, u.pathname + u.search)), />Choose a new password</);
  const r = await req(a, "/reset/finish", { body: { a: u.searchParams.get("a")!, t: u.searchParams.get("t")!, e: "dee@example.com", password: "second pass phrase" } });
  assert.deepEqual(sentTo(r), [204, "/lists"]);
  assert.match(await text(req(a, "/lists", { session: cookieOf(r) })), /id="lists"/);
  assert.match(await text(req(a, "/lists", { session: old })), /id="signin-title"/);   // the old session ended
  const wrong = await text(req(a, "/signin", { body: { email: "dee@example.com", password: "first pass phrase" } }));
  assert.equal(said(wrong, "signin-said"), "Wrong email or password.");
});

test("Job 6: set password refuses a password under 15 characters beside its field, the link unused; 15 are enough", async () => {
  const a = await fresh();
  await req(a, "/signup", { body: { email: "eve@example.com" } });
  const u = new URL(a.sent.pop()!.link);
  const form = { a: u.searchParams.get("a")!, t: u.searchParams.get("t")!, e: "eve@example.com" };
  for (let i = 0; i < 2; i++) {
    const r = await req(a, "/signup/finish", { body: { ...form, password: "fourteen chars" } });
    assert.equal(r.status, 200);
    const html = await r.text();
    assert.equal(said(html, "password-said"), "At least 15 characters.");     // beside its field (App answer 22)
    assert.match(html, /<input id="password"[^>]*value=""[^>]*aria-invalid="true" aria-describedby="password-said"/);
    assert.equal(said(html, "signup-finish-said"), "");                       // nothing beside the button
    assert.doesNotMatch(html, /This link has expired/);
  }
  const done = await req(a, "/signup/finish", { body: { ...form, password: "fifteen chars!!" } });
  assert.deepEqual(sentTo(done), [204, "/lists"]);   // the link was not used by the refusals
  // a reset's new password the same (App answer 23)
  await req(a, "/reset", { body: { email: "eve@example.com" } });
  const v = new URL(a.sent.pop()!.link);
  const short = await text(req(a, "/reset/finish", { body: { a: v.searchParams.get("a")!, t: v.searchParams.get("t")!, e: "eve@example.com", password: "short" } }));
  assert.equal(said(short, "password-said"), "At least 15 characters.");
  assert.match(short, />Choose a new password</);
});

test("the you menu shows the signed-in email, then Your account and Sign out (App check 20)", async () => {
  const a = await fresh(); const s = await person(a, "Fay@Example.com");
  const html = await text(req(a, "/lists", { session: s }));
  const menu = /<menu id="you"[^>]*>(.*?)<\/menu>/s.exec(html)?.[1] ?? "";
  assert.match(menu, /<li id="you-email"[^>]*title="fay@example.com"[^>]*>fay@example.com<\/li>/);
  assert.deepEqual([...menu.matchAll(/id="(you-[a-z]+)"/g)].map((m) => m[1]), ["you-email", "you-account", "you-signout"]);
  // another person's page shows their own email, never this one's
  const other = await text(req(a, "/lists", { session: await person(a, "gus@example.com") }));
  assert.match(other, />gus@example.com<\/li>/);
  assert.doesNotMatch(other, /fay@example.com/);
});

test("sign out ends the session: the cookie is cleared and the session's next page is the gateway", async () => {
  const a = await fresh(); const s = await person(a);
  const r = await req(a, "/signout", { body: {}, session: s, fx: false });   // a plain post: a redirect to the gateway
  assert.deepEqual([r.status, r.headers.get("location")], [303, "/signin"]);
  assert.match(r.headers.get("set-cookie")!, /todo_session=;/);
  assert.match(await text(req(a, "/lists", { session: s })), /id="signin-title"/);
  // the page's own request on an ended session goes to sign in
  const fx = await req(a, "/lists/piece", { session: s, fx: true });
  assert.deepEqual([fx.status, fx.headers.get("FX-Location")], [204, "/signin"]);
});

// ---- signed in: the main page

test("Job 5: the main page shows every list of mine by its name with its open count, each open, its tasks in read list's order", async () => {
  const a = await fresh(); const s = await person(a);
  const L = await withLists(a, s, [["Groceries", ["Milk", "Eggs", "Bread"]], ["Work", ["Invoice"]]]);
  await act(a.store, deps(), "complete", s, { "list id": L.Groceries.id, "task id": L.Groceries.tasks[2] });
  const html = await text(req(a, "/lists", { session: s }));
  assert.match(html, /<header[^>]*><h1[^>]*>Todo<\/h1>/);
  assert.match(html, /id="new-list"/);
  assert.match(html, /<button id="you-button" popovertarget="you"/);           // the you menu: the browser's popover
  assert.match(html, /<menu id="you" popover="auto"/);
  for (const [name, { id }] of Object.entries(L)) {
    assert.match(html, new RegExp(`<section id="list-${id}" data-list="${id}" aria-labelledby="name-${id}"`));
    assert.match(html, new RegExp(`<details id="open-${id}" open=""`));
    assert.match(html, new RegExp(`<h2 id="name-${id}"[^>]*>${name}</h2>`));
    // the add field at the card's foot says New task…, and its label names the list (comp rule 0)
    assert.match(html, new RegExp(`id="add-${id}" name="description"[^>]*placeholder="New task…"[^>]*aria-label="New task in ${name}"`));
    assert.doesNotMatch(html, new RegExp(`id="jump-${id}"`));                    // no + at the card's top right (comp rule 9)
    assert.match(html, new RegExp(`<button id="menu-button-${id}" popovertarget="menu-${id}"`));
    assert.match(html, new RegExp(`<menu id="menu-${id}" popover="auto"`));     // ⋯: Rename, Sharing, Completed, Delete
    assert.deepEqual([...card(html, id).matchAll(/<li><a id="[^"]*" class="[^"]*"[^>]*>([A-Za-z]+)<\/a>/g)].map((m) => m[1]), ["Rename", "Sharing", "Completed", "Delete"]);
    assert.doesNotMatch(card(html, id), /id="people-/);                         // a list not shared shows no circle (comp rule 4)
  }
  // the progress circle holds the open count, and no badge follows the name (comp rule 13)
  assert.match(html, new RegExp(`id="count-${L.Groceries.id}" role="img" aria-label="2 open"[^>]*>.*?<span aria-hidden="true">2</span></span>`));
  assert.match(html, new RegExp(`id="count-${L.Work.id}" role="img" aria-label="1 open"[^>]*>.*?<span aria-hidden="true">1</span></span>`));
  assert.deepEqual(words(html, L.Groceries.id), ["Milk", "Eggs", "Bread"]);
  assert.match(card(html, L.Groceries.id), /<span class="line-through text-muted-foreground">Bread<\/span>/);
  assert.match(card(html, L.Groceries.id), /stroke-dasharray="25\.13 75\.40"/);   // the ring a third full: one of three done
  assert.doesNotMatch(html, /react/i);
  assert.doesNotMatch(html, /why=/);
  assert.match(html, /<link rel="manifest" href="\/manifest.webmanifest"\/>/);
});

test("Job 5: another person's lists are not on my page; a list's own address opens the page at it", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com");
  const L = await withLists(a, ana, [["Groceries", []]]);
  assert.doesNotMatch(await text(req(a, "/lists", { session: bo })), /Groceries/);
  const r = await req(a, `/lists/${L.Groceries.id}`, { session: ana });
  assert.deepEqual([r.status, r.headers.get("location")], [303, `/lists#list-${L.Groceries.id}`]);
});

test("New list: a blank name takes the next free letter, and the new list's add field takes focus", async () => {
  assert.equal(nextFreeName([]), "List A");
  assert.equal(nextFreeName(["List A", "Groceries"]), "List B");
  assert.equal(nextFreeName([...Array(26)].map((_, i) => `List ${String.fromCharCode(65 + i)}`)), "List AA");
  const a = await fresh(); const s = await person(a);
  const first = await text(req(a, "/lists", { body: {}, session: s }));
  assert.ok(first.startsWith('<section id="lists"'));   // the lists piece, drawn again in place
  assert.match(first, />List A<\/h2>/);
  assert.match(first, /id="add-[^"]*"[^>]*autofocus=""/);
  const piece = await text(req(a, "/lists", { body: {}, session: s }));
  assert.match(piece, />List B<\/h2>/);
  // the page's address that names the field draws it focused, and names no fragment (a browser skips autofocus then)
  const id = /id="add-([^"]*)"[^>]*autofocus=""/.exec(piece)![1];
  assert.match(await text(req(a, `/lists?focus=add-${id}`, { session: s })), new RegExp(`id="add-${id}"[^>]*autofocus=""`));
});

test("Rename: the menu's link opens the name for editing; Save renames; a blank name takes the next free letter", async () => {
  const a = await fresh(); const s = await person(a);
  const L = await withLists(a, s, [["Groceries", ["Milk"]]]); const id = L.Groceries.id;
  const form = await text(req(a, `/lists/${id}/card?rename=${id}`, { session: s, fx: true }));
  assert.ok(form.startsWith(`<section id="list-${id}"`));
  assert.match(form, new RegExp(`<input id="name-input-${id}" name="name"[^>]*value="Groceries" autofocus=""`));
  const whole = await req(a, `/lists/${id}/card?rename=${id}`, { session: s });   // the card's address, opened whole
  assert.equal(whole.headers.get("location"), `/lists?rename=${id}`);
  assert.match(await text(req(a, `/lists?rename=${id}`, { session: s })), new RegExp(`id="rename-${id}"`));
  const renamed = await text(req(a, `/lists/${id}/rename`, { body: { name: "Shop" }, session: s, fx: true }));
  assert.match(renamed, />Shop<\/h2>/);
  assert.match(await text(req(a, `/lists/${id}/rename`, { body: { name: " " }, session: s, fx: true })), />List A<\/h2>/);
});

test("Delete list asks first, the server's confirm open over the lists made inert; Cancel and Delete list", async () => {
  const a = await fresh(); const s = await person(a);
  const L = await withLists(a, s, [["Groceries", ["Milk"]], ["Work", []]]); const id = L.Groceries.id;
  const html = await text(req(a, `/lists?confirm=${id}`, { session: s }));
  assert.match(html, new RegExp(`<dialog id="confirm-${id}" open=""`));
  assert.match(html, />Delete Groceries\?</);
  assert.match(html, new RegExp(`id="confirm-cancel-${id}"[^>]*autofocus=""`));
  assert.match(html, new RegExp(`<section id="list-${id}"[^>]*inert=""`));
  assert.match(html, new RegExp(`<section id="list-${L.Work.id}"[^>]*inert=""`));
  const gone = await text(req(a, `/lists/${id}/delete`, { body: {}, session: s }));
  assert.ok(gone.startsWith('<section id="lists"'));
  assert.doesNotMatch(gone, /Groceries|<dialog/);
  const after = await text(req(a, "/lists", { session: s }));
  assert.doesNotMatch(after, /Groceries/);
  assert.doesNotMatch(after, /<dialog/);
  assert.match(await text(req(a, `/lists/${L.Work.id}/delete`, { body: {}, session: s, fx: true })), /No lists yet/);
});

// ---- a list's tasks

test("add: the card read again after the commit, the add field empty and holding focus for the next", async () => {
  const a = await fresh(); const s = await person(a);
  const L = await withLists(a, s, [["Groceries", ["Milk"]]]); const id = L.Groceries.id;
  const piece = await text(req(a, `/lists/${id}/tasks`, { body: { description: "Eggs" }, session: s, fx: true }));
  assert.ok(piece.startsWith(`<section id="list-${id}"`));
  assert.doesNotMatch(piece, /<html/);
  assert.deepEqual(wordsIn(piece), ["Milk", "Eggs"]);
  assert.match(piece, new RegExp(`id="add-${id}"[^>]*autofocus=""`));
  assert.match(piece, /aria-label="2 open"/);
  assert.equal(said(await text(req(a, `/lists/${id}/tasks`, { body: { description: " " }, session: s, fx: true })), `said-${id}`),
               "A task needs a few words, and no more than the cap. Write it again.");
});

test("Job 3: a check crosses a task out and a second check says Task already completed; reopen unchecks it", async () => {
  const a = await fresh(); const s = await person(a);
  const L = await withLists(a, s, [["Groceries", ["Milk", "Eggs"]]]); const id = L.Groceries.id; const milk = L.Groceries.tasks[0];
  const done = await text(req(a, `/tasks/${milk}/complete?list=${id}`, { body: {}, session: s, fx: true }));
  assert.match(done, new RegExp(`id="check-${milk}" role="checkbox" aria-checked="true" aria-label="Reopen: Milk"`));
  assert.match(done, /<span class="line-through text-muted-foreground">Milk<\/span>/);
  assert.match(done, /aria-label="1 open"/);
  const again = await text(req(a, `/tasks/${milk}/complete?list=${id}`, { body: {}, session: s, fx: true }));
  assert.equal(said(again, `said-${id}`), "Task already completed");
  const open = await text(req(a, `/tasks/${milk}/reopen?list=${id}`, { body: {}, session: s, fx: true }));
  assert.match(open, new RegExp(`id="check-${milk}" role="checkbox" aria-checked="false" aria-label="Complete: Milk"`));
  assert.equal(said(await text(req(a, `/tasks/${milk}/reopen?list=${id}`, { body: {}, session: s })), `said-${id}`), "Task already open");
  // the page's address that names the refusal draws it on the list that met it
  assert.equal(said(await text(req(a, `/lists?said=notDone&on=${id}`, { session: s })), `said-${id}`), "Task already open");
});

test("Job 1: the X removes at once; its reply alone shows Task removed. and Undo, which brings it back in its place", async () => {
  const a = await fresh(); const s = await person(a);
  const L = await withLists(a, s, [["Groceries", ["Milk", "Eggs", "Bread"]]]); const id = L.Groceries.id; const eggs = L.Groceries.tasks[1];
  const gone = await text(req(a, `/tasks/${eggs}/delete?list=${id}`, { body: {}, session: s, fx: true }));
  assert.doesNotMatch(gone, new RegExp(`id="task-${eggs}"`));
  assert.match(gone, new RegExp(`<form id="removed-${eggs}"[^>]*action="/tasks/${eggs}/restore\\?list=${id}"`));
  assert.match(gone, /<span role="status">Task removed\.<\/span>/);
  assert.match(gone, new RegExp(`<button id="undo-${eggs}"[^>]*autofocus="">Undo</button>`));
  // the next action's reply leaves it out, with no clock
  const next = await text(req(a, `/tasks/${L.Groceries.tasks[0]}/complete?list=${id}`, { body: {}, session: s, fx: true }));
  assert.doesNotMatch(next, /removed-/);
  // the page's address that names the removed task draws its Undo (Contact Layer Operation 87)
  await req(a, `/tasks/${L.Groceries.tasks[2]}/delete?list=${id}`, { body: {}, session: s });
  assert.match(await text(req(a, `/lists?removed=${L.Groceries.tasks[2]}`, { session: s })), new RegExp(`id="undo-${L.Groceries.tasks[2]}"`));
  const back = await text(req(a, `/tasks/${eggs}/restore?list=${id}`, { body: {}, session: s, fx: true }));
  assert.deepEqual(wordsIn(back), ["Milk", "Eggs"]);
  assert.match(back, new RegExp(`id="check-${eggs}"[^>]*autofocus=""`));
  assert.equal(said(await text(req(a, `/tasks/${eggs}/restore?list=${id}`, { body: {}, session: s, fx: true })), `said-${id}`),
               "That task is already back.");
});

test("edit: the words open the task and its note for editing; Save changes both; a blank note leaves none", async () => {
  const a = await fresh(); const s = await person(a);
  const L = await withLists(a, s, [["Groceries", ["Milk"]]]); const id = L.Groceries.id; const milk = L.Groceries.tasks[0];
  const html = await text(req(a, "/lists", { session: s }));
  assert.match(html, new RegExp(`<a id="words-${milk}" href="/lists\\?edit=${milk}" aria-label="Edit: Milk"`));
  const form = await text(req(a, `/lists/${id}/card?edit=${milk}`, { session: s, fx: true }));
  assert.match(form, new RegExp(`<input id="edit-words-${milk}" name="description"[^>]*value="Milk" autofocus=""`));
  assert.match(form, new RegExp(`<input id="edit-note-${milk}" name="note"[^>]*value=""`));
  const saved = await text(req(a, `/tasks/${milk}/edit?list=${id}`, { body: { description: "Oat milk", note: "the big carton" }, session: s, fx: true }));
  assert.match(saved, new RegExp(`<span class="">Oat milk</span><span id="note-${milk}" class="block text-sm text-muted-foreground">the big carton</span>`));
  assert.match(saved, new RegExp(`id="check-${milk}"[^>]*autofocus=""`));
  const cleared = await text(req(a, `/tasks/${milk}/edit?list=${id}`, { body: { description: "Oat milk", note: "" }, session: s, fx: true }));
  assert.doesNotMatch(cleared, /note-/);
  const blank = await text(req(a, `/tasks/${milk}/edit?list=${id}`, { body: { description: "", note: "" }, session: s, fx: true }));
  assert.match(blank, new RegExp(`id="edit-${milk}"`));   // the form stays open with what happened
  assert.equal(said(blank, `said-${id}`), "A task needs a few words, and no more than the cap. Write it again.");
});

test("Job 4: another person's calls on my list are refused, and say so; my list is unchanged", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com");
  const L = await withLists(a, ana, [["Groceries", ["Milk"]]]); const id = L.Groceries.id; const milk = L.Groceries.tasks[0];
  for (const [path, body] of [[`/lists/${id}/tasks`, { description: "Eggs" }], [`/tasks/${milk}/complete?list=${id}`, {}],
                              [`/tasks/${milk}/delete?list=${id}`, {}], [`/tasks/${milk}/edit?list=${id}`, { description: "x", note: "" }]] as const) {
    const html = await text(req(a, path, { body: body as Record<string, string>, session: bo, fx: true }));
    assert.equal(said(html, "lists-said"), "That list is not there. Go back to your lists.", path);
  }
  for (const path of [`/lists/${id}/rename`, `/lists/${id}/delete`])
    assert.equal(said(await text(req(a, path, { body: { name: "x" }, session: bo, fx: true })), "lists-said"),
                 path.endsWith("rename") ? "That list is not there. Go back to your lists." : "That list is not yours. Your lists are below.");
  const mine = await text(req(a, "/lists", { session: ana }));
  assert.deepEqual(words(mine, id), ["Milk"]);
  assert.match(mine, />Groceries<\/h2>/);
});

test("ids on every island and every row in it, built from the record, the same on every render", async () => {
  const a = await fresh(); const s = await person(a);
  const L = await withLists(a, s, [["Groceries", ["Milk"]]]); const id = L.Groceries.id; const milk = L.Groceries.tasks[0];
  const one = await text(req(a, "/lists", { session: s }));
  for (const x of ["lists", `list-${id}`, `open-${id}`, `menu-${id}`, `add-${id}`, `count-${id}`, `tasks-${id}`, `task-${milk}`,
                   `check-${milk}`, `words-${milk}`, `delete-${milk}`])
    assert.match(one, new RegExp(`id="${x}"`), x);
  assert.equal(await text(req(a, "/lists", { session: s })), one);
});

test("an address the app does not know: a page in the app's look, with the way back to the lists", async () => {
  const a = await fresh();
  const r = await req(a, "/no/such/page");
  const html = await r.text();
  assert.equal(r.status, 404);
  assert.ok(html.startsWith("<!doctype html>"));
  assert.match(html, /<link rel="stylesheet" href="\/screen.css"\/>/);
  assert.match(html, />That page is not here</);
  assert.match(html, /<a id="lost-back"[^>]*href="\/lists"[^>]*>Back to your lists<\/a>/);
});

test("JavaScript is required: the layout of every page, and of the not-found screen, carries the notice for script off", async () => {
  const a = await fresh(); const s = await person(a);
  await req(a, "/signup", { body: { email: "hal@example.com" } });
  const u = new URL(a.sent.pop()!.link);
  for (const [path, session] of [["/signin", undefined], ["/signup", undefined], ["/reset", undefined], [u.pathname + u.search, undefined],
                                 ["/lists", s], ["/no/such/page", undefined]] as const) {
    const html = await text(req(a, path, { session }));
    assert.match(html, /<noscript><style>body > :not\(noscript\) \{ display: none !important; \}<\/style><\/noscript>/, path);
    assert.match(html, /<body[^>]*><noscript><p id="script-notice"[^>]*>Javascript Required<\/p><\/noscript>/, path);
    assert.equal(html.match(/<noscript>/g)?.length, 2, path);
  }
  // a piece the page asks for carries none: the page it is drawn into has it
  assert.doesNotMatch(await text(req(a, "/lists/piece", { session: s, fx: true })), /noscript/);
});

test("the layout of every page carries one meta description, the app's own sentence (screen.sdd, the layout)", async () => {
  const a = await fresh(); const s = await person(a);
  for (const [path, session] of [["/signin", undefined], ["/signup", undefined], ["/reset", undefined], ["/lists", s],
                                 ["/no/such/page", undefined]] as const) {
    const html = await text(req(a, path, { session }));
    assert.equal(html.match(/<meta name="description" content="Your own to-do lists: add tasks, put them in your order and check them off\."\/>/g)?.length, 1, path);
  }
  // a piece the page asks for carries none: the page it is drawn into has it
  assert.doesNotMatch(await text(req(a, "/lists/piece", { session: s, fx: true })), /name="description"/);
});

test("the emailed link opens one page, and a reply to a signed-out form is its card alone, never the page again (screen.sdd)", async () => {
  const a = await fresh();
  for (const kind of ["signup", "reset"] as const) {
    if (kind === "reset") await person(a, "fay@example.com");
    await req(a, `/${kind}`, { body: { email: "fay@example.com" } });
    const u = new URL(a.sent.pop()!.link);
    const title = kind === "signup" ? "Set your password" : "Choose a new password";
    const page = await req(a, u.pathname + u.search);
    assert.equal(page.status, 200);   // the link's address answers the form itself, no redirect between
    const html = await page.text();
    assert.equal(html.match(/<main/g)?.length, 1, kind);
    assert.equal(html.match(/<h1/g)?.length, 1, kind);
    assert.equal(html.match(new RegExp(`>${title}<`, "g"))?.length, 1, kind);
    // each refusal redraws the one card in place: no layout, no main, one title
    const form = { a: u.searchParams.get("a")!, t: u.searchParams.get("t")!, e: "fay@example.com" };
    for (const password of ["", "fourteen chars"]) {
      const piece = await text(req(a, `/${kind}/finish`, { body: { ...form, password } }));
      assert.ok(piece.startsWith(`<section id="${kind}-finish"`), `${kind} ${JSON.stringify(password)}`);
      assert.doesNotMatch(piece, /<main|<html|<title/);
      assert.equal(piece.match(/<h1/g)?.length, 1);
    }
    const spent = await text(req(a, `/${kind}/finish`, { body: { ...form, t: "not the token" + "x".repeat(9), password: "fifteen chars!!" } }));
    assert.ok(spent.startsWith(`<section id="${kind}-finish"`));
    assert.match(spent, /This link has expired/);
  }
  for (const [path, body] of [["/signin", { email: "fay@example.com", password: "wrong" }], ["/signup", { email: "" }], ["/reset", { email: "gus@example.com" }]] as const) {
    const piece = await text(req(a, path, { body }));
    assert.ok(piece.startsWith(`<section id="${path.slice(1)}"`), path);
    assert.doesNotMatch(piece, /<main/, path);
  }
});

// ---- Shared Todo's sharing (library/apps/shared-todo/index.md at b302aa49; units `build: sharing reaches staging` and
// `build: the live app takes sharing`), the list card to assets/design/list-card-comp.md

/** The author's invite through Sharing's form: the warned tap of Send invite, which shows the confirm step and calls
 *  nothing, then the step's Send invite; the lists piece's reply and the link the transport got. */
async function inviteBy(a: App, session: string, listId: string, email: string) {
  const step = await text(req(a, `/lists/piece?${new URLSearchParams({ invitecheck: listId, sharing: listId, email })}`, { session, fx: true }));
  const before = a.sent.length;
  if (email.trim()) assert.match(step, new RegExp(`<dialog id="invite-confirm-${listId}" open=""`));
  assert.equal(a.sent.length, before);                                           // the warned tap calls nothing
  const html = await text(req(a, `/lists/${listId}/invite`, { body: { email }, session }));
  return { html, step, link: a.sent.length ? new URL(a.sent.pop()!.link) : undefined };
}

test("Job 7: the author invites by email from the list's menu; a new address joins from the link and sees the list, shared by its author", async () => {
  const a = await fresh(); const ana = await person(a);
  const L = await withLists(a, ana, [["Groceries", ["Milk", "Eggs"]]]); const id = L.Groceries.id;
  // the menu holds Sharing for the author; it opens Sharing in the card: the email field, the warning and Send invite
  const page = await text(req(a, "/lists", { session: ana }));
  assert.match(card(page, id), new RegExp(`id="sharing-${id}-go"[^>]*>Sharing</a>`));
  const opened = await text(req(a, `/lists/${id}/card?sharing=${id}`, { session: ana, fx: true }));
  assert.match(opened, new RegExp(`<section id="sharing-${id}" aria-label="Sharing"`));
  assert.match(opened, /<input id="invite-email-[^"]*" name="email" type="email"/);
  assert.match(opened, new RegExp(`id="invite-warning-${id}"[^>]*>An invitation email can&#39;t be unsent\.`));   // Contact Layer Check 8
  // a blank email shows no confirm step and says what is missing
  const blank = await text(req(a, `/lists/piece?invitecheck=${id}&sharing=${id}&email=`, { session: ana, fx: true }));
  assert.doesNotMatch(blank, /<dialog id="invite-confirm-/);
  assert.equal(said(blank, `invite-said-${id}`), "Enter an email address, like name@example.com.");
  // the confirm step's Cancel keeps the email and puts focus back on Send invite (Contact Layer Operation 46, 91)
  const { step } = await inviteBy(a, ana, id, "not an email");
  assert.match(step, /An invitation email can&#39;t be unsent/);
  const back = /id="invite-confirm-cancel-[^"]*"[^>]*fx-action="([^"]*)"/.exec(step)![1].replace(/&amp;/g, "&");
  const cancelled = await text(req(a, back, { session: ana, fx: true }));
  assert.doesNotMatch(cancelled, /<dialog/);
  assert.match(cancelled, new RegExp(`id="invite-email-${id}"[^>]*value="not an email"`));
  assert.match(cancelled, new RegExp(`id="invite-send-${id}"[^>]*autofocus=""`));
  // a bad address, sent from the step, is said beside the field, the email kept; a good one shows its dashed circle
  // and its line in Sharing, and no line says it was sent (comp rule 6)
  const bad = (await inviteBy(a, ana, id, "not an email")).html;
  assert.equal(said(bad, `invite-said-${id}`), "Enter an email address, like name@example.com.");
  const { html, link } = await inviteBy(a, ana, id, "Bea@Example.com");
  assert.doesNotMatch(html, /Invitation sent/);
  assert.match(card(html, id), /<li id="invitation-[^"]*"[^>]*>.*?bea@example\.com <span class="text-muted-foreground">· invited<\/span>/s);
  assert.match(card(html, id), new RegExp(`id="people-${id}"[^>]*aria-label="Sharing: bea@example.com, invited"`));
  assert.match(card(html, id), /border-dashed[^"]*"[^>]*>B</);
  assert.ok(!html.includes(link!.searchParams.get("t")!), "the link is never in the page (App answer 6)");
  assert.equal(link!.pathname, "/join");                                  // no person holds the email: the invite minted one
  // the link opens one page: Join a shared list, a password field and Join
  const join = await text(req(a, link!.pathname + link!.search));
  assert.match(join, /<h1 id="join-title"[^>]*>Join a shared list<\/h1>/);
  assert.match(join, /Set a password to join, for bea@example\.com\./);
  const body = { a: link!.searchParams.get("a")!, t: link!.searchParams.get("t")!, e: link!.searchParams.get("e")! };
  assert.match(await text(req(a, "/join", { body: { ...body, password: "short" } })), /id="password-said" role="status"[^>]*>At least 15 characters\./);
  const r = await req(a, "/join", { body: { ...body, password: "bea's long pass phrase" } });
  assert.deepEqual(sentTo(r), [204, "/lists"]);
  const bea = cookieOf(r)!;
  const hers = await text(req(a, "/lists", { session: bea }));
  assert.deepEqual(words(hers, id), ["Milk", "Eggs"]);
  assert.match(card(hers, id), /id="by-[^"]*"[^>]*>Shared by ana@example\.com</);
  // a member sees no author control: no menu, no add field, no edit link, no X; the author's circle opens Sharing,
  // the names alone (comp rules 5, 8)
  assert.doesNotMatch(card(hers, id), /id="menu-|id="add-|<a id="words-|id="delete-/);
  assert.match(card(hers, id), new RegExp(`id="people-${id}"[^>]*aria-label="Sharing: ana@example.com"`));
  const herSharing = card(await text(req(a, `/lists/${id}/card?sharing=${id}`, { session: bea, fx: true })), id);
  assert.match(herSharing, />ana@example\.com</);
  assert.doesNotMatch(herSharing, /id="invite-|id="cancel-|invited/);
  // the author now reads bea on the list: a solid circle in place of the dashed one
  const now = card(await text(req(a, "/lists", { session: ana })), id);
  assert.match(now, new RegExp(`id="people-${id}"[^>]*aria-label="Sharing: bea@example.com"`));
  assert.doesNotMatch(now, /border-dashed/);
  // the link is one-use: a second Join says it has expired or was used
  assert.match(await text(req(a, "/join", { body: { ...body, password: "bea's long pass phrase" } })), /This invitation has expired or was already used\./);
});

test("Job 7: an address that holds an account opens accept or decline, signed in; signed out the gateway returns to it", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com"); const cy = await person(a, "cy@example.com");
  const L = await withLists(a, ana, [["Groceries", ["Milk"]]]); const id = L.Groceries.id;
  const toBo = (await inviteBy(a, ana, id, "bo@example.com")).link!;
  const toCy = (await inviteBy(a, ana, id, "cy@example.com")).link!;
  assert.equal(toBo.pathname, "/invite");
  // signed out, the link's page is the gateway, returning to it
  assert.match(await text(req(a, toBo.pathname + toBo.search)), new RegExp(`name="next" value="/invite\\?t=${toBo.searchParams.get("t")}"`));
  const page = await text(req(a, toBo.pathname + toBo.search, { session: bo }));
  assert.match(page, /id="invited-accept"[^>]*>Accept</);
  assert.match(page, /id="invited-decline"[^>]*>Decline</);
  assert.deepEqual(sentTo(await req(a, "/invite/accept", { body: { t: toBo.searchParams.get("t")! }, session: bo })), [204, "/lists"]);
  assert.deepEqual(words(await text(req(a, "/lists", { session: bo })), id), ["Milk"]);
  // a decline says so, and the list stays off the decliner's lists; the link answered once says so after
  assert.match(await text(req(a, "/invite/decline", { body: { t: toCy.searchParams.get("t")! }, session: cy })), /You declined\. The list stays off your lists\./);
  assert.doesNotMatch(await text(req(a, "/lists", { session: cy })), new RegExp(`id="list-${id}"`));
  assert.equal(said(await text(req(a, "/invite/accept", { body: { t: toCy.searchParams.get("t")! }, session: cy })), "invited-said"),
               "This invitation has expired or was already answered.");
});

test("Job 2 and 3 on the page: a member claims and unclaims; the author unclaims; the first check-off shows its completer's circle", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com");
  const L = await withLists(a, ana, [["Groceries", ["Milk"]]]); const id = L.Groceries.id; const milk = L.Groceries.tasks[0];
  const t = (await inviteBy(a, ana, id, "bo@example.com")).link!.searchParams.get("t")!;
  await req(a, "/invite/accept", { body: { t }, session: bo });
  assert.match(card(await text(req(a, "/lists", { session: bo })), id), new RegExp(`id="claim-${milk}"[^>]*>\\s*Claim`));
  let html = await text(req(a, `/tasks/${milk}/claim?list=${id}`, { body: {}, session: bo }));
  // the person on it is a circle on the row, the sentence its words (comp rule 7); bo, on it, sees Unclaim
  assert.match(html, new RegExp(`id="who-${milk}" tabindex="0" role="img" aria-label="bo@example\\.com is on it"`));
  assert.match(html, new RegExp(`id="unclaim-${milk}"[^>]*>\\s*Unclaim`));
  html = await text(req(a, `/tasks/${milk}/unclaim?list=${id}`, { body: {}, session: bo }));
  assert.match(html, new RegExp(`id="claim-${milk}"`));
  await req(a, `/tasks/${milk}/claim?list=${id}`, { body: {}, session: bo });
  // the author sees who holds it and Unclaim; a second claim says someone is on it
  html = await text(req(a, "/lists", { session: ana }));
  assert.match(card(html, id), new RegExp(`id="unclaim-${milk}"`));
  assert.equal(said(await text(req(a, `/tasks/${milk}/claim?list=${id}`, { body: {}, session: ana })), `said-${id}`), "Someone is already on that task.");
  html = await text(req(a, `/tasks/${milk}/unclaim?list=${id}`, { body: {}, session: ana }));
  assert.match(html, new RegExp(`id="claim-${milk}"`));
  assert.doesNotMatch(html, new RegExp(`id="who-${milk}"`));
  // bo checks it off first; ana's check-off says it is done already, and both see bo as its completer
  await req(a, `/tasks/${milk}/complete?list=${id}`, { body: {}, session: bo });
  assert.equal(said(await text(req(a, `/tasks/${milk}/complete?list=${id}`, { body: {}, session: ana })), `said-${id}`), "Task already completed");
  for (const who of [ana, bo])
    assert.match(card(await text(req(a, "/lists", { session: who })), id), new RegExp(`id="who-${milk}"[^>]*aria-label="Done by bo@example\\.com"`));
});

test("the list card: a member sees no button on another's claimed task; more than three circles show three and +N; Cancel withdraws an invitation (comp rules 3, 10, 11)", async () => {
  const a = await fresh(); const ana = await person(a);
  const L = await withLists(a, ana, [["Groceries", ["Milk", "Eggs"]]]); const id = L.Groceries.id; const [milk, eggs] = L.Groceries.tasks;
  const bo = await person(a, "bo@example.com"); const cy = await person(a, "cy@example.com");
  for (const [who, email] of [[bo, "bo@example.com"], [cy, "cy@example.com"]] as const)
    await req(a, "/invite/accept", { body: { t: (await inviteBy(a, ana, id, email)).link!.searchParams.get("t")! }, session: who });
  await req(a, `/tasks/${milk}/claim?list=${id}`, { body: {}, session: bo });
  const cys = card(await text(req(a, "/lists", { session: cy })), id);
  assert.doesNotMatch(cys, new RegExp(`id="(claim|unclaim)-${milk}"`));         // bo's claim: no button for cy
  assert.match(cys, new RegExp(`id="claim-${eggs}"`));
  // cy's circles: ana and bo, not cy herself
  assert.match(cys, new RegExp(`id="people-${id}"[^>]*aria-label="Sharing: ana@example.com, bo@example.com"`));
  // two more invited: ana reads bo, cy and two dashed, so three circles and +1
  await inviteBy(a, ana, id, "dee@example.com");
  const { html } = await inviteBy(a, ana, id, "eve@example.com");
  const anas = card(html, id);
  const people = new RegExp(`<a id="people-${id}"[^>]*>(.*?)</a>`, "s").exec(anas)![1];
  assert.equal(people.match(/rounded-full border-2/g)?.length, 3);
  assert.match(people, />\+1</);
  // Cancel beside dee's invitation withdraws it: its line and circle go, and its link answers as an answered one
  const dee = /<li id="invitation-([^"]*)"[^>]*>.*?dee@example\.com/s.exec(anas)![1];
  const after = await text(req(a, `/invitations/${dee}/cancel?list=${id}`, { body: {}, session: ana }));
  assert.doesNotMatch(after, /dee@example\.com/);
  assert.match(after, new RegExp(`<section id="sharing-${id}"`));                // Sharing stays open
  // a member's cancel is refused (App permission 1), and so is a second one (Invitation's already-resolved)
  assert.equal(said(await text(req(a, `/invitations/${dee}/cancel?list=${id}`, { body: {}, session: ana })), `said-${id}`),
               "This invitation has expired or was already answered.");
});

// ---- the social sign-in and account module: provider buttons, the provider's answer, your account

/** A fresh app whose deployment has settings for the given providers and a stand-in for GitHub's answers. */
async function freshWith(env: Record<string, string>, github: unknown = { token: { access_token: "at" }, user: { id: 7, name: "Dee", login: "dee" },
    emails: [{ email: "dee@example.com", primary: true, verified: true }] }) {
  const a = await fresh();
  const g: any = github;
  const reply = (body: unknown) => ({ ok: true, status: 200, json: async () => body });
  const fake = async (url: string) => url.includes("login/oauth/access_token") ? reply(g.token) : url.endsWith("/user") ? reply(g.user) : reply(g.emails);
  const app = screen({ store: a.store, deps, mail: (mail, link) => a.sent.push({ mail, link }),
                       providers: providers(settingsOf(env), fake as any), origin: "https://todo.example.org" });
  return { ...a, app };
}
const ON = { GITHUB_CLIENT_ID: "hid", GITHUB_CLIENT_SECRET: "hs", GOOGLE_CLIENT_ID: "gid", GOOGLE_CLIENT_SECRET: "gs" };

test("the gateway shows a button for each provider whose settings are set, and none for one whose are not", async () => {
  assert.doesNotMatch(await text((await freshWith({})).app.request("/signin")), /Continue with/);
  const only = await text((await freshWith({ GITHUB_CLIENT_ID: "hid", GITHUB_CLIENT_SECRET: "hs" })).app.request("/signin"));
  assert.match(only, /id="provider-github"[^>]*href="\/auth\/github">Continue with GitHub</);
  assert.doesNotMatch(only, /Google/);
  const both = await text((await freshWith(ON)).app.request("/signin"));
  assert.match(both, /Continue with Google/); assert.match(both, /Continue with GitHub/);
});

test("a provider's button goes to the provider's page with a state; its answer, checked, signs the person in", async () => {
  const a = await freshWith(ON);
  const go = await a.app.request("/auth/github");
  assert.equal(go.status, 303);
  const to = new URL(go.headers.get("location")!);
  assert.equal(to.origin + to.pathname, "https://github.com/login/oauth/authorize");
  assert.equal(to.searchParams.get("redirect_uri"), "https://todo.example.org/auth/github/callback");
  const state = to.searchParams.get("state")!;
  const jar = /todo_oauth=([^;]*)/.exec(go.headers.get("set-cookie")!)![1];
  const back = await a.app.request(`/auth/github/callback?code=c1&state=${state}`, { headers: { cookie: `todo_oauth=${jar}` } });
  assert.deepEqual([back.status, back.headers.get("location")], [303, "/lists"]);
  const session = cookieOf(back)!;
  const you = await text(a.app.request("/lists", { headers: { cookie: `${COOKIE}=${session}` } }));
  assert.match(you, /dee@example\.com/);
});

test("a provider's answer with a wrong state, no code or no verified email signs no one in", async () => {
  const a = await freshWith(ON);
  const jar = { cookie: "todo_oauth=right" };
  for (const q of ["code=c&state=wrong", "state=right", ""]) {
    const r = await a.app.request(`/auth/github/callback?${q}`, { headers: jar });
    assert.deepEqual([r.status, r.headers.get("location"), cookieOf(r)], [303, "/signin?said=provider", undefined]);
  }
  const b = await freshWith(ON, { token: { access_token: "at" }, user: { id: 7 }, emails: [{ email: "x@y.io", primary: true, verified: false }] });
  const r = await b.app.request("/auth/github/callback?code=c&state=right", { headers: jar });
  assert.equal(r.headers.get("location"), "/signin?said=provider");
  assert.match(await text(b.app.request("/signin?said=provider")), /did not work/);
  assert.equal((await a.app.request("/auth/facebook")).headers.get("location"), "/signin");   // no such provider: no route
});

test("your account: set user name, change password and delete account, each by its own card; delete asks first and signs the person out", async () => {
  const a = await fresh(); const s = await person(a);
  const page = await text(req(a, "/account", { session: s }));
  assert.match(page, /id="name-go"/); assert.match(page, /id="password-go"/); assert.match(page, /href="\/account\/delete"/);
  const name = await text(req(a, "/account/name", { body: { "user name": "Annie" }, session: s }));
  assert.equal(said(name, "name-said"), "Saved.");
  assert.match(name, /value="Annie"/);
  const short = await text(req(a, "/account/password", { body: { "current password": "correct horse staple", "new password": "short" }, session: s }));
  assert.match(short, /At least 15 characters\./);
  const wrong = await text(req(a, "/account/password", { body: { "current password": "nope nope nope nope", "new password": "a brand new pass phrase" }, session: s }));
  assert.equal(said(wrong, "password-said"), "That is not your current password.");
  const changed = await req(a, "/account/password", { body: { "current password": "correct horse staple", "new password": "a brand new pass phrase" }, session: s });
  assert.equal(said(await changed.text(), "password-said"), "Password changed.");
  const s2 = cookieOf(changed)!;
  assert.notEqual(s2, s);
  assert.match(await text(req(a, "/lists", { session: s })), /id="signin-title"/);                 // the old session ended
  const confirm = await text(req(a, "/account/delete", { session: s2 }));
  assert.match(confirm, /Delete your account\?/); assert.match(confirm, /id="delete-cancel"[^>]*href="\/account"/);
  const gone = await req(a, "/account/delete", { method: "POST", body: {}, session: s2, fx: false });
  assert.deepEqual([gone.status, gone.headers.get("location")], [303, "/signin"]);
  const again = await req(a, "/signin", { body: { email: "ana@example.com", password: "a brand new pass phrase" } });
  assert.match(await again.text(), /Wrong email or password/);
});

// ---- Shared Todo's due-dates module on the pages (unit `build: the live app takes due dates and the completed view`):
// the due day and its marks on a row, the author's date picker and Move in the row's editor, a heart on every row, the
// Today page and the Completed pages. The tests' clock reads 2026-12-04 00:00Z, the evening of 2026-12-03 in the app
// place (America/Chicago), so that is today.
test("Job 8 on the page: the author sets a due day with the date picker; the row shows it, Overdue or Due today; a day that is no date says so; Clear takes it off", async () => {
  const a = await fresh(); const ana = await person(a);
  const L = await withLists(a, ana, [["Groceries", ["Milk", "Eggs"]]]); const id = L.Groceries.id; const [milk, eggs] = L.Groceries.tasks;
  // the row's editor holds the browser's own date picker, Set date, and no Clear while there is no due day
  const form = await text(req(a, `/lists/${id}/card?edit=${milk}`, { session: ana, fx: true }));
  assert.match(form, new RegExp(`<input id="due-${milk}" name="due day" type="date"[^>]*value=""`));
  assert.doesNotMatch(form, new RegExp(`id="due-clear-${milk}"`));
  let html = await text(req(a, `/tasks/${milk}/due?list=${id}`, { body: { "due day": "2026-12-02" }, session: ana, fx: true }));
  assert.match(html, new RegExp(`id="due-line-${milk}"[^>]*>Due <time datetime="2026-12-02">Dec 2, 2026</time><span id="overdue-${milk}"[^>]*>Overdue</span>`));
  assert.match(html, new RegExp(`id="check-${milk}"[^>]*autofocus=""`));
  html = await text(req(a, `/tasks/${eggs}/due?list=${id}`, { body: { "due day": "2026-12-03" }, session: ana, fx: true }));
  assert.match(html, new RegExp(`id="today-${eggs}"[^>]*>Due today</span>`));
  // February 29 of a year with none: the editor stays open and says so (Due Date's invalid-date)
  html = await text(req(a, `/tasks/${eggs}/due?list=${id}`, { body: { "due day": "2026-02-29" }, session: ana, fx: true }));
  assert.match(html, new RegExp(`id="edit-${eggs}"`));
  assert.equal(said(html, `said-${id}`), "That date will not work. Pick a day on the calendar.");
  html = await text(req(a, `/lists/${id}/card?edit=${milk}`, { session: ana, fx: true }));
  assert.match(html, new RegExp(`<input id="due-${milk}" name="due day" type="date"[^>]*value="2026-12-02"`));
  html = await text(req(a, `/tasks/${milk}/due/clear?list=${id}`, { body: {}, session: ana, fx: true }));
  assert.doesNotMatch(html, new RegExp(`id="due-line-${milk}"`));
});

test("Job 8 and 9 on the page: a member sees the due day and no date picker; a heart on every row is the person's own", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com");
  const L = await withLists(a, ana, [["Groceries", ["Milk"]]]); const id = L.Groceries.id; const milk = L.Groceries.tasks[0];
  await act(a.store, deps(), "set due date", ana, { "list id": id, "task id": milk, "due day": "2026-12-10" });
  await req(a, "/invite/accept", { body: { t: (await inviteBy(a, ana, id, "bo@example.com")).link!.searchParams.get("t")! }, session: bo });
  let bos = card(await text(req(a, "/lists", { session: bo })), id);
  assert.match(bos, new RegExp(`id="due-line-${milk}"[^>]*>Due <time datetime="2026-12-10">Dec 10, 2026</time></span>`));
  assert.doesNotMatch(bos, new RegExp(`id="words-${milk}" href`));               // no editor, so no picker, for a member
  assert.match(bos, new RegExp(`<button id="heart-${milk}" aria-pressed="false" aria-label="Important: Milk"`));
  // bo hearts it: bo's heart is filled, ana's is not (App check 30)
  const html = await text(req(a, `/tasks/${milk}/important?list=${id}`, { body: {}, session: bo, fx: true }));
  assert.match(html, new RegExp(`<button id="heart-${milk}" aria-pressed="true"[^>]*autofocus=""|<button id="heart-${milk}" aria-pressed="true"`));
  assert.match(card(await text(req(a, "/lists", { session: ana })), id), new RegExp(`<button id="heart-${milk}" aria-pressed="false"`));
  await req(a, `/tasks/${milk}/unimportant?list=${id}`, { body: {}, session: bo, fx: true });
  bos = card(await text(req(a, "/lists", { session: bo })), id);
  assert.match(bos, new RegExp(`<button id="heart-${milk}" aria-pressed="false"`));
});

test("Job 10 on the page: the author's row editor offers Move to the author's other lists; the move redraws both cards; a list holding the words says so", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com");
  const L = await withLists(a, ana, [["Home", ["Call the bank", "Milk"]], ["Work", ["Milk"]]]);
  const B = await withLists(a, bo, [["Bo's", []]]);
  await req(a, "/invite/accept", { body: { t: (await inviteBy(a, bo, B["Bo's"].id, "ana@example.com")).link!.searchParams.get("t")! }, session: ana });
  const [bank, milk] = L.Home.tasks;
  const form = await text(req(a, `/lists/${L.Home.id}/card?edit=${bank}`, { session: ana, fx: true }));
  // the targets: Work, which ana wrote, and not Bo's, where ana is a member (App permission 37)
  assert.deepEqual([...new RegExp(`<select id="move-to-${bank}" name="to"[^>]*>(.*?)</select>`, "s").exec(form)![1].matchAll(/<option value="([^"]*)">([^<]*)</g)].map((m) => [m[1], m[2]]),
                   [[L.Work.id, "Work"]]);
  let html = await text(req(a, `/tasks/${bank}/move?list=${L.Home.id}`, { body: { to: L.Work.id }, session: ana, fx: true }));
  assert.ok(html.startsWith('<section id="lists"'));
  assert.deepEqual(words(html, L.Home.id), ["Milk"]);
  assert.deepEqual(words(html, L.Work.id), ["Milk", "Call the bank"]);            // at the bottom
  html = await text(req(a, `/tasks/${milk}/move?list=${L.Home.id}`, { body: { to: L.Work.id }, session: ana, fx: true }));
  assert.equal(said(html, `said-${L.Home.id}`), "The other list already has that task.");
  assert.match(card(html, L.Home.id), new RegExp(`id="edit-${milk}"`));         // the editor stays open
  html = await text(req(a, `/tasks/${milk}/move?list=${L.Home.id}`, { body: { to: B["Bo's"].id }, session: ana, fx: true }));
  assert.equal(said(html, `said-${L.Home.id}`), "Only the author of both lists can move a task between them.");
});

test("the Today page: every open task due today or overdue from every list I may read, earliest first, each with its list; nothing else", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com");
  const L = await withLists(a, ana, [["Home", ["Rent", "Milk", "Paint", "Someday"]]]); const [rent, milk, paint] = L.Home.tasks;
  const B = await withLists(a, bo, [["Work", ["Invoice"]]]);
  await req(a, "/invite/accept", { body: { t: (await inviteBy(a, bo, B.Work.id, "ana@example.com")).link!.searchParams.get("t")! }, session: ana });
  for (const [t, d, who, l] of [[rent, "2026-11-30", ana, L.Home.id], [milk, "2026-12-03", ana, L.Home.id], [paint, "2026-12-04", ana, L.Home.id],
                                [B.Work.tasks[0], "2026-12-01", bo, B.Work.id]])
    await act(a.store, deps(), "set due date", who, { "list id": l, "task id": t, "due day": d });
  await act(a.store, deps(), "mark important", ana, { "list id": L.Home.id, "task id": milk });
  const main = await text(req(a, "/lists", { session: ana }));
  assert.match(main, /<a id="today-go"[^>]*href="\/today">Today<\/a>/);
  const html = await text(req(a, "/today", { session: ana }));
  assert.ok(html.startsWith("<!doctype html>"));
  assert.deepEqual([...html.matchAll(/<li id="today-task-([^"]*)"/g)].map((m) => m[1]), [rent, B.Work.tasks[0], milk]);
  assert.match(html, new RegExp(`id="overdue-${rent}"[^>]*>Overdue`));
  assert.match(html, new RegExp(`id="today-${milk}"[^>]*>Due today`));
  assert.match(html, new RegExp(`id="today-heart-${milk}" role="img" aria-label="Important"`));
  assert.doesNotMatch(html, new RegExp(`id="today-heart-${rent}"`));
  assert.match(html, new RegExp(`<a id="today-list-${B.Work.tasks[0]}"[^>]*href="/lists#list-${B.Work.id}">Work</a>`));
  // bo reads only Work: one task, and nothing of ana's own list
  assert.deepEqual([...(await text(req(a, "/today", { session: bo }))).matchAll(/<li id="today-task-([^"]*)"/g)].map((m) => m[1]), [B.Work.tasks[0]]);
  // signed out, the gateway, returning to Today
  assert.match(await text(req(a, "/today")), /name="next" value="\/today"/);
});

test("the Completed pages: a list's checked-off tasks of the last 30 days, latest first, who did each; read-only; from the author's menu and the header", async () => {
  const a = await fresh(); const ana = await person(a);
  const L = await withLists(a, ana, [["Groceries", ["Milk", "Eggs", "Bread"]]]); const id = L.Groceries.id; const [milk, eggs] = L.Groceries.tasks;
  await act(a.store, deps(), "complete", ana, { "list id": id, "task id": milk });
  await act(a.store, deps(), "complete", ana, { "list id": id, "task id": eggs });
  const main = await text(req(a, "/lists", { session: ana }));
  assert.match(card(main, id), new RegExp(`<a id="completed-${id}-go"[^>]*href="/lists/${id}/completed">Completed</a>`));
  assert.match(main, /<a id="completed-go"[^>]*href="\/completed">Completed<\/a>/);
  const html = await text(req(a, `/lists/${id}/completed`, { session: ana }));
  assert.match(html, /<h1[^>]*>Completed in Groceries<\/h1>/);
  assert.deepEqual([...html.matchAll(/<li id="done-([^"]*)"/g)].map((m) => m[1]), [eggs, milk]);   // the latest first
  assert.match(html, new RegExp(`id="done-by-${milk}"[^>]*>Done by ana@example\\.com, <time`));
  assert.doesNotMatch(html, /<form|<button id="check-/);                         // read-only: no control calls an action
  const all = await text(req(a, "/completed", { session: ana }));
  assert.match(all, new RegExp(`<section id="completed-${id}"`));
  // someone the list is not shared with reads none of it
  const cy = await person(a, "cy@example.com");
  assert.equal((await req(a, `/lists/${id}/completed`, { session: cy })).status, 404);
});
