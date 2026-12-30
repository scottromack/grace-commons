// ai-built: the connector's sign-in on the authorization module, backed by the store (app.sdd; library/apps/shared-todo/
// index.md, App permission 69, 79, 82, 87, 89, 94, 97 to 101, 106, Term access token, Term code, Term code life, Term
// registered client, Term client's agent, Term authorization exchange). Runs on the store GRACE_STORE names, memory or
// XTDB (store/fixtures.ts), through the screen's own routes: the module's /register, /authorize and /token, the page that
// asks to pick and its answer, and /mcp behind the module's bearer check.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { act, TABLES, deploymentAction } from "./app.js";
import type { Deps } from "../store/runner.js";
import type { Store } from "../store/store.js";
import { again, end, fresh } from "../store/fixtures.js";
import { COOKIE, screen } from "../screen/screen.js";

after(end);
let ids = 0;
let clock = Date.parse("2026-12-21T12:00:00Z");
const deps = (): Deps => ({ clock: () => new Date(clock).toISOString(), id: () => `id${++ids}` });
const ok = (o: any) => { assert.equal(o.tag, "right", JSON.stringify(o)); return o.value.answer; };
const CB = "https://claude.ai/api/mcp/auth_callback";
const verifier = "v".repeat(50), challenge = createHash("sha256").update(verifier).digest("base64url");

const store = async (): Promise<Store> => { const s = fresh(); for (const t of TABLES) await s.declare(t); return s; };
const signUp = async (s: Store, email: string, name: string) => {
  const sent: any[] = [];
  ok(await act(s, deps(), "request sign up", null, { email }, (m) => sent.push(m)));
  const link = sent.pop();
  const issued = ok(await act(s, deps(), "finish sign up", null,
    { "actor id": link.actorId, "link token": link.token, email, password: `${name} pass phrase long`, "user name": name }));
  return { session: issued.value.sessionTokenDigest as string, actor: link.actorId as string };
};
type App = ReturnType<typeof screen>;
const get = (a: App, path: string, session?: string) => a.request(path, { headers: session ? { cookie: `${COOKIE}=${session}` } : {} });
const form = (a: App, path: string, body: Record<string, string | string[]>, session?: string) => {
  const f = new URLSearchParams();
  for (const [k, v] of Object.entries(body)) for (const x of [v].flat()) f.append(k, x);
  return a.request(path, { method: "POST", body: f, headers: { "content-type": "application/x-www-form-urlencoded", ...(session ? { cookie: `${COOKIE}=${session}` } : {}) } });
};
const register = async (a: App) => {
  const r = await a.request("/register", { method: "POST", headers: { "content-type": "application/json" },
    body: JSON.stringify({ client_name: "Claude", redirect_uris: [CB], token_endpoint_auth_method: "none",
                           grant_types: ["authorization_code"], response_types: ["code"] }) });
  assert.equal(r.status, 201);
  return (await r.json() as any).client_id as string;
};
const request = (clientId: string, state = "xyz") => ({ response_type: "code", client_id: clientId, redirect_uri: CB,
  code_challenge: challenge, code_challenge_method: "S256", state });
/** The person, signed in, answers the page that asks to pick: the code the browser carries back to the client. */
const signInFor = async (a: App, clientId: string, session: string, lists: string[], state = "xyz") => {
  const asked = await get(a, `/authorize?${new URLSearchParams(request(clientId, state))}`, session);
  assert.equal(asked.status, 200);
  const page = await asked.text();
  const hidden = Object.fromEntries([...page.matchAll(/<input type="hidden" name="([^"]+)" value="([^"]*)"/g)].map((m) => [m[1], m[2]]));
  const back = await form(a, "/authorize/answer", { ...hidden, list: lists }, session);
  assert.equal(back.status, 302, await back.clone().text());
  const to = new URL(back.headers.get("location")!);
  assert.equal(to.origin + to.pathname, CB);
  assert.equal(to.searchParams.get("state"), state);
  return to.searchParams.get("code")!;
};
const exchange = (a: App, clientId: string, code: string, v = verifier) => a.request("/token", { method: "POST",
  headers: { "content-type": "application/x-www-form-urlencoded" },
  body: new URLSearchParams({ grant_type: "authorization_code", code, code_verifier: v, client_id: clientId, redirect_uri: CB }) });
const mcp = (a: App, token: string, name: string, args: unknown) => a.request("/mcp", { method: "POST",
  headers: { authorization: `Bearer ${token}`, "content-type": "application/json" },
  body: JSON.stringify({ jsonrpc: "2.0", id: 1, method: "tools/call", params: { name, arguments: args } }) });
const readList = async (a: App, token: string, listId: string) => {
  const r = await mcp(a, token, "read_list", { list_id: listId });
  return r.status === 200 ? ((await r.json()) as any).result.isError === false : r.status;
};
const capabilities = async (s: Store, person: string) => ok(await deploymentAction(s, deps(), (call) => call("Capability", "Read", [{ allocatorRef: person }])));
const agentKeys = async (s: Store, agent: string) =>
  ok(await deploymentAction(s, deps(), (call) => call("Credential", "Read", [{ principalRef: agent, credentialType: "agent key" }])));

test("the connector signs in by the module (App permission 106): register, a restart keeps the client, sign in first, pick, a code spent once, the access token opens /mcp", async () => {
  const s = await store();
  const A = await signUp(s, "ann@example.com", "Ann");
  const groceries = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  const work = ok(await act(s, deps(), "make list", A.session, { name: "Work" }));
  let a = screen({ store: s, deps });
  // the module's metadata: the authorization server's at the issuer, the protected resource's for <origin>/mcp
  const meta: any = await (await a.request("/.well-known/oauth-authorization-server")).json();
  assert.equal(meta.issuer, "http://localhost");   // the origin as the issuer identifier, no trailing slash (RFC 8414)
  assert.deepEqual(meta.code_challenge_methods_supported, ["S256"]);
  assert.equal(meta.revocation_endpoint, undefined);
  const resource: any = await (await a.request("/.well-known/oauth-protected-resource/mcp")).json();
  assert.equal(resource.resource, "http://localhost/mcp");
  // App permission 101: a registered client of the app's table; a restart (a fresh router over the same database) keeps it
  const clientId = await register(a);
  const restarted = again(s);
  a = screen({ store: restarted, deps });
  assert.equal((await get(a, `/authorize?${new URLSearchParams(request("no-such-client"))}`)).status, 400);
  // Term person of an authorization request: none, so sign in and back to the request
  const unsigned = await get(a, `/authorize?${new URLSearchParams(request(clientId))}`);
  assert.equal(unsigned.status, 303);
  assert.match(unsigned.headers.get("location")!, /^\/signin\?next=%2Fauthorize%3F.*client_id/);
  // App permission 79: signed in and not answered, the page that asks to pick, the person's author lists to pick among
  const asked = await (await get(a, `/authorize?${new URLSearchParams(request(clientId))}`, A.session)).text();
  assert.match(asked, /Add Claude to TOTO\?/);
  assert.match(asked, new RegExp(`name="list" value="${groceries}"`));
  assert.match(asked, /action="\/authorize\/answer"/);
  // a cross-site GET carrying picks grants nothing: a GET is never an answer
  const crossSite = await get(a, `/authorize?${new URLSearchParams({ ...request(clientId), answer: "add", lists: groceries, list: groceries })}`, A.session);
  assert.equal(crossSite.status, 200);
  assert.equal(crossSite.headers.get("location"), null);
  assert.deepEqual(ok(await act(s, deps(), "read my lists", A.session, {})).agents, []);
  // the answer without the person's cookie (a cross-site post carries no Lax cookie) grants nothing either
  const noCookie = await form(a, "/authorize/answer", { ...request(clientId), list: groceries });
  assert.equal(noCookie.status, 303);
  assert.match(noCookie.headers.get("location")!, /^\/signin\?next=/);
  assert.deepEqual(ok(await act(s, deps(), "read my lists", A.session, {})).agents, []);
  // App permission 69, 97, 87: the agent made with the client's name, kept, its key issued, added to Groceries; a code
  const code = await signInFor(a, clientId, A.session, [groceries]);
  assert.equal(code.length, 22);   // App permission 82
  const agents = ok(await act(s, deps(), "read my lists", A.session, {})).agents;
  assert.deepEqual(agents.map((x: any) => [x.displayName, x.keyActive]), [["Claude", true]]);
  const [codeCap] = (await capabilities(s, A.actor)).filter((c: any) => c.scope === challenge);
  assert.deepEqual([codeCap.maxRedemptions, codeCap.effectiveStatus, Date.parse(codeCap.expiresAt.value) - Date.parse(codeCap.allocatedAt)], [1, "allocated", 600_000]);
  // App permission 89: the access token, no expiry, no refresh token
  const first = await exchange(a, clientId, code);
  assert.equal(first.status, 200);
  const tokens: any = await first.json();
  assert.deepEqual(Object.keys(tokens).sort(), ["access_token", "token_type"]);
  assert.equal(tokens.token_type, "Bearer");
  assert.equal(tokens.access_token.length, 22);
  assert.ok(!tokens.access_token.includes("."));
  // THE CODE SPENT ONCE: a second exchange of the same code is invalid_grant and issues no second token
  const second = await exchange(a, clientId, code);
  assert.equal(second.status, 400);
  assert.equal(((await second.json()) as any).error, "invalid_grant");
  const all = (await capabilities(s, A.actor)).filter((c: any) => c.scope === "all");
  assert.equal(all.length, 1);
  assert.equal(all[0].expiresAt.tag, "none");
  assert.equal((await capabilities(s, A.actor)).find((c: any) => c.scope === challenge).effectiveStatus, "redeemed");
  // Term access token: it opens a session at /mcp, on Groceries and not on Work
  assert.equal(await readList(a, tokens.access_token, groceries), true);
  assert.equal(await readList(a, tokens.access_token, work), false);
  const who: any = await (await mcp(a, tokens.access_token, "who_I_act_for", {})).json();
  assert.deepEqual(JSON.parse(who.result.content[0].text), { shownName: "Ann", email: "ann@example.com" });
  // a token the module does not know is 401 with the challenge naming the router's protected resource metadata
  const bad = await mcp(a, "AAAAAAAAAAAAAAAAAAAAAA", "read_list", { list_id: groceries });
  assert.equal(bad.status, 401);
  assert.match(bad.headers.get("www-authenticate")!, /resource_metadata="http:\/\/localhost\/\.well-known\/oauth-protected-resource\/mcp"/);
  const none = await a.request("/mcp", { method: "POST", body: "{}" });
  assert.equal(none.status, 401);
  assert.match(none.headers.get("www-authenticate")!, /resource_metadata="http:\/\/localhost\/\.well-known\/oauth-protected-resource\/mcp"/);
  // a restart keeps the client, the agent and the token working
  const later = screen({ store: again(s), deps });
  assert.equal(await readList(later, tokens.access_token, groceries), true);
  await restarted.close();
});

test("the code's checks: a wrong verifier leaves the code unspent, a lapsed code is refused, another client's code is refused, Cancel makes nothing", async () => {
  const s = await store();
  const A = await signUp(s, "ann@example.com", "Ann");
  const a = screen({ store: s, deps });
  const clientId = await register(a), other = await register(a);
  // the module's PKCE check refuses a wrong verifier before the exchange: nothing is redeemed
  const code = await signInFor(a, clientId, A.session, []);
  const wrong = await exchange(a, clientId, code, "w".repeat(50));
  assert.equal(((await wrong.json()) as any).error, "invalid_grant");
  assert.equal((await capabilities(s, A.actor)).find((c: any) => c.scope === challenge).effectiveStatus, "allocated");
  // a code issued to another client is invalid_grant, and stays unspent (nothing of the one transaction commits)
  assert.equal(((await (await exchange(a, other, code)).json()) as any).error, "invalid_grant");
  assert.equal((await capabilities(s, A.actor)).find((c: any) => c.scope === challenge).effectiveStatus, "allocated");
  assert.equal((await exchange(a, clientId, code)).status, 200);
  // Term code life: 600 seconds after the allocation the code is refused
  const lapsing = await signInFor(a, clientId, A.session, [], "later");
  clock += 601_000;
  const lapsed = await exchange(a, clientId, lapsing);
  assert.equal(lapsed.status, 400);
  assert.equal(((await lapsed.json()) as any).error, "invalid_grant");
  // Cancel: access_denied to the client, no call
  const before = (await capabilities(s, A.actor)).length;
  const asked = await (await get(a, `/authorize?${new URLSearchParams(request(other))}`, A.session)).text();
  const hidden = Object.fromEntries([...asked.matchAll(/<input type="hidden" name="([^"]+)" value="([^"]*)"/g)].map((m) => [m[1], m[2]]));
  const denied = await form(a, "/authorize/answer", { ...hidden, deny: "1" }, A.session);
  assert.equal(new URL(denied.headers.get("location")!).searchParams.get("error"), "access_denied");
  assert.equal((await capabilities(s, A.actor)).length, before);
  assert.equal(ok(await act(s, deps(), "read my lists", A.session, {})).agents.length, 1);   // the other client made none
  // no refresh token is issued, so the grant is refused
  const refresh = await a.request("/token", { method: "POST", headers: { "content-type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ grant_type: "refresh_token", refresh_token: "x", client_id: clientId }) });
  assert.equal(((await refresh.json()) as any).error, "unsupported_grant_type");
});

test("a second sign-in from the same client and person (App permission 98, 99, 100): no second agent, no second key, the first token still works; revoke agent key ends both tokens", async () => {
  const s = await store();
  const A = await signUp(s, "ann@example.com", "Ann");
  const groceries = ok(await act(s, deps(), "make list", A.session, { name: "Groceries" }));
  const work = ok(await act(s, deps(), "make list", A.session, { name: "Work" }));
  const a = screen({ store: s, deps });
  const clientId = await register(a);
  const t1: any = await (await exchange(a, clientId, await signInFor(a, clientId, A.session, [groceries]))).json();
  const [agent] = ok(await act(s, deps(), "read my lists", A.session, {})).agents;
  assert.equal((await agentKeys(s, agent.actorId)).length, 1);
  const t2: any = await (await exchange(a, clientId, await signInFor(a, clientId, A.session, [work]))).json();
  assert.equal(ok(await act(s, deps(), "read my lists", A.session, {})).agents.length, 1);   // App permission 99
  assert.equal((await agentKeys(s, agent.actorId)).length, 1);                                 // App permission 100
  assert.equal(await readList(a, t1.access_token, work), true);                                // App permission 98, the first token too
  assert.equal(await readList(a, t2.access_token, groceries), true);
  // revoke agent key: its delegations end with it (Bonds Key 3), and both tokens answer 401
  ok(await act(s, deps(), "revoke agent key", A.session, { agent: agent.actorId }));
  assert.equal(await readList(a, t1.access_token, groceries), 401);
  assert.equal(await readList(a, t2.access_token, groceries), 401);
  // signing in again issues a key only now that none is active (App permission 100), on the same agent
  const t3: any = await (await exchange(a, clientId, await signInFor(a, clientId, A.session, []))).json();
  assert.equal(ok(await act(s, deps(), "read my lists", A.session, {})).agents.length, 1);
  assert.deepEqual((await agentKeys(s, agent.actorId)).map((k: any) => k.effectiveStatus).sort(), ["active", "revoked"]);
  assert.equal(await readList(a, t3.access_token, groceries), true);
  assert.equal(await readList(a, t1.access_token, groceries), 401);
});

test("a reset link's material presented at the token address as a code gets no access token and keeps its one use (App permission 89; App answer 36)", async () => {
  const s = await store();
  await signUp(s, "ann@example.com", "Ann");
  const sent: any[] = [];
  ok(await act(s, deps(), "request reset", null, { email: "ann@example.com" }, (m) => sent.push(m)));
  const link = sent.pop();
  const a = screen({ store: s, deps });
  const clientId = await register(a);
  // the code of the link's material, as a client presents it (the link token, a line feed, the normalized email)
  for (const material of [`${link.token}\nann@example.com`, link.token]) {
    const out = await exchange(a, clientId, material);
    assert.equal(out.status, 400);
    assert.equal(((await out.json()) as any).error, "invalid_grant");
  }
  // the link keeps its use: it still sets the password, once
  assert.deepEqual(ok(await act(s, deps(), "finish reset", null, { "link token": link.token, email: "ann@example.com", "new password": "a new pass phrase" })), { tag: "ok" });

});
