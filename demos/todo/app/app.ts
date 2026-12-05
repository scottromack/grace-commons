// ai-built: the to-do app's flow interpreter (app.sdd). It runs an action's generated flow (gen/todo_flow.ts, from
// library/apps/todo/index.md by tools/grace/lower_app.py) through store/runner.ts's runApp, in the order the page's
// Actions section gives: Session's Validate of the session (App answer 1), the gate (App permission 1, 2), the refusal
// a malformed input answers (App answer 9), the checks (App check 1, 3, 5, 7, 8), the row's calls, the answer
// (App answer 3), the inputs (the Actions table's Inputs column), each read's join (App check 6, 10 to 16) and a read
// of one field (App check 20, 21). What
// the page says only in prose, and the evaluation of what the flow chooses, is the AI-built part, each piece counted in
// ../CORNERS.md: ARGS, ON_END, SEAM, BEFORE and AFTER, EACH and SKIP, Term shown name and the join's evaluation.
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
import * as credService from "../credential/gen/credential_service.js";
import * as credStore from "../credential/gen/credential_store.js";
import * as noteService from "../notification/gen/notification_service.js";
import * as noteStore from "../notification/gen/notification_store.js";
import * as actorService from "../actor-identity/gen/actor_identity_service.js";
import * as actorStore from "../actor-identity/gen/actor_identity_store.js";
import { drawLinkToken, linkMaterial, registerPasswordSeam, registerSeam, verifyPasswordSeam, verifySeam, type Mail } from "./host.js";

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
  Credential: atom(credService, credStore, "credentials_journal"),
  Notification: atom(noteService, noteStore, "notifications_journal"),
  "Actor Identity": atom(actorService, actorStore, "actors_journal"),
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
/** A call's inputs as the flow gives them: the value the app action's call carries, the caller (the actor id Session's
 *  Validate answers), or a Term of the page. */
const argsOf = (inputs: Record<string, any>, input: Record<string, any>, caller?: string) =>
  Object.entries(inputs).map(([n, v]: any) => v.from === "the call" ? input[n] : v.from === "the caller" ? caller
    : v.term === "one week" ? ONE_WEEK : undefined);
const camel = (p: string) => p.replace(/_(.)/g, (_, x) => x.toUpperCase());

type Ctx = { input: Record<string, any>; caller: string; session: string; answers: any[]; now: string;
             token?: string; mail?: Mail };
// Term sign-up link life and Term reset link life, in seconds (the deployment may declare others, App permission 18)
const SIGN_UP_LINK_LIFE = 604800;
const RESET_LINK_LIFE = 3600;
// Term password minimum, in Unicode code points (the deployment may declare another, not under 15, App permission 26)
const PASSWORD_MINIMUM = 15;
/** App answer 22, 23: the password minimum EXCEEDS the password's length, counted in code points as Execution
 *  Contract Input 2 counts a string's (a blank password's length is zero). */
const tooShort = (password: unknown) => [...String(password)].length < PASSWORD_MINIMUM;
/** Term link expiry: now at the seam plus the link's life, as Credential's Register's expiry instant. */
const linkExpiry = (c: Ctx, life: number) => rt.instantPlusSeconds(c.now, life);
const normal = (e: unknown) => rt.normalizeEmail(String(e));
// AI-built: each call's arguments as the row says them in prose (`with the caller as author`, `of the task Add
// answers`, `of \`author\` on the new list to the caller`), by the call's place in the row.
// Form that replaces it: a call's arguments read from the row's words.
const ARGS: Record<string, (c: Ctx, i: number) => unknown[]> = {
  "make list": (c, i) => [[c.input["name"], c.caller], [c.caller, `${c.answers[0]}:author`],
                          [c.caller, `${c.answers[0]}:member`]][i],
  "rename list": (c) => [c.input["list id"], c.input["name"]],
  // add task and edit task carry the note, optional: an omitted one is blank, which Task holds as no note
  "add task": (c, i) => i === 0 ? [c.input["list id"], c.input["description"], c.input["note"] ?? ""]
                                : [c.input["list id"], c.answers[0]],
  "edit task": (c) => [c.input["task id"], c.input["new description"], c.input["new note"] ?? ""],
  "move task": (c) => [c.input["list id"], c.input["task id"], c.input["place"]],
  "delete task": (c) => [c.input["task id"]],
  "complete": (c) => [c.input["task id"], c.caller],
  "reopen task": (c) => [c.input["task id"]],
  "restore task": (c) => [c.input["task id"]],
  "sign out": (c) => [c.session, c.caller, "signed out"],
  "delete list": (c) => [c.input["list id"]],
  // sign in: Find By Email of the email; Verify of the actor id it answers, `password` and the password; Issue of the
  // principal and the credential id Verify answers, `shared todo`, no session duration
  "sign in": (c, i) => [[c.input["email"]], [c.answers[0]?.value?.actorId, "password", c.input["password"]],
                        [c.answers[1]?.value?.principalRef, c.answers[1]?.value?.credentialId, "shared todo", null]][i],
  // request sign up: Find By Email; where none, Mint Actor Id, Register of that actor id, the link material,
  // `sign-up link` and the link expiry, and Notification's Create of that actor id and `sign-up link`
  "request sign up": (c, i) => [[c.input["email"]], [],
                                [c.answers[1], linkMaterial(c.token!, normal(c.input["email"])), "sign-up link",
                                 linkExpiry(c, SIGN_UP_LINK_LIFE)],
                                [c.answers[1], "sign-up link"]][i],
  // finish sign up: Verify of the link; Issue; Revoke of the link's credential, `used`; Profile's Create; Register of
  // the password, Credential's no expiry as the expiry instant (Credential Operation 85); Verify of the password;
  // Issue (App answer 15: its issued is the answer)
  "finish sign up": (c, i) => {
    const link = linkMaterial(String(c.input["link token"]), normal(c.input["email"]));
    const who = c.answers[0]?.value?.principalRef;
    return [[c.input["actor id"], "sign-up link", link], [who, c.answers[0]?.value?.credentialId, "shared todo", null],
            [c.answers[0]?.value?.credentialId, "shared todo", "used"], [who, c.input["email"], c.input["user name"] ?? ""],
            [who, c.input["password"], "password", rt.noExpiry], [who, "password", c.input["password"]],
            [who, c.answers[5]?.value?.credentialId, "shared todo", null]][i];
  },
  // request reset: Find By Email; where found, Read of the owner's reset links, Revoke of each effective-active one
  // (EACH), Register of a new one with the reset link life, and Notification's Create of the owner and `reset link`
  "request reset": (c, i) => {
    const owner = c.answers[0]?.value?.actorId;
    return [[c.input["email"]], [{ principalRef: owner, credentialType: "reset link" }], [],
            [owner, linkMaterial(c.token!, normal(c.input["email"])), "reset link", linkExpiry(c, RESET_LINK_LIFE)],
            [owner, "reset link"]][i];
  },
  // finish reset: Verify of the link; Issue; Revoke of the link's credential, `used`; Read of the principal's passwords;
  // Rotate of the effective-active one with the new password, or, where none is, Register of it (SKIP); each with
  // Credential's no expiry as the expiry instant (Credential Operation 85, 86); then ending the person's sessions (AFTER)
  "finish reset": (c, i) => {
    const who = c.answers[0]?.value?.principalRef;
    const live = activeOf(c.answers[3])[0];
    return [[c.input["actor id"], "reset link", linkMaterial(String(c.input["link token"]), normal(c.input["email"]))],
            [who, c.answers[0]?.value?.credentialId, "shared todo", null],
            [c.answers[0]?.value?.credentialId, "shared todo", "used"], [{ principalRef: who, credentialType: "password" }],
            [live?.credentialId, c.input["new password"], rt.noExpiry],
            [who, c.input["new password"], "password", rt.noExpiry]][i];
  },
};
/** Credential's Read answer, its effective-active credentials (Credential Term effective-active credential). */
const activeOf = (read: unknown): any[] => (Array.isArray(read) ? read : []).filter((x: any) => x.effectiveStatus === "active");
// AI-built: a row's call made once for each item of an earlier call's answer (`Revoke of each effective-active one`),
// once for each. Form that replaces it: a row's iteration over a call's answer.
const EACH: Record<string, (c: Ctx, i: number) => unknown[][] | undefined> = {
  "request reset": (c, i) => (i === 2 ? activeOf(c.answers[1]).map((x) => [x.credentialId, "shared todo", "replaced"]) : undefined),
};
// AI-built: a call the row makes only where an earlier answer holds (`or, where none is effective-active, Register`).
// Form that replaces it: a branch on a call's answer's contents, beside `where it answers <answer>,`.
const SKIP: Record<string, (c: Ctx, i: number) => boolean> = {
  "finish reset": (c, i) => (i === 4 ? activeOf(c.answers[3]).length === 0 : i === 5 ? activeOf(c.answers[3]).length > 0 : false),
};
// AI-built: what the host supplies at the seam for one call (Credential's derivation and check functions, host.ts).
// Form that replaces it: the deployment's derivation registry read at the seam (App permission 14).
const SEAM: Record<string, (c: Ctx, i: number) => Record<string, unknown> | undefined> = {
  "sign in": (c, i) => (i === 1 ? verifyPasswordSeam(String(c.input["password"])) : undefined),
  "request sign up": (c, i) => (i === 2 ? registerSeam(linkMaterial(c.token!, normal(c.input["email"]))) : undefined),
  "finish sign up": (c, i) => (i === 0 ? verifySeam(linkMaterial(String(c.input["link token"]), normal(c.input["email"])))
    : i === 4 ? registerPasswordSeam(String(c.input["password"])) : i === 5 ? verifyPasswordSeam(String(c.input["password"])) : undefined),
  "request reset": (c, i) => (i === 3 ? registerSeam(linkMaterial(c.token!, normal(c.input["email"]))) : undefined),
  "finish reset": (c, i) => (i === 0 ? verifySeam(linkMaterial(String(c.input["link token"]), normal(c.input["email"])))
    : i === 4 || i === 5 ? registerPasswordSeam(String(c.input["new password"])) : undefined),
};
// AI-built: the action's own checks before its calls (App answer 8, 22, 23) and after a call (App answer 2, 7, 13, 14;
// App check 4, 9). Form that replaces them: a refuse-where on the call's input, and on a call's answer (the resolver
// stops on both: "no form for an action's rule with this verb and object yet").
const BEFORE: Record<string, (c: Ctx, refuse: AppRefuse) => void> = {
  "request sign up": (c, refuse) => {   // App answer 8: invalid-email ahead of every call the row names
    const e = normal(c.input["email"]);
    if (rt.isBlank(e) || !rt.inValidEmails(e) || [...e].length > rt.emailCap) refuse("invalidEmail");
    c.token = drawLinkToken();           // drawn at the seam once per attempt; the committed attempt's is mailed
  },
  "request reset": (c) => { c.token = drawLinkToken(); },
  // App answer 22, 23: password-too-short ahead of every call the row names, decided on the call's inputs alone, after
  // the refusal a malformed input answers (the Actions section's order), so a short password uses no link
  "finish sign up": (c, refuse) => { if (tooShort(c.input["password"])) refuse("passwordTooShort"); },
  "finish reset": (c, refuse) => { if (tooShort(c.input["new password"])) refuse("passwordTooShort"); },
};
/** App answer 7, 20 and App check 4, 9 after a Verify of a finish: the failure unchanged, nothing committed. */
const afterVerify = async (c: Ctx, i: number, call: (a: string, x: string, args: unknown[]) => Promise<any>, refuse: AppRefuse) => {
  if (c.answers[i]?.tag === "failedVerification") refuse("failedVerification", c.answers[i].value);
  const got = await call("Credential", "Read", [{ credentialId: c.answers[i].value.credentialId }]);
  if (!Array.isArray(got) || got.length === 0) refuse("notKnown");
};
const AFTER: Record<string, (c: Ctx, i: number, call: (a: string, x: string, args: unknown[]) => Promise<any>,
                             refuse: AppRefuse) => Promise<void>> = {
  "sign in": async (c, i, call, refuse) => {
    // App answer 2, 13, 14: no profile for the email, or a failed Verify: failed-verification carrying
    // material-mismatch, no Session action, nothing committed (a refusal commits nothing)
    if (i === 0 && c.answers[0]?.tag === "none") refuse("failedVerification", { tag: "materialMismatch" });
    if (i === 1 && c.answers[1]?.tag === "failedVerification") refuse("failedVerification", { tag: "materialMismatch" });
    if (i === 1) {   // App check 4, 9: Credential's Read of the credential id Verify answers answers the credential
      const got = await call("Credential", "Read", [{ credentialId: c.answers[1].value.credentialId }]);
      if (!Array.isArray(got) || got.length === 0) refuse("notKnown");
    }
  },
  "request sign up": async (c, i) => {
    if (i === 3) c.mail = { kind: "sign-up link", email: normal(c.input["email"]), actorId: c.answers[1], token: c.token! };
  },
  "finish sign up": async (c, i, call, refuse) => { if (i === 0 || i === 5) await afterVerify(c, i, call, refuse); },
  "request reset": async (c, i) => {
    if (i === 4) c.mail = { kind: "reset link", email: normal(c.input["email"]), actorId: c.answers[0].value.actorId, token: c.token! };
  },
  "finish reset": async (c, i, call, refuse) => {
    if (i === 0) await afterVerify(c, i, call, refuse);
    // Term ending a person's sessions, after the Rotate or the Register (whichever the row makes): Credential's Read of
    // the person's actor id alone, no type and no status filter, then Session's Revoke Sessions For Credential of each
    // credential id it answers, in the action's one transaction; an app call, not an on end call (Bonds Key 3), so it
    // reaches the sessions issued on the rotated password and on every link
    if (i === 4 || i === 5) {
      const all = await call("Credential", "Read", [{ principalRef: c.answers[0]?.value?.principalRef }]);
      for (const x of Array.isArray(all) ? all : []) await call("Session", "Revoke Sessions For Credential", [x.credentialId]);
    }
  },
};

// AI-built: the on end calls that follow an ending (Bonds Key 3), as the page's Bonds prose names them for the slice.
// Form that replaces it: the on end calls read from the atoms' own need and offer lines (step 3 of the unit).
const ON_END: Record<string, (id: string) => [string, string, unknown[]][]> = {
  // (no "Task Delete": since Restore, Task's Delete removes a task and keeps its place, and ends no task id; the
  // delete task row says no on end call follows)
  "List Delete List": (id) => [["Task", "Delete List Tasks", [id]], ["Ordering", "Remove List Sequence", [id]]],
  // Credential's Revoke ends a credential id (its offer: `ends Revoke`); Session's Revoke Sessions For Credential
  // follows in the same transaction (Bonds Key 3; App permission 10 names it for a Revoke outside an action's flow).
  // Rotate ends none: a reset ends the person's sessions by the app's own calls (Term ending a person's sessions)
  "Credential Revoke": (id) => [["Session", "Revoke Sessions For Credential", [id]]],
};

async function runCall(call: AppCall, atomName: string, action: string, args: unknown[], seam?: Record<string, unknown>) {
  const a = await callOf(call)(atomName, action, args, seam ? { seam } : undefined);
  for (const [o, oa, oargs] of ON_END[`${atomName} ${action}`]?.(String(args[0])) ?? []) await callOf(call)(o, oa, oargs);
  return a;
}

/** One app action: the session it is called with (a token digest, Session's Validate) and its inputs by name. */
export async function act(store: Store, deps: Deps, action: string, session: string | null,
                          input: Record<string, unknown>, transport?: (mail: Mail) => void): Promise<Outcome> {
  const flow = (flows as any)[action];
  if (!flow) throw new Error(`no action ${action} in the slice`);
  let mail: Mail | undefined;
  const out = await runApp(store, deps, async (call: AppCall, _a: unknown[], refuse: AppRefuse) => {
    const c = callOf(call);
    const ctx: Ctx = { input: input as any, caller: "", session: session ?? "", answers: [], now: deps.clock() };
    mail = undefined;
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
          // a read of the list answers its tasks (App check 7); Task's Read Task answers one task, which must carry the
          // list id the call carries (App check 18, restore task)
          const one = !Array.isArray(ans);
          const hit = (one ? (ans ? [ans] : []) : (ans as any[])).find((r: any) => r?.taskId === input["task id"]
            && (!one || w["answers not"]["record carrying"] !== "list id" || r.listId === input["list id"]));
          if (!hit) refuse("notKnown");
          read[k.rule.replace("7", "1")] = hit;   // App check 1's read: the task it answers
        }
      } else if (w["read of"]) {
        if (read[w["read of"]]?.state?.tag === w.state) refuse(k.refusal.replace(/-(.)/g, (_: string, x: string) => x.toUpperCase()));
      }
    }
    if (flow.read?.field) return readField(c, ctx, flow.read);
    if (flow.read) return readJoin(c, ctx, flow.read, read);
    BEFORE[action]?.(ctx, refuse);
    for (const [i, k] of flow.calls.entries()) {
      // a branch on an earlier call's answer (the flow's `when`, lowered from the row's `where it answers <answer>,`):
      // a call whose branch the answer does not take is not made, and keeps its place in the answers
      const w = (k as { when?: { call: number; answers: string } }).when;
      if (w && (ctx.answers[w.call] as { tag?: string } | undefined)?.tag !== w.answers) { ctx.answers.push(undefined); continue; }
      if (SKIP[action]?.(ctx, i)) { ctx.answers.push(undefined); continue; }
      const each = EACH[action]?.(ctx, i);
      if (each) {
        const got = [];
        for (const a of each) got.push(await runCall(call, k.atom, k.action, a));
        ctx.answers.push(got);
        await AFTER[action]?.(ctx, i, c, refuse);
        continue;
      }
      ctx.answers.push(await runCall(call, k.atom, k.action, ARGS[action](ctx, i), SEAM[action]?.(ctx, i)));
      await AFTER[action]?.(ctx, i, c, refuse);
    }
    mail = ctx.mail;
    if (flow.success) return { tag: flow.success };   // App answer 4: ok on success, whichever branch ran (App answer 5)
    return ctx.answers[flow.answer];
  }, []);
  // App answer 19: the link goes to the mail transport alone, at the seam, once the action commits; never in the answer
  if (out.tag === "right" && mail) transport?.(mail);
  return out;
}


// AI-built: Term shown name (of a non-blank actor id, the display name Profile's Read Profile answers, or `a former
// member` where it answers none; a blank actor id has none). Form that replaces it: a Term's lowering.
const given = (v: any) => v && typeof v === "object" ? (v.tag === "given" ? v.value : undefined) : (v === "" ? undefined : v);
async function shownName(c: ReturnType<typeof callOf>, actor: string | undefined) {
  if (actor === undefined) return undefined;
  const p = await c("Profile", "Read Profile", [actor]);
  return p?.tag === "found" ? p.value.displayName : "a former member";
}

// AI-built: a read of one field evaluated from the flow (flow.read, from App check 20 and 21): the call, of the caller,
// answers its found arm with the record's field alone, or none where the call answers none. Form that replaces it: the
// read's lowering.
async function readField(c: ReturnType<typeof callOf>, ctx: Ctx, spec: any) {
  const f = spec.field;
  const ans = await c(f.call.atom, f.call.action, argsOf(f.inputs, ctx.input, ctx.caller));
  if (ans?.tag === f.arm) return ans.value[camel(f.projection)];
  return { tag: spec["none where"]?.answers.arm ?? "none" };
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
      } else if (it["count of"]) {   // App check 19: how many records the call answers for this record, in one state
        const args = Object.entries(it.in.inputs).map(([n, v]: any) =>
          v.from === "the record" ? r[camel(v.field.replace(/ /g, "_"))] : v.from === "the call" ? ctx.input[n]
            : v.term === "one week" ? ONE_WEEK : undefined);
        const ans = await c(it.in.call.atom, it.in.call.action, args);
        row[camel(it.projection)] = (Array.isArray(ans) ? ans : [])
          .filter((t: any) => !it.state || t[camel(it["state field"])]?.tag === it.state).length;
      }
    }
    out.push(row);
  }
  return out;
}
