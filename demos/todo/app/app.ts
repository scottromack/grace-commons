// ai-built: Shared Todo's flow interpreter (app.sdd). It runs an action's generated flow (gen/shared_todo_flow.ts,
// from library/apps/shared-todo/index.md by tools/grace/lower_app.py) through store/runner.ts's runApp, in the order the
// page's refusal order gives (Term refusal order): Session's Validate of the session (App answer 1, App answer 34), the
// agent's denial (App check 43), the gate (App permission 1, 2), the refusal a malformed input answers (App answer 9),
// the checks (App check 1, 3, 5, 7, 8, 17, 18), the row's calls, the answer (App answer 3, 4, 15), the inputs (the Actions
// table's Inputs column), each read's join (App check 6, 10 to 16, 19) and a read of one field (App check 20, 21). What
// the page says only in prose, and the evaluation of what the flow chooses, is the AI-built part, each piece counted in
// ../CORNERS.md: ARGS, ON_END, SEAM, BEFORE and AFTER, EACH and SKIP, CARRY, BESIDE, Term shown name, Term caller's
// order of lists, Term caller and the join's evaluation.
import { flows } from "./gen/shared_todo_flow.js";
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
import * as asgService from "../assignment/gen/assignment_service.js";
import * as asgStore from "../assignment/gen/assignment_store.js";
import * as invService from "../invitation/gen/invitation_service.js";
import * as delService from "../deletion-record/gen/deletion_record_service.js";
import * as delStore from "../deletion-record/gen/deletion_record_store.js";
import * as invStore from "../invitation/gen/invitation_store.js";
import * as dueService from "../due-date/gen/due_date_service.js";
import * as dueStore from "../due-date/gen/due_date_store.js";
import * as reactService from "../reaction/reaction.service.js";
import * as reactStore from "../reaction/reaction.store.js";
import * as calService from "../calendar-time/calendar-time.service.js";
import * as calStore from "../calendar-time/calendar-time.store.js";
import * as capService from "../capability/capability.service.js";
import * as capStore from "../capability/capability.store.js";
import * as dlgService from "../delegation/delegation.service.js";
import * as dlgStore from "../delegation/delegation.store.js";
import * as clients from "./clients.js";
import { declarations, derive, drawLinkToken, linkMaterial, registerPasswordSeam, registerSeam, verifyPasswordSeam, verifySeam, type Mail } from "./host.js";

const atom = (service: any, st: any, journal: string): Atom =>
  ({ service, table: st.table, plans: st.plans, rt, journal, ...(st.tables ? { tables: st.tables } : {}) });
/** A second instance of an atom (Shared Todo holds Ordering twice: Term task Ordering, Term list Ordering): the same
 *  generated code and plans, its records in tables of its own, named with the instance's prefix, so no write or read of
 *  one instance meets the other's records. */
const instance = (a: Atom, prefix: string): Atom =>
  ({ ...a, table: { ...a.table, name: `${prefix}_${a.table.name}` }, journal: `${prefix}_${a.journal}`,
     ...(a.tables ? { tables: Object.fromEntries(Object.entries(a.tables).map(([k, t]) => [k, { ...t, name: `${prefix}_${t.name}` }])) } : {}) });
/** The atoms the app calls, by the name the page gives them. task Ordering keeps the records the one Ordering of Todo's
 *  build kept (the table `entries`), so the lists and tasks written before this build read as they stood; list
 *  Ordering, new with the sharing build, keeps its own (`list_entries`). Since Ordering's sequence key (Final Critique
 *  9) both keep a sequence in `sequence_key`, where the builds before kept `list_id`: ./migrate-ordering.ts carries the
 *  entries written before. */
export const ATOMS: Record<string, Atom> = {
  List: atom(listService, listStore, "lists_journal"),
  Permissions: atom(permService, permStore, "grants_journal"),
  Task: atom(taskService, taskStore, "tasks_journal"),
  "task Ordering": atom(ordService, ordStore, "entries_journal"),
  "list Ordering": instance(atom(ordService, ordStore, "entries_journal"), "list"),
  Session: atom(sessService, sessStore, "sessions_journal"),
  Profile: atom(profService, profStore, "profiles_journal"),
  Credential: atom(credService, credStore, "credentials_journal"),
  Notification: atom(noteService, noteStore, "notifications_journal"),
  "Actor Identity": atom(actorService, actorStore, "actors_journal"),
  Assignment: atom(asgService, asgStore, "assignments_journal"),
  Invitation: atom(invService, invStore, "invitations_journal"),
  "Deletion Record": atom(delService, delStore, "deletion_records_journal"),
  // the due-dates module: Due Date lowered by form, Calendar Time AI-built (calendar-time.sdd); the task row's
  // Reaction AI-built (reaction.sdd), its reaction set and holding rule the deployment's (App permission 58, 59); none
  // of the three keeps a journal (Due Date, Reaction and Calendar Time need none, Shared Todo's journal paragraph), so
  // each stand-in journal stays empty. Favorite left the app with the task row: its table is no longer declared, and
  // the hearts it held are not carried over (no migration: the page has no heart).
  "Due Date": atom(dueService, dueStore, "due_dates_journal"),
  Reaction: { ...atom(reactService, reactStore, "reactions_journal"),
              rt: { ...rt, reactionSet: declarations.reactionSet, holdingRule: declarations.holdingRule } },
  "Calendar Time": atom(calService, calStore, "places_journal"),
  // the connector's sign-in: Capability and Delegation AI-built (capability.sdd, delegation.sdd), the calls the host
  // makes (App permission 87, 89; Term code, Term access token) and the on end call of every Credential's Revoke (Bonds
  // Key 3); neither keeps a journal the page names, so each stand-in journal stays empty. Delegation's scope set the
  // deployment's, `all` (App permission 92); Capability's maximum length the runtime's string cap (App permission 93)
  Capability: atom(capService, capStore, "capabilities_journal"),
  Delegation: { ...atom(dlgService, dlgStore, "delegations_journal"), rt: { ...rt, scopeSet: declarations.delegationScopeSet } },
};
/** The app's one table (Execution Contract, App state, the one app table): the registered clients of the connector's
 *  sign-in and the client's agent of each person (App permission 97, App permission 101; ./clients.ts), run by the runner
 *  as an atom's table is, named `registered clients` in a call. No journal: its stand-in journal stays empty. */
export const APP_TABLE: Atom = { service: clients, table: clients.table, plans: clients.plans, rt, journal: "registered_clients_journal" };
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
/** Term agent's actions: the actions an agent may call; every other action called with a session answers `denied` for
 *  an agent (App check 43); who I act for is called by an agent alone (App check 77). */
export const AGENTS_ACTIONS = new Set(["make list", "read list", "take", "drop", "complete", "reopen task",
                                "set reaction", "clear reaction", "read my lists", "who I act for"]);
/** Term agent domain: no mail reaches an address in it (App answer 31). */
const AGENT_DOMAIN = "agent.invalid";
/** The list id the scope `member` of a list names: the scope with its 7-code-point suffix `:member` taken off (Term
 *  scope length). */
const listOfScope = (scope: unknown) => String(scope).replace(/:member$/, "");
/** App answer 8 and App answer 31: invalid-email ahead of every call the row names. */
const badEmail = (email: unknown, refuse: AppRefuse, agentToo = true) => {
  const e = normal(email);
  if (rt.isBlank(e) || !rt.inValidEmails(e) || [...e].length > rt.emailCap) refuse("invalidEmail");
  if (agentToo && e.slice(e.lastIndexOf("@") + 1) === AGENT_DOMAIN) refuse("invalidEmail");
};
/** The seam's token digest of an invitation token: the host's digest function, as Invitation's key (Invitation Term
 *  token digest), the same derivation the link credential types use. */
const tokenSeam = (token: unknown) => ({ tokenDigest: derive(String(token)) });
// Term sign-up link life and Term reset link life, in seconds (the deployment may declare others, App permission 18)
const SIGN_UP_LINK_LIFE = declarations.signUpLinkLife;
const RESET_LINK_LIFE = declarations.resetLinkLife;
// Term password minimum, in Unicode code points (the deployment may declare another, not under 15, App permission 26)
const PASSWORD_MINIMUM = declarations.passwordMinimum;
/** Term provider (App permission 35): the providers the deployment declares. */
const PROVIDERS = declarations.providers;
/** App answer 22, 23: the password minimum EXCEEDS the password's length, counted in code points as Execution
 *  Contract Input 2 counts a string's (a blank password's length is zero). */
const tooShort = (password: unknown) => [...String(password)].length < PASSWORD_MINIMUM;
/** Term link expiry: now at the seam plus the link's life, as Credential's Register's expiry instant. */
const linkExpiry = (c: Ctx, life: number) => rt.instantPlusSeconds(c.now, life);
const normal = (e: unknown) => rt.normalizeEmail(String(e));
// AI-built: each call's arguments as the row says them in prose (`with the caller as author`, `of the task Add
// answers`, `of \`author\` on the new list to the caller`), by the call's place in the row.
// Form that replaces it: a call's arguments read from the row's words.
// Term list touch (App check 52): list Ordering's Place Item of the list id the call carries, the caller as the
// sequence key; each row names it last, so a row's touch is its last call. list Ordering's sequence key is the
// caller's actor id and its entry the list id (Bond instance 7, Bond instance 8); task Ordering's sequence key is the
// list id and its entry the task id (Bond instance 5, Bond instance 6: add task's Place Item, move task's Move Item).
/** Term agent's keeper, of the agent the caller is: the subject of the active grant on the scope `keeper` of the caller
 *  that Permissions' Read answers (the make list row's Read). */
const keeperOf = (read: unknown, agent: string): string | undefined =>
  (Array.isArray(read) ? read : []).find((g: any) => g.actionScope === `${agent}:keeper` && g.status?.tag === "active")?.subjectRef;
const touch = (c: Ctx) => [c.caller, c.input["list id"]];
const ARGS: Record<string, (c: Ctx, i: number) => unknown[]> = {
  // make list: Make List; Permitted of the caller on the scope `is-agent` of the caller and, where it answers permitted,
  // Permissions' Read, which finds the agent's keeper (App check 74); Grant of `author` and of `member` on the new list to
  // the caller, an agent as a person ("AI is just another worker", Scott, 2026-12-18 11:49 PM Central); where the caller is
  // an agent, Grant of `author` and of `member` on it to its keeper (App check 74, App check 75, SKIP otherwise); the list
  // touch, and, where the caller is an agent, the list touch of its keeper, the keeper as a second sequence key (Term
  // list touch, App check 52; SKIP otherwise)
  "make list": (c, i) => [[c.input["name"], c.caller], [c.caller, `${c.caller}:is-agent`], [],
                          [c.caller, `${c.answers[0]}:author`], [c.caller, `${c.answers[0]}:member`],
                          [keeperOf(c.answers[2], c.caller), `${c.answers[0]}:author`],
                          [keeperOf(c.answers[2], c.caller), `${c.answers[0]}:member`], [c.caller, c.answers[0]],
                          [keeperOf(c.answers[2], c.caller), c.answers[0]]][i],
  // make agent: Mint Actor Id; Profile's Create of that actor id, its agent email and the user name; Grant of the scope
  // `is-agent` of the agent to the agent, and of the scope `keeper` of the agent to the caller (Term agent, Term agent's
  // keeper); the answer is the actor id (App answer 3)
  "make agent": (c, i) => [[], [c.answers[0], `${c.answers[0]}@${AGENT_DOMAIN}`, String(c.input["user name"]).trim()],
                           [c.answers[0], `${c.answers[0]}:is-agent`], [c.caller, `${c.answers[0]}:keeper`]][i],
  // issue agent key: Read of the agent's `agent key` credentials; Revoke of each effective-active one, the caller as
  // revoked_by_ref and the reason `replaced` (EACH; the on end calls end its sessions); Register of the agent, the key
  // token, `agent key` and no expiry (Credential Operation 85; SEAM); the answer is the bearer key (App answer 28)
  "issue agent key": (c, i) => [[{ principalRef: c.input["agent"], credentialType: "agent key" }], [],
                                [c.input["agent"], c.token!, "agent key", rt.noExpiry]][i],
  // revoke agent key: Read as issue's; Revoke of each effective-active one, the reason `key revoked` (EACH)
  "revoke agent key": (c, i) => [[{ principalRef: c.input["agent"], credentialType: "agent key" }], []][i],
  // add agent: Grant of the scope `member` of the list to the agent; list Ordering's Place Item of the list id with the
  // agent as the sequence key; the caller's list touch (App check 52)
  "add agent": (c, i) => [[c.input["agent"], `${c.input["list id"]}:member`], [c.input["agent"], c.input["list id"]], touch(c)][i],
  "rename list": (c, i) => [[c.input["list id"], c.input["name"]], touch(c)][i],
  // add task and edit task carry the note, optional: an omitted one is blank, which Task holds as no note
  "add task": (c, i) => [[c.input["list id"], c.input["description"], c.input["note"] ?? ""],
                         [c.input["list id"], c.answers[0]], touch(c)][i],
  "edit task": (c, i) => [[c.input["task id"], c.input["new description"], c.input["new note"] ?? ""], touch(c)][i],
  "move task": (c, i) => [[c.input["list id"], c.input["task id"], c.input["place"]], touch(c)][i],
  "delete task": (c, i) => [[c.input["task id"]], touch(c)][i],
  "complete": (c, i) => [[c.input["task id"], c.caller], touch(c)][i],
  "reopen task": (c, i) => [[c.input["task id"]], touch(c)][i],
  "restore task": (c, i) => [[c.input["task id"]], touch(c)][i],
  // take (named claim until the task row): Assign of the task id, the caller as assignee (Bonds Key 19)
  "take": (c, i) => [[c.input["task id"], c.caller], touch(c)][i],
  // drop (named unclaim until the task row): Active For of the task id; where it answers an assignment whose assignee
  // is not the caller, Permitted of the caller on the scope `author` of the list (App check 53's reads, SKIP
  // otherwise); Recall For Task of the task id
  "drop": (c, i) => [[c.input["task id"]], [c.caller, `${c.input["list id"]}:author`], [c.input["task id"]], touch(c)][i],
  // reassign: Permitted of the new assignee on the scope `member` of the list (App check 2's read); Active For of the
  // task id (App check 23's read); Reassign of the assignment it answers to the new assignee
  "reassign": (c, i) => [[c.input["new assignee"], `${c.input["list id"]}:member`], [c.input["task id"]],
                         [c.answers[1]?.value?.assignmentId, c.input["new assignee"]], touch(c)][i],
  // invite: Find By Email; where none, Mint Actor Id, which mints the person before Register names it as principal
  // (App permission 6, App permission 8); Initiate, the caller as inviter, the invited email as invitee (Term invited
  // email: in this app an invitation's invitee is the invited email, never an actor id), the list id as context, the
  // scope `member` of the list as offered scope, no lifespan; where minted, Register of the minted person's `list
  // invitation` link with the sign-up link life; Notification's Create of the person found or minted; the list touch
  "invite": (c, i) => {
    const invitee = inviteeOf(c);
    return [[c.input["email"]], [], [c.caller, normal(c.input["email"]), c.input["list id"], `${c.input["list id"]}:member`, null],
            [invitee, linkMaterial(c.token!, normal(c.input["email"])), "list invitation", linkExpiry(c, SIGN_UP_LINK_LIFE)],
            [invitee, "list invitation"], touch(c)][i];
  },
  // accept: Accept of the token, the caller as accepting identity; Grant, its follow-up, of the accepting identity on
  // the offered scope Accept answers (Bonds Follow-up 1, 2); list Ordering's Place Item of the scope's list, the
  // accepting identity as the sequence key
  "accept": (c, i) => {
    const got = c.answers[0]?.value;
    return [[c.input["invitation token"], c.caller], [got?.acceptingIdentityRef, got?.offeredScope],
            [got?.acceptingIdentityRef, listOfScope(got?.offeredScope)]][i];
  },
  "decline": (c) => [c.input["invitation token"]],
  // cancel invitation: Invitation's Read of a filter naming the invitation id (App check 64's read); Revoke of the
  // invitation id, the caller as revoked_by_ref, the reason `invitation cancelled`
  "cancel invitation": (c, i) => [[{ invitationId: c.input["invitation id"] }],
                                  [c.input["invitation id"], c.caller, "invitation cancelled"]][i],
  // accept and sign up: finish sign up's calls but its last Verify and Issue, the invitation token as the link token and
  // `list invitation` as the credential type; Accept of the token, the principal as accepting identity, Grant following
  // it, the list touch of the accepting person; Verify of the password; Issue (App answer 15: its issued is the answer)
  "accept and sign up": (c, i) => {
    const link = linkMaterial(String(c.input["invitation token"]), normal(c.input["email"]));
    const who = c.answers[0]?.value?.principalRef;
    const got = c.answers[5]?.value;
    return [[c.input["actor id"], "list invitation", link], [who, c.answers[0]?.value?.credentialId, "shared todo", null],
            [c.answers[0]?.value?.credentialId, who, "used"], [who, c.input["email"], c.input["user name"] ?? ""],
            [who, c.input["password"], "password", rt.noExpiry],
            [c.input["invitation token"], who], [got?.acceptingIdentityRef, got?.offeredScope],
            [got?.acceptingIdentityRef, listOfScope(got?.offeredScope)],
            [who, "password", c.input["password"]], [who, c.answers[8]?.value?.credentialId, "shared todo", null]][i];
  },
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
  // finish sign up: Verify of the link; Issue; Revoke of the link's credential, the principal Verify answers as
  // revoked_by_ref (Credential Composition note 15), `used`; Profile's Create; Register of
  // the password, Credential's no expiry as the expiry instant (Credential Operation 85); Verify of the password;
  // Issue (App answer 15: its issued is the answer)
  "finish sign up": (c, i) => {
    const link = linkMaterial(String(c.input["link token"]), normal(c.input["email"]));
    const who = c.answers[0]?.value?.principalRef;
    return [[c.input["actor id"], "sign-up link", link], [who, c.answers[0]?.value?.credentialId, "shared todo", null],
            [c.answers[0]?.value?.credentialId, who, "used"], [who, c.input["email"], c.input["user name"] ?? ""],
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
  // finish reset: Verify of the link; Issue; Revoke of the link's credential, the principal as revoked_by_ref, `used`;
  // Read of the principal's passwords;
  // Rotate of the effective-active one with the new password, or, where none is, Register of it (SKIP); each with
  // Credential's no expiry as the expiry instant (Credential Operation 85, 86); then ending the person's sessions (AFTER)
  "finish reset": (c, i) => {
    const who = c.answers[0]?.value?.principalRef;
    const live = activeOf(c.answers[3])[0];
    return [[c.input["actor id"], "reset link", linkMaterial(String(c.input["link token"]), normal(c.input["email"]))],
            [who, c.answers[0]?.value?.credentialId, "shared todo", null],
            [c.answers[0]?.value?.credentialId, who, "used"], [{ principalRef: who, credentialType: "password" }],
            [live?.credentialId, c.input["new password"], rt.noExpiry],
            [who, c.input["new password"], "password", rt.noExpiry]][i];
  },
  // set user name: Set User Name of the caller and the user name (App answer 3)
  "set user name": (c) => [c.caller, c.input["user name"]],
  // set due date: Due Date's Set of the task id and the due day (Term due day), the task id its item reference (Bond
  // instance 9: Task's key offer of task id serves Due Date's key need); the list touch
  "set due date": (c, i) => [[c.input["task id"], c.input["due day"]], touch(c)][i],
  // clear due date: Due Date's Clear of the task id; the list touch
  "clear due date": (c, i) => [[c.input["task id"]], touch(c)][i],
  // change password: Verify of the caller, `password` and the current password; Issue; Rotate of the credential id Verify
  // answers with the new password and Credential's no expiry as the expiry instant (Operation 86); (ending the caller's
  // sessions, AFTER); Verify of the caller, `password` and the new password; Issue, the caller's new session
  "change password": (c, i) => {
    const who = c.answers[0]?.value?.principalRef;
    return [[c.caller, "password", c.input["current password"]], [who, c.answers[0]?.value?.credentialId, "shared todo", null],
            [c.answers[0]?.value?.credentialId, c.input["new password"], rt.noExpiry],
            [c.caller, "password", c.input["new password"]], [who, c.answers[3]?.value?.credentialId, "shared todo", null]][i];
  },
  // sign in with a provider: Find By Email; where found, Read of the owner's credentials of the provider's type and,
  // where none is effective-active (SKIP), Register of the owner, the provider's id, the type and no expiry; where none,
  // Mint Actor Id, Create (the provider's name as the user name, none where trimmed it exceeds the user name cap), Register
  // of the minted person; Verify of the person, the type and the provider's id; Issue (App answer 15)
  "sign in with a provider": (c, i) => {
    const type = String(c.input["provider"]), pid = c.input["provider id"];
    const found = c.answers[0]?.tag === "found", owner = found ? c.answers[0].value.actorId : c.answers[3];
    const nm = String(c.input["provider name"]).trim();
    return [[c.input["email"]], [{ principalRef: owner, credentialType: type }], [owner, pid, type, rt.noExpiry], [],
            [owner, c.input["email"], [...nm].length > rt.userNameCap ? "" : nm], [owner, pid, type, rt.noExpiry],
            [owner, type, pid], [c.answers[6]?.value?.principalRef, c.answers[6]?.value?.credentialId, "shared todo", null]][i];
  },
};
/** invite's person: the actor id Find By Email answers, or, where it answers none, the one Mint Actor Id answers (the
 *  principal of the link and the party of the notification; the invitation's invitee is the invited email). */
const inviteeOf = (c: Ctx) => (c.answers[0]?.tag === "found" ? c.answers[0].value.actorId : c.answers[1]);
/** Credential's Read answer, its effective-active credentials (Credential Term effective-active credential). */
const activeOf = (read: unknown): any[] => (Array.isArray(read) ? read : []).filter((x: any) => x.effectiveStatus === "active");
// AI-built: a row's call made once for each item of an earlier call's answer (`Revoke of each effective-active one`),
// once for each. Form that replaces it: a row's iteration over a call's answer.
const EACH: Record<string, (c: Ctx, i: number) => unknown[][] | undefined> = {
  "issue agent key": (c, i) => (i === 1 ? activeOf(c.answers[0]).map((x) => [x.credentialId, c.caller, "replaced"]) : undefined),
  "revoke agent key": (c, i) => (i === 1 ? activeOf(c.answers[0]).map((x) => [x.credentialId, c.caller, "key revoked"]) : undefined),
  "request reset": (c, i) => (i === 2 ? activeOf(c.answers[1]).map((x) => [x.credentialId, "shared todo", "replaced"]) : undefined),
};
// AI-built: a call the row makes only where an earlier answer holds (`or, where none is effective-active, Register`).
// Form that replaces it: a branch on a call's answer's contents, beside `where it answers <answer>,`.
const SKIP: Record<string, (c: Ctx, i: number) => boolean> = {
  // make list: the keeper's two grants and its list touch only where the caller is an agent (Permitted answered
  // permitted) whose keeper stands
  "make list": (c, i) => (i === 5 || i === 6 || i === 8) && !(c.answers[1] === "permitted" && keeperOf(c.answers[2], c.caller)),
  "finish reset": (c, i) => (i === 4 ? activeOf(c.answers[3]).length === 0 : i === 5 ? activeOf(c.answers[3]).length > 0 : false),
  // sign in with a provider: Register on the found branch only where no credential of the provider's type is effective-active
  "sign in with a provider": (c, i) => i === 2 && activeOf(c.answers[1]).length > 0,
  // drop: Permitted of the caller on the scope `author` only where Active For answers an assignment whose assignee
  // is not the caller (the row's `where it answers an assignment whose assignee is not the caller`)
  "drop": (c, i) => i === 1 && !(c.answers[0]?.tag === "assignment" && c.answers[0].value.assigneeRef !== c.caller),
};
// AI-built: what the host supplies at the seam for one call (Credential's derivation and check functions, host.ts).
// Form that replaces it: the deployment's derivation registry read at the seam (App permission 14).
const SEAM: Record<string, (c: Ctx, i: number) => Record<string, unknown> | undefined> = {
  // issue agent key: the key token's verifier, derived at the seam as a link's is (App permission 43)
  "issue agent key": (c, i) => (i === 2 ? registerSeam(c.token!) : undefined),
  "sign in": (c, i) => (i === 1 ? verifyPasswordSeam(String(c.input["password"])) : undefined),
  "request sign up": (c, i) => (i === 2 ? registerSeam(linkMaterial(c.token!, normal(c.input["email"]))) : undefined),
  "finish sign up": (c, i) => (i === 0 ? verifySeam(linkMaterial(String(c.input["link token"]), normal(c.input["email"])))
    : i === 4 ? registerPasswordSeam(String(c.input["password"])) : i === 5 ? verifyPasswordSeam(String(c.input["password"])) : undefined),
  "request reset": (c, i) => (i === 3 ? registerSeam(linkMaterial(c.token!, normal(c.input["email"]))) : undefined),
  // invite: the host draws the invitation token at the seam and supplies it and its digest to Initiate (App permission
  // 29, 30; Invitation Capability requirement 15); the link credential of a minted invitee is the token's
  "invite": (c, i) => (i === 2 ? { allocatedInvitationToken: c.token!, allocatedTokenDigest: derive(c.token!) }
    : i === 3 ? registerSeam(linkMaterial(c.token!, normal(c.input["email"]))) : undefined),
  "accept": (c, i) => (i === 0 ? tokenSeam(c.input["invitation token"]) : undefined),
  "decline": (c, i) => (i === 0 ? tokenSeam(c.input["invitation token"]) : undefined),
  "accept and sign up": (c, i) => (i === 0 ? verifySeam(linkMaterial(String(c.input["invitation token"]), normal(c.input["email"])))
    : i === 4 ? registerPasswordSeam(String(c.input["password"])) : i === 5 ? tokenSeam(c.input["invitation token"])
    : i === 8 ? verifyPasswordSeam(String(c.input["password"])) : undefined),
  "finish reset": (c, i) => (i === 0 ? verifySeam(linkMaterial(String(c.input["link token"]), normal(c.input["email"])))
    : i === 4 || i === 5 ? registerPasswordSeam(String(c.input["new password"])) : undefined),
  "change password": (c, i) => (i === 0 ? verifyPasswordSeam(String(c.input["current password"]))
    : i === 2 ? registerPasswordSeam(String(c.input["new password"])) : i === 3 ? verifyPasswordSeam(String(c.input["new password"])) : undefined),
  // a provider's credential: the provider's id is its material, derived as a link's is (App permission 14)
  "sign in with a provider": (c, i) => (i === 2 || i === 5 ? registerSeam(String(c.input["provider id"]))
    : i === 6 ? verifySeam(String(c.input["provider id"])) : undefined),
};
// AI-built: the action's own checks before its calls (App answer 8, 22, 23) and after a call (App answer 2, 7, 13, 14;
// App check 4, 9). Form that replaces them: a refuse-where on the call's input, and on a call's answer (the resolver
// stops on both: "no form for an action's rule with this verb and object yet").
const BEFORE: Record<string, (c: Ctx, refuse: AppRefuse) => void> = {
  // App answer 30: a blank user name answers invalid-user-name ahead of every call the row names
  "make agent": (c, refuse) => { if (String(c.input["user name"]).trim() === "") refuse("invalidUserName"); },
  // App permission 44, 45: the key token, drawn at the seam, 22 characters of unpadded base64url
  "issue agent key": (c) => { c.token = drawLinkToken(); },
  "request sign up": (c, refuse) => {   // App answer 8, App answer 31: invalid-email ahead of every call the row names
    badEmail(c.input["email"], refuse);
    c.token = drawLinkToken();           // drawn at the seam once per attempt; the committed attempt's is mailed
  },
  // App answer 31: an email in the agent domain answers invalid-email, decided on the call's inputs alone
  "request reset": (c, refuse) => {
    const e = normal(c.input["email"]);
    if (e.slice(e.lastIndexOf("@") + 1) === AGENT_DOMAIN) refuse("invalidEmail");
    c.token = drawLinkToken();
  },
  // App answer 8, App answer 31; the invitation token drawn at the seam as a link token is (App permission 29, 30)
  "invite": (c, refuse) => { badEmail(c.input["email"], refuse); c.token = drawLinkToken(); },
  "accept and sign up": (c, refuse) => { if (tooShort(c.input["password"])) refuse("passwordTooShort"); },
  // App answer 22, 23: password-too-short ahead of every call the row names, decided on the call's inputs alone, after
  // the refusal a malformed input answers (the Actions section's order), so a short password uses no link
  "finish sign up": (c, refuse) => { if (tooShort(c.input["password"])) refuse("passwordTooShort"); },
  "finish reset": (c, refuse) => { if (tooShort(c.input["new password"])) refuse("passwordTooShort"); },
  // App answer 26: password-too-short ahead of every call the row names
  "change password": (c, refuse) => { if (tooShort(c.input["new password"])) refuse("passwordTooShort"); },
  // App answer 9: a reaction name over Reaction's string cap is malformed (Term malformed input, an input over a cap),
  // answered by Reaction's Operation 3, decided on the call's inputs alone
  "set reaction": (c, refuse) => {
    if ([...String(c.input["reaction name"])].length > ((ATOMS.Reaction.rt as any).stringCap ?? 1024)) refuse("invalidReactionName");
  },
  // App answer 27: a move to the list the task is on answers invalid-request ahead of every call the row names
  "move to list": (c, refuse) => { if (c.input["new list id"] === c.input["list id"]) refuse("invalidRequest"); },
  // a provider the deployment declares (App permission 35): google or github; another answers invalid-request
  "sign in with a provider": (c, refuse) => { if (!PROVIDERS.includes(String(c.input["provider"]))) refuse("invalidRequest"); },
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
  // App answer 11, 25, App check 4, 9 after each Verify; Term ending a person's sessions after the Rotate (the caller's own
  // sessions too, App answer 24), in the action's one transaction, before the Verify and Issue of the new session
  "change password": async (c, i, call, refuse) => {
    if (i === 0 || i === 3) await afterVerify(c, i, call, refuse);
    if (i === 2) {
      const all = await call("Credential", "Read", [{ principalRef: c.caller }]);
      for (const x of Array.isArray(all) ? all : []) await call("Session", "Revoke Sessions For Credential", [x.credentialId]);
    }
  },
  "sign in with a provider": async (c, i, call, refuse) => { if (i === 6) await afterVerify(c, i, call, refuse); },
  "request sign up": async (c, i) => {
    if (i === 3) c.mail = { kind: "sign-up link", email: normal(c.input["email"]), actorId: c.answers[1], token: c.token! };
  },
  "finish sign up": async (c, i, call, refuse) => { if (i === 0 || i === 5) await afterVerify(c, i, call, refuse); },
  "accept and sign up": async (c, i, call, refuse) => { if (i === 0 || i === 8) await afterVerify(c, i, call, refuse); },
  // reassign: App check 22, `denied` where Permitted of the new assignee does not answer permitted; App check 23,
  // `not-known` where Active For answers none (in the row's order, each after its read)
  "reassign": async (c, i, _call, refuse) => {
    if (i === 0 && c.answers[0] !== "permitted") refuse("denied");
    if (i === 1 && c.answers[1]?.tag !== "assignment") refuse("notKnown");
  },
  // drop: App check 54, `denied` where another person's claim stands and Permitted of the caller on the scope
  // `author` of the list does not answer permitted (App check 53 confirms the same)
  "drop": async (c, i, _call, refuse) => {
    if (i === 1 && c.answers[1] !== undefined && c.answers[1] !== "permitted") refuse("denied");
  },
  // cancel invitation: App check 65, `not-known` where Invitation's Read of the invitation id answers no invitation
  // whose context is the list id the call carries (App check 64 confirms the same)
  "cancel invitation": async (c, i, _call, refuse) => {
    if (i === 0 && !(Array.isArray(c.answers[0]) && c.answers[0].some((x: any) =>
      x.invitationId === c.input["invitation id"] && x.context === c.input["list id"]))) refuse("notKnown");
  },
  // the mail the invite hands the transport once it commits (App answer 19): the invitation's link, to the email it is
  // for; a minted invitee's link opens accept and sign up, and a person's who holds an account opens accept
  "invite": async (c, i) => {
    if (i === 4) c.mail = { kind: "list invitation", email: normal(c.input["email"]), actorId: inviteeOf(c), token: c.token!,
                            minted: c.answers[0]?.tag !== "found" };
  },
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
const ON_END: Record<string, (id: string, answer: any) => [string, string, unknown[]][]> = {
  // (no "Task Delete": since Restore, Task's Delete removes a task and keeps its place, and ends no task id; the
  // delete task row says no on end call follows)
  // List's Delete List ends the list id: Task's Delete List Tasks, task Ordering's Remove List Sequence (Bond instance
  // 6), list Ordering's Remove Item Everywhere (Bond instance 7) and Invitation's Revoke List Invitations
  "List Delete List": (id) => [["Task", "Delete List Tasks", [id]], ["task Ordering", "Remove List Sequence", [id]],
                               ["list Ordering", "Remove Item Everywhere", [id]], ["Invitation", "Revoke List Invitations", [id]]],
  // Task's Delete List Tasks ends each task id it answers, the two-level case: task Ordering's Remove Item Everywhere
  // (Bond instance 5), Assignment's Recall For Task and Due Date's Clear (Bond instance 9; Due Date's need: `on end
  // Clear`), the on end actions of the three of Task's offer's four needs that name one; Reaction's need names none,
  // so an emoji on a task taken out stays and no read answers it (the Bonds section's `Not ended by deleting a list`)
  "Task Delete List Tasks": (_id, ids) => (Array.isArray(ids) ? ids : []).flatMap((t: string) =>
    [["task Ordering", "Remove Item Everywhere", [t]], ["Assignment", "Recall For Task", [t]], ["Due Date", "Clear", [t]]] as [string, string, unknown[]][]),
  // Credential's Revoke ends a credential id (its offer: `ends Revoke`); Session's Revoke Sessions For Credential and
  // Delegation's Revoke Delegations For Client follow in the same transaction, in each action of the app that revokes
  // (finish sign up, accept and sign up, request reset, finish reset, delete account, issue agent key and revoke agent
  // key; Bonds Key 3; App permission 10 names both for a Revoke outside an action's flow), so an agent key's delegations
  // end with it and every token they recorded answers revoked (Delegation Operation 34). Rotate ends none: a reset ends
  // the person's sessions by the app's own calls (Term ending a person's sessions)
  "Credential Revoke": (id) => [["Session", "Revoke Sessions For Credential", [id]],
                                ["Delegation", "Revoke Delegations For Client", [id]]],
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
  // AI-built: move to list's row (App answer 27, App check 1, 5, 27, 28, 42, App answer 3; App permission 37's gate is
  // asked with the action's own, GATES below): App check 27 and 28, List's Read List of the new list id, `not-known`
  // where it answers none; Task's Move of the task id to the new list id, its refusals passed through (duplicate-active,
  // Task Operation 90); task Ordering's Remove Item of the list id and the task id; task Ordering's Place Item of the new
  // list id and the task id, at the bottom (Ordering 2); Assignment's Active For of the task id and, where it answers an
  // assignment, Permissions' Permitted of its assignee on the scope `member` of the new list, and, where Permitted does
  // not answer permitted, Assignment's Recall For Task of the task id (App check 42); the due day and the emoji stay
  // with the task id, but where Reaction's Count of the task id answers a tally, the task's reaction is found (Term
  // task's reaction: Permissions' Read and Reaction's Look Up of each subject of a grant on the scope `member` of the
  // list), then Permissions' Permitted of its setter on the scope `member` of the new list, and, where Permitted does
  // not answer permitted, Reaction's Withdraw of the setter, the task id and the reaction name (App check 73); list
  // Ordering's Place Item of the list id and of the new list id, the caller as the sequence key (App check 52); the
  // action answers Task's Move's answer, ok (App answer 3).
  // Form that replaces it: the row's branch on a call's answer and a call made once for each of two inputs, read by
  // lower_app.py, with the resolver reading App check 27, 28 and 42 (it stops on each: "no input of List's Read List
  // reads it", "'call': no form for an action's rule with this verb and object yet").
  "move to list": async (call, ctx, r, refuse) => {
    const from = ctx.input["list id"], to = ctx.input["new list id"], task = ctx.input["task id"];
    if ((await r("List", "Read List", [to]))?.tag !== "found") refuse("notKnown");   // App check 27, 28
    const moved = await runCall(call, "Task", "Move", [task, to]);
    await runCall(call, "task Ordering", "Remove Item", [from, task]);
    await runCall(call, "task Ordering", "Place Item", [to, task]);
    const a: any = await r("Assignment", "Active For", [task]);
    if (a?.tag === "assignment"
        && await r("Permissions", "Permitted", [a.value.assigneeRef, `${to}:member`]) !== "permitted")
      await runCall(call, "Assignment", "Recall For Task", [task]);                   // App check 42
    const mine = await taskReaction(r, from, task);
    if (mine && await r("Permissions", "Permitted", [mine.setter, `${to}:member`]) !== "permitted")
      await runCall(call, "Reaction", "Withdraw", [mine.setter, task, mine.reactionName]);   // App check 73
    await runCall(call, "list Ordering", "Place Item", [ctx.caller, from]);
    await runCall(call, "list Ordering", "Place Item", [ctx.caller, to]);
    return moved;
  },
  // AI-built: set reaction's row (App check 1, then App check 67; App check 68, 69; App answer 3): Reaction's Count of
  // the task id; where it answers a tally, the task's reaction and its setter (Term task's reaction), and, where the
  // setter is not the caller, Permissions' Permitted of the caller on the scope `author` of the list; App check 68's
  // `already-reacted` where Count answers a tally, the caller's own Look Up lacks the name the call carries and the
  // caller is not the author; App check 69's Withdraw of another setter's emoji (the author's override); then
  // Reaction's React, the caller as person reference, the task id as item reference and the name the call carries,
  // its refusals passed through (invalid-reaction-name, Reaction Operation 4), under one-per-item withdrawing the
  // caller's own earlier emoji (Reaction Operation 10); the list touch. Form that replaces it: the row's branch on a
  // call's answer and a call made once for each grant, read by lower_app.py, with the resolver reading App check 67
  // to 69 (it stops on each: "no form for an action's rule with this verb and object yet").
  "set reaction": async (call, ctx, r, refuse) => {
    const list = ctx.input["list id"], task = ctx.input["task id"], name = ctx.input["reaction name"];
    const tally: any[] = await r("Reaction", "Count", [task]);
    let author: boolean | undefined;
    const isAuthor = async () => (author ??= await r("Permissions", "Permitted", [ctx.caller, `${list}:author`]) === "permitted");
    const held = Array.isArray(tally) && tally.length > 0;
    const theirs = held ? await taskReaction(r, list, task) : undefined;
    if (held) {
      const own: string[] = await r("Reaction", "Look Up", [ctx.caller, task]);
      if (!(Array.isArray(own) && own.includes(name)) && !await isAuthor()) refuse("alreadyReacted");   // App check 68
    }
    if (theirs && theirs.setter !== ctx.caller)                                                       // App check 69
      await runCall(call, "Reaction", "Withdraw", [theirs.setter, task, theirs.reactionName]);
    // the task id as Reaction's item reference (Bond instance 10: Task's key offer of task id serves Reaction's key need
    // of item; App check 1's read is its key check), the caller as its person reference (Bonds Key 19)
    const answered = await runCall(call, "Reaction", "React", [ctx.caller, task, name]);
    await runCall(call, "list Ordering", "Place Item", touch(ctx));
    return answered;
  },
  // AI-built: clear reaction's row (App check 1, then App check 70; App check 71, 72; App answer 4): Reaction's Count
  // of the task id; where it answers a tally, the task's reaction and its setter (Term task's reaction), and, where the
  // setter is not the caller, Permissions' Permitted of the caller on the scope `author` of the list; App check 71's
  // `denied` where another person set it and the caller is not the author; App check 72's Withdraw of the setter's
  // emoji; where the task has none, no further Reaction call; the list touch. Form that replaces it: as set reaction's.
  "clear reaction": async (call, ctx, r, refuse) => {
    const list = ctx.input["list id"], task = ctx.input["task id"];
    const tally: any[] = await r("Reaction", "Count", [task]);
    const theirs = Array.isArray(tally) && tally.length > 0 ? await taskReaction(r, list, task) : undefined;
    if (theirs && theirs.setter !== ctx.caller
        && await r("Permissions", "Permitted", [ctx.caller, `${list}:author`]) !== "permitted") refuse("denied");   // App check 71
    if (theirs) await runCall(call, "Reaction", "Withdraw", [theirs.setter, task, theirs.reactionName]);       // App check 72
    await runCall(call, "list Ordering", "Place Item", touch(ctx));
  },
  // AI-built: set my place's row (App answer 4; App permission 60; Term caller's place): Calendar Time's Read of the
  // caller as the place id; where it answers not-known, Calendar Time's Open of the time zone and the week start, the
  // host supplying the caller as the new place's place id at the seam; where it answers the place, Calendar Time's
  // Change of the caller, the time zone and the week start, which writes nothing where both are the place's own; each
  // refusal of Open and Change passed through (unknown-time-zone, invalid-week-start). Form that replaces it: the row's
  // branch on a call's answer, read by lower_app.py (the flow lowers the three calls with no branch).
  "set my place": async (call, ctx, r) => {
    const tz = ctx.input["time zone"], ws = ctx.input["week start"];
    const got: any = await r("Calendar Time", "Read", [ctx.caller], { refusal: "answer" });
    if (got?.refused) await callOf(call)("Calendar Time", "Open", [tz, ws], { seam: { allocatedPlaceId: ctx.caller } });
    else await runCall(call, "Calendar Time", "Change", [ctx.caller, tz, ws]);
  },
  // AI-built: remove agent's row (App check 3, 47; App answer 4): Permissions' Read, then Revoke of the agent's active grant
  // on the scope `member` of the list, where one stands; task Ordering's Read Order of the list id, Task's Read Task and
  // Assignment's Active For of each task id, and Assignment's Recall of each active assignment whose assignee is the agent
  // and whose task carries no completion instant; list Ordering's Remove Item of the agent and the list id, which writes
  // nothing where the agent's order holds none; the caller's list touch. Form that replaces it: a row's iteration over a
  // call's answer, `each`, in lower_app.py.
  "remove agent": async (call, ctx, r) => {
    const list = ctx.input["list id"], agent = ctx.input["agent"];
    await leaveOf(call, r, list, agent);
    await runCall(call, "list Ordering", "Place Item", touch(ctx));
  },
  // AI-built: who I act for's row (App check 77, 78, 79; App permission 3, ungated; Term agent's actions): Permissions'
  // Permitted of the caller on the scope `is-agent` of the caller, `denied` where it does not answer permitted (App check
  // 77, a person's call); Permissions' Read, which finds the agent's keeper (Term agent's keeper: the subject of the grant
  // on the scope `keeper` of the agent, active or revoked); Profile's Read Profile of the keeper; the answer the keeper's
  // shown name and the email Read Profile answers found, or none (null) where it answers none, and nothing else (App
  // check 79). Form that replaces it: the row's answer of a Term and a call's field, read by lower_app.py (the resolver
  // stops on App check 77: "'denied' is no refusal any atom of the app answers", and App check 78: "'answer': no form
  // for an action's rule with this verb and object yet").
  "who I act for": async (_call, ctx, r, refuse) => {
    if (await r("Permissions", "Permitted", [ctx.caller, `${ctx.caller}:is-agent`]) !== "permitted") refuse("denied");
    const grants: any[] = await r("Permissions", "Read", []);
    const keeper = grants.find((g) => g.actionScope === `${ctx.caller}:keeper`)?.subjectRef;
    const p: any = keeper === undefined ? undefined : await r("Profile", "Read Profile", [keeper]);
    return { shownName: (await shownName(r, keeper)) ?? null, email: p?.tag === "found" ? p.value.email : null };
  },
  // AI-built: leave list's row (App permission 2, the gate `member`; App check 3, 8, then App check 80, 81, 82; App answer
  // 4): Permissions' Permitted of the caller on the scope `author` of the list, `denied` where it answers permitted (App
  // check 81: the author does not leave); then as remove agent's row for the caller: Permissions' Read and Revoke of the
  // caller's active grant on the scope `member` of the list; task Ordering's Read Order of the list id (a removed task
  // keeps its place, so removed tasks are among them), Task's Read Task and Assignment's Active For of each task id, and
  // Assignment's Recall of each active assignment whose assignee is the caller and whose task carries the list id and no
  // completion instant (App check 82); list Ordering's Remove Item of the caller and the list id; no list touch; the
  // action answers ok (App answer 4). Form that replaces it: as remove agent's.
  "leave list": async (call, ctx, r, refuse) => {
    const list = ctx.input["list id"];
    if (await r("Permissions", "Permitted", [ctx.caller, `${list}:author`]) === "permitted") refuse("denied");
    await leaveOf(call, r, list, ctx.caller);
  },
  "delete account": async (call, ctx, read) => {
    const me = ctx.caller, r = callOf(call), why = "account deleted";
    const grants: any[] = await r("Permissions", "Read", []);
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
    await runCall(call, "list Ordering", "Remove List Sequence", [me]);
    const gone: any = await runCall(call, "Profile", "Destroy", [me]);
    if (gone?.tag === "destroyed") await runCall(call, "Deletion Record", "Record Destruction", ["profile", me, "erasure-request", me, me, []]);
  },
};

/** A person or agent taken off a list (remove agent's row and leave list's, App check 47, App check 82): Permissions'
 *  Read, then Revoke of the active grant of who on the scope `member` of the list, where one stands; task Ordering's
 *  Read Order of the list id, Task's Read Task and Assignment's Active For of each task id, and Assignment's Recall of
 *  each active assignment whose assignee is who and whose task carries the list id and no completion instant; list
 *  Ordering's Remove Item of who and the list id, which writes nothing where who's order holds none. */
async function leaveOf(call: AppCall, r: ReturnType<typeof callOf>, list: string, who: string) {
  const grants: any[] = await r("Permissions", "Read", []);
  const g = grants.find((x) => x.subjectRef === who && x.actionScope === `${list}:member` && x.status?.tag === "active");
  if (g) await runCall(call, "Permissions", "Revoke", [g.grantId]);
  const ids: string[] = await r("task Ordering", "Read Order", [list]);
  for (const t of Array.isArray(ids) ? ids : []) {
    const task: any = await r("Task", "Read Task", [t]);
    const a: any = await r("Assignment", "Active For", [t]);
    const rec = task?.value ?? task;
    const pending = !given(rec?.completedAt);
    const onList = rec?.listId === undefined || rec.listId === list;
    if (a?.tag === "assignment" && a.value.assigneeRef === who && pending && onList)
      await runCall(call, "Assignment", "Recall", [a.value.assignmentId]);
  }
  await runCall(call, "list Ordering", "Remove Item", [who, list]);
}

async function runCall(call: AppCall, atomName: string, action: string, args: unknown[], seam?: Record<string, unknown>) {
  const a = await callOf(call)(atomName, action, args, seam ? { seam } : undefined);
  for (const [o, oa, oargs] of ON_END[`${atomName} ${action}`]?.(String(args[0]), a) ?? []) await runCall(call, o, oa, oargs);
  return a;
}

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
   const answer = await (async () => {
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
      // App check 43: an agent calls the agent's actions alone; Permitted of the caller on the scope `is-agent` of the
      // caller, asked ahead of the gate for no gated action (so no permission check)
      if (!AGENTS_ACTIONS.has(action)
          && await c("Permissions", "Permitted", [ctx.caller, `${ctx.caller}:is-agent`]) === "permitted") refuse("denied");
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
        refuse(MALFORMED_AS[action]?.[n] ?? "invalidRequest");
    // the action's own refusals decided on the call's inputs alone (App answer 8, 22, 23, 31), which the refusal order
    // puts after a malformed input's and ahead of the checks (Term refusal order)
    BEFORE[action]?.(ctx, refuse);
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
    if (flow.read) {
      const rows = await readJoin(c, ctx, flow.read, read, action);
      return BESIDE[action] ? { tasks: rows, ...await BESIDE[action](c, ctx) } : rows;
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
// Of an agent (Term agent: an actor id a grant on the scope `is-agent` of it names), that name, `, for ` and the shown
// name of the agent's keeper (Term agent's keeper: the subject of the grant on the scope `keeper` of the agent, active
// or revoked), read from Permissions' Read.
async function shownName(c: ReturnType<typeof callOf>, actor: string | undefined, grants?: () => Promise<any[]>) {
  if (actor === undefined) return undefined;
  const p = await c("Profile", "Read Profile", [actor]);
  const name = p?.tag === "found" ? p.value.displayName : "a former member";
  if (!grants) return name;
  const all = await grants();
  if (!all.some((g) => g.actionScope === `${actor}:is-agent` && g.subjectRef === actor)) return name;
  const keeper = all.find((g) => g.actionScope === `${actor}:keeper`)?.subjectRef;
  return keeper ? `${name}, for ${await shownName(c, keeper)}` : name;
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
async function readJoin(c: ReturnType<typeof callOf>, ctx: Ctx, spec: any, read: Record<string, any>, action: string) {
  const answerOf = async (k: any) => {
    const args = argsOf(k.inputs ?? {}, ctx.input, ctx.caller);
    return read[`${k.call.atom} ${k.call.action} ${JSON.stringify(args)}`] ??= await c(k.call.atom, k.call.action, args);
  };
  let grantSet: any[] | undefined;   // Permissions' Read, once, for Term shown name of an agent
  const grants = async () => (grantSet ??= await c("Permissions", "Read", []));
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
      } else if (it.term === "shown name") {
        const sn = await shownName(c, given(r[camel(it.projection)]), grants);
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
    await CARRY[action]?.(c, row, grants, ctx);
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

// AI-built: what read list carries beside its tasks, where the resolver reads no form yet (App check 55 to 63 and 66;
// the resolver stops on each: "no form for an action's rule with this verb and object yet", and on the carries of
// App check 57, 63 and 66): the persons on the list (Term person on the list: the subjects of the active grants on the
// scope `member` of the list, each once), each with its actor id and its shown name, in the order of the grant instants
// of their active grants on that scope, earliest first, then by actor id (App check 59); the list's author List's Read
// List answers (App check 58); and, to the author alone (App check 60, 61), each pending invitation of the list (Term
// pending invitation: Invitation's Read of the list id as the context and pending as the status, its effective status
// pending, of an invited email Profile's Read Profile answers for no person on the list; App check 62) with its
// invitation id and its invited email (App check 63, 66), in the order Invitation's Read gives (Invitation Operation 66).
// Form that replaces it: a join's lowering over Permissions' Read and Invitation's Read, and a Term's.
const BESIDE: Record<string, (c: ReturnType<typeof callOf>, ctx: Ctx) => Promise<Record<string, unknown>>> = {
  "read list": async (c, ctx) => {
    const listId = ctx.input["list id"];
    const all: any[] = await c("Permissions", "Read", []);
    const grants = async () => all;
    const scope = `${listId}:member`;
    const active = all.filter((g) => g.actionScope === scope && g.status?.tag === "active")
      .sort((x, y) => (rt.instantKey(x.grantedAt) < rt.instantKey(y.grantedAt) ? -1 : rt.instantKey(x.grantedAt) > rt.instantKey(y.grantedAt) ? 1
        : x.subjectRef < y.subjectRef ? -1 : x.subjectRef > y.subjectRef ? 1 : 0));
    const persons: { actorId: string; shownName: string }[] = [];
    const emails = new Set<string>();
    for (const g of active) {
      if (persons.some((p) => p.actorId === g.subjectRef)) continue;   // each once (Term person on the list)
      persons.push({ actorId: g.subjectRef, shownName: (await shownName(c, g.subjectRef, grants))! });
      const p = await c("Profile", "Read Profile", [g.subjectRef]);
      if (p?.tag === "found") emails.add(p.value.email);
    }
    const list = await c("List", "Read List", [listId]);
    const author = list?.tag === "found" ? list.value.author : undefined;
    const out: Record<string, unknown> = { persons, author, authorShownName: await shownName(c, given(author), grants) };
    // the author alone reads the pending invitations: an active grant of the caller on the scope `author` of the list
    if (all.some((g) => g.subjectRef === ctx.caller && g.actionScope === `${listId}:author` && g.status?.tag === "active")) {
      const inv = await c("Invitation", "Read", [{ context: listId, status: "pending" }]);
      out.invitations = (Array.isArray(inv) ? inv : [])
        .filter((x: any) => x.effectiveStatus === "pending" && !emails.has(given(x.inviteeRef)))
        .map((x: any) => ({ invitationId: x.invitationId, invitedEmail: given(x.inviteeRef) }));
    }
    return out;
  },
};

// AI-built: Term caller, for the render: the actor id Session's Validate answers for the session, or none, one read
// through the runner that writes nothing. The render tells the reader among the persons on a list by it (the card's
// circles stand for everyone on the list but the reader; Drop shows to the person on the task, and a set emoji clears at its setter's tap). Form that replaces
// it: a read of the page answering the caller.
export async function callerOf(store: Store, deps: Deps, session: string | null): Promise<string | undefined> {
  if (!session) return undefined;
  const out = await runApp(store, deps, async (call: AppCall) => {
    const v = await callOf(call)("Session", "Validate", [session], { refusal: "answer" });
    return v?.tag === "valid" ? { tag: "caller", value: v.value.principalRef } : { tag: "none" };
  }, []);
  const a: any = out.tag === "right" ? out.value.answer : undefined;
  return a?.tag === "caller" ? a.value : undefined;
}

// AI-built: what a read carries with each record where the resolver reads no form yet (App check 24, 25 and 26: read
// list's active assignment and history with each assignee's shown name, and a done task's completer's shown name).
// Form that replaces it: a carry of a call's answer of the record's key, and of a Term under a condition.
const CARRY: Record<string, (c: ReturnType<typeof callOf>, row: any, grants: () => Promise<any[]>, ctx: Ctx) => Promise<void>> = {
  "read list": async (c, row, grants, ctx) => {
    const active = await c("Assignment", "Active For", [row.taskId]);
    const history: any[] = await c("Assignment", "History For", [row.taskId]);
    const named = async (a: any) => ({ ...a, assigneeShownName: await shownName(c, a.assigneeRef, grants) });
    row.assignment = active?.tag === "assignment" ? await named(active.value) : null;   // App check 24, 25
    row.history = [];
    for (const a of Array.isArray(history) ? history : []) row.history.push(await named(a));
    // App check 26: where the completer is not blank, its shown name (a pending task's completer is blank)
    const completer = given(row.completedBy);
    if (completer !== undefined) row.completedByShownName = await shownName(c, completer, grants);
    // App check 29, 31, 32, 49, 50: the due day Due Date's Read of the task id answers, or none; and, for a pending task
    // with a due day, the mark overdue or the mark due today, read from Calendar Time's Day of the caller's place and the
    // due day (Term caller's place, Term overdue, Term due today; a done task is never overdue)
    Object.assign(row, await dueOf(c, ctx, row));
    // App check 30: the task's emoji, its reaction name and its setter's shown name, where it has one (Term task's
    // reaction); the setter's actor id with them, as an assignment carries its assignee's, so the render tells the
    // reader's own emoji (a tap of it clears it)
    row.reaction = await reactionOf(c, ctx.input["list id"], row.taskId, grants);
  },
};

/** Term task's reaction: of a task of a list, where Reaction's Count of the task id answers a tally, the held reaction
 *  on the task id whose person reference is the subject of a grant of Permissions' grant set, active or revoked, on the
 *  scope `member` of the list, found by Reaction's Look Up of each such subject and the task id: its reaction name and
 *  that subject, its setter; none where Count answers an empty list or no subject holds one. */
async function taskReaction(c: ReturnType<typeof callOf>, listId: string, taskId: string, grants?: () => Promise<any[]>):
    Promise<{ reactionName: string; setter: string } | undefined> {
  const tally: any[] = await c("Reaction", "Count", [taskId]);
  if (!Array.isArray(tally) || tally.length === 0) return undefined;
  const all: any[] = grants ? await grants() : await c("Permissions", "Read", []);
  const subjects = [...new Set(all.filter((g) => g.actionScope === `${listId}:member`).map((g) => String(g.subjectRef)))];
  for (const who of subjects) {
    const names: string[] = await c("Reaction", "Look Up", [who, taskId]);
    if (Array.isArray(names) && names.length > 0) return { reactionName: names[0], setter: who };
  }
  return undefined;
}
/** What read list carries of a task's emoji (App check 30): its reaction name, its setter and the
 *  setter's shown name, a person no longer on the list included (`a former member` once their profile is gone); null
 *  where the task has none. */
async function reactionOf(c: ReturnType<typeof callOf>, listId: string, taskId: string, grants: () => Promise<any[]>) {
  const mine = await taskReaction(c, listId, taskId, grants);
  return mine ? { ...mine, setterShownName: await shownName(c, mine.setter, grants) } : null;
}
/** Term caller's place: the place Calendar Time's Read answers for the caller's actor id as its place id, or, where it
 *  answers not-known, the app place; read once a call. */
async function placeOf(c: ReturnType<typeof callOf>, ctx: Ctx & { place?: string }): Promise<string> {
  if (ctx.place) return ctx.place;
  const own: any = await c("Calendar Time", "Read", [ctx.caller], { refusal: "answer" });
  return (ctx.place = own?.refused ? declarations.appPlace.placeId : ctx.caller);
}

/** A task's due day, and where it is pending, the marks overdue and due today (Term due day span, Term overdue, Term
 *  due today): Due Date's Read of the task id, then Calendar Time's Day of the caller's place's place id (Term caller's
 *  place) and the due day; now against the day span's day start and day end (Term now: no clock allowance spent). */
async function dueOf(c: ReturnType<typeof callOf>, ctx: Ctx, task: any): Promise<{ dueDay: string | null; overdue?: boolean; dueToday?: boolean }> {
  const due: any = await c("Due Date", "Read", [task.taskId]);
  if (due?.tag !== "found") return { dueDay: null };
  const out: any = { dueDay: due.value.dueDay };
  if (task.state?.tag !== "pending") return out;
  const span: any = await c("Calendar Time", "Day", [await placeOf(c, ctx), due.value.dueDay]);
  const now = rt.instantKey(ctx.now);
  out.overdue = !(now < rt.instantKey(span.dayEnd));
  out.dueToday = !(now < rt.instantKey(span.dayStart)) && now < rt.instantKey(span.dayEnd);
  return out;
}

/** An action's second gate (App permission 37: move to list on the scope `author` of the new list), asked as the
 *  first is, `denied` where Permitted does not answer permitted (App answer 33; Term refusal order: either gate). */
const GATES: Record<string, { on: string; standing: string }[]> = {
  "move to list": [{ on: "new list id", standing: "author" }],
  // App permission 42, 41: the agent's keeper; add agent and remove agent are the list's author's too
  "issue agent key": [{ on: "agent", standing: "keeper" }],
  "revoke agent key": [{ on: "agent", standing: "keeper" }],
  "add agent": [{ on: "list id", standing: "author" }, { on: "agent", standing: "keeper" }],
  "remove agent": [{ on: "list id", standing: "author" }, { on: "agent", standing: "keeper" }],
};
/** The refusal App answer 9 gives a malformed input that is an input of an atom call one of whose rules answers a
 *  refusal for it: the due day, Due Date's Set's (Due Date Operation 4, invalid-date). Every other input that is no
 *  string answers invalid-request, as before. */
const MALFORMED_AS: Record<string, Record<string, string>> = {
  "set due date": { "due day": "invalidDate" },
  // Reaction's Operation 25 (a reaction name that is no string) and Calendar Time's Operation 1 and 2, decided on the
  // call's inputs alone (App answer 9)
  "set reaction": { "reaction name": "invalidReactionName" },
  "set my place": { "time zone": "unknownTimeZone", "week start": "invalidWeekStart" },
};

/** The deployment opens the app place before the app's first action (App permission 38, 39): Calendar Time's Read of
 *  the declared place id, and, where it answers not-known, Calendar Time's Open of the declared time zone and week
 *  start, the declared place id the one the seam supplies, which no place has carried (Calendar Time Capability
 *  requirement 1); one action of the deployment, in one transaction. It answers the app place's place id. */
export async function openAppPlace(store: Store, deps: Deps): Promise<string> {
  const { placeId, timeZone, weekStart } = declarations.appPlace;
  const out = await runApp(store, { ...deps, id: () => placeId }, async (call: AppCall) => {
    const c = callOf(call);
    const got = await c("Calendar Time", "Read", [placeId], { refusal: "answer" });
    return got?.refused ? { tag: "opened", value: await c("Calendar Time", "Open", [timeZone, weekStart]) }
      : { tag: "found", value: got.placeId };
  }, []);
  if (out.tag !== "right") throw new Error(`the app place did not open: ${JSON.stringify(out)}`);
  return placeId;
}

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
    if (!(opts?.refusal && a?.refused))
      for (const [o, oa, oargs] of ON_END[`${atomName} ${action}`]?.(String(args[0]), a) ?? []) await runCall(call, o, oa, oargs);
    return a;
  };
}

/** The connector's session (App permission 49, 50, 51; Term bearer key): Credential's Verify of the actor id and the key
 *  token a bearer key carries and `agent key`, Credential's Read of the credential id Verify answers, then Session's Issue
 *  of the principal and the credential id, `shared todo` as the issued by reference and no session duration, in one
 *  transaction, the calls being one action of the deployment. A bearer with no full stop reads as the blank actor id and
 *  the blank key token (Term bearer key). Answers the session's token digest, which the connector hands to no caller, or
 *  undefined where Verify fails (App permission 50). AI-built; CORNERS.md. */
export async function openAgentSession(store: Store, deps: Deps, bearer: string): Promise<string | undefined | { failure: string }> {
  const dot = bearer.lastIndexOf(".");
  const actor = dot < 0 ? "" : bearer.slice(0, dot), key = dot < 0 ? "" : bearer.slice(dot + 1);
  const out = await runApp(store, deps, async (call: AppCall, _a: unknown[], refuse: AppRefuse) => {
    const c = callOf(call);
    const v = await c("Credential", "Verify", [actor, "agent key", key], { refusal: "answer", seam: verifySeam(key) });
    if (v?.refused || v?.tag === "failedVerification") refuse("failedVerification");
    const got = await c("Credential", "Read", [{ credentialId: v.value.credentialId }]);
    if (!Array.isArray(got) || got.length === 0) refuse("notKnown");
    return c("Session", "Issue", [v.value.principalRef, v.value.credentialId, "shared todo", null]);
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
