// ai-built: the list page's server on Bun (screen.sdd): the store GRACE_STORE names (memory by default, seeded with
// one list so the page has something to show), the page's handlers, and its static files. `npm run screen`.
import { readFileSync } from "node:fs";
import { randomUUID } from "node:crypto";
import { fileURLToPath } from "node:url";
import { MemoryStore } from "../store/memory.js";
import { XtdbStore } from "../store/xtdb.js";
import { run, type Deps } from "../store/runner.js";
import { screen, task, list, PERSON } from "./screen.js";

const here = (f: string) => fileURLToPath(new URL(f, import.meta.url));
const store = process.env.GRACE_STORE === "xtdb" ? new XtdbStore({ port: Number(process.env.XTDB_PORT ?? 5432) }) : new MemoryStore();
const deps = (): Deps => ({ clock: () => new Date().toISOString(), id: () => randomUUID() });
await store.declare(task.table); await store.declare(list.table);

const made = await run(store, list, deps(), "makeList", ["Groceries", PERSON]);
if (made.tag !== "right") throw new Error("the seed list was refused");
const listId: string = made.value.answer;
for (const [d, note] of [["Milk", ""], ["Bread", ""], ["Coffee beans", "whole beans, not ground"]])
  await run(store, task, deps(), "add", [listId, d, note]);

const app = screen({ store, deps });
app.get("/", (c) => c.redirect(`/lists/${listId}`, 303));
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
const port = Number(process.env.PORT ?? 3000);
console.log(`the list page: http://localhost:${port}/`);
export default { port, fetch: app.fetch };
