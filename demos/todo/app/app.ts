// ai-built: the to-do app's flow interpreter (app.sdd). It runs an action's generated flow (gen/todo_flow.ts, from
// library/apps/todo/index.md by tools/grace/lower_app.py) through store/runner.ts's runApp, in the order the page's
// Actions section gives: Session's Validate of the session (App answer 1), the gate (App permission 1, 2), the refusal
// a malformed input answers (App answer 9), the checks (App check 1, 3, 5, 7, 8), the row's calls, the answer
// (App answer 3), the inputs (the Actions table's Inputs column) and each read's join (App check 6, 10 to 16). What
// the page says only in prose, and the evaluation of what the flow chooses, is the AI-built part, each piece counted in
// ../CORNERS.md: ARGS, ON_END, deleteList's iteration, Term shown name and the join's evaluation.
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

// Term one week (604800 seconds) as Task's Read takes a window: a duration
const ONE_WEEK = "P7D";
/** A call's inputs as the flow gives them: the value the app action's call carries, or a Term of the page. */
const argsOf = (inputs: Record<string, any>, input: Record<string, any>) =>
  Object.entries(inputs).map(([n, v]: any) => v.from === "the call" ? input[n] : v.term === "one week" ? ONE_WEEK : undefined);
const camel = (p: string) => p.replace(/_(.)/g, (_, x) => x.toUpperCase());

type Ctx = { input: Record<string, any>; caller: string; session: string; answers: any[] };
// AI-built: each call's arguments as the row says them in prose (`with the caller as author`, `of the task Add
// answers`, `of \`author\` on the new list to the caller`), by the call's place in the row.
// Form that replaces it: a call's arguments read from the row's words.
const ARGS: Record<string, (c: Ctx, i: number) => unknown[]> = {
  "make list": (c, i) => [[c.input["name"], c.caller], [c.caller, `${c.answers[0]}:author`],
                          [c.caller, `${c.answers[0]}:member`]][i],
  "rename list": (c) => [c.input["list id"], c.input["name"]],
  "add task": (c, i) => i === 0 ? [c.input["list id"], c.input["description"]] : [c.input["list id"], c.answers[0]],
  "edit task": (c) => [c.input["task id"], c.input["new description"]],
  "move task": (c) => [c.input["list id"], c.input["task id"], c.input["place"]],
  "delete task": (c) => [c.input["task id"]],
  "complete": (c) => [c.input["task id"], c.caller],
  "reopen task": (c) => [c.input["task id"]],
  "sign out": (c) => [c.session, c.caller, "signed out"],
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
    // App answer 9 (AI-built: the form is the atom's own Input 1 guard): an input of the flow's Inputs that is no
    // string answers invalid-request ahead of the checks, as the Actions section orders it; an optional one may be omitted
    for (const { name: n, optional } of flow.inputs as readonly { name: string; optional: boolean }[])
      if (!(optional && input[n] === undefined) && typeof input[n] !== "string" && !(n === "place" && Number.isInteger(input[n])))
        refuse("invalidRequest");
    // the checks, each refuse-where with its call (its confirm the same call): App check 3 and 8, 1 and 7, 5
    const read: Record<string, any> = {};
    for (const k of flow.checks.filter((x: any) => x.form === "refuse where")) {
      const w = k.where;
      if (w.call) {
        const key = `${w.call.atom} ${w.call.action} ${JSON.stringify(argsOf(w.inputs, input))}`;
        read[key] ??= await c(w.call.atom, w.call.action, argsOf(w.inputs, input));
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
    if (flow.read) return readJoin(c, ctx, flow.read, read);
    if (action === "delete list") return deleteList(call, ctx, flow.answer);
    for (const [i, k] of flow.calls.entries()) ctx.answers.push(await runCall(call, k.atom, k.action, ARGS[action](ctx, i)));
    return ctx.answers[flow.answer];
  }, []);
}

// AI-built: delete list's row, `each task id it answers` (one Delete per id). Its answer is the flow's (App answer 3:
// List's Delete List, whether or not a Task's Delete ran). Form that replaces it: a row's iteration over a call's answer.
async function deleteList(call: AppCall, ctx: Ctx, answer: number) {
  const id = ctx.input["list id"];
  const order = await callOf(call)("Ordering", "Read Order", [id]);
  const answers: any[] = [order, undefined];
  for (const t of order as string[]) { const a = await runCall(call, "Task", "Delete", [t]); answers[1] ??= a; }
  answers.push(await runCall(call, "List", "Delete List", [id]));
  return answers[answer];
}

// AI-built: Term shown name (of a non-blank actor id, the display name Profile's Read Profile answers, or `a former
// member` where it answers none; a blank actor id has none). Form that replaces it: a Term's lowering.
const given = (v: any) => v && typeof v === "object" ? (v.tag === "given" ? v.value : undefined) : (v === "" ? undefined : v);
async function shownName(c: ReturnType<typeof callOf>, actor: string | undefined) {
  if (actor === undefined) return undefined;
  const p = await c("Profile", "Read Profile", [actor]);
  return p?.tag === "found" ? p.value.displayName : "a former member";
}

// AI-built: a read's join evaluated from the flow (flow.read, from App check 6 and 10 to 16): which records, the
// order, what each carries. The choices are the flow's; the evaluation is this. Form that replaces it: a join's lowering.
async function readJoin(c: ReturnType<typeof callOf>, ctx: Ctx, spec: any, read: Record<string, any>) {
  const answerOf = async (k: any) => {
    const args = argsOf(k.inputs ?? {}, ctx.input);
    return read[`${k.call.atom} ${k.call.action} ${JSON.stringify(args)}`] ??= await c(k.call.atom, k.call.action, args);
  };
  let recs: any[] = [];
  let keys: string[] = [];
  for (const w of spec.every.where) {
    if (w.source) recs = await answerOf(w.source);
    else if (w["named by"]) {    // the keys an active grant of the caller names in the scope's standing
      const n = w["named by"], suffix = n.scope.bytes.replace(/^<[^>]+>/, "");
      const grants: any[] = await c(n.atom, n.read, []);
      keys = [...new Set(grants.filter((g) => g[camel(n.subject.projection)] === ctx.caller
        && g[camel(n.state.projection)].tag === n.state.member && g[camel(n.scope.projection)].endsWith(suffix))
        .map((g) => g[camel(n.scope.projection)].slice(0, -suffix.length)))];
    } else if (w.call) {         // the records the key's call answers in its arm, the key with them
      for (const k of keys) {
        const a = await c(w.call.atom, w.call.action, [k]);
        if (a.tag === w.answers.arm) recs.push({ [camel(w.projection)]: k, ...a.value });
      }
    } else if (w["in answer of"]) {
      const ids: string[] = await answerOf(w["in answer of"]);
      recs = recs.filter((r) => ids.includes(r[camel(w.projection)]));
    }
  }
  const o = spec.order, by = camel(o.projection);
  if (o["answer of"]) {
    const seq: string[] = await answerOf(o["answer of"]);
    recs = [...recs].sort((x, y) => seq.indexOf(x[by]) - seq.indexOf(y[by]));
  } else recs = [...recs].sort((x, y) => (x[by] < y[by] ? -1 : x[by] > y[by] ? 1 : 0) * (o.direction === "descending" ? -1 : 1));
  const out = [];
  for (const r of recs) {
    const row: any = { ...r };
    for (const it of spec.carries.items) {
      if (it["field of the call"]) {   // its place: the record's number in the call's whole sequence, from 1
        const seq: string[] = await answerOf(it.in);
        row[camel(it["field of the call"])] = seq.indexOf(r[camel(it.projection)]) + 1;
      } else if (it.term === "shown name") {
        const sn = await shownName(c, given(r[camel(it.projection)]));
        if (sn !== undefined) row[`${camel(it.projection)}ShownName`] = sn;
      }
    }
    out.push(row);
  }
  return out;
}
