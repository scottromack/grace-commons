// ai-built: Shared Todo's flow interpreter (app.sdd). It runs an action's generated flow (gen/shared_todo_flow.ts,
// from library/apps/shared-todo/index.md by tools/grace/lower_app.py) through store/runner.ts's runApp, in the order the
// page's refusal order gives (Term refusal order): Session's Validate of the session (App answer 1, App answer 34), the
// agent's denial (App check 43), the gate (App permission 1, 2), the refusal a malformed input answers (App answer 9),
// the checks (App check 1, 3, 5, 7, 8, 17, 18), the row's calls, the answer (App answer 3, 4, 15), the inputs (the Actions
// table's Inputs column), each read's join (App check 6, 10 to 16, 19) and a read of one field (App check 20, 21). What
// the page says only in prose, and the evaluation of what the flow chooses, is the AI-built part, each piece counted in
// ../CORNERS.md: ARGS, SEAM, BEFORE and AFTER, EACH and SKIP, Term shown name, Term caller's
// order of lists, Term caller and the join's evaluation. The calls the bonds owe after a call (the on end calls, the
// follow-up calls and their referential integrity checks) are printed from the atoms' bond lines, gen/shared_todo_owing.ts.
import { flows } from "./gen/shared_todo_flow.js";
import { owedAfter, owedUnnamed } from "./gen/shared_todo_owing.js";
import * as steps from "./gen/shared_todo_service.js";
import * as runner from "./gen/shared_todo_runner.js";
import { draws } from "./gen/shared_todo_draws.js";
import { runApp, type AppCall, type AppRefuse, type Atom, type Deps, type Outcome } from "../store/runner.js";
import { type Store } from "../store/store.js";
import { rt, stepRt } from "../runtime/runtime.js";
import { tools as connectorTools } from "./gen/shared_todo_connector.js";
import * as clients from "./clients.js";
import { PICKS, SETTINGS } from "./gen/shared_todo_atoms.js";
import { streams } from "./gen/shared_todo_journals.js";
import { declarations, derive, drawLinkToken, injection, registerPasswordSeam, registerSeam, registerSeamOf, verifySeamOf, type Mail } from "./host.js";

const atom = (service: any, st: any): Atom =>
  ({ service, table: st.table, plans: st.plans, rt, ...(st.tables ? { tables: st.tables } : {}) });
/** A second instance of an atom (Shared Todo holds Ordering twice: Term task Ordering, Term list Ordering): the same
 *  generated code and plans, its records in tables of its own, named with the instance's prefix, so no write or read of
 *  one instance meets the other's records. */
const instance = (a: Atom, prefix: string): Atom =>
  ({ ...a, table: { ...a.table, name: `${prefix}_${a.table.name}` },
     ...(a.tables ? { tables: Object.fromEntries(Object.entries(a.tables).map(([k, t]) => [k, { ...t, name: `${prefix}_${t.name}` }])) } : {}) });
/** task Ordering keeps the records the one Ordering of Todo's build kept (the table `entries`), so the lists and tasks
 *  written before this build read as they stood; list Ordering, new with the sharing build, keeps its own
 *  (`list_entries`). Since Ordering's sequence key (Final Critique 9) both keep a sequence in `sequence_key`, where the
 *  builds before kept `list_id`: ./migrate-ordering.ts carries the entries written before. A migration's, no page's. */
const KEEPS_TODOS_TABLES = new Set(["task Ordering"]);
/** Permissions' Term filter naming no field, which matches every grant, active and revoked: the filter the AI-built pieces
 *  below pass to Permissions' Read where they read the whole grant set (Permissions Operation 26; Term grant set). */
const EVERY_GRANT = {};
/** A setting the runtime hands an atom's code (Reaction's reaction set, Delegation's scope set: Reaction and Delegation
 *  Term of each): each row of the settings table whose value is names or a number, by its words in camel case. */
const settingsOf = (atomName: string) => ({ ...Object.fromEntries(Object.entries(SETTINGS[atomName] ?? {})
  .filter(([k, v]) => !k.includes("`") && (Array.isArray(v) || typeof v === "number"))
  .map(([k, v]) => [k.replace(/[ -](.)/g, (_, x) => x.toUpperCase()), v])), ...perValueOf(atomName) });
/** A setting the deployment declares per value of an input (Credential's Term default validity, PER credential type,
 *  Capability requirement 7): the settings table's rows `<setting> of `<value>``, each a number of seconds, handed to
 *  the atom's code as `<setting>For`, which answers the value's row, or none for a value the table names no row of
 *  (Credential Operation 87: Register of such a type answers invalid-request). */
const perValueOf = (atomName: string) => {
  const rows = new Map<string, Map<string, number>>();
  for (const [k, v] of Object.entries(SETTINGS[atomName] ?? {})) {
    const m = /^(.+) of `([^`]+)`$/.exec(k);
    if (!m || typeof v !== "number") continue;
    rows.set(m[1], (rows.get(m[1]) ?? new Map()).set(m[2], v));
  }
  return Object.fromEntries([...rows].map(([setting, byValue]) => [`${setting.replace(/[ -](.)/g, (_, x) => x.toUpperCase())}For`,
    (value: unknown) => (typeof value === "string" && byValue.has(value) ? { tag: "given", value: byValue.get(value)! } : { tag: "none" })]));
};
/** A value a rule of the page has the deployment declare that the settings table prints no row of: Reaction's item
 *  cap, 1 (App permission 107; Reaction Capability requirement 11, Term item cap), from ./host.ts's declarations. */
const DECLARED_RT: Record<string, Record<string, unknown>> = { Reaction: { itemCap: declarations.reactionItemCap },
  // Invitation's Read finds an invitation by the token digest the host supplies (Invitation Term token digest, Term filter):
  // the host's derivation, as the Accept it follows is supplied by tokenSeam, not the runtime's stand-in
  Invitation: { tokenDigest: derive } };
/** The atoms the app calls, by the name the page gives them: gen/shared_todo_atoms.ts's picks, each with its settings. */
export const ATOMS: Record<string, Atom> = Object.fromEntries(PICKS.map((p) => {
  const a = atom(p.service, p.store);
  const placed = p.instanceWords && !KEEPS_TODOS_TABLES.has(p.name) ? instance(a, p.instanceWords) : a;
  const set = { ...settingsOf(p.atom), ...DECLARED_RT[p.name] };
  return [p.name, Object.keys(set).length ? { ...placed, rt: { ...rt, ...set } } : placed];
}));
/** An atom's journal need is served by Event Log, in the stream the page names for it (gen/shared_todo_journals.ts, printed
 *  from the page; Bonds journal 8, Event Log Term supplied stream): runApp turns each append of the atom into a call of
 *  Event Log's append there. */
for (const [name, stream] of Object.entries(streams)) ATOMS[name] = { ...ATOMS[name], stream: { log: ATOMS["Event Log"], name: stream } };
/** The app's one table (Execution Contract, App state, the one app table): the registered clients of the connector's
 *  sign-in and the client's agent of each person (App permission 97, App permission 101; ./clients.ts), run by the runner
 *  as an atom's table is, named `registered clients` in a call. */
export const APP_TABLE: Atom = { service: clients, table: clients.table, plans: clients.plans, rt };
/** Every table the app's atoms keep, and the app's one table, for a store to declare. */
export const TABLES = [...Object.values(ATOMS).flatMap((a) => [a.table, ...Object.values(a.tables ?? {})]), APP_TABLE.table];

const fn = (action: string) => {
  const c = action.replace(/^./, (x) => x.toLowerCase()).replace(/ (.)/g, (_, x) => x.toUpperCase());
  return c;
};
const callOf = (call: AppCall) => (atomName: string, action: string, args: unknown[],
                                   opts?: { refusal?: "answer"; seam?: Record<string, unknown> }) =>
  call(atomName === "registered clients" ? APP_TABLE : ATOMS[atomName], fn(action), args, opts);

// Term one week (604800 seconds) as Task's Read takes a window: a duration
const ONE_WEEK = "P7D";
/** A call's inputs as the flow gives them: the value the app action's call carries, the caller (the actor id Session's
 *  Validate answers), or a Term of the page. */
const argsOf = (inputs: Record<string, any>, input: Record<string, any>, caller?: string) =>
  Object.entries(inputs).map(([n, v]: any) => v.from === "the call" ? input[v.value ?? n] : v.from === "the caller" ? caller
    : v.term === "one week" ? ONE_WEEK : undefined);
const camel = (p: string) => p.replace(/_(.)/g, (_, x) => x.toUpperCase());

type Ctx = { input: Record<string, any>; caller: string; session: string; answers: any[]; now: string;
             token?: string; mail?: Mail; place?: string };
/** The actions an agent may call, the tools of the connector (the printed Connector table,
 *  gen/shared_todo_connector.ts): every action but Term human actions, which answer `denied` to an agent (App check
 *  43); who I act for is called by an agent alone (App check 83). */
export const AGENTS_ACTIONS: ReadonlySet<string> = new Set(connectorTools.map((t) => t.action));
/** The seam's token digest of an invitation token or a link's material: the host's digest function, as Invitation's key
 *  (Invitation Term token digest) and Capability's (Capability Term token digest). */
const tokenSeam = (token: unknown) => ({ tokenDigest: derive(String(token)) });
/** Term provider (App permission 35): the providers the deployment declares. */
const PROVIDERS = declarations.providers;
const normal = (e: unknown) => rt.normalizeEmail(String(e));
// AI-built: each call's arguments as the row says them in prose (`with the caller as author`, `of the task Add
// answers`, `of \`author\` on the new list to the caller`), by the call's place in the row.
// Form that replaces it: a call's arguments read from the row's words.
// Term list touch (App check 52): list Ordering's Place Item of the list id the call carries, the caller as the
// sequence key; each row names it last, so a row's touch is its last call. list Ordering's sequence key is the
// caller's actor id and its entry the list id (Bond instance 7, Bond instance 8); task Ordering's sequence key is the
// list id and its entry the task id (Bond instance 5, Bond instance 6: add task's Place Item, move task's Move Item).
const touch = (c: Ctx) => [c.caller, c.input["list id"]];
const ARGS: Record<string, (c: Ctx, i: number) => unknown[]> = {
  // issue agent key: Read of the agent's `agent key` credentials; Revoke of each effective-active one, the caller as
  // revoked_by_ref and the reason `replaced` (EACH; the on end calls end its sessions); Register of the agent, the key
  // token, `agent key` and no expiry (Credential Operation 85; SEAM); the answer is the bearer key (App answer 28)
  "issue agent key": (c, i) => [[{ principalRef: c.input["agent"], credentialType: "agent key" }], [],
                                [c.input["agent"], "agent key", c.input["agent"], c.token!, "", rt.noExpiry]][i],
  // sign in with a provider: Read of a filter naming the provider's type and the provider's id as the presented id; where
  // it answers an effective-active one, no more calls of Profile, Actor Identity or Register (SKIP); Find By Email; where
  // found, Read of the owner's credentials of the provider's type and, where none of those is effective-active (SKIP),
  // Register of the owner, the type, the provider's id as the presented id, no material, no name and no expiry; where none,
  // Mint Actor Id, Create (the provider's name as the user name, none where trimmed it exceeds the user name cap), Register
  // of the minted person; Verify of the type, the provider's id and the provider's id as the material; Issue (App answer 15)
  "sign in with a provider": (c, i) => {
    const type = String(c.input["provider"]), pid = c.input["provider id"];
    const found = c.answers[1]?.tag === "found", owner = found ? c.answers[1].value.actorId : c.answers[4];
    const nm = String(c.input["provider name"]).trim();
    return [[{ credentialType: type, presentedId: pid }], [c.input["email"]], [{ principalRef: owner, credentialType: type }],
            [owner, type, pid, rt.nothing, "", rt.noExpiry], [],
            [owner, c.input["email"], [...nm].length > rt.userNameCap ? "" : nm],
            [owner, type, pid, rt.nothing, "", rt.noExpiry], [type, pid, pid]][i];
  },
};
/** Credential's Read answer, its effective-active credentials (Credential Term effective-active credential). */
const activeOf = (read: unknown): any[] => (Array.isArray(read) ? read : []).filter((x: any) => x.effectiveStatus === "active");
// AI-built: a row's call made once for each item of an earlier call's answer (`Revoke of each effective-active one`),
// once for each. Form that replaces it: a row's iteration over a call's answer.
const EACH: Record<string, (c: Ctx, i: number) => unknown[][] | undefined> = {
  "issue agent key": (c, i) => (i === 1 ? activeOf(c.answers[0]).map((x) => [x.credentialId, c.caller, "replaced"]) : undefined),
};
// AI-built: a call the row makes only where an earlier answer holds (`or, where none is effective-active, Register`).
// Form that replaces it: a branch on a call's answer's contents, beside `where it answers <answer>,`.
const SKIP: Record<string, (c: Ctx, i: number) => boolean> = {
  // sign in with a provider: no call of Profile, Actor Identity or Register where the provider's id already stands on an
  // effective-active credential; Register on the found branch only where no credential of the provider's type is effective-active
  "sign in with a provider": (c, i) => (i >= 1 && i <= 6 && activeOf(c.answers[0]).length > 0) || (i === 3 && activeOf(c.answers[2]).length > 0),
};
// AI-built: what the host supplies at the seam for one call (Credential's derivation and check functions, host.ts).
// Form that replaces it: the deployment's derivation registry read at the seam (App permission 14).
const SEAM: Record<string, (c: Ctx, i: number) => Record<string, unknown> | undefined> = {
  // issue agent key: the key token's verifier, derived at the seam as a link's is (App permission 43)
  "issue agent key": (c, i) => (i === 2 ? registerSeam(c.token!) : undefined),
  // a provider's credential: a connected account carries no verifier, the type naming no derivation function; Verify's check
  // matches only the presented id as the material (the provider check, App permission 15, 34)
  "sign in with a provider": (c, i) => (i === 3 || i === 6 ? registerSeamOf(String(c.input["provider"]), "")
    : i === 7 ? verifySeamOf(String(c.input["provider"]), String(c.input["provider id"]), String(c.input["provider id"])) : undefined),
};
// AI-built: the action's own checks before its calls (App answer 8, 22, 23) and after a call (App answer 7, 13, 14;
// App check 4, 9). Form that replaces them: a refuse-where on the call's input, and on a call's answer (the resolver
// stops on both: "no form for an action's rule with this verb and object yet").
const BEFORE: Record<string, (c: Ctx, refuse: AppRefuse) => void> = {
  // App permission 44, 45: the key token, drawn at the seam, 22 characters of unpadded base64url
  "issue agent key": (c) => { c.token = drawLinkToken(); },
  // App answer 26: password-too-short ahead of every call the row names
  // a provider the deployment declares (App permission 35): google or github; another answers invalid-request
  // App answer 31: an email at the agent domain (Term agent domain) answers invalid-email, ahead of every call the row names
  "sign in with a provider": (c, refuse) => {
    if (!PROVIDERS.includes(String(c.input["provider"]))) refuse("invalidRequest");
    if (stepRt.domainOf(normal(c.input["email"])) === "agent.invalid") refuse("invalidEmail");
  },
};
/** App answer 7, 11 and 20 after a Verify: the failure unchanged, nothing committed. (Credential's Read of the credential
 *  id a verified Verify answers is the Issue's referential integrity check, owed: Bonds Key 22, Key 24.) */
const afterVerify = async (c: Ctx, i: number, _call: unknown, refuse: AppRefuse) => {
  if (c.answers[i]?.tag === "failedVerification") refuse("failedVerification", c.answers[i].value);
};
const AFTER: Record<string, (c: Ctx, i: number, call: (a: string, x: string, args: unknown[]) => Promise<any>,
                             refuse: AppRefuse) => Promise<void>> = {
  "sign in with a provider": async (c, i, call, refuse) => { if (i === 7) await afterVerify(c, i, call, refuse); },
};

// AI-built: delete account's row (App answer 4): the calls the row names, in its order, each repeated over what the earlier
// call answers, in the one transaction. Permissions' Read; List's Delete List of each list id an active grant of the
// caller on a scope `author` names; task Ordering's Read Order of each other list an active grant of the caller on a
// scope `member` names, Task's Read Task and Assignment's Active For of each task id, and Assignment's Recall of each
// active assignment whose assignee is the caller and whose task carries no completion instant; Credential's Read of the
// `agent key` credentials of each agent whose scope `keeper` an active grant of the caller stands on, and Credential's
// Revoke of each effective-active one (the reason `account deleted`, the on end calls follow); Permissions' Revoke of
// each active grant of the caller; Credential's Read of the caller's credentials, Credential's Revoke of each
// effective-active one, and Session's Revoke Sessions For Credential of each that is not (Term ending a person's
// sessions); list Ordering's Remove List Sequence of the caller; Profile's Destroy of the caller; where it answers
// destroyed, Deletion Record's Record Destruction of `profile`, the actor id, `erasure-request`, the caller as authority
// reference and as actor reference (Profile Composition note 2), and no key values: the row names none, so the call
// supplies the empty list, which Deletion Record's lowering takes for none (Term key values: `empty where the call
// supplies none`).
// Form that replaces it: a row's iteration over a call's answer, `each`, in lower_app.py.
const CUSTOM: Record<string, (call: AppCall, c: Ctx, read: ReturnType<typeof callOf>, refuse: AppRefuse) => Promise<unknown>> = {
  "delete account": async (call, ctx, read) => {
    const me = ctx.caller, r = callOf(call), why = "account deleted";
    const grants: any[] = await r("Permissions", "Read", [EVERY_GRANT]);
    const mine = grants.filter((g) => g.subjectRef === me && g.status?.tag === "active");
    const ended = (n: string) => mine.filter((g) => String(g.actionScope).endsWith(`:${n}`))
      .map((g) => String(g.actionScope).slice(0, -(n.length + 1)));
    const authored = ended("author");
    for (const l of authored) await runCall(call, "List", "Delete List", [l]);
    for (const l of ended("member").filter((x) => !authored.includes(x))) {
      const ids: string[] = await r("task Ordering", "Read Order", [l]);
      for (const t of Array.isArray(ids) ? ids : []) {
        const task: any = await r("Task", "Read Task", [t]);
        const a: any = await r("Assignment", "Active For", [t]);
        const pending = !given(task?.completedAt) && !given(task?.value?.completedAt);
        if (a?.tag === "assignment" && a.value.assigneeRef === me && pending) await runCall(call, "Assignment", "Recall", [a.value.assignmentId]);
      }
    }
    for (const agent of ended("keeper")) {
      const keys: any[] = await r("Credential", "Read", [{ principalRef: agent, credentialType: "agent key" }]);
      for (const x of activeOf(keys)) await runCall(call, "Credential", "Revoke", [x.credentialId, me, why]);
    }
    for (const g of mine) await runCall(call, "Permissions", "Revoke", [g.grantId]);
    const creds: any[] = await r("Credential", "Read", [{ principalRef: me }]);
    for (const x of Array.isArray(creds) ? creds : []) {
      if (x.effectiveStatus === "active") await runCall(call, "Credential", "Revoke", [x.credentialId, me, why]);
      else await runCall(call, "Session", "Revoke Sessions For Credential", [x.credentialId]);
    }
    // Capability's Revoke Capabilities For Scope of the caller, `reset link` as scope, the caller as revoked_by_ref, the reason:
    // ends a reset link of theirs still live, so no link sets a password for an account that is gone
    await runCall(call, "Capability", "Revoke Capabilities For Scope", [me, "reset link", me, why]);
    await runCall(call, "list Ordering", "Remove List Sequence", [me]);
    const gone: any = await runCall(call, "Profile", "Destroy", [me]);
    if (gone?.tag === "destroyed") await runCall(call, "Deletion Record", "Record Destruction", ["profile", me, "erasure-request", me, me, []]);
  },
};

/** The app action a call is made in, by the runner's call of it: the action's name and refusal, the referential
 *  integrity checks made so far (one per key value per app action, Bonds Term referential integrity check), and the
 *  follow-up calls made, whose answers take their places in the row's answers. */
/** Term now: the deployment's clock reading at the call, the one this call's attempt hands its step with the values it draws. */
const NOW = new WeakMap<AppCall, string>();
const OWING = new WeakMap<AppCall, { action: string; refuse: AppRefuse; checked: Set<string>;
                                     followed: { atom: string; action: string; answer: unknown }[] }>();
/** The calls the bonds owe after a call answers (Bonds Term owed call), the whole table one printed function
 *  (gen/shared_todo_owing.ts `owedAfter`, printed from the bond lines and proved over its print in proof/shared_todo_owed_proofs.v). Where the call answers what a
 *  follow-up offer names and the app action's row names no value for the follow-up call beside what it takes, the print owes
 *  nothing and says so apart (`owedUnnamed`), and this throws (Bonds Follow-up 8). `appAction` is none outside every app action,
 *  where the bonds owe the on end calls alone. */
function owes(appAction: string | undefined, atomName: string, action: string, args: unknown[], answer: unknown) {
  if (appAction !== undefined && owedUnnamed(stepRt, atomName, action, appAction, answer as any))
    throw new Error(`${appAction}: its row names no value for the follow-up call of ${atomName}'s ${action} beside what it takes (Bonds Follow-up 8)`);
  return owedAfter(stepRt, atomName, action, appAction ?? "", args as any, answer as any) as {
    tag: { tag: "onEnd" | "followUp" | "check" }; ask: { atom: string; action: string; args: unknown[] } }[];
}
/** A call, then every call the bonds owe after it (`owes`), each owed call's own owed calls with it. A
 *  check that finds no record answers not-known (Bonds Key 24). Every action whose step is printed runs on the runner
 *  (`driveByRunner`) and does not use this; the actions with no printed step do (gen/shared_todo_left.ts: sign in with a
 *  provider, delete account, read my lists, issue agent key), and so do the deployment's own calls (`deploymentCall`:
 *  the on end calls), so `OWING` and the `checked` memory stay for them. */
async function runCall(call: AppCall, atomName: string, action: string, args: unknown[], seam?: Record<string, unknown>) {
  const a = await callOf(call)(atomName, action, args, seam ? { seam } : undefined);
  const st = OWING.get(call);
  for (const o of owes(st?.action, atomName, action, args, a)) {
    if (o.tag.tag !== "check") {
      const got = await runCall(call, o.ask.atom, o.ask.action, o.ask.args);
      if (o.tag.tag === "followUp") st!.followed.push({ atom: o.ask.atom, action: o.ask.action, answer: got });
    } else if (!st!.checked.has(JSON.stringify(o))) {
      st!.checked.add(JSON.stringify(o));
      const got = await callOf(call)(o.ask.atom, o.ask.action, o.ask.args);
      if (Array.isArray(got) ? got.length === 0 : got?.tag === "none") st!.refuse("notKnown");
    }
  }
  return a;
}

/** An app action's printed step (gen/shared_todo_service.ts, by the action's name). */
// An action that revokes a grant of `member` of a list recalls the claims the grant held (App check 82): leave list's and
// remove agent's printed steps make Assignment's Active For and Recall of each (the print reads the rows' own words).
const stepName = (action: string) => action.replace(/ (.)/g, (_, x) => x.toUpperCase());
/** What an attempt of a printed action drew and made, for the mail it hands the transport once it commits (App answer 19). */
const MADE = new WeakMap<AppCall, { drawn: Record<string, string>; made: { atom: string; action: string; answer: any }[] }>();
/** AI-built: the link the action hands the mail transport (App answer 19; Term link, Term link token): the token the step
 *  drew and supplied at the seam (the link token of a sign-up link or a reset link, the invitation token of an invitation),
 *  the normalized email it is for, and the actor id the notification was made for (the one Find By Email answers, or the one
 *  Mint Actor Id answers; the address and the mail's text carry none); none where the row made no notification (request
 *  sign up where an account holds the email, request reset where none does). Form that replaces it: a Term's lowering, the link the transport receives.
 *  CORNERS.md counts it. */
const MAIL: Record<string, (input: Record<string, any>, drawn: Record<string, string>, made: { atom: string; action: string; answer: any }[]) => Mail | undefined> = {
  "request sign up": (input, drawn, made) => {
    const minted = made.find((x) => x.atom === "Actor Identity" && x.action === "Mint Actor Id");
    return minted ? { kind: "sign-up link", email: normal(input["email"]), actorId: minted.answer, token: drawn["link token"] } : undefined;
  },
  "request reset": (input, drawn, made) => {
    const found = made.find((x) => x.atom === "Profile" && x.action === "Find By Email")?.answer;
    return found?.tag === "found" ? { kind: "reset link", email: normal(input["email"]), actorId: found.value.actorId, token: drawn["link token"] } : undefined;
  },
  // a minted invitee's link opens accept and sign up, and a person's who holds an account opens accept
  "invite": (input, drawn, made) => {
    // a repeat that a memo answered made no Notification's Create: there is no invitation whose link a mail could carry
    if (!made.some((x) => x.atom === "Notification" && x.action === "Create")) return undefined;
    const found = made.find((x) => x.atom === "Profile" && x.action === "Find By Email")?.answer;
    const minted = made.find((x) => x.atom === "Actor Identity" && x.action === "Mint Actor Id");
    return { kind: "list invitation", email: normal(input["email"]), actorId: found?.tag === "found" ? found.value.actorId : minted?.answer,
             token: drawn["invitation token"], minted: found?.tag !== "found" };
  },
};
/** The runner's loop (units `proof: the runner is one printed function, on accept alone` and `proof: the runner ends an
 *  action itself, and its proofs print for every action`): the core (gen/shared_todo_runner.ts, proved over its print in
 *  proof/runner_form.v) says which call is next, this makes the one call and tells the core its reply, a refusal as
 *  the reply like any other (every call is made seeing its refusal), until the core says the action is over. It runs an
 *  action whose step is printed over entries (`<name>OverEntries`). The core holds the order, the owed calls
 *  (gen/shared_todo_owing.ts, handed in as `owing`) and where a refusal ends the action: it answers stopped, and this
 *  returns that (runApp commits nothing). The `checked` memory of `runCall` is not kept. */
async function driveByRunner(call: AppCall, step: (...a: any[]) => any, input: unknown, session: string | null, refuse: AppRefuse) {
  const injected = { ...injection(draws), now: NOW.get(call) }, seen: any[] = [];
  // Term request digest (Idempotency Result Memo Capability requirement 3): worked out, not drawn. The step reads it when it asks, by
  // which time Session's Validate has answered: the host's digest of the action, the caller and every input the call carries but the
  // request key, in the order the action's row names them, as one JSON array (an unambiguous encoding).
  Object.defineProperty(injected, "request digest", { enumerable: true, get: () => {
    const action = OWING.get(call)!.action;
    const validated = MADE.get(call)!.made.find((x) => x.atom === "Session" && x.action === "Validate")?.answer;
    const caller = validated?.value?.principalRef ?? "";
    const named = ((flows as any)[action].inputs as readonly { name: string }[]).map((i) => i.name).filter((n) => n !== "request key");
    return derive(JSON.stringify([action, caller, ...named.map((n) => (input as any)?.[n] ?? null)]));
  } });
  MADE.set(call, { drawn: injected as any, made: [] });      // Term now too: read list's marks overdue and due today read it
  const entries = (d: unknown) => step(stepRt, input, session ?? undefined, injected, d);
  const owing = (q: any, v: unknown) => owes(OWING.get(call)!.action, q.atom, q.action, q.args, v);
  const none = (v: any) => (Array.isArray(v) ? v.length === 0 : v?.tag === "none");
  let st: any = runner.start(entries);
  while (st.over.tag === "none") {
    // a call made for each of nothing: the plan asks for no call, so there is none to make; the core goes on (runner_form.v's empty_goes_on)
    if (st.todo.length === 0) { st = runner.advance(entries, owing, none, "notKnown", (c: string) => ({ refused: seen[Number(c)] }), st, { tag: "ok", value: null }); continue; }
    const q = st.todo[0].ask, k = `${q.atom} ${q.action}`;
    const seam = q.seam === undefined ? CALL_SEAM[k]?.(q.args) : { ...CALL_SEAM[k]?.(q.args, q.seam), ...q.seam };
    const a = await callOf(call)(q.atom, q.action, q.args, { refusal: "answer", ...(seam ? { seam } : {}) });
    MADE.get(call)!.made.push({ atom: q.atom, action: q.action, answer: a });
    const refused = a !== null && typeof a === "object" && Object.keys(a).length === 1 && "refused" in a;
    if (refused) seen.push(a.refused);
    st = runner.advance(entries, owing, none, "notKnown", (c: string) => ({ refused: seen[Number(c)] }), st,
                        refused ? { tag: "refused", value: String(seen.length - 1) } : { tag: "ok", value: a });
  }
  const end = st.over.value;
  if (end.tag === "answered") return end.value;
  const told = /^\d+$/.test(end.value.code) ? seen[Number(end.value.code)] : undefined;   // a refusal a call answered, as it answered it
  return told ? refuse(told.tag, told.value) : refuse(end.value.code, end.value.carries.tag === "given" ? end.value.carries.value : undefined);
}
/** What the host supplies at the seam for an atom's call, keyed by the call and never by an app action (join.md's SEAM
 *  row): the digest of the invitation token Accept and Decline carry (App permission 30; Invitation Term token digest). */
// The pin's App check 64 and App check 65 (cancel invitation's confirm that Invitation's Read of a filter naming the
// invitation id answers an invitation of the list, `not-known` where none) are the page's Bonds Key 33 and Key 34 since
// 5015a9fb, printed in gen/shared_todo_service.ts's cancelInvitation; this line leaves when the pin moves to that page.
const CALL_SEAM: Record<string, (args: readonly unknown[], seam?: Record<string, unknown>) => Record<string, unknown>> = {
  "Invitation Accept": (args) => tokenSeam(args[0]),
  "Invitation Decline": (args) => tokenSeam(args[0]),
  // Capability's Redeem: the digest of the link material it presents (finish sign up, finish reset; Capability Term token digest)
  "Capability Redeem": (args) => tokenSeam(args[0]),
  // an Allocate of a link and an Initiate: the token material the step supplies at the seam (the link material, the
  // invitation token) and the digest the host derives from it (App permission 14, 29; Capability Identity 4, Invitation Identity 4)
  "Capability Allocate": (_args, seam) => ({ allocatedTokenDigest: derive(String(seam?.["allocatedCapabilityToken"])) }),
  "Invitation Initiate": (_args, seam) => ({ allocatedTokenDigest: derive(String(seam?.["allocatedInvitationToken"])) }),
  // Credential's Verify: the check function the derivation registry gives the call's credential type (the settings
  // table's derivation registry row; host.ts), of the material it presents
  // Credential's Rotate of a password (finish reset and change password): the verifier its new material derives
  "Credential Rotate": (args) => registerPasswordSeam(String(args[1])),
  // Credential's Register of a password (finish sign up): the verifier its material derives
  "Credential Register": (args) => registerSeamOf(String(args[1]), String(args[3] ?? "")),
  "Credential Verify": (args) => verifySeamOf(String(args[0]), String(args[1]), String(args[2])),
};

/** The app's irreversible actions (App answer 21; Execution Contract Undo 1, Undo 2): the link each sign-up or reset
 *  mails cannot be called back, and delete account erases every version of the profile (its module builds it). Invite
 *  is not one: cancel invitation undoes it (App answer 21 narrowed). */
export const IRREVERSIBLE = ["request sign up", "request reset", "delete account"] as const;

/** One app action: the session it is called with (a token digest, Session's Validate) and its inputs by name. A read
 *  that gets no answer answers state-unavailable ahead of every refusal the call decides, through runApp
 *  (App answer 35; store/runner.ts, Constituent failure 3). */
export async function act(store: Store, deps: Deps, action: string, session: string | null,
                          input: Record<string, unknown>, transport?: (mail: Mail) => void,
                          within?: (call: DeploymentCall, answer: any, refuse: AppRefuse) => Promise<void>): Promise<Outcome> {
  const flow = (flows as any)[action];
  if (!flow) throw new Error(`no action ${action} in the slice`);
  let mail: Mail | undefined;
  const out = await runApp(store, deps, async (call: AppCall, _a: unknown[], refuse: AppRefuse) => {
   // `within`: the host's own calls in the action's one transaction, after its answer (App permission 97: the agent make
   // agent answers kept as the client's agent, in the transaction of make agent); a refusal of one commits nothing
   OWING.set(call, { action, refuse, checked: new Set(), followed: [] });
   NOW.set(call, deps.clock());
   const overEntries = (steps as any)[`${stepName(action)}OverEntries`];
   const answer = overEntries ? await driveByRunner(call, overEntries, input, session, refuse) : await (async () => {
    const c = callOf(call);
    // the refusal order (Term refusal order; App answer 32): each refusal below is decided in the order the page lists
    // them, and the first that applies answers, so no later refusal answers where an earlier one applies
    const ctx: Ctx = { input: input as any, caller: "", session: session ?? "", answers: [], now: deps.clock() };
    mail = undefined;
    // App answer 34: a call of an action called with a session that carries none answers invalid carrying not-known,
    // and calls no atom's action
    if (flow.session && (session === null || session === undefined)) refuse("invalid", { tag: "notKnown" });
    if (flow.session) {   // App answer 1, App answer 12: nothing past Validate where it does not answer valid
      const v = await c("Session", "Validate", [session], { refusal: "answer" });
      if (v.refused) refuse("invalid", v.refused);
      if (v.tag !== "valid") refuse("invalid", v.value);
      ctx.caller = v.value.principalRef;
      // App check 43: an agent calls no human action; Actor Identity's Read Actor of the caller, asked ahead of the gate
      // for no gated action (so no permission check)
      if (!AGENTS_ACTIONS.has(action) && await isAgent(c, ctx.caller)) refuse("denied");
    }
    if (flow.gate) {      // App permission 1, 2, App answer 33: Permissions' Permitted of the caller and the list's scope
      const p = await c("Permissions", "Permitted", [ctx.caller, `${input[flow.gate.on]}:${flow.gate.standing}`]);
      if (p !== "permitted") refuse("denied");
    }
    for (const g of GATES[action] ?? []) {   // a second gate of the action (App permission 37), the same refusal
      const p = await c("Permissions", "Permitted", [ctx.caller, `${input[g.on]}:${g.standing}`]);
      if (p !== "permitted") refuse("denied");
    }
    // App answer 9 and App answer 10 (AI-built: the form is the atom's own Input 1 guard): an input of the flow's Inputs that is no
    // string answers invalid-request ahead of the checks, as the Actions section orders it; an optional one may be omitted
    for (const { name: n, optional } of flow.inputs as readonly { name: string; optional: boolean }[])
      if (!(optional && input[n] === undefined) && typeof input[n] !== "string" && !(n === "place" && Number.isInteger(input[n])))
        refuse("invalidRequest");
    // the action's own refusals decided on the call's inputs alone (App answer 8, 22, 23, 31), which the refusal order
    // puts after a malformed input's and ahead of the checks (Term refusal order)
    BEFORE[action]?.(ctx, refuse);
    // AI-built: the list id's referential integrity check, List's Read List of the list id the call carries, `not-known`
    // where it answers none (Bonds Key 21, Key 24; Execution Contract Refusal 3), for the row run here that names it at
    // or ahead of its first call (read list's own Read List is the check, printed) and
    // invite, whose Invitation's Initiate takes the list id as a foreign key (Bonds Key 22, Key 24). Form that replaces
    // it: the flow's lowering of a row's Bonds Key 21, Key 24, and the foreign key's lowering (Bonds Key 22), which no
    // tool prints: the flow prints only App checks, and gen/shared_todo_owing.ts only a follow-up call's keys (App check
    // 8, which named these actions, deleted by 5015a9fb). The printed steps of add task and add agent print none.
    if (LIST_KEY_CHECK.has(action) && (await c("List", "Read List", [input["list id"]]))?.tag !== "found") refuse("notKnown");
    // the checks, each refuse-where with its call (its confirm the same call): App check 1, 5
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
    if (flow.read) {
      const rows = await readJoin(c, ctx, flow.read, read, action);
      return rows;
    }
    if (CUSTOM[action]) {   // a row whose calls repeat over what earlier calls answer, run by its own function (CORNERS.md)
      const answered = await CUSTOM[action](call, ctx, c, refuse);
      return flow.success ? { tag: flow.success } : answered;
    }
    for (const [i, k] of flow.calls.entries()) {
      // a branch on an earlier call's answer (the flow's `when`, lowered from the row's `where it answers <answer>,`):
      // a call whose branch the answer does not take is not made, and keeps its place in the answers
      // (request sign up and request reset: no call writes on the branch the answer does not take, so each commits
      // nothing there, App answer 17, App answer 18)
      const w = (k as { when?: { call: number; answers: string } }).when;
      const was = ctx.answers[w?.call ?? 0] as { tag?: string } | string | undefined;   // Permitted answers a string, a Read a tagged answer
      if (w && (typeof was === "string" ? was : was?.tag) !== w.answers) { ctx.answers.push(undefined); continue; }
      // a follow-up call the bonds made after the call before (Bonds Follow-up 1, Follow-up 3): its answer takes its place
      const followed = OWING.get(call)!.followed;
      if (followed[0]?.atom === k.atom && followed[0]?.action === k.action) { ctx.answers.push(followed.shift()!.answer); continue; }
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
    if (action === "issue agent key") return `${input["agent"]}.${ctx.token}`;   // App answer 28: the bearer key (Term bearer key)
    return ctx.answers[flow.answer];
   })();
   const attempt = MADE.get(call);
   if (overEntries && attempt) mail = MAIL[action]?.(input as any, attempt.drawn, attempt.made);
   if (within) await within(deploymentCall(call), answer, refuse);
   return answer;
  }, []);
  // App answer 19: the link goes to the mail transport alone, at the seam, once the action commits; never in the answer
  if (out.tag === "right" && mail) transport?.(mail);
  return out;
}


// AI-built: Term shown name (of a non-blank actor id, the display name Profile's Read Profile answers, or `a former
// member` where it answers none; a blank actor id has none). Form that replaces it: a Term's lowering.
const given = (v: any) => v && typeof v === "object" ? (v.tag === "given" ? v.value : undefined) : (v === "" ? undefined : v);
/** Term agent: an actor whose actor type, Actor Identity's Read Actor answers, EQUALS ai. */
async function isAgent(c: ReturnType<typeof callOf>, actor: string): Promise<boolean> {
  const a = await c("Actor Identity", "Read Actor", [actor]);
  return a?.tag !== "refused" && (a?.value ?? a)?.actorType === "ai";
}

// Of an agent (Term agent), that name, `, for ` and the shown
// name of the agent's keeper (Term agent's keeper: the subject of the grant on the scope `keeper` of the agent, active
// or revoked), read from Permissions' Read.
async function shownName(c: ReturnType<typeof callOf>, actor: string | undefined, grants?: () => Promise<any[]>) {
  const parts = await shownParts(c, actor, grants);
  return parts && (parts.keeperShownName === undefined ? parts.name : `${parts.name}, for ${parts.keeperShownName}`);
}
/** The agent's own name and its keeper's shown name, each of its own, where the actor is an agent (Term shown name: a read
 *  answers them beside the shown name, and the screen reads nothing out of a name); the name alone where it is not. */
async function shownParts(c: ReturnType<typeof callOf>, actor: string | undefined, grants?: () => Promise<any[]>)
  : Promise<{ name: string; keeperShownName?: string } | undefined> {
  if (actor === undefined) return undefined;
  const p = await c("Profile", "Read Profile", [actor]);
  const name = p?.tag === "found" ? p.value.displayName : "a former member";
  if (!grants) return { name };
  const all = await grants();
  const keeper = all.find((g) => g.actionScope === `${actor}:keeper`)?.subjectRef;
  return keeper ? { name, keeperShownName: await shownName(c, keeper) } : { name };
}

// AI-built: a read's join evaluated from the flow (flow.read, from App check 6 and 10 to 16): which records, the
// order, what each carries. The choices are the flow's; the evaluation is this. Form that replaces it: a join's lowering.
async function readJoin(c: ReturnType<typeof callOf>, ctx: Ctx, spec: any, read: Record<string, any>, action: string) {
  const answerOf = async (k: any) => {
    const args = argsOf(k.inputs ?? {}, ctx.input, ctx.caller);
    return read[`${k.call.atom} ${k.call.action} ${JSON.stringify(args)}`] ??= await c(k.call.atom, k.call.action, args);
  };
  let grantSet: any[] | undefined;   // Permissions' Read, once, for Term shown name of an agent
  const grants = async () => (grantSet ??= await c("Permissions", "Read", [EVERY_GRANT]));
  let recs: any[] = [];
  let keys: string[] = [];
  let callerGrants: any[] = [];   // the caller's active grants Permissions' Read answered, for the mark `author`
  for (const w of spec.every.where) {
    if (w.source) recs = await answerOf(w.source);
    else if (w["named by"]) {    // the keys an active grant of the caller names in the scope's standing
      const n = w["named by"], suffix = n.scope.bytes.replace(/^<[^>]+>/, "");
      // the filter the row names (`of a filter naming the caller as the subject reference and active as the status`),
      // each field by the name the grant holds it under
      const named = (k: string) => (k === n.subject.field ? n.subject.projection : k === n.state.field ? n.state.projection : k);
      const filter = Object.fromEntries(Object.entries(n.filter ?? {}).map(([k, v]) => [camel(named(k).replace(/ /g, "_")),
        v === "the caller" ? ctx.caller : v]));
      const grants: any[] = await c(n.atom, n.read, [filter]);
      callerGrants = grants.filter((g) => g[camel(n.subject.projection)] === ctx.caller && g[camel(n.state.projection)].tag === n.state.member);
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
  const o = spec.order, by = camel(o.projection ?? "list_id");
  if (o.term === "caller's order of lists") {
    // AI-built: Term caller's order of lists. The lists whose list ids list Ordering's Read Order of the caller gives,
    // in that order, then the rest by list id, ascending (a list made before list Ordering kept the person's order).
    // Form that replaces it: a Term's lowering.
    const seq: string[] = await c("list Ordering", "Read Order", [ctx.caller]);
    const at = (r: any) => { const k = seq.indexOf(r.listId); return k < 0 ? Infinity : k; };
    recs = [...recs].sort((x, y) => at(x) - at(y) || (x.listId < y.listId ? -1 : x.listId > y.listId ? 1 : 0));
  } else if (o["answer of"]) {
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
      } else if (it.mark) {   // the mark `author`: an active grant of the caller on the scope `author` of the list (Term author of the list)
        const suffix = it.bytes.replace(/^<[^>]+>/, "");
        row[camel(it.projection)] = callerGrants.some((g) => g.actionScope === `${r[camel(it["of projection"])]}${suffix}`);
      } else if (it.term === "shown name") {
        const sp = await shownParts(c, given(r[camel(it.projection)]), grants);
        if (sp !== undefined) {
          row[`${camel(it.projection)}ShownName`] = sp.keeperShownName === undefined ? sp.name : `${sp.name}, for ${sp.keeperShownName}`;
          if (it["agent parts"] && sp.keeperShownName !== undefined) {   // the agent's own name and its keeper's, items of their own
            row[`${camel(it.projection)}AgentName`] = sp.name;
            row[`${camel(it.projection)}KeeperShownName`] = sp.keeperShownName;
          }
        }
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
  // App check 44 to 46 (AI-built: the answer stays the array of lists, the agents carried on it as `agents`, which the
  // page's own pages read in-process): every agent on whose scope `keeper` an active grant of the caller stands, its actor
  // id, the display name Profile's Read Profile answers, whether its `agent key` has an effective-active credential, and
  // the list id of each of the caller's lists (the lists answered above, in their order) on whose scope `member` an
  // active grant of the agent stands
  if (action === "read my lists") {
    const all: any[] = await grants();
    const mine = all.filter((g: any) => g.subjectRef === ctx.caller && g.status?.tag === "active"
      && String(g.actionScope).endsWith(":keeper")).map((g: any) => String(g.actionScope).slice(0, -":keeper".length));
    const agents = [];
    for (const actorId of [...new Set(mine)]) {
      const p: any = await c("Profile", "Read Profile", [actorId]);
      const keys: any[] = await c("Credential", "Read", [{ principalRef: actorId, credentialType: "agent key" }]);
      const listIds = out.map((l: any) => l.listId).filter((id: string) => all.some((g: any) =>
        g.subjectRef === actorId && g.actionScope === `${id}:member` && g.status?.tag === "active"));
      agents.push({ actorId, displayName: p?.tag === "found" ? p.value.displayName : "", keyActive: activeOf(keys).length > 0, listIds });
    }
    Object.defineProperty(out, "agents", { value: agents, enumerable: false });   // beside the lists, in the answer
  }
  return out;
}

/** An action's second gate (App permission 41 and 42: the agent's keeper), asked as the first is, `denied` where
 *  Permitted does not answer permitted (App answer 33; Term refusal order: either gate). */
const GATES: Record<string, { on: string; standing: string }[]> = {
  // App permission 42, 41: the agent's keeper
  "issue agent key": [{ on: "agent", standing: "keeper" }],
};
/** The actions whose list id the referential integrity check reads ahead of their calls (Bonds Key 21, Key 22, Key 24). */
const LIST_KEY_CHECK: ReadonlySet<string> = new Set(["invite"]);

/** One atom call of the deployment's own, by the page's names, its on end calls following (Bonds Key 3). */
export type DeploymentCall = (atomName: string, action: string, args: unknown[],
                              opts?: { refusal?: "answer"; seam?: Record<string, unknown> }) => Promise<any>;
/** The deployment's own calls, one action of the deployment and no action of the app (App permission 10, App permission
 *  87, App permission 89; Term access token; Execution Contract Database 1): the body's calls run in one transaction
 *  through the runner, each atom named as the page names it (ATOMS), every on end call following the call that ends a
 *  key (Bonds Key 3: a Credential's Revoke is followed by Session's Revoke Sessions For Credential and Delegation's Revoke
 *  Delegations For Client, App permission 10); a refusal commits nothing. Answers the runner's outcome, the body's answer
 *  in its right arm. AI-built; CORNERS.md. */
export async function deploymentAction(store: Store, deps: Deps,
                                       body: (call: DeploymentCall, refuse: AppRefuse) => Promise<unknown>): Promise<Outcome> {
  return runApp(store, deps, async (call: AppCall, _a: unknown[], refuse: AppRefuse) => body(deploymentCall(call), refuse), []);
}
/** A call of the deployment's own, inside the runner's transaction, its on end calls following. */
function deploymentCall(call: AppCall): DeploymentCall {
  const c = callOf(call);
  return async (atomName, action, args, opts) => {
    const a = await c(atomName, action, args, opts);
    // outside every app action the bonds owe the on end calls alone, which the deployment makes (App permission 10)
    if (!(opts?.refusal && a?.refused))
      for (const o of owes(undefined, atomName, action, args, a)) await runCall(call, o.ask.atom, o.ask.action, o.ask.args);
    return a;
  };
}

/** The connector's session (App permission 49, 50, 54, 71; Term bearer key): the deployment action App permission 49
 *  names, printed from its rule (lower_app.py --step): Credential's Verify of the actor id and the key token of the
 *  bearer key and `agent key`, a failed Verify answered carrying its failure (App permission 54), then the referential
 *  integrity checks and Session's Issue the bonds owe, `shared todo` as the issued by reference and no session duration
 *  (gen/shared_todo_owing.ts), in one transaction. Answers the session's token digest, which the connector hands to no
 *  caller (App permission 51), or undefined where Verify fails (App permission 50). */
export async function openAgentSession(store: Store, deps: Deps, bearer: string): Promise<string | undefined | { failure: string }> {
  // the deployment action's printed step over the runner's entries (gen/shared_todo_service.ts appPermission49OverEntries), driven as an app action's is:
  // its Verify, the referential integrity checks and the Issue `owed` owes after it (Bonds Key 22, Follow-up 1)
  const action = "App permission 49 (a deployment action)";
  const out = await runApp(store, deps, async (call: AppCall, _a: unknown[], refuse: AppRefuse) => {
    OWING.set(call, { action, refuse, checked: new Set(), followed: [] });
    return driveByRunner(call, steps.appPermission49OverEntries, { "bearer key": bearer }, null, refuse);
  }, []);
  return sessionOf(out);
}
/** App permission 81: a state the database could not answer, or no answer, is answered as it was (no answer as
 *  state-unavailable), never as a key that failed Verify; App permission 71: a credential Read answers none for is
 *  not-known. Else the session's token digest, or undefined where the token or key does not verify. */
function sessionOf(out: Outcome): string | undefined | { failure: string } {
  if (out.tag === "noAnswer") return { failure: "stateUnavailable" };
  if (out.tag === "left" && ["stateUnavailable", "storageFailure", "notKnown"].includes(out.value?.tag)) return { failure: out.value.tag };
  return out.tag === "right" ? out.value.answer?.value?.sessionTokenDigest : undefined;
}

/** Term access token: the connector's session for a call carrying an access token, one action of the deployment in one
 *  transaction: Capability's Read of the token (its digest at the seam), refused unless its effective status is allocated;
 *  Delegation's Validate Token of its capability id, refused unless valid; Credential's Read of the credential id the
 *  delegation names, its principal the agent; then Session's Issue of the agent and that credential id, `shared todo` as
 *  the issued by reference and no session duration, as App permission 49 does for a bearer key. Answers as
 *  openAgentSession does. AI-built; CORNERS.md. */
export async function openTokenSession(store: Store, deps: Deps, token: string): Promise<string | undefined | { failure: string }> {
  const out = await deploymentAction(store, deps, async (call, refuse) => {
    const [cap]: any[] = await call("Capability", "Read", [{ capabilityToken: token }], { seam: { tokenDigest: derive(token) } });
    if (cap?.effectiveStatus !== "allocated") refuse("invalidToken");
    const v: any = await call("Delegation", "Validate Token", [cap.capabilityId]);
    if (v?.tag !== "valid") refuse("invalidToken");
    const [cred]: any[] = await call("Credential", "Read", [{ credentialId: v.value.credentialId }]);
    if (!cred) refuse("notKnown");
    return call("Session", "Issue", [cred.principalRef, v.value.credentialId, "shared todo", null]);
  });
  return sessionOf(out);
}
