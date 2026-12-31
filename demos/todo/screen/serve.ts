// ai-built: the to-do app's pages served on Bun (screen.sdd), on the store GRACE_STORE names (memory by default; xtdb
// at XTDB_HOST and XTDB_PORT). Each emailed link goes to the mail transport (../app/mail.ts), which sends it where SMTP
// is set and prints it to this console where not. APP_ORIGIN, where set, begins every emailed link, never the address
// a request names, and an https one marks the session's cookie Secure. With GRACE_DEMO set (`npm run screen` sets it),
// a demo person is made through the app's own actions (request sign up, finish sign up, make list, add task), as a
// test's own setup makes one, so the pages have something to show; the address and password are printed. `npm run
// screen` locally; the Dockerfile runs it on Fly with GRACE_STORE=xtdb and no GRACE_DEMO.
import { readFileSync } from "node:fs";
import { randomUUID } from "node:crypto";
import { fileURLToPath } from "node:url";
import { MemoryStore } from "../store/memory.js";
import { XtdbStore } from "../store/xtdb.js";
import type { Deps } from "../store/runner.js";
import { act, ATOMS, TABLES } from "../app/app.js";
import { lackingPresentedId } from "../app/migrate-credentials.js";
import { lackingActorType } from "../app/migrate-actor-types.js";
import { deploymentFails, type Mail } from "../app/host.js";
import { rt } from "../runtime/runtime.js";
import { mailer } from "../app/mail.js";
import { providers, settingsOf } from "../app/provider.js";
import { screen } from "./screen.js";

const here = (f: string) => fileURLToPath(new URL(f, import.meta.url));
// the deployment's declarations against the rules that bound them (app/host.ts): refuse to serve where one fails
const failing = deploymentFails(rt);
if (failing.length) throw new Error(`the deployment breaks ${failing.join(", ")}`);
const store = process.env.GRACE_STORE === "xtdb"
  ? new XtdbStore({ host: process.env.XTDB_HOST || undefined, port: Number(process.env.XTDB_PORT ?? 5432) })
  : new MemoryStore();
const deps = (): Deps => ({ clock: () => new Date().toISOString(), id: () => randomUUID() });
// The deployment calls no atom's action outside the flow of an action of the app: the pages call act alone, so every
// actor id a credential or a session names is minted by Mint Actor Id in an action's row before Register names it, and
// no Register or Revoke is made outside one (App permission 6, App permission 8, App permission 10, App permission 12,
// App permission 32, App permission 33).
for (const t of TABLES) await store.declare(t);
// Credential finds a credential by the id it presents: a store that holds one from the build before, with no presented id,
// is carried first (app/migrate-credentials.ts), so no person is turned away by a credential that nothing finds
const lacking = await lackingPresentedId(store, ATOMS.Credential.table);
if (lacking.length) {
  console.error(`${lacking.length} credential(s) in this store hold no presented id (written by the build before); carry them first. On a deployed app, run from demos/todo:\n`
    + "  bash deploy.sh staging   (or: bash deploy.sh live)\n"
    + "or by hand, copy first:\n"
    + "  GRACE_STORE=xtdb npx tsx app/migrate-credentials.ts --copy <file> [--dry-run]");
  process.exit(1);
}
// Actor Identity keeps the actor type of each actor (human or ai), and the app tells an agent by it: a store that holds an
// actor from the build before, with no actor type, is carried first (app/migrate-actor-types.ts), so no agent is read as a person
const untyped = await lackingActorType(store, ATOMS["Actor Identity"].tables!.actor);
if (untyped.length) {
  console.error(`${untyped.length} actor(s) in this store hold no actor type (written by the build before); carry them first. On a deployed app, run from demos/todo:\n`
    + "  bash deploy.sh staging   (or: bash deploy.sh live)\n"
    + "or by hand, copy first:\n"
    + "  GRACE_STORE=xtdb npx tsx app/migrate-actor-types.ts --copy <file> [--dry-run]");
  process.exit(1);
}
const port = Number(process.env.PORT ?? 3000);

if (process.env.GRACE_DEMO) {
  const email = "demo@example.com", password = "the demo password";   // at least 15 code points (App answer 22)
  let link: Mail | undefined;
  await act(store, deps(), "request sign up", null, { email }, (m) => { link = m; });
  const made: any = link && await act(store, deps(), "finish sign up", null,
    { "link token": link.token, email, password, "user name": "Demo" });
  if (made?.tag === "right") {
    const session = made.value.answer.value.sessionTokenDigest;
    for (const [name, tasks] of [["Groceries", [["Milk", ""], ["Eggs", "the brown ones"], ["Coffee", ""], ["Bread", ""]]],
                                 ["Work", [["Send the invoice", ""], ["Book the venue", "for 40 people"]]]] as const) {
      const listId = (await act(store, deps(), "make list", session, { name }) as any).value.answer;
      for (const [description, note] of tasks) await act(store, deps(), "add task", session, { "list id": listId, description, note });
    }
    const groceries = (await act(store, deps(), "read my lists", session, {}) as any).value.answer.find((l: any) => l.name === "Groceries");
    const tasks = (await act(store, deps(), "read list", session, { "list id": groceries.listId }) as any).value.answer.tasks;
    const task = (d: string) => tasks.find((t: any) => t.description === d).taskId;
    await act(store, deps(), "complete", session, { "list id": groceries.listId, "task id": task("Bread") });
    // the task row's parts to look at: due days around today in the app place (one overdue), and an emoji
    const day = (n: number) => Temporal.Now.plainDateISO("America/Chicago").add({ days: n }).toString();
    for (const [d, n] of [["Milk", 1], ["Eggs", 3], ["Coffee", -1]] as const)
      await act(store, deps(), "set due date", session, { "list id": groceries.listId, "task id": task(d), "due day": day(n) });
    await act(store, deps(), "set reaction", session, { "list id": groceries.listId, "task id": task("Eggs"), "reaction name": "fire" });
    // a shared list, so every part only a shared list draws shows here (Take, Drop, the taker's circle, the member
    // circles, an invited person's dashed circle, a reaction another set): a second person on Groceries who holds one task
    // as Demo holds another, sets an emoji, and one invitation still waiting
    let toSam: Mail | undefined, toPat: Mail | undefined;
    await act(store, deps(), "invite", session, { "list id": groceries.listId, email: "sam@example.com" }, (m) => { toSam = m; });
    await act(store, deps(), "invite", session, { "list id": groceries.listId, email: "pat@example.com" }, (m) => { toPat = m; });
    void toPat;
    const sam: any = toSam && await act(store, deps(), "accept and sign up", null,
      { "invitation token": toSam.token, password, "user name": "Sam" });
    if (sam?.tag === "right") {
      const samSession = sam.value.answer.value.sessionTokenDigest;
      await act(store, deps(), "take", session, { "list id": groceries.listId, "task id": task("Milk") });
      await act(store, deps(), "take", samSession, { "list id": groceries.listId, "task id": task("Coffee") });
      await act(store, deps(), "set reaction", samSession, { "list id": groceries.listId, "task id": task("Milk"), "reaction name": "thumbs-up" });
      await act(store, deps(), "sign out", samSession, {});
    }
    await act(store, deps(), "sign out", session, {});
    console.log(`demo person: ${email}, password "${password}"`);
  }
}

const origin = process.env.APP_ORIGIN ? new URL(process.env.APP_ORIGIN).origin : undefined;
/** The link with the deployment's own origin in place of the one the request named. */
const at = (url: string) => (origin ? origin + url.slice(new URL(url).origin.length) : url);
const send = mailer();
// the connector at /mcp and its sign-in (App permission 49 to 54, 106) are the screen's: their origin is the deployment's,
// APP_ORIGIN, or this machine's port where none is set (the sign-in's issuer must be https or localhost)
const app = screen({ store, deps, mail: (m, url) => { void send(m, at(url)); }, secure: origin?.startsWith("https:"),
                    providers: providers(settingsOf(process.env)), origin: origin ?? `http://localhost:${port}` });
const files: Record<string, [string, string]> = {
  "/screen.css": ["./screen.built.css", "text/css"],
  "/guard.js": ["./guard.js", "text/javascript"],
  "/dates.js": ["./dates.js", "text/javascript"],
  // Temporal where the browser has none (Safari on iOS among them): the polyfill's own global build, unedited
  "/temporal.js": ["../node_modules/temporal-polyfill/global.js", "text/javascript"],
  "/fixi.js": ["../node_modules/fixi-js/fixi.js", "text/javascript"],
  "/paxi.js": ["../node_modules/@bigskysoftware/paxi-js/paxi.js", "text/javascript"],
  "/manifest.webmanifest": ["./manifest.webmanifest", "application/manifest+json"],
  "/icon.svg": ["./icon.svg", "image/svg+xml"],
  "/icon-192.png": ["./icon-192.png", "image/png"],
  "/icon-512.png": ["./icon-512.png", "image/png"],
};
for (const [path, [file, type]] of Object.entries(files)) {
  // npm run screen sets GRACE_WATCH: a file is read again at each request and never cached, so a saved change shows on
  // refresh; the deployed app reads each once
  const body = process.env.GRACE_WATCH ? undefined : readFileSync(here(file));
  app.get(path, (c) => process.env.GRACE_WATCH
    ? c.body(readFileSync(here(file)), 200, { "content-type": type, "cache-control": "no-store" })
    : c.body(body!, 200, { "content-type": type, "cache-control": "max-age=3600" }));
}
console.log(`the to-do app: ${origin ?? `http://localhost:${port}`}/`);
export default { port, fetch: app.fetch };
