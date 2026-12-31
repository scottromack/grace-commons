// ai-built: the connector (app.sdd; library/apps/shared-todo/index.md, the Connector section, App permission 49 to 54, 71,
// 81, 94, 106, Term bearer key, Term access token): an MCP server over Streamable HTTP at /mcp, whose tools are the
// actions an agent may call (every action but Term human actions) with the inputs the Actions table names, each a string. The bearer check is the
// authorization module's (App permission 106): @hono/mcp's bearerAuth, whose verifyToken opens the agent's session for
// the call's bearer token, a bearer key (a full stop in it: openAgentSession, Verify, Read, Issue, one transaction,
// App permission 49, verified on every call, App permission 94) or an access token (none: openTokenSession, Capability's
// Read, Delegation's Validate Token, Credential's Read and Session's Issue, one transaction, Term access token); the
// handler calls the one action with that session and hands the session token to no caller (App permission 51). A call
// whose token does not verify answers 401 and calls no action of the app (App permission 50, App permission 54).
// Nothing here is written by hand per action: the tool list, each tool's inputs and its description are printed from
// the page's Connector table (tools/grace/lower_app.py --connector).
import { Hono, type Context } from "hono";
import { HTTPException } from "hono/http-exception";
import { bearerAuth } from "@hono/mcp/auth";
import { act, openAgentSession, openTokenSession } from "./app.js";
import { tools as printed } from "./gen/shared_todo_connector.js";
import { resourceMetadata } from "./oauth.js";
import type { Store } from "../store/store.js";
import type { Deps } from "../store/runner.js";

// An input's name as the tool schema spells it: the Anthropic API takes only ^[a-zA-Z0-9_.-]{1,64}$ in a property name, so
// the Actions table's "list id" is `list_id` here (the app's own spelling is kept inside; a call may carry either).
export const propName = (input: string) => input.replace(/ /g, "_");
const actionOf = new Map<string, string>(printed.map((t) => [t.name, t.action]));

/** The tools, as the page's Connector table prints them (gen/shared_todo_connector.ts): one for each row, in its order,
 *  its name, its Description and its inputs in the Actions table's order. */
export const tools = () => printed.map((t) => ({
  name: t.name, description: t.description,
  inputSchema: { type: "object", properties: Object.fromEntries(t.inputs.map((i) => [propName(i.name), { type: "string" }])),
                 required: t.inputs.filter((i) => !i.optional).map((i) => propName(i.name)) } }));

const json = (body: unknown, status = 200, headers: Record<string, string> = {}) =>
  new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json", ...headers } });
const rpcError = (id: unknown, code: number, message: string) => json({ jsonrpc: "2.0", id: id ?? null, error: { code, message } });

type Env = { Variables: { agentSession: string; refused: string } };
/** The connector at /mcp on the app, behind the module's bearer check. `origin` is the deployment's own, so the challenge
 *  names the protected resource metadata the sign-in's router serves for `<origin>/mcp` (oauth.ts resourceMetadata),
 *  never an origin a request names. */
export function mountConnector(app: Hono<any>, store: Store, deps: () => Deps, origin?: string) {
  const challenge = (error?: string) => (c: Context) =>
    `Bearer ${error ? `error="${error}", ` : ""}resource_metadata="${resourceMetadata(origin ?? new URL(c.req.url).origin)}"`;
  app.all("/mcp", bearerAuth({
    noAuthenticationHeader: { wwwAuthenticateHeader: challenge() },
    invalidAuthenticationHeader: { wwwAuthenticateHeader: challenge("invalid_request") },
    // App permission 54: a key that fails Verify answers failed-verification; App permission 71: not-known
    invalidToken: { wwwAuthenticateHeader: challenge("invalid_token"), message: (c: Context<Env>) => ({ error: c.get("refused") ?? "invalid_token" }) },
    verifyToken: async (token: string, c: Context<Env>) => {
      const bearerKey = token.includes(".");   // Term bearer key: a full stop; none is an access token
      const session = bearerKey ? await openAgentSession(store, deps(), token) : await openTokenSession(store, deps(), token);
      if (session && typeof session === "object") {
        // App permission 81: the failing call's answer, unchanged, and no action called
        if (session.failure !== "notKnown") throw new HTTPException(503, { res: json({ error: session.failure }, 503) });
        c.set("refused", "not-known");
        return false;
      }
      if (!session) { if (bearerKey) c.set("refused", "failed-verification"); return false; }
      c.set("agentSession", session);
      return true;
    },
  }) as any, (c: Context<Env>) => handle(store, deps, c.req.raw, c.get("agentSession")));
}

/** One request to /mcp, through the bearer check (tests call it with a Request alone). */
export function connector(store: Store, deps: () => Deps, req: Request, origin?: string): Promise<Response> {
  const app = new Hono();
  mountConnector(app, store, deps, origin);
  return Promise.resolve(app.fetch(req));
}

/** The JSON-RPC of one call whose bearer token opened `session`. */
async function handle(store: Store, deps: () => Deps, req: Request, session: string): Promise<Response> {
  if (req.method !== "POST") return new Response("POST a JSON-RPC message here", { status: 405, headers: { allow: "POST" } });
  let msg: any;
  try { msg = await req.json(); } catch { return rpcError(null, -32700, "parse error"); }
  const { id, method, params } = msg ?? {};
  if (id === undefined) return new Response(null, { status: 202 });   // a notification
  if (method === "initialize")
    return json({ jsonrpc: "2.0", id, result: { protocolVersion: params?.protocolVersion ?? "2025-03-26", capabilities: { tools: {} },
                                                serverInfo: { name: "todo", version: "1" } } });
  if (method === "ping") return json({ jsonrpc: "2.0", id, result: {} });
  if (method === "tools/list") return json({ jsonrpc: "2.0", id, result: { tools: tools() } });
  if (method === "tools/call") {
    const action = actionOf.get(String(params?.name));
    if (!action) return rpcError(id, -32602, `no tool ${params?.name}`);
    const names = new Map<string, string>(printed.find((t) => t.action === action)!.inputs.map((i) => [propName(i.name), i.name]));
    const args = Object.fromEntries(Object.entries(params?.arguments ?? {}).map(([k, v]) => [names.get(k) ?? k, v]));
    const out: any = await act(store, deps(), action, session, args);
    const ok = out.tag === "right";
    const text = JSON.stringify(ok ? out.value.answer : out.value);
    return json({ jsonrpc: "2.0", id, result: { content: [{ type: "text", text }], isError: !ok } });
  }
  return rpcError(id, -32601, `no method ${method}`);
}
