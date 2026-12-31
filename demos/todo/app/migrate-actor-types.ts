// ai-built: the migration of the actors a store holds to the actor type they carry (migrate-actor-types.sdd). Actor Identity
// (Mint Actor Id's optional actor type, Read Actor's actor type, Invariant 11.1) keeps a type, human or ai, on each actor; the
// build before kept none, and told an agent by a grant of Permissions' on the scope `is-agent` of its own actor id (Term agent
// of the page before). This carries each actor that holds no actor type to the form the rebuilt Actor Identity reads, through
// the store contract: one snapshot read, a copy of what it read written to a file first, then one commit, all or none
// (Execution Contract Database 1), checked against the versions it read (Database 2), so a write that comes between answers
// Conflict and nothing is written. A second run finds none to carry and writes nothing.
//
//   - an actor on whose scope `is-agent` of its own id a grant of Permissions' stands, active or revoked, takes the actor
//     type `ai`; every other actor takes `human`;
//   - each such grant that is active is then ended by Permissions' own Revoke, the on end calls following, in the same commit
//     (Permissions deletes no grant, Invariant 10.1: the grant stays, revoked, as the record that it was an agent's mark).
//
//   GRACE_STORE=xtdb XTDB_HOST=<host> XTDB_PORT=<port> npx tsx app/migrate-actor-types.ts --copy <file> [--dry-run]
//
// --copy is required: the actors it will change, and the grants it will end, are written to the file before the store is
// written. --dry-run reads, writes the copy where one is named, reports, and writes nothing to the store. screen/serve.ts
// refuses to start on a store that holds an actor with no actor type (lackingActorType) and prints this command.
import { writeFileSync } from "node:fs";
import { type Check, type Found, type Rec, type Store, type Table, type Write, keyOf } from "../store/store.js";

const AGENT_SUFFIX = ":is-agent";

/** The table the build before this one kept actors in: the actor id alone, no actor type. */
export const oldTable = (t: Table): Table => ({ ...t, columns: t.columns.filter((c) => c.field !== "actorType") });

const hasType = (r: Rec): boolean => r.actorType === "human" || r.actorType === "ai";

/** The actors the store holds that carry no actor type (the build before this one wrote them). */
export async function lackingActorType(store: Store, table: Table): Promise<Found[]> {
  const found = await store.reading((snap) => store.readSet(snap, table, []));
  return found.filter((f) => !hasType(f.record));
}

export type Carried = { key: string; version: string; old: Rec; actorType: "human" | "ai" };
export type Report = { dryRun: boolean; copy?: string; read: number; carried: number; ai: number; human: number; ended: number;
                       already: number; position?: number };

export type Options = {
  /** The file the changed actors and the grants to end are written to before the store is written; required unless dryRun. */
  copy?: string;
  dryRun?: boolean;
  /** How the copy is written (a test hands its own); writeFileSync by default. */
  write?: (path: string, text: string) => void;
  /** Called between the reads and the commit: a test makes another write come between. */
  beforeCommit?: () => Promise<void>;
  /** The clock and the ids of the deployment's own calls (Permissions' Revoke reads now); the app's own by default. */
  deps?: { clock: () => string; id: () => string };
};

/** Carry every actor with no actor type, as the file's header says. `table` is Actor Identity's actors table
 *  (app.ts ATOMS["Actor Identity"].tables.actor) and `grants` Permissions' (ATOMS.Permissions.table). */
export async function migrateActorTypes(store: Store, table: Table, grants: Table, o: Options = {}): Promise<Report> {
  if (!o.dryRun && !o.copy) throw new Error("migrate-actor-types: no --copy file: the actors are copied first");
  const { deploymentAction } = await import("./app.js");
  const deps: any = o.deps ?? { clock: () => new Date().toISOString(), id: () => crypto.randomUUID() };
  const { actors, marks } = await store.reading(async (snap) => ({
    actors: await store.readSet(snap, table, []),
    marks: await store.readSet(snap, grants, []),
  }));
  // the grants that mark an agent: the scope `is-agent` of the actor id, to whom it is held by
  const mark = (g: Found) => String(g.record.actionScope).endsWith(AGENT_SUFFIX);
  const agents = new Set(marks.filter(mark).map((g) => String(g.record.actionScope).slice(0, -AGENT_SUFFIX.length)));
  const plan: Carried[] = actors.filter((f) => !hasType(f.record)).map((f) => ({
    key: keyOf(table, f.record), version: f.version, old: f.record,
    actorType: agents.has(String(f.record.actorId)) ? "ai" : "human" }));
  // the grants to end: each active one that marks an agent (a revoked one is ended already)
  const toEnd = marks.filter((g) => mark(g) && (g.record.status as any)?.tag === "active");
  const report: Report = { dryRun: !!o.dryRun, ...(o.copy ? { copy: o.copy } : {}), read: actors.length, carried: plan.length,
    ai: plan.filter((c) => c.actorType === "ai").length, human: plan.filter((c) => c.actorType === "human").length,
    ended: toEnd.length, already: actors.length - plan.length };
  if (o.copy) {
    // the copy first: every actor it will change and every grant it will end, with their keys and versions, before any write
    const copy = { what: "Actor Identity's actors with no actor type, and Permissions' active grants on the scope is-agent, before the migration to the actor type",
                   actors: plan.map((c) => ({ key: c.key, version: c.version, entry: c.old, becomes: c.actorType })),
                   grants: toEnd.map((g) => ({ key: keyOf(grants, g.record), version: g.version, entry: g.record, becomes: "revoked" })) };
    (o.write ?? ((p, t) => writeFileSync(p, t, { flag: "wx" })))(o.copy, JSON.stringify(copy, null, 2) + "\n");
  }
  if (o.dryRun || (!plan.length && !toEnd.length)) return report;
  await o.beforeCommit?.();
  const own: Write[] = plan.map((c) => ({ kind: "put" as const, table, record: { ...c.old, actorType: c.actorType } }));
  const checks: Check[] = [...plan.map((c) => ({ kind: "version" as const, table, key: c.key, version: c.version })),
                           ...toEnd.map((g) => ({ kind: "version" as const, table: grants, key: keyOf(grants, g.record), version: g.version }))];
  let position: number | undefined;
  if (!toEnd.length) {
    position = (await store.commit(own, checks)).position;
  } else {
    // one commit: the carried puts, and the revocations Permissions' own Revoke decides (and the on end calls after them)
    const wrapped: Store = new Proxy(store, {
      get: (t, p) => p === "commit" ? (writes: Write[], cs: Check[]) => t.commit([...writes, ...own], [...cs, ...checks])
        : typeof (t as any)[p] === "function" ? (t as any)[p].bind(t) : (t as any)[p],
    });
    const out: any = await deploymentAction(wrapped, deps, async (call) => {
      for (const g of toEnd) await call("Permissions", "Revoke", [g.record.grantId]);
    });
    if (out.tag !== "right") throw new Error(`migrate-actor-types: nothing written: ${JSON.stringify(out.value)}`);
  }
  // read back: no actor lacks an actor type, and no grant on the scope is-agent stands active
  const bad = await lackingActorType(store, table);
  if (bad.length) throw new Error(`migrate-actor-types: committed, but read back wrong: ${bad.map((f) => keyOf(table, f.record)).join("; ")}`);
  const left = (await store.reading((snap) => store.readSet(snap, grants, []))).filter((g) => mark(g) && (g.record.status as any)?.tag === "active");
  if (left.length) throw new Error(`migrate-actor-types: committed, but ${left.length} grant(s) on the scope is-agent stand active`);
  return { ...report, ...(position !== undefined ? { position } : {}) };
}

/** The command line: the store GRACE_STORE names, as screen/serve.ts opens it. */
async function main(argv: string[]) {
  const copy = argv.includes("--copy") ? argv[argv.indexOf("--copy") + 1] : undefined;
  const dryRun = argv.includes("--dry-run");
  const { ATOMS, TABLES } = await import("./app.js");
  const store: Store = process.env.GRACE_STORE === "xtdb"
    ? new (await import("../store/xtdb.js")).XtdbStore({ host: process.env.XTDB_HOST || undefined, port: Number(process.env.XTDB_PORT ?? 5432) })
    : new (await import("../store/memory.js")).MemoryStore();
  try {
    for (const t of TABLES) await store.declare(t);
    console.log(JSON.stringify(await migrateActorTypes(store, ATOMS["Actor Identity"].tables!.actor, ATOMS.Permissions.table, { copy, dryRun }), null, 2));
  } finally {
    await store.close();
  }
}

if (import.meta.url === `file://${process.argv[1]}`) main(process.argv.slice(2)).catch((e) => { console.error(String(e?.message ?? e)); process.exit(1); });
