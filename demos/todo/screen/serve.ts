// ai-built: the to-do app's pages served on Bun (screen.sdd), on the store GRACE_STORE names (memory by default). The
// local deployment's mail transport prints each emailed link to this console: no mail is sent from here. With
// GRACE_DEMO set (`npm run screen` sets it), a demo person is made through the app's own actions (request sign up,
// finish sign up, make list, add task), as a test's own setup makes one, so the pages have something to show; the
// address and password are printed. `npm run screen`.
import { readFileSync } from "node:fs";
import { randomUUID } from "node:crypto";
import { fileURLToPath } from "node:url";
import { MemoryStore } from "../store/memory.js";
import { XtdbStore } from "../store/xtdb.js";
import type { Deps } from "../store/runner.js";
import { act, TABLES } from "../app/app.js";
import type { Mail } from "../app/host.js";
import { screen } from "./screen.js";

const here = (f: string) => fileURLToPath(new URL(f, import.meta.url));
const store = process.env.GRACE_STORE === "xtdb" ? new XtdbStore({ port: Number(process.env.XTDB_PORT ?? 5432) }) : new MemoryStore();
const deps = (): Deps => ({ clock: () => new Date().toISOString(), id: () => randomUUID() });
for (const t of TABLES) await store.declare(t);
const port = Number(process.env.PORT ?? 3000);

if (process.env.GRACE_DEMO) {
  const email = "demo@example.com", password = "the demo password";   // at least 15 code points (App answer 22)
  let link: Mail | undefined;
  await act(store, deps(), "request sign up", null, { email }, (m) => { link = m; });
  const made: any = link && await act(store, deps(), "finish sign up", null,
    { "actor id": link.actorId, "link token": link.token, email, password, "user name": "Demo" });
  if (made?.tag === "right") {
    const session = made.value.answer.value.sessionTokenDigest;
    for (const [name, tasks] of [["Groceries", [["Milk", ""], ["Eggs", "the brown ones"], ["Coffee", ""], ["Bread", ""]]],
                                 ["Work", [["Send the invoice", ""], ["Book the venue", "for 40 people"]]]] as const) {
      const listId = (await act(store, deps(), "make list", session, { name }) as any).value.answer;
      for (const [description, note] of tasks) await act(store, deps(), "add task", session, { "list id": listId, description, note });
    }
    const groceries = (await act(store, deps(), "read my lists", session, {}) as any).value.answer.find((l: any) => l.name === "Groceries");
    const bread = (await act(store, deps(), "read list", session, { "list id": groceries.listId }) as any).value.answer.find((t: any) => t.description === "Bread");
    await act(store, deps(), "complete", session, { "list id": groceries.listId, "task id": bread.taskId });
    await act(store, deps(), "sign out", session, {});
    console.log(`demo person: ${email}, password "${password}"`);
  }
}

const app = screen({ store, deps, mail: (m, url) => console.log(`[mail to ${m.email}] your ${m.kind}: ${url}`) });
const files: Record<string, [string, string]> = {
  "/screen.css": ["./screen.built.css", "text/css"],
  "/guard.js": ["./guard.js", "text/javascript"],
  "/fixi.js": ["../node_modules/fixi-js/fixi.js", "text/javascript"],
  "/paxi.js": ["../node_modules/@bigskysoftware/paxi-js/paxi.js", "text/javascript"],
  "/manifest.webmanifest": ["./manifest.webmanifest", "application/manifest+json"],
  "/icon.svg": ["./icon.svg", "image/svg+xml"],
  "/icon-192.png": ["./icon-192.png", "image/png"],
  "/icon-512.png": ["./icon-512.png", "image/png"],
};
for (const [path, [file, type]] of Object.entries(files)) {
  const body = readFileSync(here(file));
  app.get(path, (c) => c.body(body, 200, { "content-type": type, "cache-control": "max-age=3600" }));
}
console.log(`the to-do app: http://localhost:${port}/`);
export default { port, fetch: app.fetch };
