// ai-built: the list page rendered thin (screen.sdd): plain HTML from Hono's own JSX on the backend, Task and List
// read through the runner, a change shown only in the reply that follows its commit. No React anywhere.
import { Hono } from "hono";
import type { Context } from "hono";
import type { Child } from "hono/jsx";
import * as taskService from "../task/gen/task_service.js";
import * as taskStore from "../task/gen/task_store.js";
import * as listService from "../list/gen/list_service.js";
import * as listStore from "../list/gen/list_store.js";
import { rt } from "../runtime/runtime.js";
import { run, type Atom, type Deps, type Outcome } from "../store/runner.js";
import type { Store } from "../store/store.js";

export const task: Atom = { service: taskService as any, ...taskStore, rt, journal: "tasks_journal" };
export const list: Atom = { service: listService as any, ...listStore, rt, journal: "lists_journal" };

/** The person the screen acts for. Sign-in is the app's own action (unit `build: the to-do app's actions, a first
 *  slice`), so this trial names one person and calls the atoms' actions directly. */
export const PERSON = "you";

// shadcn/ui's class recipes (new-york, Tailwind v4), copied down for the static pieces this page needs.
const ui = {
  button: "inline-flex items-center justify-center gap-2 whitespace-nowrap rounded-md text-sm font-medium transition-all disabled:pointer-events-none disabled:opacity-50 outline-none focus-visible:border-ring focus-visible:ring-ring/50 focus-visible:ring-[3px] touch-manipulation",
  primary: "bg-primary text-primary-foreground shadow-xs hover:bg-primary/90 h-9 px-4 py-2",
  destructive: "bg-destructive text-white shadow-xs hover:bg-destructive/90 h-9 px-4 py-2",
  outline: "border bg-background shadow-xs hover:bg-accent hover:text-accent-foreground dark:bg-input/30 dark:border-input dark:hover:bg-input/50 h-9 px-4 py-2",
  ghostIcon: "hover:bg-accent hover:text-accent-foreground dark:hover:bg-accent/50 size-11",
  // Checkbox's box, drawn inside a 44px button (the touch target): its focus and off variants read the button
  // (group-), and data-state sits on the box as Radix puts it on the Indicator.
  checkTarget: "group inline-flex size-11 shrink-0 items-center justify-center rounded-md outline-none touch-manipulation disabled:cursor-not-allowed",
  checkbox: "border-input dark:bg-input/30 data-[state=checked]:bg-primary data-[state=checked]:text-primary-foreground dark:data-[state=checked]:bg-primary data-[state=checked]:border-primary group-focus-visible:border-ring group-focus-visible:ring-ring/50 group-focus-visible:ring-[3px] flex items-center justify-center size-4 shrink-0 rounded-[4px] border shadow-xs transition-shadow group-disabled:opacity-50",
  input: "placeholder:text-muted-foreground selection:bg-primary selection:text-primary-foreground dark:bg-input/30 border-input h-9 w-full min-w-0 rounded-md border bg-transparent px-3 py-1 text-base shadow-xs transition-[color,box-shadow] outline-none disabled:pointer-events-none disabled:cursor-not-allowed disabled:opacity-50 md:text-sm focus-visible:border-ring focus-visible:ring-ring/50 focus-visible:ring-[3px] aria-invalid:ring-destructive/20 dark:aria-invalid:ring-destructive/40 aria-invalid:border-destructive touch-manipulation",
  card: "bg-card text-card-foreground flex flex-col gap-6 rounded-xl border py-6 shadow-sm",
  cardHeader: "grid auto-rows-min items-start gap-1.5 px-6",
  cardTitle: "leading-none font-semibold",
  cardContent: "px-6",
  item: "flex items-center gap-1 rounded-md border border-border p-1 text-sm transition-colors",
};

/** What a refusal says (Execution Contract: a failure says what happened and what to do next). The first is the one
 *  Scott named (2026-11-30 3:28 PM Central). */
const SAID: Record<string, string> = {
  notPending: "Task already completed",
  notDone: "Task already open",
  duplicateActive: "Another open task already says that.",
  notKnown: "That task is gone. The list shows what is there now.",
  invalidDescription: "A task needs a few words, and no more than the cap. Write it again.",
  invalidListId: "That list is not there. Go back to your lists.",
  notEditable: "That task can no longer change.",
  stateUnavailable: "The list could not be read just now. Try again in a moment.",
  storageFailure: "That was not saved. Try again in a moment.",
  noAnswer: "No connection. That was not saved.",
};
const said = (tag: string | undefined) => (tag ? SAID[tag] ?? "That was not done. Try again." : undefined);

export type Screen = { store: Store; deps: () => Deps };

/** What a request asks of the piece besides the read (screen.sdd, the confirm is server state): the task whose confirm
 *  is open, and the task whose confirm was just cancelled, whose X takes focus back. The request says it; the server
 *  keeps nothing between requests. */
type Asked = { confirm?: string; closed?: string };
const asked = (c: Context): Asked => ({ confirm: c.req.query("confirm") || undefined, closed: c.req.query("closed") || undefined });

/** The tasks piece: the one handler that renders a read of the list's tasks, alone or inside the whole page. It
 *  carries the list it shows (data-list), so a later push need only name a list for the page to ask again. A confirm
 *  is open only where the request names one of the list's tasks: the piece then renders that confirm open and the rest
 *  of the piece inert, so nothing behind it takes a tap or a key, as a modal dialog's page does. */
async function tasksPiece(s: Screen, listId: string, message?: string, ask: Asked = {}) {
  const out = await run(s.store, task, s.deps(), "read", [listId, ""]);
  const message2 = out.tag === "right" ? message : said(refusalOf(out));
  const tasks: any[] = out.tag === "right" ? out.value.answer : [];
  const id = `tasks-${listId}`;
  const confirming = tasks.find((t) => t.taskId === ask.confirm);
  return (
    <section id={id} data-list={listId} aria-label="Tasks" class={ui.card}>
      <form class={`${ui.cardHeader} grid-cols-[1fr_auto] gap-2`} method="post" action={`/lists/${listId}/tasks`}
            fx-action={`/lists/${listId}/tasks`} fx-method="post" fx-target={`#${id}`} inert={!!confirming}>
        <label class="sr-only" for={`add-${listId}`}>New task</label>
        <input id={`add-${listId}`} name="description" class={ui.input} placeholder="Add a task" autocomplete="off" required />
        <button class={`${ui.button} ${ui.primary}`}>Add</button>
      </form>
      <p role="status" class={`${ui.cardContent} text-sm ${message2 ? "text-destructive" : "sr-only"}`}>{message2 ?? ""}</p>
      {tasks.length === 0 ? <p class={`${ui.cardContent} text-muted-foreground text-sm`}>Nothing to do yet.</p> : (
        <ol class={`${ui.cardContent} grid gap-2`} inert={!!confirming}>
          {tasks.map((t) => <TaskItem t={t} listId={listId} piece={id} refocus={t.taskId === ask.closed && !confirming} />)}
        </ol>
      )}
      {confirming ? <Confirm t={confirming} listId={listId} piece={id} /> : ""}
    </section>
  );
}

/** A task's row (its id, and its checkbox's and X's, built from its task id: screen.sdd, the island rule; a row's
 *  change morphs the piece in, so the person keeps their place): a checkbox, the task's words, an X, and nothing else
 *  (Scott, 2026-12-01 8:17 PM Central: "Usually a checkbox and X"). The checkbox is its form's own button, so it works
 *  with no script: Complete for a pending task, Reopen for a done one (Scott, 2026-12-01 8:26 PM Central: "of course,
 *  all ui stuff is undoable"). The X asks the server for the piece with this task's confirm open, and posts nothing
 *  (Scott, 2026-12-02 9:23 AM Central, of the browser owning the dialog's state: "yeah, seems backwards"); with no
 *  script it asks for the whole page so. `refocus` marks the X the confirm was cancelled from: focus goes back to it. */
function TaskItem({ t, listId, piece, refocus }: { t: any; listId: string; piece: string; refocus: boolean }) {
  const done = t.state.tag === "done";
  const state = done ? "checked" : "unchecked";
  const verb = done ? "reopen" : "complete";
  return (
    <li id={`task-${t.taskId}`} class={ui.item} data-task={t.taskId}>
      <form method="post" action={`/tasks/${t.taskId}/${verb}?list=${listId}`}
            fx-action={`/tasks/${t.taskId}/${verb}?list=${listId}`} fx-method="post" fx-target={`#${piece}`} fx-swap="morph">
        <button id={`check-${t.taskId}`} role="checkbox" aria-checked={done ? "true" : "false"} aria-label={`${done ? "Reopen" : "Complete"}: ${t.description}`}
                class={ui.checkTarget}>
          <span data-state={state} class={ui.checkbox} aria-hidden="true">
            {done ? <svg viewBox="0 0 24 24" class="size-3.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5" /></svg> : ""}
          </span>
        </button>
      </form>
      <span class={`flex-1 min-w-0 break-words${done ? " line-through text-muted-foreground" : ""}`}>{t.description}</span>
      <form method="get" action={`/lists/${listId}`}
            fx-action={`/lists/${listId}/tasks`} fx-method="get" fx-target={`#${piece}`} fx-swap="morph">
        <button id={`delete-${t.taskId}`} name="confirm" value={t.taskId} class={`${ui.button} ${ui.ghostIcon}`}
                aria-label={`Delete: ${t.description}`} aria-haspopup="dialog" autofocus={refocus}>
          <svg viewBox="0 0 24 24" class="size-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12" /></svg>
        </button>
      </form>
    </li>
  );
}

/** A task's confirm, rendered open by the server because the request named it: a dialog element of its own, its
 *  Cancel asking for the piece again with no confirm open (and this task's X to take focus back), its Delete posting
 *  the delete. Cancel takes focus when it opens, the choice that loses nothing. It is open by its attribute, so the
 *  browser shows it in place, not as a modal: the server makes the rest of the piece inert, and the dialog is fixed
 *  in the middle of the screen over a shade of its own drawing (a box shadow, since only a modal dialog has a
 *  backdrop). */
function Confirm({ t, listId, piece }: { t: any; listId: string; piece: string }) {
  const id = `confirm-delete-${t.taskId}`;
  return (
    <dialog id={id} open aria-modal="true" aria-labelledby={`${id}-title`}
            class={`${ui.card.replace("shadow-sm", "shadow-[0_0_0_100vmax_rgb(0_0_0/0.5)]")} fixed inset-0 z-10 m-auto h-fit max-w-sm`}>
      <h2 id={`${id}-title`} class={`${ui.cardHeader} ${ui.cardTitle}`}>Delete this task?</h2>
      <p class={`${ui.cardContent} text-sm text-muted-foreground`}>{t.description}</p>
      <footer class={`${ui.cardContent} flex justify-end gap-2`}>
        <form method="get" action={`/lists/${listId}`}
              fx-action={`/lists/${listId}/tasks`} fx-method="get" fx-target={`#${piece}`} fx-swap="morph">
          <button id={`${id}-cancel`} name="closed" value={t.taskId} class={`${ui.button} ${ui.outline}`} autofocus>Cancel</button>
        </form>
        <form method="post" action={`/tasks/${t.taskId}/delete?list=${listId}`}
              fx-action={`/tasks/${t.taskId}/delete?list=${listId}`} fx-method="post" fx-target={`#${piece}`} fx-swap="morph">
          <button id={`${id}-yes`} class={`${ui.button} ${ui.destructive}`}>Delete</button>
        </form>
      </footer>
    </dialog>
  );
}

function Page({ title, children }: { title: string; children: Child }) {
  return (
    <html lang="en">
      <head>
        <meta charset="utf-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <meta name="color-scheme" content="light dark" />
        <title>{title}</title>
        <link rel="manifest" href="/manifest.webmanifest" />
        <link rel="icon" href="/icon.svg" type="image/svg+xml" />
        <link rel="apple-touch-icon" href="/icon-192.png" />
        <link rel="stylesheet" href="/screen.css" />
        <script src="/fixi.js" defer></script>
        <script src="/paxi.js" defer></script>
        <script src="/guard.js" defer></script>
      </head>
      <body class="min-h-dvh bg-background text-foreground antialiased">
        <main class="mx-auto grid max-w-xl gap-6 p-6">{children}</main>
      </body>
    </html>
  );
}

const refusalOf = (o: Outcome) => (o.tag === "left" ? o.value.tag : o.tag === "noAnswer" ? "noAnswer" : undefined);
const fx = (c: Context) => c.req.header("FX-Request") === "true";

/** The wrapper-div rule (Scott, 2026-11-30 11:01 AM Central): a div in a template carries `why="..."`, its reason,
 *  in the source; the reason is left out of what the browser is sent. */
export const stripWhy = (html: string) => html.replace(/(<div\b[^>]*?)\s+why="[^"]*"/g, "$1");

export function screen(s: Screen) {
  const app = new Hono();
  const html = async (c: Context, node: any, status = 200) =>
    c.html(stripWhy("<!doctype html>" + (await node).toString()), status as any);
  const piece = async (c: Context, node: any) => c.html(stripWhy((await node).toString()));

  // the whole page: the list's name, and the tasks piece from its own handler
  app.get("/lists/:listId", async (c) => {
    const listId = c.req.param("listId");
    const found = await run(s.store, list, s.deps(), "readList", [listId]);
    const named = found.tag === "right" && found.value.answer.tag === "found" ? found.value.answer.value.name : null;
    if (!named) return html(c, <Page title="Not found"><h1 class="text-xl font-semibold">That list is not there.</h1></Page>, 404);
    return html(c, (
      <Page title={named}>
        <h1 class="text-2xl font-semibold tracking-tight">{named}</h1>
        {await tasksPiece(s, listId, said(c.req.query("said")), asked(c))}
      </Page>
    ));
  });

  // the tasks piece at its own address: alone for the page's own requests, inside the whole page otherwise; a
  // confirm the request names is open in either
  app.get("/lists/:listId/tasks", async (c) => {
    const listId = c.req.param("listId");
    const query = new URL(c.req.url).search;
    return fx(c) ? piece(c, tasksPiece(s, listId, undefined, asked(c))) : c.redirect(`/lists/${listId}${query}`, 303);
  });

  // a change, then the piece read again: the reply shows only what the commit made (pessimistic)
  const change = (path: string, action: string, args: (c: Context, form: FormData) => unknown[], listOf: (c: Context) => string) =>
    app.post(path, async (c) => {
      const form = /form/.test(c.req.header("content-type") ?? "") ? await c.req.formData() : new FormData();
      const out = await run(s.store, task, s.deps(), action, args(c, form));
      const listId = listOf(c);
      const tag = refusalOf(out);
      if (fx(c)) return piece(c, tasksPiece(s, listId, said(tag)));
      return c.redirect(`/lists/${listId}${tag ? `?said=${tag}` : ""}`, 303);
    });
  change("/lists/:listId/tasks", "add", (c, f) => [c.req.param("listId"), String(f.get("description") ?? "")], (c) => c.req.param("listId"));
  change("/tasks/:taskId/complete", "complete", (c) => [c.req.param("taskId"), PERSON], (c) => c.req.query("list") ?? "");
  change("/tasks/:taskId/reopen", "reopen", (c) => [c.req.param("taskId")], (c) => c.req.query("list") ?? "");
  change("/tasks/:taskId/delete", "delete", (c) => [c.req.param("taskId")], (c) => c.req.query("list") ?? "");
  return app;
}
