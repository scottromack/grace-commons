// ai-built: the connector (app.sdd; library/apps/shared-todo/index.md, the Connector section, App permission 49 to 54): an
// MCP server over Streamable HTTP at /mcp, whose tools are the agent's actions (Term agent's actions) with the inputs the
// Actions table names, each a string. A call carries the agent's bearer key (Term bearer key); the connector opens a
// session with it (openAgentSession: Verify, Read, Issue, one transaction), calls the one action with that session, and
// hands the session token to no caller (App permission 51). A call whose key Verify fails answers 401 and calls no action
// of the app (App permission 50, App permission 54). Nothing here is written by hand per action: the tool list is read from
// the flows the page lowers.
import { act, AGENTS_ACTIONS, openAgentSession } from "./app.js";
import { challenge } from "./oauth.js";
import { flows } from "./gen/shared_todo_flow.js";
import type { Store } from "../store/store.js";
import type { Deps } from "../store/runner.js";

const WORDS: Record<string, string> = {
  "make list": "Make a new list you author; the person you act for is its author too.",
  "read list": "Read a list you are on: its tasks, who is on it, and who holds each task.",
  "read my lists": "Read every list you are on, with its name and open task count.",
  "take": "Take a task that no one holds, so it is yours.",
  "drop": "Drop a task you hold.",
  "complete": "Check a task off.",
  "reopen task": "Put a checked task back.",
  "set reaction": "Set your one emoji on a task (heart, fire, ice, thumbs-up, thumbs-down, eyes).",
  "clear reaction": "Clear the emoji you set on a task.",
};
const toolName = (action: string) => action.replace(/ /g, "_");
// An input's name as the tool schema spells it: the Anthropic API takes only ^[a-zA-Z0-9_.-]{1,64}$ in a property name, so
// the Actions table's "list id" is `list_id` here (the app's own spelling is kept inside; a call may carry either).
export const propName = (input: string) => input.replace(/ /g, "_");
const actionOf = new Map([...AGENTS_ACTIONS].map((a) => [toolName(a), a]));

/** The tools, read from the flows the page lowers: one for each agent's action, its inputs the Actions table's. */
export const tools = () => [...AGENTS_ACTIONS].sort().map((action) => {
  const inputs: { name: string; optional: boolean }[] = (flows as any)[action].inputs;
  return { name: toolName(action), description: WORDS[action] ?? action,
           inputSchema: { type: "object", properties: Object.fromEntries(inputs.map((i) => [propName(i.name), { type: "string" }])),
                          required: inputs.filter((i) => !i.optional).map((i) => propName(i.name)) } };
});

const json = (body: unknown, status = 200, headers: Record<string, string> = {}) =>
  new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json", ...headers } });
const rpcError = (id: unknown, code: number, message: string) => json({ jsonrpc: "2.0", id: id ?? null, error: { code, message } });

/** One request to /mcp. */
export async function connector(store: Store, deps: () => Deps, req: Request, origin = new URL(req.url).origin): Promise<Response> {
  if (req.method !== "POST") return new Response("POST a JSON-RPC message here", { status: 405, headers: { allow: "POST" } });
  const bearer = /^Bearer (.+)$/i.exec(req.headers.get("authorization") ?? "")?.[1]?.trim() ?? "";
  const session = await openAgentSession(store, deps(), bearer);
  // App permission 66, 54: a call with no bearer token gets the authorization challenge; a key that fails Verify is answered
  // failed-verification, 401, with the same challenge so a client signs in again; no action of the app is called (App permission 50)
  if (session && typeof session === "object") return json({ error: session.failure }, 503);   // App permission 81
  if (!session) return json(bearer ? { error: "failed-verification" } : { error: "unauthorized" }, 401, { "www-authenticate": challenge(origin) });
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
    const names = new Map<string, string>(((flows as any)[action].inputs as { name: string }[]).map((i) => [propName(i.name), i.name]));
    const args = Object.fromEntries(Object.entries(params?.arguments ?? {}).map(([k, v]) => [names.get(k) ?? k, v]));
    const out: any = await act(store, deps(), action, session, args);
    const ok = out.tag === "right";
    const text = JSON.stringify(ok ? out.value.answer : out.value);
    return json({ jsonrpc: "2.0", id, result: { content: [{ type: "text", text }], isError: !ok } });
  }
  return rpcError(id, -32601, `no method ${method}`);
}
