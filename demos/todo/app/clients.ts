// ai-built: the app's one table (app.sdd; library/apps/shared-todo/index.md, App permission 97, App permission 101, Term
// registered client, Term client's agent; Execution Contract, the section titled App state, the one app table): each
// client the connector's sign-in registers, a record carrying its client identifier, its name, each redirect address its
// registration names, the client information the sign-in module hands back for it, and the client's agent of each person
// who has signed in from it. Declared as an atom's table is (store/store.ts Table, a read plan for each action), so the
// runner runs its three actions as it runs an atom's, in the transaction of the app action or the deployment's action that
// calls them, on memory and on XTDB alike. No action removes a client (Execution Contract Database 3). CORNERS.md.
import type { Plan, Table } from "../store/store.js";

type Client = { clientId: string; name: string; redirects: string[]; information: string; agents: [string, string][] };
const left = (tag: string) => ({ tag: "left", value: { tag } });
const right = (answer: unknown, writes: unknown[] = []) => ({ tag: "right", value: { answer, writes } });
const recs = (reads: any): Client[] => (Array.isArray(reads?.clients) ? reads.clients : []);
const one = (reads: any, clientId: string) => recs(reads).find((c) => c.clientId === clientId);

export const table: Table & { read: { now: string; records: string } } = {
  name: "registered_clients", record: "registered client", key: "clientId",
  columns: [{ field: "clientId", column: "_id", kind: "text" },
            { field: "name", column: "name", kind: "text" },
            { field: "redirects", column: "redirects", kind: "pairs" },
            { field: "information", column: "information", kind: "text" },
            { field: "agents", column: "agents", kind: "pairs" }],
  read: { now: "now", records: "clients" },
};

const byId: Plan["reads"] = [{ name: "r1", kind: "key", where: [{ field: "clientId", from: { input: "clientId" } }] }];
export const plans: Record<string, Plan> = {
  register: { inputs: ["clientId", "name", "redirects", "information"], reads: byId },
  get: { inputs: ["clientId"], reads: byId },
  keepAgent: { inputs: ["clientId", "person", "agent"], reads: byId },
};

/** App permission 101: a client carrying a client identifier no registered client of the table carries. */
export function register(_rt: unknown, reads: any, clientId: string, name: string, redirects: string[], information: string): any {
  if (one(reads, clientId)) return left("clientIdTaken");
  const c: Client = { clientId, name, redirects, information, agents: [] };
  return right({ tag: "registered", value: c }, [{ tag: "record", value: c }]);
}

/** The registered client, or none. */
export function get(_rt: unknown, reads: any, clientId: string): any {
  const c = one(reads, clientId);
  return right(c ? { tag: "found", value: c } : { tag: "none" });
}

/** App permission 97: the agent kept as the client's agent of the person; a person the client already names one for
 *  keeps it (App permission 99), so a second is refused and the action that made it commits nothing. */
export function keepAgent(_rt: unknown, reads: any, clientId: string, person: string, agent: string): any {
  const c = one(reads, clientId);
  if (!c) return left("notKnown");
  if (c.agents.some(([p]) => p === person)) return left("alreadyKept");
  const kept: Client = { ...c, agents: [...c.agents, [person, agent]] };
  return right({ tag: "kept" }, [{ tag: "record", value: kept }]);
}

/** Term client's agent: the agent the client names for the person, or none. */
export const agentOf = (c: Client | undefined, person: string): string | undefined => c?.agents.find(([p]) => p === person)?.[1];
