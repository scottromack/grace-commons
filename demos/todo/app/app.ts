// ai-built: the to-do app's flow interpreter (app.sdd). It runs an action's generated flow (gen/todo_flow.ts, from
// library/apps/todo/index.md by tools/grace/lower_app.py) through store/runner.ts's runApp, in the order the page's
// Actions section gives: Session's Validate of the session (App answer 1), the gate (App permission 1, 2), the refusal
// a malformed input answers (App answer 9), the checks (App check 1, 3, 5, 7, 8), the row's calls, the answer
// (App answer 3). What the page says only in prose is the AI-built part, each piece counted in ../CORNERS.md:
// INPUTS, ARGS, ON_END and the two reads' joins.
import { flows } from "./gen/todo_flow.js";
import { runApp, type AppCall, type AppRefuse, type Atom, type Deps, type Outcome } from "../store/runner.js";
import { type Store } from "../store/store.js";
import { rt } from "../runtime/runtime.js";
import * as listService from "../list/gen/list_service.js";
import * as listStore from "../list/gen/list_store.js";
import * as permService from "../permissions/gen/permissions_service.js";
import * as permStore from "../permissions/gen/permissions_store.js";
import * as taskService from "../task/gen/task_service.js";
import * as taskStore from "../task/gen/task_store.js";
import * as ordService from "../ordering/gen/ordering_service.js";
import * as ordStore from "../ordering/gen/ordering_store.js";
import * as sessService from "../session/gen/session_service.js";
import * as sessStore from "../session/gen/session_store.js";
import * as profService from "../profile/gen/profile_service.js";
import * as profStore from "../profile/gen/profile_store.js";

const atom = (service: any, st: any, journal: string): Atom =>
  ({ service, table: st.table, plans: st.plans, rt, journal, ...(st.tables ? { tables: st.tables } : {}) });
/** The atoms the slice calls, by the name the page gives them. */
export const ATOMS: Record<string, Atom> = {
  List: atom(listService, listStore, "lists_journal"),
  Permissions: atom(permService, permStore, "grants_journal"),
  Task: atom(taskService, taskStore, "tasks_journal"),
  Ordering: atom(ordService, ordStore, "entries_journal"),
  Session: atom(sessService, sessStore, "sessions_journal"),
  Profile: atom(profService, profStore, "profiles_journal"),
};
/** Every table the slice's atoms keep, for a store to declare. */
export const TABLES = Object.values(ATOMS).flatMap((a) => [a.table, ...Object.values(a.tables ?? {})]);

const fn = (action: string) => {
  const c = action.replace(/^./, (x) => x.toLowerCase()).replace(/ (.)/g, (_, x) => x.toUpperCase());
  return c;
};
const callOf = (call: AppCall) => (atomName: string, action: string, args: unknown[], opts?: { refusal?: "answer" }) =>
  call(ATOMS[atomName], fn(action), args, opts);

// AI-built: the actions' inputs, read off the rows' prose (no row or rule names them; BUILD-NOTES finding 1). Form that
// replaces it: an app action's inputs read from its row (a signature column, or the inputs its calls take from the call).
export const INPUTS: Record<string, string[]> = {
  "make list": ["name"], "rename list": ["list id", "name"], "delete list": ["list id"],
  "add task": ["list id", "description"], "edit task": ["list id", "task id", "new description"],
  "move task": ["list id", "task id", "place"], "delete task": ["list id", "task id"],
  "complete": ["list id", "task id"], "reopen task": ["list id", "task id"], "sign out": [],
  "read my lists": [], "read list": ["list id"],
};
// Term one week (604800 seconds) as Task's Read takes a window: a duration
const ONE_WEEK = "P7D";

type Ctx = { input: Record<string, any>; caller: string; session: string; answers: any[] };
// AI-built: each call's arguments as the row says them in prose (`with the caller as author`, `of the task Add
// answers`, `the caller as completer`), one list per run of the call (`of \`author\` and \`member\``: two Grants).
// Form that replaces it: a call's arguments read from the row's words.
const ARGS: Record<string, (c: Ctx, i: number) => unknown[][]> = {
  "make list": (c, i) => i === 0 ? [[c.input["name"], c.caller]]
    : [[c.caller, `${c.answers[0]}:author`], [c.caller, `${c.answers[0]}:member`]],
  "rename list": (c) => [[c.input["list id"], c.input["name"]]],
  "add task": (c, i) => i === 0 ? [[c.input["list id"], c.input["description"]]] : [[c.input["list id"], c.answers[0]]],
  "edit task": (c) => [[c.input["task id"], c.input["new description"]]],
  "move task": (c) => [[c.input["list id"], c.input["task id"], c.input["place"]]],
  "delete task": (c) => [[c.input["task id"]]],
  "complete": (c) => [[c.input["task id"], c.caller]],
  "reopen task": (c) => [[c.input["task id"]]],
  "sign out": (c) => [[c.session, c.caller, "signed out"]],
};
// AI-built: the on end calls that follow an ending (Bonds Key 3), as the page's Bonds prose names them for the slice.
// Form that replaces it: the on end calls read from the atoms' own need and offer lines (step 3 of the unit).
const ON_END: Record<string, (id: string) => [string, string, unknown[]][]> = {
  "Task Delete": (id) => [["Ordering", "Remove Item Everywhere", [id]]],
  "List Delete List": (id) => [["Task", "Delete List Tasks", [id]], ["Ordering", "Remove List Sequence", [id]]],
};

async function runCall(call: AppCall, atomName: string, action: string, args: unknown[]) {
  const a = await callOf(call)(atomName, action, args);
  for (const [o, oa, oargs] of ON_END[`${atomName} ${action}`]?.(String(args[0])) ?? []) await callOf(call)(o, oa, oargs);
  return a;
}

/** One app action: the session it is called with (a token digest, Session's Validate) and its inputs by name. */
export async function act(store: Store, deps: Deps, action: string, session: string | null,
                          input: Record<string, unknown>): Promise<Outcome> {
  const flow = (flows as any)[action];
  if (!flow) throw new Error(`no action ${action} in the slice`);
  return runApp(store, deps, async (call: AppCall, _a: unknown[], refuse: AppRefuse) => {
    const c = callOf(call);
    const ctx: Ctx = { input: input as any, caller: "", session: session ?? "", answers: [] };
    if (flow.session) {   // App answer 1, App answer 12: nothing past Validate where it does not answer valid
      const v = await c("Session", "Validate", [session], { refusal: "answer" });
      if (v.refused) refuse("invalid", v.refused);
      if (v.tag !== "valid") refuse("invalid", v.value);
      ctx.caller = v.value.principalRef;
    }
    if (flow.gate) {      // App permission 1, 2: Permissions' Permitted of the caller and the list's scope
      const p = await c("Permissions", "Permitted", [ctx.caller, `${input[flow.gate.on]}:${flow.gate.standing}`]);
      if (p !== "permitted") refuse("denied");
    }
    // App answer 9 (AI-built: the form is the atom's own Input 1 guard): an input that is no string answers
    // invalid-request ahead of the checks, as the Actions section orders it
    for (const n of INPUTS[action]) if (typeof input[n] !== "string" && !(n === "place" && Number.isInteger(input[n])))
      refuse("invalidRequest");
    // the checks, each refuse-where with its call (its confirm the same call): App check 3 and 8, 1 and 7, 5
    const read: Record<string, any> = {};
    for (const k of flow.checks.filter((x: any) => x.form === "refuse where")) {
      const w = k.where;
      if (w.call) {
        const key = `${w.call.atom} ${w.call.action}`;
        const args = Object.entries(w.inputs).map(([n, v]: any) => v.from === "the call" ? input[n] : v.term === "one week" ? ONE_WEEK : undefined);
        read[key] ??= await c(w.call.atom, w.call.action, args);
        const ans = read[key];
        if (w.answers?.arm && ans?.tag === w.answers.arm) refuse(k.refusal.replace(/-(.)/g, (_: string, x: string) => x.toUpperCase()));
        if (w["answers not"]) {
          const hit = (ans as any[]).find((r) => r.taskId === input["task id"]);
          if (!hit) refuse("notKnown");
          read[k.rule.replace("7", "1")] = hit;   // App check 1's read: the task it answers
        }
      } else if (w["read of"]) {
        if (read[w["read of"]]?.state?.tag === w.state) refuse(k.refusal.replace(/-(.)/g, (_: string, x: string) => x.toUpperCase()));
      }
    }
    if (action === "read my lists") return readMyLists(c, ctx);
    if (action === "read list") return readList(c, ctx, read);
    if (action === "delete list") return deleteList(call, ctx);
    for (const [i, k] of flow.calls.entries()) {
      let first: any = undefined;
      for (const args of ARGS[action](ctx, i)) { const a = await runCall(call, k.atom, k.action, args); if (first === undefined) first = a; }
      ctx.answers.push(first);
    }
    return ctx.answers[flow.answer];
  }, []);
}

// AI-built: delete list's row, `each task id it answers` (one Delete per id), and its answer: App answer 3 names Task's
// Delete, the first call that writes; on a list with no task, List's Delete List is (BUILD-NOTES finding 2).
async function deleteList(call: AppCall, ctx: Ctx) {
  const id = ctx.input["list id"];
  const order = await callOf(call)("Ordering", "Read Order", [id]);
  let first: any = undefined;
  for (const t of order as string[]) { const a = await runCall(call, "Task", "Delete", [t]); first ??= a; }
  const d = await runCall(call, "List", "Delete List", [id]);
  return first ?? d;
}

const shown = (p: any) => p?.tag === "found" ? p.value.displayName : undefined;
// AI-built: read my lists' join (App check 6, 10, 11 do not resolve): every list an active `member` grant of the caller
// names and Read List finds, with its name, author and the author's shown name, by list id ascending.
async function readMyLists(c: ReturnType<typeof callOf>, ctx: Ctx) {
  const grants = await c("Permissions", "Read", []);
  const ids = [...new Set((grants as any[]).filter((g) => g.subjectRef === ctx.caller && g.status.tag === "active"
    && g.actionScope.endsWith(":member")).map((g) => g.actionScope.slice(0, -":member".length)))].sort();
  const out = [];
  for (const id of ids) {
    const l = await c("List", "Read List", [id]);
    if (l.tag !== "found") continue;
    out.push({ listId: id, name: l.value.name, author: l.value.author,
               authorName: shown(await c("Profile", "Read Profile", [l.value.author])) });
  }
  return out;
}

// AI-built: read list's join (the row's prose): the tasks Task's Read answers, each with its place in Ordering's
// Read Order, in that order, a completer with its shown name.
async function readList(c: ReturnType<typeof callOf>, ctx: Ctx, read: Record<string, any>) {
  const id = ctx.input["list id"];
  const order: string[] = await c("Ordering", "Read Order", [id]);
  const tasks: any[] = read["Task Read"] ?? await c("Task", "Read", [id, ONE_WEEK]);
  const byId = new Map(tasks.map((t) => [t.taskId, t]));
  const out = [];
  for (const [i, tid] of order.entries()) {
    const t = byId.get(tid);
    if (!t) continue;
    const by = t.completedBy.tag === "given" ? shown(await c("Profile", "Read Profile", [t.completedBy.value])) : undefined;
    out.push({ ...t, place: i + 1, ...(by !== undefined ? { completerName: by } : {}) });
  }
  return out;
}
