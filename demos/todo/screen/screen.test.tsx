// ai-built: the 1.0 pages' tests (screen.sdd), run on the memory store through the app's actions, as the server
// answers them: a page's address loaded whole, and the page's own requests (FX-Request) for a piece or a call, script
// being required: with script off a page shows only the layout's notice. Each page, each Job of library/apps/shared-todo/index.md the pages carry, the wrapper-div rule, an id on every island
// and every row in it. A person is made through the pages themselves (sign up from the mailed link), as the app's own
// tests make one through its actions; what a browser keeps across a redraw is morph.test.tsx's.
import { test } from "node:test";
import { readFileSync } from "node:fs";
import assert from "node:assert/strict";
import { MemoryStore } from "../store/memory.js";
import type { Deps } from "../store/runner.js";
import { act, openAgentSession, TABLES } from "../app/app.js";
import type { Mail } from "../app/host.js";
import { COOKIE, nextFreeName, REPLY_WINDOW, screen } from "./screen.js";
import { providers, settingsOf } from "../app/provider.js";
import { rt } from "../runtime/runtime.js";
import "./dates.js";
const D = (globalThis as any).todoDates;

let ids = 0;
const deps = (): Deps => ({ clock: () => new Date(Date.UTC(2026, 11, 4, 0, 0, ids)).toISOString(), id: () => `id${++ids}` });
const FX = { "FX-Request": "true" };

/** A fresh app on its own store, the mail it hands the transport kept. */
async function fresh() {
  const store = new MemoryStore();
  for (const t of TABLES) await store.declare(t);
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
const wordsIn = (html: string) => [...html.matchAll(/<span id="words-[^"]*"[^>]*>([^<]*)</g)].map((m) => m[1]);
const words = (html: string, listId: string) => wordsIn(card(html, listId));
const card = (html: string, listId: string) => new RegExp(`<section id="list-${listId}"[^>]*>(.*?)</section>(?=<section id="list-|<hr|<dialog|</section>|$)`, "s").exec(html)?.[1] ?? "";
/** The people a list's Sharing popover names (the circles are gone from the header), in
 *  its order: each person by their shown name, each pending invitation by its email and ", invited". */
const circleWords = (html: string, listId: string) => {
  const pop = new RegExp(`<section id="sharing-${listId}" popover="auto".*?</section>`, "s").exec(html)?.[0] ?? "";
  return [...pop.matchAll(/<li id="(?:person|invitation)-[^"]*"[^>]*>.*?<span class="min-w-0 wrap-anywhere">([^<]*)<\/span>(<span data-badge)?/g)]
    .map((m) => m[1] + (m[2] ? ", invited" : "")).join(", ");
};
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
  assert.match(a.sent[0].link, /^http:\/\/localhost\/signup\/finish\?t=[A-Za-z0-9_-]{22}&e=cy%40example.com$/);
  assert.ok(!html.includes(a.sent[0].mail.token));
  const page = await text(req(a, a.sent[0].link.replace("http://localhost", "")));
  assert.match(page, />Set your password</);
  assert.doesNotMatch(page, /id="you"/);   // a page an email link opens stands alone, no menu
  const u = new URL(a.sent[0].link);
  const done = await req(a, "/signup/finish", { body: { a: u.searchParams.get("a")!, t: u.searchParams.get("t")!, e: "cy@example.com", password: "first pass phrase" } });
  assert.deepEqual(sentTo(done), [204, "/lists"]);   // you land signed in on the main page
  const lists = await text(req(a, "/lists", { session: cookieOf(done) }));
  assert.doesNotMatch(lists, /<section id="list-/);   // no list yet: below the top menu only New list (the top menu bullet)
  assert.match(lists, /id="new-list"/);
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
  assert.match(menu, /<li id="you-email"[^>]*>fay@example.com<\/li>/);
  assert.doesNotMatch(menu, /title=/);                                       // no title repeating its words (pass 4)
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
  assert.match(html, /<header[^>]*>.*?<h1[^>]*>(?:<a[^>]*>)?TOTO 🐕(?:<\/a>)?<\/h1>/s);
  assert.match(html, /id="new-list"/);
  assert.match(html, /<button id="you-button" popovertarget="you"/);           // the you menu: the browser's popover
  assert.match(html, /<menu id="you" popover="auto"/);
  for (const [name, { id }] of Object.entries(L)) {
    assert.match(html, new RegExp(`<section id="list-${id}" data-list="${id}" aria-label="${name}"`));
    // one list open at a time, the browser's own accordion; the top list on a first visit (the lists bullet)
    assert.match(html, new RegExp(`<details id="open-${id}" name="lists"${name === "Groceries" ? ` open=""` : ` class=`}`));
    assert.match(html, new RegExp(`<h2 id="name-${id}"[^>]*>${name}</h2>`));
    // the add field at the card's foot says New task…, and its label names the list (comp rule 0)
    assert.match(html, new RegExp(`id="add-${id}" name="description"[^>]*placeholder="New task…"[^>]*aria-label="New task in ${name}"`));
    assert.doesNotMatch(html, new RegExp(`id="jump-${id}"`));                    // no + at the card's top right (comp rule 9)
    assert.match(html, new RegExp(`<button id="menu-button-${id}" popovertarget="menu-${id}" aria-label="More list actions"`));
    assert.match(html, new RegExp(`<menu id="menu-${id}" popover="auto"`));     // ⋯: Share, Delete list; no Rename, no Completed
    assert.deepEqual([...card(html, id).matchAll(/<li><(?:a|button)[^>]* id="[^"]*" class="[^"]*"[^>]*>([A-Za-z ]+)<\/(?:a|button)>/g)].map((m) => m[1]), ["Share", "Delete list"]);
    // the header holds no circle and no Share button of its own: people are in Sharing
    assert.doesNotMatch(card(html, id), /id="people-/);
  }
  // the progress circle holds the open count, and no badge follows the name (comp rule 13)
  // its words, "<n> open", the Tooltip's and a screen reader's from the text itself; no role, no label (pass 4)
  assert.match(html, new RegExp(`id="count-${L.Groceries.id}" class="who group/tip[^"]*">.*?<span aria-hidden="true">2</span><span class="tip">2 open</span></span>`));
  assert.match(html, new RegExp(`id="count-${L.Work.id}" class="who group/tip[^"]*">.*?<span aria-hidden="true">1</span><span class="tip">1 open</span></span>`));
  assert.deepEqual(words(html, L.Groceries.id), ["Milk", "Eggs", "Bread"]);
  assert.match(card(html, L.Groceries.id), /line-through text-muted-foreground">Bread<\/span>/);
  // no Today and no Completed, in the top menu or in a list's ⋯
  assert.doesNotMatch(html, /id="today-go"|id="completed-go"|href="\/today"|\/completed"/);
  assert.match(card(html, L.Groceries.id), /stroke-dasharray="25\.13 75\.40"/);   // the ring a third full: one of three done
  assert.doesNotMatch(html, /React|react(-dom)?(\.production)?(\.min)?\.js/);   // no React (screen.sdd; the routes /react and /unreact are the emoji's)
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

test("A request key: New list, Add AI and Send invite each carry a hidden one, drawn with the form; the form sent twice makes one list, one agent, one invitation and one mail; another request under the key redraws the page with the line (App answer 39, App answer 40)", async () => {
  const a = await fresh(); const s = await person(a);
  const L = await withLists(a, s, [["Groceries", []]]); const id = L.Groceries.id;
  const keys = (html: string) => [...html.matchAll(/<input type="hidden" name="request key" value="([^"]+)"\/>/g)].map((m) => m[1]);
  const page = await text(req(a, "/lists", { session: s }));
  const newList = /<form id="new-list-form".*?<\/form>/s.exec(page)![0], invite = new RegExp(`<form id="invite-${id}".*?</form>`, "s").exec(page)![0], addAi = new RegExp(`<form id="add-ai-${id}".*?</form>`, "s").exec(page)![0];
  for (const form of [newList, invite, addAi]) assert.equal(keys(form).length, 1);   // each form carries one
  assert.equal(new Set(keys(page)).size, 3);                                       // and not the same one
  assert.notDeepEqual(keys(await text(req(a, "/lists", { session: s }))), keys(page));   // drawn again, a new one each
  const lists = async () => ((await act(a.store, deps(), "read my lists", s, {})) as any).value.answer;
  // New list: the same form sent twice (the first answer lost) makes one list
  const [kl, ki, ka] = [keys(newList)[0], keys(invite)[0], keys(addAi)[0]];
  await text(req(a, "/lists", { body: { name: "Errands", "request key": kl }, session: s }));
  const again = await text(req(a, "/lists", { body: { name: "Errands", "request key": kl }, session: s }));
  assert.equal((await lists()).filter((l: any) => l.name === "Errands").length, 1);
  assert.ok(!again.includes("That went through the first time"));
  // the trap: a blank name picks the next free letter at the call, so the repeat of a landed one is another request, and the page says so
  await text(req(a, "/lists", { body: { "request key": "k-blank" }, session: s }));
  const count = (await lists()).length;
  const mismatch = await text(req(a, "/lists", { body: { "request key": "k-blank" }, session: s }));
  assert.equal((await lists()).length, count);
  assert.match(mismatch, /That went through the first time\. Here is how it stands\./);
  assert.ok(mismatch.startsWith('<section id="lists"'));                           // the page drawn again from its reads
  assert.match(mismatch, />List A<\/h2>/);                                        // what the first call made is there
  // Send invite: one invitation and one mail; the same key with another email is the page's line, and no second mail
  await text(req(a, `/lists/${id}/invite`, { body: { email: "bo@example.org", "request key": ki }, session: s }));
  await text(req(a, `/lists/${id}/invite`, { body: { email: "bo@example.org", "request key": ki }, session: s }));
  assert.equal(a.sent.filter((x) => x.mail.kind === "list invitation").length, 1);
  const other = await text(req(a, `/lists/${id}/invite`, { body: { email: "cy@example.org", "request key": ki }, session: s }));
  assert.match(other, /That went through the first time\. Here is how it stands\./);
  assert.equal(a.sent.filter((x) => x.mail.kind === "list invitation").length, 1);
  const invited = ((await act(a.store, deps(), "read invitations", s, { "list id": id })) as any).value.answer;
  assert.deepEqual(invited.map((i: any) => i.invitedEmail), ["bo@example.org"]);
  // Add AI: the repeat answers the same agent, so one agent; its key is shown again
  const first = await text(req(a, `/lists/${id}/ai`, { body: { name: "Claude", "request key": ka }, session: s }));
  const second = await text(req(a, `/lists/${id}/ai`, { body: { name: "Claude", "request key": ka }, session: s }));
  assert.match(first, /Claude(&#39;|')s key, shown once/); assert.match(second, /Claude(&#39;|')s key, shown once/);
  assert.equal(((await lists()) as any).agents.length, 1);
  const sharing = await text(req(a, "/lists", { session: s }));
  const members = [...sharing.matchAll(/<li id="(person-[^"]*)" data-ai=""/g)].map((m) => m[1]);
  assert.equal(members.length, 1, members.join(", "));                        // the one agent stands on the list once, in Sharing
  const mine = await text(req(a, `/lists/${id}/ai`, { body: { name: "Other", "request key": ka }, session: s }));
  assert.match(mine, /That went through the first time\. Here is how it stands\./);
  // a form that carried no key sends none: a call as before
  const before = (await lists()).length;
  await text(req(a, "/lists", { body: { name: "Errands" }, session: s })); await text(req(a, "/lists", { body: { name: "Errands" }, session: s }));
  assert.equal((await lists()).length, before + 2);
});

test("Names: the card is named by its list, the list's field `List name`, a task's field `Task`; after a rename the card answers to the new name (WCAG 2.2, 4.1.2)", async () => {
  const a = await fresh(); const s = await person(a);
  const L = await withLists(a, s, [["Groceries", ["Milk", "Eggs"]]]); const id = L.Groceries.id; const [milk, eggs] = L.Groceries.tasks;
  const html = await text(req(a, "/lists", { session: s }));
  // the card: by the list's name, and not by its heading (that heading's label would become the card's name)
  assert.match(html, new RegExp(`<section id="list-${id}" data-list="${id}" aria-label="Groceries"`));
  assert.doesNotMatch(html, new RegExp(`<section id="list-${id}"[^>]*aria-labelledby`));
  // the list's field and each task's field: named for what they are, on the element a person types in
  assert.match(html, new RegExp(`<h2 id="name-${id}" contenteditable="plaintext-only" role="textbox" aria-label="List name"`));
  for (const t of [milk, eggs]) assert.match(html, new RegExp(`<span id="words-${t}" contenteditable="plaintext-only" role="textbox" aria-label="Task"`));
  // after a rename the reply that redraws the card names it for the new words
  const renamed = await text(req(a, `/lists/${id}/rename`, { body: { name: "Shop" }, session: s, fx: true }));
  assert.match(renamed, new RegExp(`^<section id="list-${id}" data-list="${id}" aria-label="Shop"`));
  assert.match(renamed, /role="textbox" aria-label="List name"/);
});

test("Rename: the list's name edits in place, as a task's words do, calling rename list; a blank name takes the next free letter (the top row bullet)", async () => {
  const a = await fresh(); const s = await person(a);
  const L = await withLists(a, s, [["Groceries", ["Milk"]]]); const id = L.Groceries.id;
  const html = await text(req(a, "/lists", { session: s }));
  assert.match(html, new RegExp(`<form id="rename-${id}" method="post" action="/lists/${id}/rename"`));
  assert.match(html, new RegExp(`<h2 id="name-${id}" contenteditable="plaintext-only" role="textbox" aria-label="List name" data-words="name-value-${id}" data-was="Groceries"`));
  assert.match(html, new RegExp(`<input type="hidden" id="name-value-${id}" name="name" value="Groceries"/>`));
  assert.doesNotMatch(html, /\?rename=|name-input-/);
  const renamed = await text(req(a, `/lists/${id}/rename`, { body: { name: "Shop" }, session: s, fx: true }));
  assert.ok(renamed.startsWith(`<section id="list-${id}"`));
  assert.match(renamed, />Shop<\/h2>/);
  // the card answers to the new name, and the field in it stays "List name" (the card's name is the list's, not its field's)
  assert.match(renamed, new RegExp(`^<section id="list-${id}" data-list="${id}" aria-label="Shop"`));
  assert.match(renamed, /<h2 id="name-[^"]*" contenteditable="plaintext-only" role="textbox" aria-label="List name"/);
  assert.doesNotMatch(renamed, /role="textbox"(?! aria-label="(List name|Task)")/, "every editable field has its name");
  assert.doesNotMatch(renamed, /aria-labelledby="name-/);
  assert.match(await text(req(a, `/lists/${id}/rename`, { body: { name: " " }, session: s, fx: true })), />List A<\/h2>/);
});

test("Delete list asks first, the server's confirm open over the lists made inert; Cancel and Delete list", async () => {
  const a = await fresh(); const s = await person(a);
  const L = await withLists(a, s, [["Groceries", ["Milk"]], ["Work", []]]); const id = L.Groceries.id;
  const html = await text(req(a, `/lists?confirm=${id}`, { session: s }));
  // the page script makes it modal once it lands (data-confirm; the design round's pass 2)
  assert.match(html, new RegExp(`<dialog id="confirm-${id}" open="" data-confirm=""`));
  assert.match(html, />Delete Groceries\?</);
  // its solid red takes shadcn/ui's dark fill, so its words keep 4.5:1 in dark (pass 2)
  assert.match(html, new RegExp(`<button id="confirm-go-${id}" class="[^"]*bg-destructive text-white[^"]*dark:bg-destructive/60`));
  // a list's card: a border and a fill, no shadow (R49, R37; pass 2), and New list the same
  assert.match(html, new RegExp(`<section id="list-${id}"[^>]*class="[^"]*rounded-xl border bg-card text-card-foreground"`));
  assert.doesNotMatch(/<button id="new-list"[^>]*>/.exec(html)![0], /shadow/);
  assert.match(html, new RegExp(`id="confirm-cancel-${id}"[^>]*autofocus=""`));
  assert.match(html, new RegExp(`<section id="list-${id}"[^>]*inert=""`));
  assert.match(html, new RegExp(`<section id="list-${L.Work.id}"[^>]*inert=""`));
  const gone = await text(req(a, `/lists/${id}/delete`, { body: {}, session: s }));
  assert.ok(gone.startsWith('<section id="lists"'));
  assert.doesNotMatch(gone, /Groceries|<dialog/);
  const after = await text(req(a, "/lists", { session: s }));
  assert.doesNotMatch(after, /Groceries/);
  assert.doesNotMatch(after, /<dialog/);
  assert.doesNotMatch(await text(req(a, `/lists/${L.Work.id}/delete`, { body: {}, session: s, fx: true })), /<section id="list-/);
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
  assert.match(piece, /<span class="tip">2 open<\/span>/);
  // words over the cap are refused under the field, lined up with it, saying the number (the comp's rule 21)
  const over = await text(req(a, `/lists/${id}/tasks`, { body: { description: "x".repeat(rt.descriptionCap + 1) }, session: s, fx: true }));
  assert.equal(said(over, `add-said-${id}`), `Keep a task under ${rt.descriptionCap} characters.`);
  assert.match(over, new RegExp(`<form id="add-form-${id}" class="grid px-4[^"]*"`));
  assert.match(over, new RegExp(`id="add-${id}"[^>]*aria-invalid="true" aria-describedby="add-said-${id}"`));
  // the design round: the words in a tinted bar joined to the field's foot (the picks' error validation), the field's
  // own foot squared to meet it, the words lined up with the field's (px-3, the field's own)
  assert.match(over, new RegExp(`<input id="add-${id}"[^>]*class="[^"]*aria-invalid:rounded-b-none[^"]*"`));
  assert.match(over, new RegExp(`<p id="add-said-${id}" role="status" class="rounded-b-md border border-t-0 border-destructive bg-destructive/10 px-3 py-2 text-base text-destructive">`));
});

test("Job 3: a check crosses a task out and a second check says Task already completed; reopen unchecks it", async () => {
  const a = await fresh(); const s = await person(a);
  const L = await withLists(a, s, [["Groceries", ["Milk", "Eggs"]]]); const id = L.Groceries.id; const milk = L.Groceries.tasks[0];
  const done = await text(req(a, `/tasks/${milk}/complete?list=${id}`, { body: {}, session: s, fx: true }));
  assert.match(done, new RegExp(`id="check-${milk}" role="checkbox" aria-checked="true" aria-label="Reopen: Milk"`));
  assert.match(done, /line-through text-muted-foreground">Milk<\/span>/);
  assert.match(done, /<span class="tip">1 open<\/span>/);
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
  assert.match(gone, new RegExp(`<form id="removed-${eggs}" data-toast=""[^>]*action="/tasks/${eggs}/restore\\?list=${id}"`));
  assert.match(gone, /<span role="status" class="mr-auto leading-normal">Task removed\.<\/span>/);
  assert.match(gone, /data-icon="undo-2"/);                                  // Lucide's undo-2 at its left (pass 4)
  assert.match(gone, new RegExp(`<button id="undo-${eggs}"[^>]*autofocus="">Undo</button>`));
  // its X closes it at once (the page script fades it; the X bullet)
  assert.match(gone, new RegExp(`<button type="button" id="removed-${eggs}-close" data-toast-close="" aria-label="Close"`));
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

test("edit: a task's words edit in place, the same words in the same spot, no Edit view; Enter saves by edit task, the note kept (the words bullet)", async () => {
  const a = await fresh(); const s = await person(a);
  const L = await withLists(a, s, [["Groceries", ["Milk"]]]); const id = L.Groceries.id; const milk = L.Groceries.tasks[0];
  await act(a.store, deps(), "edit task", s, { "list id": id, "task id": milk, "new description": "Milk", "new note": "the big carton" });
  const html = await text(req(a, "/lists", { session: s }));
  assert.match(html, new RegExp(`<form id="edit-${milk}" method="post" action="/tasks/${milk}/edit\\?list=${id}"`));
  assert.match(html, new RegExp(`<span id="words-${milk}" contenteditable="plaintext-only" role="textbox" aria-label="Task" data-words="words-value-${milk}" data-was="Milk"[^>]*class="block cursor-text line-clamp-3 break-words px-3 py-2 outline-none md:line-clamp-none focus:line-clamp-none">Milk</span>`));
  // the note as read list answers it rides with the words, so the note stays; it is not on the row
  assert.match(html, new RegExp(`<input type="hidden" name="note" value="the big carton"/>`));
  assert.doesNotMatch(html, /\?edit=|edit-words-|edit-note-|note-/);
  const saved = await text(req(a, `/tasks/${milk}/edit?list=${id}`, { body: { description: "Oat milk", note: "the big carton" }, session: s, fx: true }));
  assert.deepEqual(wordsIn(saved), ["Oat milk"]);
  const row = ((await act(a.store, deps(), "read list", s, { "list id": id })) as any).value.answer.tasks[0];
  assert.deepEqual([row.description, row.note], ["Oat milk", { tag: "given", value: "the big carton" }]);
  // a done task's words are plain text (Task Operation 8)
  await act(a.store, deps(), "complete", s, { "list id": id, "task id": milk });
  assert.doesNotMatch(await text(req(a, "/lists", { session: s })), new RegExp(`id="words-${milk}" contenteditable`));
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
  for (const x of [`date-${milk}`, `date-pop-${milk}`, `emoji-${milk}`, `emoji-pop-${milk}`, `edit-${milk}`, `rename-${id}`])
    assert.match(one, new RegExp(`id="${x}"`), x);
  // the same but for each form's request key, which the server draws with the form, a new one at each draw (the request key test below)
  const unkeyed = (h: string) => h.replace(/(<input type="hidden" name="request key" value=")[^"]*"/g, '$1"');
  assert.equal(unkeyed(await text(req(a, "/lists", { session: s }))), unkeyed(one));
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

/** The author's invite through Sharing's form: Send invite calls invite at once, no confirm step and no warning
 *  (App answer 21 narrowed: cancel invitation undoes it); the lists piece's reply and the link the transport got. */
async function inviteBy(a: App, session: string, listId: string, email: string) {
  const html = await text(req(a, `/lists/${listId}/invite`, { body: { email }, session }));
  assert.doesNotMatch(html, /<dialog id="invite-confirm-|can&#39;t be unsent/);
  return { html, link: a.sent.length ? new URL(a.sent.pop()!.link) : undefined };
}

test("Job 7: the author invites by email from the list's menu; a new address joins from the link and sees the list, shared by its author", async () => {
  const a = await fresh(); const ana = await person(a);
  const L = await withLists(a, ana, [["Groceries", ["Milk", "Eggs"]]]); const id = L.Groceries.id;
  // the menu holds Sharing for the author; it opens Sharing, a popover, not a panel in the card (the task row comp's
  // rule 23e): the email field and Send invite, which posts to invite itself, and no line of warning anywhere
  const page = await text(req(a, "/lists", { session: ana }));
  assert.match(card(page, id), new RegExp(`id="sharing-${id}-go"[^>]*popovertarget="sharing-${id}">Share</button>`));
  // named by its own heading, Sharing, no label over it (the design round's pass 4)
  assert.match(card(page, id), new RegExp(`<section id="sharing-${id}" popover="auto" aria-labelledby="sharing-title-${id}" data-sharing="" class=`));
  assert.match(card(page, id), new RegExp(`<h3 id="sharing-title-${id}">Sharing</h3>`));
  const opened = await text(req(a, `/lists/${id}/card?sharing=${id}`, { session: ana, fx: true }));
  assert.match(opened, new RegExp(`<section id="sharing-${id}" popover="auto" aria-labelledby="sharing-title-${id}" data-sharing="" data-show=""`));
  assert.match(opened, /<input id="invite-email-[^"]*" name="email" type="email"/);
  assert.doesNotMatch(opened, /invite-warning|can&#39;t be unsent|invite-confirm-/);
  assert.match(opened, new RegExp(`<form id="invite-${id}" method="post" action="/lists/${id}/invite"[^>]*fx-action="/lists/${id}/invite" fx-method="post"`));
  // a blank email does nothing, as an empty New task… does (the design round's pass 4): the page script sends nothing,
  // and one sent anyway calls nothing and shows no words, Sharing open on its field
  const sentBefore = a.sent.length;
  const blank = (await inviteBy(a, ana, id, "  ")).html;
  assert.equal(a.sent.length, sentBefore);
  assert.doesNotMatch(blank, /id="invite-said-|aria-invalid="true"|<li id="invitation-/);
  assert.match(blank, new RegExp(`<section id="sharing-${id}"[^>]*data-show=""`));
  assert.match(blank, new RegExp(`id="invite-email-${id}"[^>]*autofocus=""`));
  // a bad address is said beside the field, the email kept; a good one, sent by Send invite with no confirm, calls
  // invite (its link to the transport) and shows its dashed circle and its line in Sharing, the popover left open,
  // and no line says it was sent (comp rule 6)
  const bad = (await inviteBy(a, ana, id, "not an email")).html;
  assert.equal(said(bad, `invite-said-${id}`), "Enter an email address, like name@example.com.");
  assert.match(bad, new RegExp(`id="invite-email-${id}"[^>]*value="not an email"`));
  const { html, link } = await inviteBy(a, ana, id, "Bea@Example.com");
  assert.ok(link, "Send invite called invite, its link handed to the transport");
  assert.match(html, new RegExp(`<section id="sharing-${id}"[^>]*data-show=""`));
  assert.doesNotMatch(html, /Invitation sent/);
  assert.match(card(html, id), /<li id="invitation-[^"]*"[^>]*>.*?bea@example\.com<\/span>.*?<span data-badge="" class="[^"]*rounded-full bg-secondary[^"]*">invited<\/span>/s);
  assert.equal(circleWords(card(html, id), id), "bea@example.com, invited");
  assert.match(card(html, id), /<span class="avatar invited" aria-hidden="true">B</);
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
  // a member sees no author control: no edit link; the X stays, since delete task is a member's (Term need permission); the add field stays too;
  // the author's circle opens Sharing, the names alone (comp rules 5, 8)
  assert.doesNotMatch(card(hers, id), /contenteditable/);
  assert.match(card(hers, id), /id="delete-[a-z0-9]*"/);
  assert.match(card(hers, id), new RegExp(`id="add-${id}" name="description"[^>]*placeholder="New task…"[^>]*aria-label="New task in `));
  // and a member's add goes through: the card read again holds the words at the bottom, the field empty and holding focus
  const added = await text(req(a, `/lists/${id}/tasks`, { body: { description: "Bread" }, session: bea, fx: true }));
  assert.deepEqual(wordsIn(added), ["Milk", "Eggs", "Bread"]);
  assert.match(added, new RegExp(`id="add-${id}"[^>]*autofocus=""`));
  // its menu: Share, then the one line of who can be asked (the muted text; screen.sdd), no Delete list
  assert.match(card(hers, id), new RegExp(`<menu id="menu-${id}"[^>]*><li><button type="button" id="sharing-${id}-go"[^>]*>Share</button></li><li><p id="only-author-${id}" class="[^"]*text-muted-foreground[^"]*">Only ana@example\\.com can rename or delete this list\\.</p></li></menu>`));
  assert.equal(circleWords(card(hers, id), id), "ana@example.com");
  const herSharing = card(await text(req(a, `/lists/${id}/card?sharing=${id}`, { session: bea, fx: true })), id);
  assert.match(herSharing, />ana@example\.com</);
  assert.doesNotMatch(herSharing, /id="invite-|id="cancel-|invited/);
  // the author now reads bea on the list: a solid circle in place of the dashed one
  const now = card(await text(req(a, "/lists", { session: ana })), id);
  assert.equal(circleWords(now, id), "bea@example.com");
  assert.doesNotMatch(now, /avatar invited/);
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

/** A task's Assignee control (the Assignee bullet): each name its popover offers in its order, Nobody first, what a pick of
 *  it is: marked or not, greyed or not, the route the form posts and the person it carries (`new assignee`). */
const assigneeOf = (html: string, taskId: string) => {
  const m = new RegExp(`<menu id="assignee-pop-${taskId}" popover="auto" role="menu" aria-label="Assignee"[^>]*>.*?</menu>`, "s").exec(html);
  if (!m) return undefined;
  return [...m[0].matchAll(/<li id="assignee-[^"]*" role="none">(.*?)<\/li>/gs)].map(([, x]) => ({
    label: (/([^<>]*)<\/button>/.exec(x) ?? [])[1], checked: /aria-checked="true"/.test(x), greyed: /aria-disabled="true"/.test(x),
    post: (/<form method="post" action="([^"]*)"/.exec(x) ?? [])[1]?.replace(/\?list=.*/, ""), person: (/name="new assignee" value="([^"]*)"/.exec(x) ?? [])[1] }));
};
const shape = (html: string, taskId: string) => assigneeOf(html, taskId)?.map((p) => `${p.checked ? "●" : p.greyed ? "-" : "○"} ${p.label}${p.post ? ` ${p.post.replace(`/tasks/${taskId}`, "")}` : ""}`);
/** The control's button: the words `Assignee` where no one is on the task, else the person's circle. */
const assigneeButton = (html: string, taskId: string) => new RegExp(`<button type="button" id="assignee-${taskId}"[^>]*>(.*?)</button>`, "s").exec(html)?.[1];

test("Job 2 and 3 on the page: the Assignee control, where a member takes and drops and the author gives a task to anyone on the list; the first check-off shows its completer's circle (the take, drop, unassign and reassign rows)", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com");
  const L = await withLists(a, ana, [["Groceries", ["Milk"]]]); const id = L.Groceries.id; const milk = L.Groceries.tasks[0];
  // a list no one else is on draws no control (the Assignee bullet)
  assert.doesNotMatch(await text(req(a, "/lists", { session: ana })), new RegExp(`id="assignee-(pop-)?${milk}"`));
  const t = (await inviteBy(a, ana, id, "bo@example.com")).link!.searchParams.get("t")!;
  await req(a, "/invite/accept", { body: { t }, session: bo });
  // a member on an open task: the word Assignee; Nobody marked, themself to take, the author greyed (comp rules 1 and 2)
  let html = card(await text(req(a, "/lists", { session: bo })), id);
  assert.match(assigneeButton(html, milk)!, /^\s*<span class="px-2 py-2 sm:px-3">Assignee<\/span>\s*$/);
  assert.deepEqual(shape(html, milk), ["● Nobody", "- ana@example.com", "○ bo@example.com (you) /take"]);
  html = await text(req(a, `/tasks/${milk}/take?list=${id}`, { body: {}, session: bo }));
  // the person on it is a circle on the row, the sentence its words (comp rule 7): the circle and its words, no tab stop, no role, no label
  assert.match(assigneeButton(html, milk)!, new RegExp(`<span id="who-${milk}" class="who group/tip"><span class="avatar bg-[a-z]+-[0-9]+" aria-hidden="true">B</span><span class="tip">bo@example\\.com is on it</span></span>`));
  assert.match(html, new RegExp(`id="assignee-${milk}"[^>]*aria-label="Assignee: bo@example\\.com: Milk"`));
  // bo, on it: Nobody drops, bo is the one marked, the author is greyed
  assert.deepEqual(shape(html, milk), ["○ Nobody /drop", "- ana@example.com", "● bo@example.com (you)"]);
  html = await text(req(a, `/tasks/${milk}/drop?list=${id}`, { body: {}, session: bo }));
  assert.deepEqual(shape(html, milk), ["● Nobody", "- ana@example.com", "○ bo@example.com (you) /take"]);
  await req(a, `/tasks/${milk}/take?list=${id}`, { body: {}, session: bo });
  // the author on another's claim: Nobody calls unassign (drop answers not-held on another's claim: the drop row, the
  // unassign row; Assignment Operation 66), themself and anyone else reassign; a second take says someone is on it
  html = card(await text(req(a, "/lists", { session: ana })), id);
  assert.deepEqual(shape(html, milk), ["○ Nobody /unassign", "○ ana@example.com (you) /reassign", "● bo@example.com"]);
  assert.equal(said(await text(req(a, `/tasks/${milk}/take?list=${id}`, { body: {}, session: ana })), `said-${id}`), "Someone is already on that task.");
  html = await text(req(a, `/tasks/${milk}/unassign?list=${id}`, { body: {}, session: ana }));
  assert.match(assigneeButton(html, milk)!, /Assignee/);
  assert.doesNotMatch(html, new RegExp(`id="who-${milk}"`));
  // nobody on it: the author picks themself, which takes, and anyone else, which puts them on it (the reassign row's new arm)
  assert.deepEqual(shape(html, milk), ["● Nobody", "○ ana@example.com (you) /take", "○ bo@example.com /reassign"]);
  const boPick = assigneeOf(html, milk)!.find((p) => p.person)!;
  assert.ok(boPick.person, "a reassign's form carries the person");
  html = await text(req(a, `/tasks/${milk}/reassign?list=${id}`, { body: { "new assignee": boPick.person! }, session: ana }));
  assert.match(html, new RegExp(`<span class="tip">bo@example\\.com is on it</span>`));
  assert.deepEqual(shape(html, milk), ["○ Nobody /unassign", "○ ana@example.com (you) /reassign", "● bo@example.com"]);
  // the author's reassign to a person who is not on the list is refused in its own words (App check 22)
  const cy = await person(a, "cy@example.com");
  await req(a, "/invite/accept", { body: { t: (await inviteBy(a, ana, id, "cy@example.com")).link!.searchParams.get("t")! }, session: cy });
  const cyPick = assigneeOf(card(await text(req(a, "/lists", { session: ana })), id), milk)!.find((p) => /^cy@/.test(p.label))!;
  await req(a, `/lists/${id}/leave`, { body: {}, session: cy });                  // cy left the list a moment before the pick
  assert.equal(said(await text(req(a, `/tasks/${milk}/reassign?list=${id}`, { body: { "new assignee": cyPick.person! }, session: ana })), `said-${id}`), "They are not on this list any more.");
  // the old addresses are gone
  assert.equal((await req(a, `/tasks/${milk}/claim?list=${id}`, { body: {}, session: bo })).status, 404);
  // bo checks it off first; ana's check-off says it is done already, and both see bo as its completer, plain, opening nothing
  await req(a, `/tasks/${milk}/complete?list=${id}`, { body: {}, session: bo });
  assert.equal(said(await text(req(a, `/tasks/${milk}/complete?list=${id}`, { body: {}, session: ana })), `said-${id}`), "Task already completed");
  for (const who of [ana, bo]) {
    const done = card(await text(req(a, "/lists", { session: who })), id);
    assert.match(done, new RegExp(`id="who-${milk}" data-col="assignee" class="who group/tip">.*?<span class="tip">Done by bo@example\\.com</span>`));
    assert.equal(assigneeOf(done, milk), undefined);
  }
});

test("the list card: a member may pick no name on another's taken task; Sharing names everyone and no header circle shows; Cancel withdraws an invitation (comp rules 3, 10, 11)", async () => {
  const a = await fresh(); const ana = await person(a);
  const L = await withLists(a, ana, [["Groceries", ["Milk", "Eggs"]]]); const id = L.Groceries.id; const [milk, eggs] = L.Groceries.tasks;
  const bo = await person(a, "bo@example.com"); const cy = await person(a, "cy@example.com");
  for (const [who, email] of [[bo, "bo@example.com"], [cy, "cy@example.com"]] as const)
    await req(a, "/invite/accept", { body: { t: (await inviteBy(a, ana, id, email)).link!.searchParams.get("t")! }, session: who });
  await req(a, `/tasks/${milk}/take?list=${id}`, { body: {}, session: bo });
  const cys = card(await text(req(a, "/lists", { session: cy })), id);
  // bo's claim: every name greyed for cy but the marked one, none to post; on eggs cy may take it
  assert.deepEqual(shape(cys, milk), ["- Nobody", "- ana@example.com", "● bo@example.com", "- cy@example.com (you)"]);
  assert.deepEqual(shape(cys, eggs), ["● Nobody", "- ana@example.com", "- bo@example.com", "○ cy@example.com (you) /take"]);
  // cy's circles: ana and bo, not cy herself
  assert.equal(circleWords(cys, id), "ana@example.com, bo@example.com");
  // two more invited: Sharing names bo, cy and the two invited, each once, no header circles and no +N
  await inviteBy(a, ana, id, "dee@example.com");
  const { html } = await inviteBy(a, ana, id, "eve@example.com");
  const anas = card(html, id);
  assert.equal(circleWords(anas, id), "bo@example.com, cy@example.com, dee@example.com, invited, eve@example.com, invited");
  assert.doesNotMatch(anas, /id="people-|\+1</);
  // Cancel beside dee's invitation withdraws it: its line and circle go, and its link answers as an answered one
  const dee = /<li id="invitation-([^"]*)"[^>]*>.*?dee@example\.com/s.exec(anas)![1];
  const after = await text(req(a, `/invitations/${dee}/cancel?list=${id}`, { body: {}, session: ana }));
  assert.doesNotMatch(after, /dee@example\.com/);
  assert.match(after, new RegExp(`<section id="sharing-${id}"[^>]*data-show=""`));   // Sharing stays open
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
  assert.match(page, /id="name-go"/); assert.match(page, /id="password-go"/); assert.match(page, /href="\/account\?delete=1"/);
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
  const confirm = await text(req(a, "/account?delete=1", { session: s2 }));
  assert.match(confirm, /Delete your account\?/); assert.match(confirm, /id="confirm-cancel-account"[^>]*href="\/account"/); assert.match(confirm, /<dialog id="confirm-account" open="" data-confirm=""/);
  const gone = await req(a, "/account/delete", { method: "POST", body: {}, session: s2, fx: false });
  assert.deepEqual([gone.status, gone.headers.get("location")], [303, "/signin"]);
  const again = await req(a, "/signin", { body: { email: "ana@example.com", password: "a brand new pass phrase" } });
  assert.match(await again.text(), /Wrong email or password/);
});

// ---- Shared Todo's due-dates module and the task row on the pages (units `build: the live app takes due dates and the
// completed view` and `build: the live app takes the task row`): the date on a row and its popover, the emoji, set my
// place; the Today and Completed pages left with `build: the live app drops Today and Completed`. The tests' clock reads 2026-12-04 00:00Z, so 2026-12-04 is today in Calendar Time's
// default place, UTC, where the reader holds no place of their own (Term caller's place; no app place: App permission
// 61, 62 deleted).
test("Job 8 on the page: the author's date is a button opening the date picker popover; set due date and No date; an overdue date alone is red; a day that is no date says so", async () => {
  const a = await fresh(); const ana = await person(a);
  const L = await withLists(a, ana, [["Groceries", ["Milk", "Eggs"]]]); const id = L.Groceries.id; const [milk, eggs] = L.Groceries.tasks;
  let html = await text(req(a, "/lists", { session: ana }));
  // no due day: `Due?`, a button opening the popover the page script fills; no No date while there is none
  assert.match(html, new RegExp(`<button type="button" id="date-${milk}" popovertarget="date-pop-${milk}"[^>]*>Due\\?</button>`));
  assert.match(html, new RegExp(`<div id="date-pop-${milk}" popover="auto" data-date-picker=""`));
  assert.match(html, new RegExp(`<form id="date-form-${milk}" data-col="date" method="post" action="/tasks/${milk}/due\\?list=${id}"`));
  assert.doesNotMatch(html, new RegExp(`id="date-clear-${milk}"`));
  html = await text(req(a, `/tasks/${milk}/due?list=${id}`, { body: { "due day": "2026-12-02" }, session: ana, fx: true }));
  // the date's words in the server's short form, which the page script redraws in the reader's day; overdue: red, the
  // date alone, never the row (App check 31)
  assert.match(html, new RegExp(`id="date-${milk}"[^>]*class="[^"]*text-destructive[^"]*"><time datetime="2026-12-02" data-day="2026-12-02">Dec 2</time><span data-overdue="">!</span></button>`));
  assert.doesNotMatch(new RegExp(`<li id="task-${milk}"[^>]*>`).exec(html)![0], /destructive/);
  assert.match(html, new RegExp(`id="date-${milk}"[^>]*autofocus=""|id="date-${milk}"`));
  assert.match(html, new RegExp(`<button type="button" id="date-clear-${milk}"[^>]*fx-action="/tasks/${milk}/due/clear\\?list=${id}"[^>]*>No date</button>`));
  html = await text(req(a, `/tasks/${eggs}/due?list=${id}`, { body: { "due day": "2026-12-04" }, session: ana, fx: true }));
  assert.doesNotMatch(new RegExp(`id="date-${eggs}"[^>]*>`).exec(html)![0], /destructive/);   // due today: not red
  assert.doesNotMatch(new RegExp(`id="date-${eggs}"[^>]*>.*?</button>`, "s").exec(html)![0], /data-overdue/);   // and no !
  // February 29 of a year with none: said on the list (Due Date's invalid-date); the picker offers only real dates
  html = await text(req(a, `/tasks/${eggs}/due?list=${id}`, { body: { "due day": "2026-02-29" }, session: ana, fx: true }));
  assert.equal(said(html, `said-${id}`), "That date will not work. Pick a day on the calendar.");
  html = await text(req(a, `/tasks/${milk}/due/clear?list=${id}`, { body: {}, session: ana, fx: true }));
  assert.match(html, new RegExp(`id="date-${milk}"[^>]*>Due\\?</button>`));
  // a done task's date is plain and not red; a done task with no due day shows no Due?
  await act(a.store, deps(), "complete", ana, { "list id": id, "task id": eggs });
  await act(a.store, deps(), "complete", ana, { "list id": id, "task id": milk });
  html = await text(req(a, "/lists", { session: ana }));
  assert.match(html, new RegExp(`<span id="date-${eggs}" data-col="date" class="block w-full px-3 py-2 text-right text-base text-muted-foreground"><time datetime="2026-12-04"`));
  assert.doesNotMatch(html, new RegExp(`id="date-${milk}"|Due\\?`));
});

test("Job 4: a member removes a task another person added and brings it back, and its claim stands; the X is on a member's row", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com");
  const L = await withLists(a, ana, [["Groceries", ["Milk", "Eggs"]]]); const id = L.Groceries.id; const [milk] = L.Groceries.tasks;
  await req(a, "/invite/accept", { body: { t: (await inviteBy(a, ana, id, "bo@example.com")).link!.searchParams.get("t")! }, session: bo });
  await act(a.store, deps(), "take", ana, { "list id": id, "task id": milk });
  const before = card(await text(req(a, "/lists", { session: bo })), id);
  assert.match(before, new RegExp(`<button id="delete-${milk}"[^>]*aria-label="Delete: Milk"`));
  // the member's X: the reply reads the card again without the task, and the toast with its Undo names it
  const gone = await text(req(a, `/tasks/${milk}/delete?list=${id}`, { body: {}, session: bo, fx: true }));
  assert.deepEqual(words(gone, id), ["Eggs"]);
  assert.match(gone, new RegExp(`id="removed-${milk}"`));
  assert.match(gone, new RegExp(`id="undo-${milk}"`));
  // the member's Undo: the task is back in its place, held by ana as before
  const back = await text(req(a, `/tasks/${milk}/restore?list=${id}`, { body: {}, session: bo, fx: true }));
  assert.deepEqual(words(back, id), ["Milk", "Eggs"]);
  assert.match(card(await text(req(a, "/lists", { session: ana })), id), new RegExp(`id="who-${milk}"`));
  // a person who is not on the list is still refused
  const cy = await person(a, "cy@example.com");
  assert.equal(said(await text(req(a, `/tasks/${milk}/delete?list=${id}`, { body: {}, session: cy, fx: true })), "lists-said"), "That list is not there. Go back to your lists.");
});

test("Job 8 and 9 on the page: a member's words and date are plain text, no Due?, and the X is there; anyone on the list sets the one emoji; the setter clears it; the author replaces it (replace reaction); to anyone else it is no button", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com"); const cy = await person(a, "cy@example.com");
  const L = await withLists(a, ana, [["Groceries", ["Milk", "Eggs"]]]); const id = L.Groceries.id; const [milk, eggs] = L.Groceries.tasks;
  await act(a.store, deps(), "set due date", ana, { "list id": id, "task id": milk, "due day": "2026-12-10" });
  for (const [who, email] of [[bo, "bo@example.com"], [cy, "cy@example.com"]] as const)
    await req(a, "/invite/accept", { body: { t: (await inviteBy(a, ana, id, email)).link!.searchParams.get("t")! }, session: who });
  let bos = card(await text(req(a, "/lists", { session: bo })), id);
  // a member's row: checkbox, words, date, the Assignee control, emoji, X; no Due? (the member's row bullet)
  assert.match(bos, new RegExp(`<span id="date-${milk}" data-col="date" class="block w-full px-3 py-2 text-right text-base text-muted-foreground"><time datetime="2026-12-10" data-day="2026-12-10">Dec 10</time></span>`));
  assert.doesNotMatch(bos, /popovertarget="date-pop-|Due\?|contenteditable/);
  assert.match(bos, new RegExp(`<button id="delete-${milk}"`));
  // with none set: ☺, shown on hover or focus where the device hovers, opening the six (the emoji bullet)
  assert.match(bos, new RegExp(`<button id="emoji-${milk}" popovertarget="emoji-pop-${milk}" aria-label="Set an emoji: Milk" class="[^"]*\\[@media\\(hover:hover\\)\\]:opacity-0[^"]*"><svg [^>]*data-add-reaction=""[^>]*>.*?</svg></button>`));
  assert.deepEqual([...new RegExp(`<form id="emoji-pop-${milk}" popover="auto"[^>]*>(.*?)</form>`, "s").exec(bos)![1].matchAll(/name="reaction name" value="([^"]*)"[^>]*>([^<]*)</g)].map((m) => [m[1], m[2]]),
                   [["heart", "♥️"], ["fire", "🔥"], ["ice", "🧊"], ["thumbs-up", "👍"], ["thumbs-down", "👎"], ["eyes", "👀"]]);
  // bo sets 🔥: everyone reads the same emoji, Set by bo; to bo a tap clears it
  let html = await text(req(a, `/tasks/${milk}/react?list=${id}`, { body: { "reaction name": "fire" }, session: bo, fx: true }));
  assert.match(html, new RegExp(`<form data-col="react" class="flex shrink-0 justify-center who group/tip p-0" method="post" action="/tasks/${milk}/unreact\\?list=${id}"`));
  // the emoji is the button's words, no label over them (the design round's pass 4); who set it in shadcn/ui's Tooltip
  // beside the button, the text itself, never the browser's title (global rule 13)
  assert.match(html, new RegExp(`<button id="emoji-${milk}" class="[^"]*">🔥</button><span class="tip">Set by bo@example.com</span>`));
  assert.doesNotMatch(html, /title="Set by/);
  // to cy, another member: the emoji with its words, no button, and no tab stop: a tip with no action takes no focus
  const cys = card(await text(req(a, "/lists", { session: cy })), id);
  assert.match(cys, new RegExp(`<span id="emoji-${milk}" class="grid place-items-center p-2.5 text-xl leading-5">🔥</span><span class="tip">Set by bo@example.com</span>`));
  assert.equal(said(await text(req(a, `/tasks/${milk}/react?list=${id}`, { body: { "reaction name": "ice" }, session: cy, fx: true })), `said-${id}`),
               "Someone already set this task&#39;s emoji.");
  // to ana, the author: a button opening the six, the set one marked, each calling replace reaction, with Clear calling
  // clear any reaction (the replace reaction and clear any reaction rows)
  const anas = card(await text(req(a, "/lists", { session: ana })), id);
  assert.match(anas, new RegExp(`<button id="emoji-${milk}" popovertarget="emoji-pop-${milk}" class="[^"]*">🔥</button><span class="tip">Set by bo@example.com</span>`));
  assert.match(anas, new RegExp(`<form id="emoji-pop-${milk}" popover="auto" method="post" action="/tasks/${milk}/replace\\?list=${id}"`));
  assert.match(anas, new RegExp(`<button type="button" id="emoji-clear-${milk}"[^>]*fx-action="/tasks/${milk}/unreact-any\\?list=${id}"`));
  html = await text(req(a, `/tasks/${milk}/replace?list=${id}`, { body: { "reaction name": "ice" }, session: ana, fx: true }));
  assert.match(html, new RegExp(`id="emoji-${milk}"[^>]*>🧊</button><span class="tip">Set by ana@example.com</span>`));
  html = await text(req(a, `/tasks/${milk}/unreact?list=${id}`, { body: {}, session: ana, fx: true }));
  assert.match(html, new RegExp(`id="emoji-${milk}" popovertarget="emoji-pop-${milk}" aria-label="Set an emoji: Milk"`));
  // bo sets it, then clears it by a tap
  await req(a, `/tasks/${eggs}/react?list=${id}`, { body: { "reaction name": "eyes" }, session: bo, fx: true });
  bos = card(await text(req(a, `/tasks/${eggs}/unreact?list=${id}`, { body: {}, session: bo, fx: true })), id);
  assert.match(bos, new RegExp(`id="emoji-${eggs}" popovertarget=`));
});

test("Job 10 on the page: no row offers Move to now; a move to list redraws both cards and says Moved to <list> in a toast; a list holding the words says so", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com");
  const L = await withLists(a, ana, [["Home", ["Call the bank", "Milk"]], ["Work", ["Milk"]]]);
  const B = await withLists(a, bo, [["Bo's", []]]);
  await req(a, "/invite/accept", { body: { t: (await inviteBy(a, bo, B["Bo's"].id, "ana@example.com")).link!.searchParams.get("t")! }, session: ana });
  const [bank, milk] = L.Home.tasks;
  assert.doesNotMatch(await text(req(a, "/lists", { session: ana })), /move-to-|Move to/);   // the words bullet: Move to waits
  let html = await text(req(a, `/tasks/${bank}/move?list=${L.Home.id}`, { body: { to: L.Work.id }, session: ana, fx: true }));
  assert.ok(html.startsWith('<section id="lists"'));
  assert.deepEqual(words(html, L.Home.id), ["Milk"]);
  assert.deepEqual(words(html, L.Work.id), ["Milk", "Call the bank"]);            // at the bottom
  assert.match(html, new RegExp(`<p id="moved-${L.Work.id}" data-toast=""[^>]*>.*?<span role="status" class="mr-auto leading-normal">Moved to Work\\.</span>`));
  html = await text(req(a, `/tasks/${milk}/move?list=${L.Home.id}`, { body: { to: L.Work.id }, session: ana, fx: true }));
  assert.equal(said(html, `said-${L.Home.id}`), "The other list already has that task.");
  html = await text(req(a, `/tasks/${milk}/move?list=${L.Home.id}`, { body: { to: B["Bo's"].id }, session: ana, fx: true }));
  assert.equal(said(html, `said-${L.Home.id}`), "Only the author of both lists can move a task between them.");
});

test("set my place on the lists page's load: the lists read again in the reader's own day; /today, /completed and a list's /completed answer the app's not-found", async () => {
  const a = await fresh(); const ana = await person(a);
  const L = await withLists(a, ana, [["Home", ["Milk"]]]); const id = L.Home.id; const [milk] = L.Home.tasks;
  await act(a.store, deps(), "set due date", ana, { "list id": id, "task id": milk, "due day": "2026-12-03" });
  const main = await text(req(a, "/lists", { session: ana }));
  // the page calls set my place on load, then reads the lists again in that place (Term caller's place)
  assert.match(main, /<form id="place" method="post" action="\/place" hidden="" fx-action="\/place" fx-method="post" fx-target="#lists" fx-swap="morph">/);
  assert.doesNotMatch(/<form id="place".*?<\/form>/s.exec(main)![0], /name="then"/);
  // no place of the reader's own: the default place, UTC, where 2026-12-03 has ended, so milk is overdue, its date red
  assert.match(new RegExp(`id="date-${milk}"[^>]*>`).exec(main)![0], /text-destructive/);
  // in Los Angeles it is still 2026-12-03: milk is due today there, not red
  const there = await text(req(a, "/place", { body: { "time zone": "America/Los_Angeles", "week start": "sunday" }, session: ana, fx: true }));
  assert.ok(there.startsWith('<section id="lists"'));
  assert.doesNotMatch(new RegExp(`id="date-${milk}"[^>]*>`).exec(there)![0], /destructive/);
  // the deleted pages: the app's own not-found, signed in or out
  for (const path of ["/today", "/completed", `/lists/${id}/completed`]) {
    for (const session of [ana, undefined]) {
      const r = await req(a, path, session ? { session } : {});
      assert.equal(r.status, 404, path);
      assert.match(await r.text(), />That page is not here</);
    }
  }
});

// ---- the task row comp (assets/design/task-row-comp.md in grace-council; library/apps/shared-todo/index.md at
// 1b6778f3, the page standing where the two differ), rule by rule, as far as the server's answer and the browser's date
// words (dates.js) show it; what a browser does with them (the edit in place, the toast's fade, the accordion) is
// morph.test.tsx's.
test("the task row comp, rules 1, 8, 10, 15: one row, left to right; X always shown; the date under the words on a narrow screen; the row lights on hover", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com");
  const L = await withLists(a, ana, [["Groceries", ["Pay feed bill"]]]); const id = L.Groceries.id; const t = L.Groceries.tasks[0];
  await req(a, "/invite/accept", { body: { t: (await inviteBy(a, ana, id, "bo@example.com")).link!.searchParams.get("t")! }, session: bo });
  await act(a.store, deps(), "set due date", ana, { "list id": id, "task id": t, "due day": "2026-12-05" });
  await req(a, `/tasks/${t}/take?list=${id}`, { body: {}, session: bo });
  await req(a, `/tasks/${t}/react?list=${id}`, { body: { "reaction name": "thumbs-up" }, session: bo });
  const row = new RegExp(`<li id="task-${t}"[^>]*>(.*?)</li>(?=<li id="task-|</ol>)`, "s").exec(await text(req(a, "/lists", { session: ana })))![0];
  const order = [`check-${t}`, `words-${t}`, `date-${t}`, `assignee-${t}`, `emoji-${t}`, `delete-${t}`].map((x) => row.indexOf(`id="${x}"`));
  assert.ok(order.every((x) => x > 0), JSON.stringify(order));
  assert.deepEqual(order, [...order].sort((x, y) => x - y));                     // rule 1 and 27: checkbox, words, date, the Assignee control (the circle of the person on it, in it), emoji, X
  assert.doesNotMatch(row, /panel|edit-words|<a id="words-/);                     // rule 1: no row opens a panel
  assert.doesNotMatch(new RegExp(`<button id="delete-${t}"[^>]*>`).exec(row)![0], /opacity-0/);   // rule 8: X always shown
  // rule 10 and the row's parts: the li is the one flex container, its parts its direct
  // children at one gap, no wrapper div and no slot holding room for a part that is absent
  assert.doesNotMatch(row, /<div why=|(?<![-\w])w-20\b|\bw-11\b/);
  assert.match(row, /^<li id="task-[^"]*" class="group\/row rounded-md text-base transition-colors hover:bg-muted\/30"/);   // rule 15
});

test("the task row comp, rules 2, 4, 11, 16: the date's words in the reader's own day, the picker's shortcuts and month, never a year (dates.js, Temporal)", () => {
  const today = "2026-12-16";   // the comp's Wednesday
  assert.deepEqual(["2026-12-16", "2026-12-17", "2026-12-15", "2026-12-18", "2026-12-22", "2026-12-23", "2026-12-28", "2026-12-12", "2027-01-05"].map((d) => D.words(d, today)),
                   ["Today", "Tomorrow", "Yesterday", "Friday", "Tuesday", "Dec 23", "Dec 28", "Dec 12", "Jan 5"]);
  // the shortcuts: Tomorrow; this week's and next week's Friday, the week from the reader's week start; each month's last day
  assert.deepEqual(D.picks(today, "sunday"), [["Today", "2026-12-16"], ["Tomorrow", "2026-12-17"], ["This week", "2026-12-18"], ["Next week", "2026-12-25"],
                                              ["This month", "2026-12-31"], ["Next month", "2027-01-31"]]);
  // Next week the Friday of the week after the reader's, each week by the reader's week start: Sunday 2026-12-27 opens
  // a Sunday week (Friday Jan 1, then Jan 8) but closes a Monday one (Friday Dec 25, then Jan 1); Next month the last
  // day of the month after the reader's, February's in a year with no leap day
  assert.deepEqual(D.picks("2026-12-27", "sunday").slice(2, 4), [["This week", "2027-01-01"], ["Next week", "2027-01-08"]]);
  assert.deepEqual(D.picks("2026-12-27", "monday").slice(2, 4), [["This week", "2026-12-25"], ["Next week", "2027-01-01"]]);
  assert.deepEqual(D.picks("2027-01-31", "monday").slice(4), [["This month", "2027-01-31"], ["Next month", "2027-02-28"]]);
  // the month calendar as the comp draws December 2026: Su to Sa, the 1st a Tuesday, no year in its name
  const m = D.month(2026, 12, "sunday");
  assert.equal(m.name, "December");
  assert.deepEqual(m.heads, ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]);
  assert.deepEqual(m.weeks.map((w: (string | null)[]) => w.map((d) => (d ? Number(d.slice(8)) : 0))),
                   [[0, 0, 1, 2, 3, 4, 5], [6, 7, 8, 9, 10, 11, 12], [13, 14, 15, 16, 17, 18, 19], [20, 21, 22, 23, 24, 25, 26], [27, 28, 29, 30, 31, 0, 0]]);
  assert.deepEqual(D.month(2026, 12, "monday").heads, ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]);
  assert.equal(D.weekStart("en-US"), "sunday");
  assert.equal(D.weekStart("en-GB"), "monday");
});

test("the task row comp, rules 19 and 20: one list open at a time, the one opened last on load, a new list opening itself; the top menu, New list under the lists", async () => {
  const a = await fresh(); const s = await person(a);
  const L = await withLists(a, s, [["Groceries", ["Milk"]], ["Work", ["Invoice"]]]);
  const opens = (html: string) => [...html.matchAll(/<details id="open-([^"]*)" name="lists"( open="")?/g)].filter((m) => m[2]).map((m) => m[1]);
  assert.deepEqual(opens(await text(req(a, "/lists", { session: s }))), [L.Groceries.id]);   // a first visit: the top list
  // the list opened last (the page script's cookie) opens on load; one gone opens the top list
  const withOpen = (open: string) => a.app.request("/lists", { headers: { cookie: `${COOKIE}=${s}; todo_open=${open}` } });
  const html = await text(withOpen(L.Work.id));
  assert.deepEqual(opens(html), [L.Work.id]);
  assert.deepEqual(opens(await text(withOpen("gone"))), [L.Groceries.id]);
  // a new list opens itself and is kept as the one opened last
  const r = await req(a, "/lists", { body: {}, session: s });
  const made = /id="add-([^"]*)"[^>]*autofocus=""/.exec(await r.text())![1];
  assert.match(r.headers.get("set-cookie") ?? "", new RegExp(`todo_open=${made}`));
  // rule 20 as rule 22 redraws it: the top menu, the title on the left, you on the right (no Today, no Completed), its
  // items wrapping; below it only the lists, then a rule and New list, shaped like a closed list
  const page = await text(withOpen(L.Work.id));
  assert.match(page, /<header id="top" class="[^"]*"><div class="[^"]*flex-wrap[^"]*"><div[^>]*><h1[^>]*>(?:<a[^>]*>)?TOTO 🐕(?:<\/a>)?<\/h1>.*?<\/div><nav[^>]*><div class="ml-auto"><button id="you-button"/s);
  assert.match(page, /<\/section><hr class="my-1 border-border"\/><form id="new-list-form"[^>]*><input type="hidden" name="request key" value="[^"]+"\/><button id="new-list" class="flex w-full[^"]*rounded-xl border[^"]*"/);
});

// ---- the second pass (unit `build: the live app takes the task row, second pass`; library/apps/shared-todo/index.md at
// 386f4ca4, the list page's bullets, and the task row comp's rule 22 a to e)

test("the task row comp, rule 22 a to e: the top menu as the site's header, the lists at a page's width, TOTO 🐕 and its tagline, the ⋯ menu's Share, ☺ on hover and focus", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com");
  const L = await withLists(a, ana, [["Groceries", ["Milk"]], ["Work", ["Invoice"]]]); const id = L.Groceries.id; const milk = L.Groceries.tasks[0];
  const page = await text(req(a, "/lists", { session: ana }));
  // (a) a bar across the window with a line under it, drawn as gracecommons.dev's header (its items in a centred
  // max-w-5xl px-6), not a card: no .raised, no rounded edge, no shadow, no narrow column; no moving background
  const header = /<header[^>]*>.*?<\/header>/s.exec(page)![0];
  assert.match(header, /^<header id="top" class="[^"]*\bborder-b\b[^"]*">/);
  assert.doesNotMatch(/^<header[^>]*>/.exec(header)![0], /raised|rounded|shadow|max-w-|mx-auto|sticky/);
  assert.match(header, /^<header[^>]*><div class="mx-auto flex max-w-5xl [^"]*px-6[^"]*">/);
  assert.doesNotMatch(header, /<canvas|<video|animate-|background-image|bg-\[url/);
  // the title at the left, the you menu alone at the right
  assert.match(header, /<h1[^>]*>(?:<a[^>]*>)?TOTO 🐕(?:<\/a>)?<\/h1><p id="tagline" class="hidden [^"]*sm:block[^"]*">your AI native everything list<\/p><\/div><nav aria-label="The app" class="[^"]*grow[^"]*"><div class="ml-auto"><button id="you-button"/);
  assert.equal(page.match(/<h1/g)?.length, 1);
  // (b) the lists at the page's width, the header's items' width and edges, not a phone's column
  assert.match(page, /<\/header><main class="mx-auto w-full max-w-5xl px-6 [^"]*">/);
  assert.doesNotMatch(page, /max-w-2xl/);
  // (c) the gateway's card title is not the top menu: it keeps its own words (the comp: the sign-in pages not redrawn)
  assert.match(await text(req(a, "/signin")), /<h1 id="signin-title"[^>]*>Todo<\/h1>/);
  // (d) Share is the first item of the list's ⋯ menu, and opens Sharing's popover with no call
  assert.match(card(page, id), new RegExp(`id="sharing-${id}-go"[^>]*popovertarget="sharing-${id}">Share</button>`));
  assert.doesNotMatch(card(page, id), /id="people-/);
  const opened = await text(req(a, `/lists/${id}/card?sharing=${id}`, { session: ana, fx: true }));
  assert.match(opened, new RegExp(`<section id="sharing-${id}"[^>]*data-show=""`));
  // once the author invites, Sharing names the invited email; on accept, the person
  const { html, link } = await inviteBy(a, ana, id, "bo@example.com");
  assert.equal(circleWords(html, id), "bo@example.com, invited");
  assert.match(card(html, id), /<span class="avatar invited" aria-hidden="true">B</);
  await req(a, "/invite/accept", { body: { t: link!.searchParams.get("t")! }, session: bo });
  const now = await text(req(a, "/lists", { session: ana }));
  assert.equal(circleWords(now, id), "bo@example.com");
  assert.doesNotMatch(card(now, id).match(/<section id="sharing-[^"]*" popover="auto".*?<\/section>/s)![0], /avatar invited/);
  // the other list, still no one else on it, has the same menu
  assert.match(card(now, L.Work.id), /id="sharing-[^"]*-go"[^>]*>Share<\/button>/);
  // a member's menu holds Share alone, and Sharing names the author
  const bos = await text(req(a, "/lists", { session: bo }));
  assert.match(card(bos, id), /id="sharing-[^"]*-go"[^>]*>Share<\/button>/);
  assert.doesNotMatch(card(bos, id), /id="delete-[a-z0-9]*"[^>]*Delete list/);
  assert.equal(circleWords(bos, id), "ana@example.com");
  // (e) ☺ stays hidden until its row's hover or focus where the device hovers (rule 18; the morph test (f) in a browser)
  assert.match(card(now, id), new RegExp(`<button id="emoji-${milk}"[^>]*class="[^"]*\\[@media\\(hover:hover\\)\\]:opacity-0 group-hover/row:opacity-100 group-focus-within/row:opacity-100[^"]*"><svg [^>]*data-add-reaction=""[^>]*>.*?</svg></button>`));
});

// ---- the third pass (unit `app: Shared Todo's screen, third pass`; the task row comp's rule 23 a to i): what
// the server writes; the morph test (x) checks it in a browser

test("the task row comp, rule 23 a to i: p-12, the X at 30%, the dashed border, Sharing a popover and nothing opened inside a card, the top row's hover, the Tooltip", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com");
  const L = await withLists(a, ana, [["Groceries", ["Milk"]], ["Work", ["Invoice"]]]); const id = L.Groceries.id; const milk = L.Groceries.tasks[0];
  await req(a, "/invite/accept", { body: { t: (await inviteBy(a, ana, id, "bo@example.com")).link!.searchParams.get("t")! }, session: bo });
  await inviteBy(a, ana, id, "cy@example.com");
  await req(a, `/tasks/${milk}/take?list=${id}`, { body: {}, session: bo });
  const page = await text(req(a, "/lists", { session: ana }));
  const g = card(page, id), w = card(page, L.Work.id);
  // (a) the top menu's items, and (b) the lists, keep a padding of 12 on a wide screen, so their edges still meet
  assert.match(page, /<header id="top"[^>]*><div class="mx-auto flex max-w-5xl [^"]*\bsm:p-12\b[^"]*">/);
  assert.match(page, /<main class="mx-auto w-full max-w-5xl [^"]*\bsm:p-12\b[^"]*">/);
  // (c) the X at 30% until its row is hovered or holds focus, where the device hovers
  assert.match(g, new RegExp(`<button id="delete-${milk}" class="[^"]*\\[@media\\(hover:hover\\)\\]:opacity-30 group-hover/row:opacity-100 group-focus-within/row:opacity-100[^"]*"`));
  // (d) the invited person's dashed circle takes New list's dashed border
  assert.match(page, /<button id="new-list" class="[^"]*\bborder border-dashed\b/);
  assert.match(/<section id="sharing-[^"]*" popover="auto".*?<\/section>/s.exec(g)![0], /<span class="avatar invited" aria-hidden="true">C</);
  assert.match(readFileSync(new URL("./screen.css", import.meta.url), "utf8"), /\.avatar\.invited \{ border: 1px dashed var\(--border\); background-color: var\(--card\); color: var\(--foreground\); \}/);
  // (e) Sharing is a popover from the ⋯ menu's Share, in the list's details after its summary: the people, each pending
  // invitation with Cancel, the email field and Send invite, and no line of warning
  for (const [c, listId] of [[g, id], [w, L.Work.id]] as const) {
    const pop = c.indexOf(`<section id="sharing-${listId}" popover="auto"`);
    assert.ok(pop > c.indexOf("</summary>") && pop < c.indexOf("</details>"), "Sharing inside the details, after the summary");
    assert.match(c, new RegExp(`id="sharing-${listId}-go"[^>]*popovertarget="sharing-${listId}">Share</button>`));
  }
  assert.doesNotMatch(w, /<details[^>]* open=""/);                               // Work stands closed
  const sharing = /<section id="sharing-[^"]*" popover="auto".*?<\/section>/s.exec(g)![0];
  assert.match(sharing, />bo@example\.com</);
  assert.match(sharing, /cy@example\.com<\/span><span data-badge=""[^>]*>invited<\/span>.*?>Cancel<\/button>/s);
  assert.match(sharing, /id="invite-email-[^"]*".*id="invite-send-[^"]*"[^>]*>Send invite</s);
  assert.doesNotMatch(page, /can&#39;t be unsent/);
  // (f) nothing opens inside a card: a card's details hold its rows, its add field and a refusal's words alone; the
  // delete list confirm and invite's confirm stand over the page, outside every card; the toast at the window's foot
  const inside = (html: string, listId: string) => /<details.*?<\/details>/s.exec(card(html, listId))![0];
  // Sharing's popover stands in the details after the summary, the one section there
  assert.equal(inside(page, id).match(/<section/g)?.length, 1);
  assert.doesNotMatch(inside(page, id), /<dialog/);
  const confirm = await text(req(a, `/lists/piece?confirm=${id}`, { session: ana, fx: true }));
  assert.match(confirm, new RegExp(`</section><hr[^>]*>.*<dialog id="confirm-${id}" open=""[^>]*class="fixed inset-0`, "s"));
  assert.doesNotMatch(card(confirm, id), /<dialog/);
  const removed = await text(req(a, `/tasks/${milk}/delete?list=${id}`, { body: {}, session: ana }));
  assert.doesNotMatch(inside(removed, id), /Task removed/);
  assert.match(card(removed, id), new RegExp(`</details>.*<form id="removed-${milk}" data-toast=""[^>]*class="fixed right-6 bottom-6`, "s"));
  await req(a, `/tasks/${milk}/restore?list=${id}`, { body: {}, session: ana });
  // (g) a list's top row lights on hover as a task's row does (the summary's own hover: nothing sits over it now)
  assert.match(g, /<summary class="[^"]*transition-colors hover:bg-muted\/30[^"]*"/);
  // (h) the person's circle on a row says who in shadcn/ui's Tooltip, its look and its arrow (screen.css's `.tip`, the
  // design round's pass 4), and no title of the browser's
  const who = new RegExp(`<span id="who-${milk}"[^>]*>.*?</span></span>`, "s").exec(card(await text(req(a, "/lists", { session: ana })), id))![0];
  assert.match(who, /class="who group\/tip"/);
  assert.doesNotMatch(who, /title=/);
  assert.match(who, /<span class="tip">bo@example\.com is on it<\/span>/);
  const css = readFileSync(new URL("./screen.css", import.meta.url), "utf8");
  assert.match(css, /\.tip \{[^}]*background-color: var\(--foreground\)[^}]*color: var\(--background\)/);
  assert.match(css, /\.tip::after \{[^}]*rotate: 45deg; border-radius: 2px; background-color: var\(--foreground\)/);
  // (i) no Share button in the header, so no icon of it either, and no 👤 emoji
  assert.doesNotMatch(w, /<\/svg> Share<\/button>/);
  assert.doesNotMatch(page, /👤/);
});

test("the task row comp, rule 23j: Your account wears the lists page's top menu and main, with its own heading and the way back", async () => {
  const a = await fresh(); const ana = await person(a);
  const L = await withLists(a, ana, [["Groceries", ["Milk"]], ["Work", ["Invoice"]]]);
  const open = (path: string) => text(a.app.request(path, { headers: { cookie: `${COOKIE}=${ana}; todo_open=${L.Work.id}` } }));
  const bar = (html: string) => /<header id="top".*?<\/header>/s.exec(html)![0];
  const same = bar;
  const lists = await open("/lists");
  const main = /<main class="[^"]*">/.exec(lists)![0];
  for (const [path, h1, back] of [["/account", "Your account", "account-back"]]) {
    const page = await open(path);
    // the one top menu, the title a line of text in place of the h1, so the page's own heading is its one h1
    assert.equal(same(page), same(lists).replace(/<h1>(<a [^>]*>TOTO 🐕<\/a>)<\/h1>/, '<p class="text-2xl font-semibold">$1</p>'), `${path}: the lists page's top menu`);
    assert.match(page, /id="you-email"[^>]*>ana@example\.com</);
    assert.ok(page.includes(`</header>${main}`), `${path}: the lists page's main`);
    assert.equal(page.match(/<h1[^>]*>/g)?.[0], '<h1>');
    assert.match(page, new RegExp(`<h1>${h1}</h1>[^]*?<a id="${back}"[^>]*href="/lists">← Your lists</a>`));
    // the page's one h1; its sections' titles h2, no cards, a separator above each (account-comp.md)
    assert.equal(page.match(/<h1/g)?.length, 1, `${path}: one h1`);
    assert.deepEqual([...page.matchAll(/<h2 id="([^"]*)">([^<]*)<\/h2>/g)].map((m) => [m[1], m[2]]),
                     [["name-title", "Your name"], ["password-title", "Change password"], ["delete-title", "Delete account"]]);
    assert.doesNotMatch(page, /max-w-2xl|class="raised/);
    // one size per heading level, set once in the stylesheet (global rule 20b): no heading carries a size or weight class
    for (const html of [page, lists]) assert.doesNotMatch(html, /<h[1-6] [^>]*class="[^"]*\b(text-(xs|sm|base|lg|xl|\dxl)|font-(medium|semibold|bold)|tracking-tight)\b/);
    assert.equal(page.match(/<hr class="border-border"\/?>/g)?.length, 3, `${path}: three separators`);
    assert.doesNotMatch(page, /<section id="(name|password|delete)"[^>]*class="[^"]*(border|shadow|bg-card)/, `${path}: no cards`);
    assert.doesNotMatch(page, /id="(name-go|password-go|delete-account)"[^>]*w-full/, `${path}: buttons as wide as their words`);
  }
  // the sign-in pages keep their own card, no top menu
  assert.doesNotMatch(await text(req(a, "/signin")), /id="top"/);
});

// ---- the design round's pass 3 (unit `app: Shared Todo's screen, design round pass 3`): look only.
test("pass 3: every popover is placed by the browser (CSS anchor positioning): each takes its button's anchor, and the page script places none", async () => {
  const a = await fresh(); const ana = await person(a);
  const L = await withLists(a, ana, [["Groceries", ["Milk"]], ["Work", []]]); const id = L.Groceries.id; const milk = L.Groceries.tasks[0];
  const page = await text(req(a, "/lists", { session: ana }));
  // each popover: the `pop` class (screen.css) and the anchor its button names, in the scope that holds both
  const pops = [...page.matchAll(/<(\w+) id="([^"]*)" popover="auto"[^>]*class="([^"]*)"/g)].map((m) => [m[2], m[3]]);
  assert.deepEqual(pops.map(([p]) => p).sort(), [`date-pop-${milk}`, `emoji-pop-${milk}`, `menu-${id}`, `menu-${L.Work.id}`, `sharing-${id}`, `sharing-${L.Work.id}`, "you"].sort());
  for (const [p, cls] of pops) {
    assert.match(cls, /(^| )pop( |$)/, `${p}: placed by screen.css's pop`);
    assert.doesNotMatch(cls, /\bfixed\b|inset-auto|\bm-0\b/, `${p}: no placing of its own`);
    const name = /\[position-anchor:(--[a-z]+)\]/.exec(cls)?.[1];
    assert.ok(name, `${p}: takes an anchor`);
    // its button names that anchor: for Sharing, the list's ⋯ (Share, in ⋯'s menu, only opens it)
    const button = (p.startsWith("sharing-") ? new RegExp(`<button id="menu-button-${p.slice(8)}"[^>]*>`) : new RegExp(`<button[^>]*popovertarget="${p}"[^>]*>`)).exec(page)![0];
    assert.match(button, new RegExp(`\\[anchor-name:${name}\\]`), `${p}: its button names ${name}`);
  }
  assert.match(page, new RegExp(`<form id="date-form-${milk}"[^>]*class="[^"]*\\[anchor-scope:--date\\]`));
  assert.match(page, new RegExp(`<section id="list-${id}"[^>]*class="[^"]*\\[anchor-scope:--menu\\]`));
  assert.doesNotMatch(page, /data-top=/);
  // the page script places nothing: no top, right or measured box
  const guard = readFileSync(new URL("./guard.js", import.meta.url), "utf8");
  assert.doesNotMatch(guard, /style\.(top|right|left|bottom)|getBoundingClientRect|innerHeight|clientWidth/);
  const css = readFileSync(new URL("./screen.css", import.meta.url), "utf8");
  assert.match(css, /position-try-fallbacks: flip-inline, --pop-wide, flip-block, flip-block flip-inline, --pop-foot;/);
  assert.match(css, /@supports not \(anchor-name: --a\) \{\s*\.pop, \.pop-start, \.pop-center \{ inset: 0; margin: auto; justify-self: auto; \}/);
});

// ---- the design round's pass 4 (unit `app: Shared Todo's screen, design round pass 4`): look only. A control's visible
// words are its name; nothing takes focus that does
// nothing; the person circle cut down.

/** Every element that carries an aria-label, with the words it shows a screen reader past its label: its text, less
 *  every part hidden from a screen reader (aria-hidden), read by the nesting of its tags. */
function labelled(html: string) {
  const VOID = new Set(["input", "img", "br", "hr", "meta", "link"]);
  const inner = (from: number, tag: string) => {
    const re = new RegExp(`<(/?)${tag}\\b[^>]*?(/?)>`, "g");
    re.lastIndex = from;
    let depth = 1, m;
    while ((m = re.exec(html))) { if (m[2]) continue; depth += m[1] ? -1 : 1; if (!depth) return html.slice(from, m.index); }
    return html.slice(from);
  };
  const shown = (part: string): string => {
    const m = /<(\w+)\b[^>]*\baria-hidden="true"[^>]*>/.exec(part);
    if (!m) return part.replace(/<[^>]*>/g, "").replace(/&nbsp;/g, " ").trim();
    const rest = part.slice(m.index + m[0].length);
    const tail = VOID.has(m[1]) || m[0].endsWith("/>") ? rest : (() => { const h = new RegExp(`<(/?)${m[1]}\\b[^>]*?(/?)>`, "g"); let d = 1, x; while ((x = h.exec(rest))) { if (x[2]) continue; d += x[1] ? -1 : 1; if (!d) return rest.slice(x.index + x[0].length); } return ""; })();
    return (shown(part.slice(0, m.index)) + " " + shown(tail)).trim();
  };
  return [...html.matchAll(/<(\w+)\b[^>]*\baria-label="([^"]*)"[^>]*?(\/?)>/g)].map((m) => {
    const body = VOID.has(m[1]) || m[3] ? "" : inner(m.index! + m[0].length, m[1]);
    return { tag: m[1], label: m[2], text: shown(body) };
  });
}

test("pass 4: no tabindex and no label over shown words anywhere on the lists page; the labels kept name controls with no words of their own", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com"); const cy = await person(a, "cy@example.com");
  const L = await withLists(a, ana, [["Groceries", ["Milk", "Eggs", "Bread"]], ["Work", ["Invoice"]]]); const id = L.Groceries.id;
  const [milk, eggs, bread] = L.Groceries.tasks;
  for (const [who, email] of [[bo, "bo@example.com"], [cy, "cy@example.com"]] as const)
    await req(a, "/invite/accept", { body: { t: (await inviteBy(a, ana, id, email)).link!.searchParams.get("t")! }, session: who });
  await inviteBy(a, ana, id, "dee@example.com");
  await req(a, `/tasks/${milk}/take?list=${id}`, { body: {}, session: bo });
  await req(a, `/tasks/${bread}/complete?list=${id}`, { body: {}, session: bo });
  await req(a, `/tasks/${milk}/react?list=${id}`, { body: { "reaction name": "fire" }, session: bo, fx: true });
  await act(a.store, deps(), "set due date", ana, { "list id": id, "task id": eggs, "due day": "2026-12-28" });
  // the author's page, with a toast, Sharing open, the confirm over it, after an invite; a member's; another member's
  const pages = [
    await text(req(a, "/lists", { session: ana })),
    await text(req(a, `/lists?sharing=${id}`, { session: ana })),
    await text(req(a, `/tasks/${eggs}/delete?list=${id}`, { body: {}, session: ana })),
    await text(req(a, `/lists?confirm=${id}`, { session: ana })),
    (await inviteBy(a, ana, id, "eve@example.com")).html,
    await text(req(a, "/lists", { session: bo })),
    await text(req(a, "/lists", { session: cy })),
    await text(req(a, "/account", { session: ana })),
  ];
  const kept = new Map<string, RegExp>([
    ["the lists piece, no heading of its own", /^Your lists$/], ["the top menu's nav, no heading of its own", /^The app$/],
    ["the add field, whose placeholder is no name (comp rule 0)", /^New task in .+/], ["the checkbox, a box and no words", /^(Complete|Reopen): .+/],
    ["the X, an icon", /^Delete: .+/], ["⋯, an icon", /^More list actions$/], ["☺, an icon", /^Set an emoji: .+/],
    ["the Assignee control, a button named for its assignee and the task's words (the Assignee bullet; comp rule 1), and its popover", /^Assignee(: .+)?$/],
    ["the date picker's popover, no heading", /^Pick a due date$/], ["the six's popover, no heading", /^Pick an emoji$/],
    ["the toast's X, an icon", /^Close$/], ["the connector address, a field with Copy beside it", /^Connector address$/], ["a password's eye, an icon", /^(Show|Hide) password$/],
    ["a list's card, named by the list", /^(Groceries|Work)$/],
    ["an editable field of words, named for what it is and not by the words it holds (WCAG 2.2, 4.1.2)", /^(List name|Task)$/],
  ]);
  for (const html of pages) {
    assert.doesNotMatch(html, /tabindex=/, "no tabindex: the markup's order is the tab order");
    assert.doesNotMatch(html, /\stitle="/, "no title repeating shown words");
    for (const { tag, label, text: words } of labelled(html)) {
      // a region (the lists, the nav, a popover) is named over what it holds, never by it: only a control or a span
      // takes its name from its words
      // and a textbox of editable words is named for what it is: `List name`, `Task`
      if (!["nav", "section", "form", "div", "menu", "dialog"].includes(tag) && !/^(List name|Task)$/.test(label) && !/^Assignee: /.test(label))
        assert.equal(words, "", `<${tag} aria-label="${label}"> shows "${words}": a label over shown words`);
      assert.ok([...kept.values()].some((re) => re.test(label)), `<${tag} aria-label="${label}">: not one of the labels kept`);
    }
  }
  // the date button's name is its printed words
  assert.match(pages[0], new RegExp(`<button type="button" id="date-${eggs}" popovertarget="date-pop-${eggs}" class="[^"]*"><time datetime="2026-12-28" data-day="2026-12-28">Dec 28</time></button>`));
  // the Assignee control's name is the person's and the task's words, Cancel, the you menu: their words alone
  assert.match(card(pages[5], id), new RegExp(`<button type="button" id="assignee-${milk}" popovertarget="assignee-pop-${milk}" aria-haspopup="menu" aria-label="Assignee: bo@example\\.com: Milk"`));
  assert.match(pages[1], /<button id="cancel-[^"]*" class="[^"]*">Cancel<\/button>/);
  assert.match(pages[0], /<button id="you-button" popovertarget="you" class="[^"]*">you <svg/);
});

test("pass 4: every person circle is the circle and its words, no tab stop, no role, no label; the words a Tooltip on hover alone", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com");
  const L = await withLists(a, ana, [["Groceries", ["Milk", "Bread"]]]); const id = L.Groceries.id; const [milk, bread] = L.Groceries.tasks;
  await req(a, "/invite/accept", { body: { t: (await inviteBy(a, ana, id, "bo@example.com")).link!.searchParams.get("t")! }, session: bo });
  await inviteBy(a, ana, id, "cy@example.com");
  await req(a, `/tasks/${milk}/take?list=${id}`, { body: {}, session: bo });
  await req(a, `/tasks/${bread}/complete?list=${id}`, { body: {}, session: bo });
  const g = card(await text(req(a, "/lists", { session: ana })), id);
  // the person circle's markup, the colour the render's palette
  assert.match(g, new RegExp(`<span id="who-${bread}" data-col="assignee" class="who group/tip"><span class="avatar bg-[a-z]+-[0-9]+" aria-hidden="true">B</span><span class="tip">Done by bo@example\\.com</span></span>`));
  assert.match(g, new RegExp(`<span id="who-${milk}" class="who group/tip"><span class="avatar bg-[a-z]+-[0-9]+" aria-hidden="true">B</span><span class="tip">bo@example\\.com is on it</span></span>`));
  assert.doesNotMatch(g, /id="people-/);                                           // the header holds no circles now
  // in Sharing the name is printed beside the circle: the circle alone, hidden from a screen reader
  const sharing = new RegExp(`<section id="sharing-${id}".*?</section>`, "s").exec(g)![0];
  assert.match(sharing, /<span class="avatar bg-[a-z]+-[0-9]+" aria-hidden="true">B<\/span><span class="min-w-0 wrap-anywhere">bo@example\.com<\/span>/);
  assert.doesNotMatch(g, /tabindex|role="img"|group-focus-visible\/tip|data-tooltip/);
  // the stylesheet: one class each, the Tooltip's look, shown on hover alone, the words never hidden from a reader
  const css = readFileSync(new URL("./screen.css", import.meta.url), "utf8");
  assert.doesNotMatch(css, /@apply/, "plain CSS on the theme's variables, no @apply (2026-12-18)");
  assert.match(css, /\.who \{ padding: calc\(var\(--spacing\) \* 2\); position: relative; anchor-name: --who; anchor-scope: all; \}/);
  assert.match(css, /\.avatar \{ display: inline-grid;[^}]*border-radius: 3\.4e38px[^}]*\}/);
  assert.match(css, /\.tip \{ pointer-events: none; z-index: 50; display: inline-flex;[^}]*background-color: var\(--foreground\)/);
  assert.match(css, /@media \(hover: hover\) \{\s*\.who:hover > \.tip \{ opacity: 1; scale: 1; translate: 0; \}/);
  assert.doesNotMatch(css.slice(css.indexOf(".who {")), /focus-visible \.tip|focus-within > \.tip|display: none|visibility: hidden/);
});

test("global rules 20e and 20f: every icon 20px, every icon-only button square from padding, one padding inside the name and words edit's ring", async () => {
  const src = readFileSync(new URL("./screen.tsx", import.meta.url), "utf8");
  const icons = /const Icon = \{.*?\n\};/s.exec(src)![0];
  assert.doesNotMatch(icons.replace(/check: [^\n]*/, ""), /class="size-(3\.5|4)\b/, "every icon size-5 but the check inside the checkbox's box");
  assert.match(src, /ghostIcon: "[^"]*\bp-2\.5"/);
  assert.match(src, /ghostTarget: "[^"]*\bp-2\.5"/);
  assert.doesNotMatch(src, /ghostIcon: "[^"]*size-/);
  const a = await fresh(); const ana = await person(a);
  const L = await withLists(a, ana, [["Groceries", ["Milk"]]]);
  const html = await text(a.app.request("/lists", { headers: { cookie: `${COOKIE}=${ana}; todo_open=${L.Groceries.id}` } }));
  assert.match(html, /<h2 id="name-[^"]*"[^>]*class="[^"]*px-3 py-2 /, "the list name's edit keeps the field's padding");
  assert.match(html, /<span id="words-[^"]*" contenteditable[^>]*class="[^"]*px-3 py-2 /, "a task's words the same");
});

test("the list header, HTML5 style (2026-12-18): no overlay, no computed padding; the ⋯ floats in the flow after the summary", async () => {
  const a = await fresh(); const ana = await person(a);
  const L = await withLists(a, ana, [["Groceries", ["Milk"]]]); const id = L.Groceries.id;
  const g = card(await text(req(a, "/lists", { session: ana })), id);
  assert.doesNotMatch(g, /data-top|\babsolute\b[^"]*right-2|style="padding-right/, "no overlay and no script-computed padding");
  assert.match(g, /<summary class="[^"]*\bpr-14\b[^"]*">/, "the summary's constant padding-right");
  const details = /<details.*?<\/details>/s.exec(g)![0];
  const more = details.indexOf('class="list-more ');
  assert.ok(more > details.indexOf("</summary>"), "the ⋯ after the summary, inside the details");
  assert.match(details.slice(more - 150, more + 30), /<button id="menu-button-[^"]*" popovertarget="menu-[^"]*" aria-label="More list actions"/);
  const css = readFileSync(new URL("./screen.css", import.meta.url), "utf8");
  assert.match(css, /\.list-more \{ float: right;/);
  assert.match(css, /--list-head: 3\.5rem/);
  assert.match(css, /details:not\(\[open\]\) > \.list-more \{ display: none; \}/);
});

test("AI members (ai-member-comp): Add AI in Sharing makes the agent, adds it, shows its key once with the connector's address; the AI shows with Lucide's bot and Remove; an empty name does nothing", async () => {
  const a = await fresh();
  const session = await person(a);
  const { Chores } = await withLists(a, session, [["Chores", ["feed the dog"]]]);
  const id = Chores.id;
  const page = await text(req(a, "/lists", { session }));
  assert.match(card(page, id), new RegExp(`<form id="add-ai-${id}" method="post" action="/lists/${id}/ai"`));
  const empty = await text(req(a, `/lists/${id}/ai`, { body: { name: " " }, session }));
  assert.doesNotMatch(empty, /id="ai-key-id/);
  const added = await text(req(a, `/lists/${id}/ai`, { body: { name: "Claude" }, session }));
  assert.match(added, new RegExp(`id="ai-key-${id}"`));
  assert.match(added, /Claude(&#39;|')s key, shown once:/);
  assert.match(added, /claude mcp add --transport http todo [^ ]*\/mcp --header &quot;Authorization: Bearer [^ ]+&quot;/);   // Use a key instead: the command, key filled in
  assert.match(added, new RegExp(`id="ai-address-${id}" readonly=""[^>]*value="[^"]*/mcp"`));            // the address, Copy beside it
  assert.match(added, /data-bot=""/);                       // Lucide's bot, in place of an initial
  assert.match(added, />Remove<\/button>/);
  const again = await text(req(a, "/lists", { session }));
  assert.doesNotMatch(again, /id="ai-key-id/);                    // the key is shown once
  const agent = /id="remove-ai-([^"]+)"/.exec(again)![1];
  const removed = await text(req(a, `/lists/${id}/ai/${agent}/remove`, { body: {}, session }));
  assert.doesNotMatch(removed, /data-bot=""/);
});

test("Add AI asks nothing (the Sharing bullet): one press posts to its route, no dialog is drawn at any time, and the page's address with `?ai=` draws none; the key shown once, Sharing open; an empty name calls nothing", async () => {
  const a = await fresh(); const session = await person(a);
  const L = await withLists(a, session, [["Chores", []], ["Work", []]]); const id = L.Chores.id;
  const agentsOf = async () => (await act(a.store, deps(), "read my lists", session, {}) as any).value.answer.agents;
  // the button is the form's own: it posts to the route at once, with no hidden `ai` and no GET to a confirm
  const form = new RegExp(`<form id="add-ai-${id}" method="post" action="/lists/${id}/ai"[^>]*fx-action="/lists/${id}/ai" fx-method="post"[^>]*>(.*?)</form>`, "s").exec(card(await text(req(a, "/lists", { session })), id))![1];
  assert.match(form, new RegExp(`id="ai-name-${id}" name="name"`));
  assert.match(form, new RegExp(`<button id="add-ai-send-${id}"[^>]*>Add AI</button>`));
  assert.doesNotMatch(form, /name="ai"|name="agent"/);
  // an address that names `?ai=` (an old link, a reload) draws no dialog, and calls nothing
  for (const q of [`ai=${id}&name=Claude`, `ai=${id}&name=+`, `ai=${id}&agent=x`]) {
    assert.doesNotMatch(await text(req(a, `/lists?${q}`, { session })), /<dialog|confirm-ai/);
    assert.doesNotMatch(await text(req(a, `/lists/piece?${q}`, { session, fx: true })), /<dialog|confirm-ai/);
  }
  assert.deepEqual(await agentsOf(), []);
  // an empty name sent anyway: nothing called, Sharing stands open on the name field
  const empty = await text(req(a, `/lists/${id}/ai`, { body: { name: " " }, session }));
  assert.doesNotMatch(empty, /<dialog/);
  assert.match(empty, new RegExp(`<section id="sharing-${id}"[^>]*data-show=""`));
  assert.match(empty, new RegExp(`id="ai-name-${id}"[^>]*autofocus=""`));
  assert.deepEqual(await agentsOf(), []);
  // one press: make agent, issue agent key, add agent; the key once, Sharing open, no dialog
  const added = await text(req(a, `/lists/${id}/ai`, { body: { name: "Claude" }, session }));
  assert.ok(added.startsWith('<section id="lists"'));
  assert.doesNotMatch(added, /<dialog/);
  assert.match(added, new RegExp(`id="ai-key-${id}"`));
  assert.match(added, new RegExp(`id="ai-key-copy-${id}"[^>]*autofocus=""`));            // focus where the key is copied
  assert.doesNotMatch(await text(req(a, "/lists", { session })), /id="ai-key-copy-[^"]*"[^>]*autofocus=""/);   // and nowhere on a page the key is not on
  assert.match(added, new RegExp(`<section id="sharing-${id}"[^>]*data-show=""`));
  assert.deepEqual((await agentsOf()).map((x: any) => [x.displayName, x.keyActive]), [["Claude", true]]);
  // a member's Sharing has no Add AI
  const bo = await person(a, "bo@example.com");
  await req(a, "/invite/accept", { body: { t: (await inviteBy(a, session, id, "bo@example.com")).link!.searchParams.get("t")! }, session: bo });
  assert.doesNotMatch(card(await text(req(a, "/lists", { session: bo })), id), /id="add-ai-|id="kept-ai-/);
  assert.doesNotMatch(await text(req(a, `/lists/piece?ai=${id}&name=Claude`, { session: bo, fx: true })), /<dialog/);
});

test("connected AIs (the Sharing bullet; read my lists' agents, App check 44, 45): beside Add AI, each assistant the author keeps with an active key not on the list, its mark and its lists; Add asks nothing and calls add agent; a revoked key is offered nowhere", async () => {
  const a = await fresh(); const session = await person(a);
  const L = await withLists(a, session, [["Chores", []], ["Work", []]]); const chores = L.Chores.id, work = L.Work.id;
  // none kept: no line
  assert.doesNotMatch(await text(req(a, "/lists", { session })), /id="kept-ai-/);
  await req(a, `/lists/${chores}/ai`, { body: { name: "Claude" }, session });
  const agent = ((await act(a.store, deps(), "read my lists", session, {})) as any).value.answer.agents[0].actorId;
  let page = await text(req(a, "/lists", { session }));
  // on Chores it is a person on the list, not offered; on Work it is offered, with its key mark and the lists it is on
  assert.doesNotMatch(card(page, chores), new RegExp(`id="kept-ai-${chores}-`));
  const line = new RegExp(`<li id="kept-ai-${work}-${agent}"[^>]*>(.*?)</li>`, "s").exec(card(page, work))?.[1] ?? "";
  assert.match(line, /<span class="min-w-0 wrap-anywhere">Claude<\/span>/);
  assert.match(line, />key active</);
  assert.match(line, />on Chores</);
  // Add asks nothing: the button is in a form that posts to the route, with no dialog and no hidden field
  assert.match(line, new RegExp(`<form class="ml-auto" method="post" action="/lists/${work}/ai/${agent}/add"[^>]*fx-method="post"[^>]*><button id="add-kept-ai-${work}-${agent}"`));
  assert.doesNotMatch(await text(req(a, `/lists/piece?ai=${work}&agent=${agent}`, { session, fx: true })), /<dialog|confirm-ai/);
  assert.doesNotMatch(card(await text(req(a, "/lists", { session })), work), new RegExp(`id="person-${work}-${agent}"`));
  // its one press: add agent of the list and that assistant; Sharing open, the assistant on the list, offered no more
  const added = await text(req(a, `/lists/${work}/ai/${agent}/add`, { body: {}, session }));
  assert.doesNotMatch(added, /<dialog/);
  assert.match(card(added, work), new RegExp(`id="person-${work}-${agent}"`));
  assert.doesNotMatch(added, /id="kept-ai-/);
  // a third list offers it, on both lists; Remove (remove agent, then revoke agent key) leaves it offered nowhere
  const { Home } = await withLists(a, session, [["Home", []]]);
  page = await text(req(a, "/lists", { session }));
  assert.match(card(page, Home.id), />on Chores, Work</);
  await req(a, `/lists/${work}/ai/${agent}/remove`, { body: {}, session });
  assert.doesNotMatch(await text(req(a, "/lists", { session })), /id="kept-ai-/);
});

test("a list an agent makes gives its keeper the author's controls, drawn from the mark `author` read my lists carries; a member reads who can be asked, the keeper (screen.sdd)", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com");
  const ok = (o: any) => { assert.equal(o.tag, "right", JSON.stringify(o)); return o.value.answer; };
  const agent = ok(await act(a.store, deps(), "make agent", ana, { "user name": "Claude" }));
  const key = ok(await act(a.store, deps(), "issue agent key", ana, { agent }));
  const agentSession = (await openAgentSession(a.store, deps(), key)) as string;
  const id = ok(await act(a.store, deps(), "make list", agentSession, { name: "Prove List first" }));
  ok(await act(a.store, deps(), "add task", ana, { "list id": id, description: "Milk" }));   // the keeper adds to it
  // the keeper reads the author's marks: read my lists says `author` of the list, which the agent made
  const mine = ok(await act(a.store, deps(), "read my lists", ana, {}));
  assert.deepEqual(mine.map((l: any) => [l.name, l.authorMark]), [["Prove List first", true]]);
  // and the screen draws the author's controls from it: Delete list, the name edited in place, the add field, Sharing's invite and Add AI, the X
  const hers = await text(req(a, "/lists", { session: ana }));
  const c = card(hers, id);
  assert.match(c, new RegExp(`id="delete-${id}"[^>]*>Delete list<`));
  assert.match(c, /contenteditable/);
  assert.match(c, /id="add-/);
  assert.doesNotMatch(c, /id="only-author-/);
  assert.match(card(await text(req(a, `/lists/${id}/card?sharing=${id}`, { session: ana, fx: true })), id), new RegExp(`id="invite-${id}"`));
  // its delete asks, and the keeper's delete list is not refused
  assert.match(await text(req(a, `/lists/piece?confirm=${id}`, { session: ana, fx: true })), /<dialog/);
  // a member, invited by the keeper, reads one line where the author's items would be, and the keeper's name
  let mail: Mail | undefined;
  ok(await act(a.store, deps(), "invite", ana, { "list id": id, email: "bo@example.com" }, (m) => { mail = m; }));
  ok(await act(a.store, deps(), "accept", bo, { "invitation token": mail!.token }));
  const his = card(await text(req(a, "/lists", { session: bo })), id);
  assert.match(his, new RegExp(`<p id="only-author-${id}"[^>]*>Only ana@example\\.com can rename or delete this list\\.</p>`));
  assert.doesNotMatch(his, /id="delete-[a-z0-9]*"[^>]*Delete list|contenteditable/);
  assert.match(his, new RegExp(`id="add-${id}"`));   // the member keeps the add field (add task is a member's)
  // the author of a list the author made herself never sees it
  const mineOwn = await withLists(a, ana, [["Home", []]]);
  assert.doesNotMatch(card(await text(req(a, "/lists", { session: ana })), mineOwn.Home.id), /id="only-author-/);
});

test("a person named `Cake, for Ana` is a person: the screen reads the agent's own name and its keeper's from the items a read answers beside the shown name, and nothing out of a name (Term shown name; screen.sdd)", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com");
  const ok = (o: any) => { assert.equal(o.tag, "right", JSON.stringify(o)); return o.value.answer; };
  ok(await act(a.store, deps(), "set user name", bo, { "user name": "Cake, for Ana" }));
  const boId = ok(await act(a.store, deps(), "who am I", bo, {})).actorId;
  // Ana's list, Bo on it: Bo is a circle and a line of Sharing as a person, no AI, whose name is the words typed
  const L = await withLists(a, ana, [["Home", ["Milk"]]]); const home = L.Home.id;
  let mail: Mail | undefined;
  ok(await act(a.store, deps(), "invite", ana, { "list id": home, email: "bo@example.com" }, (m) => { mail = m; }));
  ok(await act(a.store, deps(), "accept", bo, { "invitation token": mail!.token }));
  const read = ok(await act(a.store, deps(), "read list", ana, { "list id": home }));
  const him = read.persons.find((p: any) => p.actorId === boId);
  assert.equal(him.shownName, "Cake, for Ana");
  assert.equal(him.keeperShownName, undefined);      // a person has no keeper's name beside it
  assert.equal(him.agentName, undefined);
  const sharing = card(await text(req(a, `/lists/${home}/card?sharing=${home}`, { session: ana, fx: true })), home);
  assert.match(sharing, new RegExp(`id="person-${home}-${boId}"`));
  assert.doesNotMatch(sharing, new RegExp(`id="person-${home}-${boId}"[^>]*data-ai`));
  assert.match(sharing, /Cake, for Ana/);
  assert.doesNotMatch(sharing, /AI · /);
  // Bo's own list, Ana on it: Ana's card says who shared it and who can be asked, in the words typed, not Ana's name
  const M = await withLists(a, bo, [["Work", []]]); const work = M.Work.id;
  ok(await act(a.store, deps(), "invite", bo, { "list id": work, email: "ana@example.com" }, (m) => { mail = m; }));
  ok(await act(a.store, deps(), "accept", ana, { "invitation token": mail!.token }));
  const hers = card(await text(req(a, "/lists", { session: ana })), work);
  assert.match(hers, /Shared by Cake, for Ana/);
  assert.match(hers, new RegExp(`<p id="only-author-${work}"[^>]*>Only Cake, for Ana can rename or delete this list\\.</p>`));
});

test("leave list (the Sharing bullet; Contact Layer's Example, the List page): a member's Sharing has Leave, which asks once first; a member leaves, the list gone from their lists and from Sharing; the author, a stranger and a gone list are refused in Contact Layer's words", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com"); const cy = await person(a, "cy@example.com");
  const L = await withLists(a, ana, [["Groceries", ["Milk"]]]); const id = L.Groceries.id;
  await req(a, "/invite/accept", { body: { t: (await inviteBy(a, ana, id, "bo@example.com")).link!.searchParams.get("t")! }, session: bo });
  // the author's Sharing has no Leave (the mark `author`); a member's has it at its own end, a link to the confirm, which posts nothing itself
  assert.doesNotMatch(card(await text(req(a, "/lists", { session: ana })), id), />Leave<\/a>|id="leave-/);
  const bos = card(await text(req(a, "/lists", { session: bo })), id);
  assert.match(bos, new RegExp(`<a id="leave-${id}"[^>]*href="/lists\\?leave=${id}"[^>]*fx-action="/lists/piece\\?leave=${id}"[^>]*>Leave</a>`));
  assert.doesNotMatch(bos, new RegExp(`action="/lists/${id}/leave"`));
  // Leave asks once first, by the confirm Delete list uses: the words, Cancel taking focus, the list behind it inert
  for (const [url, fxr] of [[`/lists?leave=${id}`, false], [`/lists/piece?leave=${id}`, true]] as const) {
    const asked = await text(req(a, url, { session: bo, fx: fxr }));
    assert.match(asked, new RegExp(`<dialog id="confirm-leave-${id}" open="" data-confirm=""`));
    assert.match(asked, /Leave Groceries\?/);
    assert.match(asked, /You are on it again only if its author adds you\./);
    assert.match(asked, new RegExp(`id="confirm-leave-cancel-${id}"[^>]*autofocus=""`));
    assert.match(asked, new RegExp(`<form method="post" action="/lists/${id}/leave"`));
    assert.match(asked, new RegExp(`id="list-${id}"[^>]*inert=""`));
  }
  // a list with no such id draws no confirm
  assert.doesNotMatch(await text(req(a, `/lists?leave=no-such-list`, { session: bo })), /<dialog/);
  // the author cannot leave (App check 81)
  assert.equal(said(await text(req(a, `/lists/${id}/leave`, { body: {}, session: ana })), "lists-said"), "The list&#39;s author cannot leave it. Delete the list, or keep it.");
  // a person not on the list (App permission 2)
  assert.equal(said(await text(req(a, `/lists/${id}/leave`, { body: {}, session: cy })), "lists-said"), "Only people on this list can do that. Ask the author to invite you.");
  // bo takes Milk, then leaves: the list gone from bo's lists, bo gone from ana's Sharing, the claim recalled
  await req(a, `/tasks/${L.Groceries.tasks[0]}/take?list=${id}`, { body: {}, session: bo });
  const left = await text(req(a, `/lists/${id}/leave`, { body: {}, session: bo }));
  assert.ok(left.startsWith('<section id="lists"'));
  assert.doesNotMatch(left, new RegExp(`id="list-${id}"`));
  const anas = await text(req(a, "/lists", { session: ana }));
  assert.equal(circleWords(anas, id), "");
  assert.doesNotMatch(card(anas, id), new RegExp(`id="who-${L.Groceries.tasks[0]}"`));
  // a gone list (App check 8)
  await req(a, `/lists/${id}/delete`, { body: {}, session: ana });
  assert.equal(said(await text(req(a, `/lists/${id}/leave`, { body: {}, session: ana })), "lists-said"), "That list is gone. Make a new list.");
  // signed out, the gateway
  assert.deepEqual(sentTo(await req(a, `/lists/${id}/leave`, { body: {} })), [204, "/signin"]);
});

test("remove person (the Sharing bullet): the author's Sharing ends each person's line in Remove, which asks nothing; the person is gone from Sharing and from their own lists, and a member's Sharing has no Remove", async () => {
  const a = await fresh(); const ana = await person(a); const bo = await person(a, "bo@example.com"); const cy = await person(a, "cy@example.com");
  const L = await withLists(a, ana, [["Groceries", ["Milk"]]]); const id = L.Groceries.id;
  await req(a, "/invite/accept", { body: { t: (await inviteBy(a, ana, id, "bo@example.com")).link!.searchParams.get("t")! }, session: bo });
  await req(a, "/invite/accept", { body: { t: (await inviteBy(a, ana, id, "cy@example.com")).link!.searchParams.get("t")! }, session: cy });
  const anas = card(await text(req(a, "/lists", { session: ana })), id);
  const boId = /id="person-[^"]+-([^"]+)"/.exec(anas)![1];
  // each person's line ends in Remove, the form and button an AI's has (no confirm: no dialog, no GET), and the author's own line is not among them
  const lines = [...anas.matchAll(/<li id="person-[^"]+-([^"]+)"[^>]*>(.*?)<\/li>/gs)];
  assert.equal(lines.length, 2);
  for (const [, who, inner] of lines) {
    assert.match(inner, new RegExp(`<form class="ml-auto" method="post" action="/lists/${id}/person/${who}/remove"[^>]*fx-action="/lists/${id}/person/${who}/remove" fx-method="post"`));
    assert.match(inner, new RegExp(`<button id="remove-person-${who}"[^>]*>Remove</button>`));
  }
  // a member's Sharing is the names and Leave: no Remove
  assert.doesNotMatch(card(await text(req(a, "/lists", { session: cy })), id), /remove-person-|\/person\//);
  // bo held Milk: Remove takes bo off, the claim ends with it, Sharing stays open, the person's line is gone
  await req(a, `/tasks/${L.Groceries.tasks[0]}/take?list=${id}`, { body: {}, session: bo });
  const gone = await text(req(a, `/lists/${id}/person/${boId}/remove`, { body: {}, session: ana }));
  assert.doesNotMatch(gone, new RegExp(`id="remove-person-${boId}"|id="person-${id}-${boId}"`));
  assert.match(gone, new RegExp(`id="remove-person-`));              // cy's stays
  assert.match(gone, new RegExp(`id="sharing-${id}"[^>]*data-show=""`));
  assert.doesNotMatch(gone, new RegExp(`id="who-${L.Groceries.tasks[0]}"`));
  assert.doesNotMatch(await text(req(a, "/lists", { session: bo })), new RegExp(`id="list-${id}"`));
  // a member names another member: refused in the words of denied; signed out, the gateway
  const cyId = /id="remove-person-([^"]+)"/.exec(gone)![1];
  const refused = await text(req(a, `/lists/${id}/person/${cyId}/remove`, { body: {}, session: cy }));
  assert.match(refused, /id="list-/);
  assert.match(refused, /role="status"/);
  assert.deepEqual(sentTo(await req(a, `/lists/${id}/person/${cyId}/remove`, { body: {} })), [204, "/signin"]);
});

test("who I act for (Contact Layer's page map, /who-i-act-for): a person who opens it is answered App check 77's denied, in the words of its row; signed out, the gateway returns to it", async () => {
  const a = await fresh(); const ana = await person(a);
  const html = await text(req(a, "/who-i-act-for", { session: ana }));
  assert.match(html, /<h1>Who I act for<\/h1>/);
  assert.equal(said(html, "who-said"), "Only an assistant signed in through the connector can read who it acts for. Open your lists.");
  assert.match(html, /id="back-to-lists"[^>]*href="\/lists"/);
  assert.doesNotMatch(html, /id="who-keeper"/);
  const out = await req(a, "/who-i-act-for");
  assert.match(await out.text(), /who-i-act-for/);
});

test("no answer (Dropped Connection; the settings table's reply window): every page carries the window, 30 seconds from the table, a test's shorter one where it hands one; a page that has a read holds the message with its line and Check again, the lists page's the page's own read, Your account's a link to its address; a page that has none holds the words alone; the lists piece marks the records it answers", async () => {
  const a = await fresh();
  const me = await person(a);
  await withLists(a, me, [["Groceries", ["Milk"]]]);
  const template = (html: string) => /<template id="no-answer">(.*?)<\/template>/s.exec(html)?.[1];
  const words = "No connection. That may not have gone through. Your words are still here.";
  // the number is the table's, read once (the settings table's row of Dropped Connection): a window the page prints
  assert.equal(REPLY_WINDOW, 30);
  const lists = await text(req(a, "/lists", { session: me }));
  assert.match(lists, /<meta name="reply-window" content="30"\/?>/);
  assert.equal(lists.match(/name="reply-window"/g)?.length, 1, "in the head once");
  // the lists page: the words, the line, Check again calling the page's own read and morphing it in
  assert.match(template(lists)!, new RegExp(`<span>${words} Tap Check again when you are back\\.</span><button type="button" data-check-again="" fx-action="/lists/piece" fx-method="get" fx-target="#lists" fx-swap="morph" class="[^"]*">Check again</button>`));
  // Your account: the same words, Check again a link to the page's address
  const account = await text(req(a, "/account", { session: me }));
  assert.match(template(account)!, new RegExp(`<span>${words} Tap Check again when you are back\\.</span><a data-check-again="" href="/account" class="[^"]*">Check again</a>`));
  // the signed-out cards have no read: the words alone, no line, no control
  for (const path of ["/signin", "/signup", "/reset"]) {
    const t = template(await text(req(a, path)))!;
    assert.match(t, new RegExp(`<span>${words}</span>`), path);
    assert.doesNotMatch(t, /Check again|data-check-again/, path);
  }
  // the lists piece marks the records its read answered, the read the guard's Check again needs to see
  assert.match(await text(req(a, "/lists/piece", { session: me, fx: true })), /<section id="lists"[^>]* data-records=""/);
  // a window a test hands the screen
  const short = screen({ store: a.store, deps, replyWindow: 2 });
  assert.match(await text(short.request("/signin")), /<meta name="reply-window" content="2"\/?>/);
});
