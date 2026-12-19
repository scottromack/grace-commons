// ai-built: the connector's sign-in (library/apps/shared-todo/index.md, App permission 66 to 78, Term authorization
// exchange, Term code life, Term safe addresses): the authorization metadata, the registration of a client, the
// authorization request's check, the agent's making once the person has picked the lists, and the token address's answer.
// The host's authorization exchange (each registered client, each code with its instant, challenge and the bearer key held
// for it, and whether the token address answered it) is the host's own record, held in this process and written to no atom:
// declared extraction-pending (the proposed atom Authorization Code), so a restart leaves each client unregistered and each
// code unanswerable (App permission 72, App permission 78) and the person authorizes again. CORNERS.md.
import { createHash, randomBytes } from "node:crypto";
import { act } from "./app.js";
import type { Store } from "../store/store.js";
import type { Deps } from "../store/runner.js";

/** Term code life: 600 seconds. */
export const CODE_LIFE_MS = 600_000;
type Client = { name: string; redirects: string[] };
type Code = { at: number; challenge: string; bearer: string; clientId: string; redirect: string; answered: boolean };
const clients = new Map<string, Client>();
const codes = new Map<string, Code>();

/** Term safe addresses: a secure web address or a loopback address. */
export const safeAddress = (a: unknown): boolean => {
  if (typeof a !== "string") return false;
  try {
    const u = new URL(a);
    if (u.hash) return false;
    return u.protocol === "https:" || (u.protocol === "http:" && ["localhost", "127.0.0.1", "[::1]"].includes(u.hostname));
  } catch { return false; }
};

/** App permission 66: the authorization challenge a call without a bearer token is answered with. */
export const challenge = (origin: string) => `Bearer resource_metadata="${origin}/.well-known/oauth-protected-resource"`;
export const protectedResource = (origin: string) => ({ resource: `${origin}/mcp`, authorization_servers: [origin], bearer_methods_supported: ["header"] });
/** App permission 67. */
export const metadata = (origin: string) => ({
  issuer: origin, authorization_endpoint: `${origin}/oauth/authorize`, token_endpoint: `${origin}/oauth/token`,
  registration_endpoint: `${origin}/oauth/register`, response_types_supported: ["code"], grant_types_supported: ["authorization_code"],
  code_challenge_methods_supported: ["S256"], token_endpoint_auth_methods_supported: ["none"],
});

/** App permission 68: a registered client only where each redirect address IS a safe address. */
export function register(body: any): { status: number; body: unknown } {
  const redirects = body?.redirect_uris;
  if (!Array.isArray(redirects) || redirects.length === 0 || !redirects.every(safeAddress))
    return { status: 400, body: { error: "invalid_redirect_uri", error_description: "each redirect address must be a secure web address or a loopback address" } };
  const clientId = randomBytes(16).toString("base64url");
  const name = typeof body.client_name === "string" && body.client_name.trim() ? body.client_name.trim().slice(0, 60) : "AI";
  clients.set(clientId, { name, redirects });
  return { status: 201, body: { client_id: clientId, client_name: name, redirect_uris: redirects, grant_types: ["authorization_code"],
                                response_types: ["code"], token_endpoint_auth_method: "none" } };
}

export type Request1 = { clientId: string; redirect: string; challenge: string; state?: string };
/** App permission 72: an authorization request only for a registered client, a redirect address of the client and a code
 *  challenge of the method S256; answers the request and the client's name, or why not. */
export function check(q: Record<string, string | undefined>): { ok: true; req: Request1; name: string } | { ok: false; error: string; redirect?: string } {
  const c = clients.get(q.client_id ?? "");
  if (!c) return { ok: false, error: "unknown client" };
  if (!q.redirect_uri || !c.redirects.includes(q.redirect_uri)) return { ok: false, error: "redirect address not registered" };
  // App permission 84: an unknown client or address is shown to the person, no redirect; App permission 85: a registered client
  // and address with a method other than S256 is redirected back with invalid_request.
  if (q.response_type !== "code" || q.code_challenge_method !== "S256" || !q.code_challenge) {
    const u = new URL(q.redirect_uri); u.searchParams.set("error", "invalid_request"); if (q.state) u.searchParams.set("state", q.state);
    return { ok: false, error: "needs response_type=code and a code challenge of the method S256", redirect: u.toString() };
  }
  return { ok: true, name: c.name, req: { clientId: q.client_id!, redirect: q.redirect_uri, challenge: q.code_challenge, state: q.state } };
}

const back = (r: Request1, params: Record<string, string>) => {
  const u = new URL(r.redirect);
  for (const [k, v] of Object.entries(params)) u.searchParams.set(k, v);
  if (r.state) u.searchParams.set("state", r.state);
  return u.toString();
};
/** App permission 69, 73, 74, 75: the person, signed in, has picked the lists: make agent with the client's name, issue
 *  agent key and add agent for each picked list, each with the person's session; the bearer key is carried for the code, and a
 *  refusal of any call answers the request access_denied and carries none. Answers where the browser goes. */
export async function approve(store: Store, deps: () => Deps, session: string, name: string, r: Request1, listIds: string[]): Promise<string> {
  const made: any = await act(store, deps(), "make agent", session, { "user name": name });
  if (made.tag !== "right") return back(r, { error: "access_denied" });
  const agent = made.value.answer as string;
  const keyed: any = await act(store, deps(), "issue agent key", session, { agent });
  if (keyed.tag !== "right") return back(r, { error: "access_denied" });
  for (const l of listIds) {
    const added: any = await act(store, deps(), "add agent", session, { "list id": l, agent });
    if (added.tag !== "right") return back(r, { error: "access_denied" });
  }
  const code = randomBytes(24).toString("base64url");
  codes.set(code, { at: Date.now(), challenge: r.challenge, bearer: keyed.value.answer as string, clientId: r.clientId, redirect: r.redirect, answered: false });
  return back(r, { code });
}
/** The person said no: access_denied to the client, no call made. */
export const deny = (r: Request1) => back(r, { error: "access_denied" });

/** App permission 70, 78: the bearer key as the access token, once, for a code within the code life with a code verifier whose
 *  SHA-256 digest equals the request's code challenge; every other code invalid_grant. */
export function token(form: Record<string, string | undefined>): { status: number; body: unknown } {
  const bad = { status: 400, body: { error: "invalid_grant" } };
  if (form.grant_type !== "authorization_code") return { status: 400, body: { error: "unsupported_grant_type" } };
  const c = codes.get(form.code ?? "");
  if (!c || c.answered || Date.now() - c.at > CODE_LIFE_MS) return bad;
  if (form.client_id !== c.clientId || form.redirect_uri !== c.redirect) return bad;
  if (createHash("sha256").update(form.code_verifier ?? "").digest("base64url") !== c.challenge) return bad;
  c.answered = true;
  return { status: 200, body: { access_token: c.bearer, token_type: "Bearer" } };
}
