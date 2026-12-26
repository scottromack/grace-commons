// ai-built: the connector's sign-in (app.sdd; library/apps/shared-todo/index.md, App permission 69, 79, 82, 87, 89, 97 to
// 101, 106, Term authorization exchange, Term code, Term code life, Term access token, Term registered client, Term
// client's agent, Term person of an authorization request). App permission 106: the standard (OAuth 2.1 as the Model
// Context Protocol's authorization specification has it: discovery, registration, the authorization request's checks,
// PKCE, the token address and their answers) is the authorization module's, @hono/mcp's mcpAuthRouter over the SDK's
// OAuthServerProvider interface and errors; what is here is what the page decides of it, the provider, whose every record
// is in the database: each registered client and its client's agents in the app's one table (./clients.ts), each code and
// access token Capability's, the delegation each is recorded under Delegation's. Nothing is held in this process, so a
// restart or a deploy changes nothing an assistant sees. CORNERS.md.
import type { Context } from "hono";
import { mcpAuthRouter } from "@hono/mcp/auth";
import { AccessDeniedError, InvalidGrantError, ServerError, UnsupportedGrantTypeError } from "@modelcontextprotocol/sdk/server/auth/errors.js";
import { act, deploymentAction } from "./app.js";
import { agentOf } from "./clients.js";
import { declarations, derive, drawLinkToken } from "./host.js";
import { NO_EXPIRY } from "../capability/capability.service.js";
import type { Store } from "../store/store.js";
import type { Deps } from "../store/runner.js";

/** What the sign-in asks of the screen: the browser's session (the cookie the pages read), and the page that asks the
 *  person to pick lists (App permission 79), carrying the request's parameters back to `answerPath`. */
export type SignInOptions = {
  store: Store; deps: () => Deps; origin: string;
  sessionOf: (c: Context) => string | null;
  askToPick: (c: Context, ask: { name: string; session: string; person: string; request: Record<string, string> }) => Promise<Response>;
};

/** The address the page that asks to pick posts the person's answer to (form-encoded, the same-site cookie with it). */
export const ANSWER_PATH = "/authorize/answer";

/** The authorization request's parameters as the standard names them, to carry on the page that asks to pick and back
 *  (Term authorization exchange: client identifier, redirect address, code challenge and state, and the rest the
 *  request named). */
const requestOf = (clientId: string, p: { redirectUri: string; codeChallenge: string; state?: string; scopes?: string[]; resource?: URL }) => {
  const r: Record<string, string> = { response_type: "code", client_id: clientId, redirect_uri: p.redirectUri,
                                      code_challenge: p.codeChallenge, code_challenge_method: "S256" };
  if (p.state !== undefined) r.state = p.state;
  if (p.scopes?.length) r.scope = p.scopes.join(" ");
  if (p.resource) r.resource = p.resource.href;
  return r;
};

/** The client's record, read through the runner. */
const clientRecord = async (store: Store, deps: Deps, clientId: string) => {
  const out: any = await deploymentAction(store, deps, (call) => call("registered clients", "Get", [clientId]));
  if (out.tag !== "right") throw new ServerError("the registered clients could not be read");
  return out.value.answer.tag === "found" ? out.value.answer.value : undefined;
};

/** The SDK's OAuthServerProvider, its storage the database. */
export function provider(o: SignInOptions) {
  const { store, deps } = o;
  const fail = (out: any): never => { throw new ServerError(`the database answered ${out?.value?.tag ?? out?.tag}`); };
  return {
    clientsStore: {
      async getClient(clientId: string) {
        const c = await clientRecord(store, deps(), clientId);
        return c ? JSON.parse(c.information) : undefined;
      },
      // App permission 101: kept in the app's table, the client identifier the module drew, the name, each redirect address
      async registerClient(info: any) {
        const out: any = await deploymentAction(store, deps(), (call) => call("registered clients", "Register",
          [info.client_id, info.client_name ?? "", info.redirect_uris.map(String), JSON.stringify(info)]));
        if (out.tag !== "right") fail(out);
        return info;
      },
    },

    /** App permission 79, 69, 97 to 100, 87; Term person of an authorization request. The module has checked the request
     *  (client, redirect address, S256 challenge) before this is called, on a GET and on the person's answer alike. Only
     *  the answer, a POST the screen relays from `ANSWER_PATH` as JSON, carries picks; a GET never grants. */
    async authorize(client: any, params: any, c: Context) {
      const request = requestOf(client.client_id, params);
      const session = o.sessionOf(c);
      // the person: the caller's actor id who am I answers, none where it answers none or refuses
      const who: any = session ? await act(store, deps(), "who am I", session, {}) : undefined;
      const person: string | undefined = who?.tag === "right" ? who.value.answer?.actorId : undefined;
      if (!session || !person) {   // no person: sign in, then back to the request
        c.res = c.redirect(`/signin?next=${encodeURIComponent(`/authorize?${new URLSearchParams(request)}`)}`, 303);
        return;
      }
      const answer: any = c.req.method === "POST" ? await c.req.json() : undefined;
      if (!answer || (answer.answer !== "add" && answer.answer !== "deny")) {   // not answered: ask to pick (App permission 79)
        c.res = await o.askToPick(c, { name: client.client_name ?? "", session, person, request });
        return;
      }
      if (answer.answer === "deny") throw new AccessDeniedError("the person said no");   // no call
      const lists: string[] = Array.isArray(answer.lists) ? answer.lists.map(String) : [];
      const denied = () => { throw new AccessDeniedError("the request could not be granted"); };
      const record = await clientRecord(store, deps(), client.client_id);
      let agent = agentOf(record, person);
      if (!agent) {
        // App permission 69, 97: make agent with the client's name, the agent kept as the client's agent of the person
        // in make agent's own transaction
        const made: any = await act(store, deps(), "make agent", session, { "user name": record?.name ?? "" }, undefined,
          async (call, made, refuse) => {
            const kept = await call("registered clients", "Keep Agent", [client.client_id, person, made], { refusal: "answer" });
            if (kept?.refused) refuse(kept.refused.tag);
          });
        if (made.tag !== "right") denied();
        agent = made.value.answer as string;
        if ((await act(store, deps(), "issue agent key", session, { agent })).tag !== "right") denied();
      } else {
        // App permission 99, 100: no make agent; issue agent key only where the agent holds no effective-active key
        const keys: any = await deploymentAction(store, deps(), (call) =>
          call("Credential", "Read", [{ principalRef: agent, credentialType: "agent key" }]));
        if (keys.tag !== "right") fail(keys);
        if (!keys.value.answer.some((k: any) => k.effectiveStatus === "active")
            && (await act(store, deps(), "issue agent key", session, { agent })).tag !== "right") denied();
      }
      // App permission 69, 98: add agent for each list picked, with the person's session
      for (const l of lists) if ((await act(store, deps(), "add agent", session, { "list id": l, agent })).tag !== "right") denied();
      // App permission 87: one action of the deployment, one transaction
      const code = drawLinkToken();   // App permission 82
      const granted: any = await deploymentAction(store, deps(), async (call, refuse) => {
        const keys: any[] = await call("Credential", "Read", [{ principalRef: agent, credentialType: "agent key" }]);
        const live = keys.find((k) => k.effectiveStatus === "active");
        if (!live) refuse("noActiveKey");
        const g: any = await call("Delegation", "Grant", [person, live.credentialId, "all"]);
        const a: any = await call("Capability", "Allocate", [person, params.codeChallenge, null, declarations.codeLife],
          { seam: { allocatedCapabilityToken: code, allocatedTokenDigest: derive(code) } });
        await call("Delegation", "Add Token", [g.value.delegationId, a.value.capabilityId]);
        return a.value.capabilityToken;
      });
      if (granted.tag === "left" && granted.value.tag === "noActiveKey") denied();
      if (granted.tag !== "right") fail(granted);
      const back = new URL(params.redirectUri);
      back.searchParams.set("code", granted.value.answer);
      if (params.state !== undefined) back.searchParams.set("state", params.state);
      c.res = c.redirect(back.href, 302);
    },

    /** The code's challenge, its scope (Term code): Capability's Read, spending nothing; a code not allocated, a lapsed
     *  one among them, is invalid_grant. */
    async challengeForAuthorizationCode(_client: any, code: string) {
      const out: any = await deploymentAction(store, deps(), (call) =>
        call("Capability", "Read", [{ capabilityToken: code }], { seam: { tokenDigest: derive(code) } }));
      if (out.tag !== "right") fail(out);
      const [cap] = out.value.answer;
      if (cap?.effectiveStatus !== "allocated") throw new InvalidGrantError("the code is not valid");
      return cap.scope as string;
    },

    /** App permission 89, one transaction: Capability's Redeem of the code first; where it answers redeemed, the code's
     *  delegation (Capability's Read, Delegation's Validate Token), the code issued to this client (the delegation's
     *  credential is the agent key of this client's agent of the person), Capability's Allocate of the person, `all`,
     *  no max redemptions, no expiry, then Delegation's Add Token. Any other answer is invalid_grant and commits nothing,
     *  so a code is spent once and a second exchange of it is refused. */
    async exchangeAuthorizationCode(client: any, code: string) {
      const token = drawLinkToken();   // App permission 82
      const out: any = await deploymentAction(store, deps(), async (call, refuse) => {
        const seam = { tokenDigest: derive(code) };
        const r: any = await call("Capability", "Redeem", [code], { seam });
        if (r?.tag !== "redeemed") refuse("invalidGrant");
        const [cap]: any[] = await call("Capability", "Read", [{ capabilityToken: code }], { seam });
        const v: any = await call("Delegation", "Validate Token", [cap.capabilityId]);
        if (v?.tag !== "valid") refuse("invalidGrant");
        const own: any = await call("registered clients", "Get", [client.client_id]);
        const [cred]: any[] = await call("Credential", "Read", [{ credentialId: v.value.credentialId }]);
        const agent = own?.tag === "found" ? agentOf(own.value, v.value.personReference) : undefined;
        if (!agent || cred?.principalRef !== agent) refuse("invalidGrant");
        const a: any = await call("Capability", "Allocate", [v.value.personReference, "all", null, NO_EXPIRY],
          { seam: { allocatedCapabilityToken: token, allocatedTokenDigest: derive(token) } });
        await call("Delegation", "Add Token", [v.value.delegationId, a.value.capabilityId]);
        return a.value.capabilityToken;
      });
      if (out.tag === "left" && out.value.tag === "invalidGrant") throw new InvalidGrantError("the code is not valid");
      if (out.tag !== "right") fail(out);
      // Term access token: no expiry, so no expires_in; no refresh token
      return { access_token: out.value.answer as string, token_type: "Bearer" };
    },

    async exchangeRefreshToken(): Promise<never> {
      throw new UnsupportedGrantTypeError("no refresh token is issued");
    },
  };
}

/** The module's router (App permission 106), at the application root: the authorization server's metadata, /register,
 *  /authorize, /token and the protected resource's metadata of `<origin>/mcp`, at
 *  /.well-known/oauth-protected-resource/mcp. No revocation address: the provider has no revokeToken (a token ends with
 *  its delegation, Term access token). */
export function signInRouter(o: SignInOptions) {
  return mcpAuthRouter({ provider: provider(o) as any, issuerUrl: o.origin, resourceServerUrl: new URL(`${o.origin}/mcp`) });
}

/** The protected resource metadata's address the bearer check names: the one the router serves for `<origin>/mcp`. */
export const resourceMetadata = (origin: string) => `${origin}/.well-known/oauth-protected-resource/mcp`;

/** The person's answer, posted form-encoded from the page that asks to pick, sent on to the module's own POST /authorize
 *  as the JSON it reads, with the same cookie, so the module checks the request again (Term authorization exchange). */
export async function relayAnswer(c: Context, router: { request: (path: string, init: RequestInit) => Response | Promise<Response> }) {
  const f = /form/.test(c.req.header("content-type") ?? "") ? await c.req.formData() : new FormData();
  const body: Record<string, unknown> = {};
  for (const k of ["response_type", "client_id", "redirect_uri", "code_challenge", "code_challenge_method", "state", "scope", "resource"])
    if (f.has(k)) body[k] = String(f.get(k));
  body.lists = f.getAll("list").map(String);
  body.answer = f.get("deny") ? "deny" : "add";
  return router.request("/authorize", { method: "POST", headers: { "content-type": "application/json", cookie: c.req.header("cookie") ?? "" },
                                        body: JSON.stringify(body) });
}
