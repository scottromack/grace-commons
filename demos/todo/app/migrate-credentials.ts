// ai-built: the migration of Credential's live records to the id they present (migrate-credentials.sdd). Credential
// (found by the id it presents, and a connected account carries no verifier) finds a credential by its credential type and
// its presented id; the build before kept neither a presented id nor a credential name, and kept every credential's
// verifier. This carries each credential that holds no presented id to the form the new Credential reads, through the
// store contract: one snapshot read, a copy of what it read written to a file first, then one commit, all or none
// (Execution Contract Database 1), checked against the versions it read (Database 2), so a write that comes between
// answers Conflict and nothing is written. A second run finds none to carry and writes nothing.
//
//   - a `password`, an `agent key`, and a credential of a type the deployment serves no longer (the emailed links'
//     `sign-up link`, `list invitation` and `reset link`) takes its own principal as the id it presents: the principal
//     is what a password presents, and what the app registers an agent key's presented id as (App permission 43). Its
//     verifier stays as it is.
//   - a provider's credential (`google`, `github`) held only a digest of the provider's id, which names no id to find it
//     by. An effective-active one is revoked, by `shared todo`, with the reason `replaced`, through Credential's own
//     Revoke, and the on end calls follow in the same commit (Session's Revoke Sessions For Credential, Delegation's
//     Revoke Delegations For Client): the person signs in with the provider once more, which registers a connected
//     account by the provider's id, and holds no other session of the old one. One that is not effective-active stays as
//     it was, with its principal as the id it presents, for it is found by no one.
//
//   GRACE_STORE=xtdb XTDB_HOST=<host> XTDB_PORT=<port> npx tsx app/migrate-credentials.ts --copy <file> [--dry-run]
//
// --copy is required: the credentials it will change are written to the file before the store is written. --dry-run
// reads, writes the copy where one is named, reports, and writes nothing to the store. screen/serve.ts refuses to start
// on a store that holds a credential with no presented id (lackingPresentedId) and prints this command.
import { writeFileSync } from "node:fs";
import { type Check, type Found, type Rec, type Store, type Table, type Write, keyOf } from "../store/store.js";
import { declarations } from "./host.js";

/** The table the build before this one kept credentials in: no presented id, no credential name, a verifier every credential
 *  carried (the generated credential_store.ts as Credential stood at 2920d5d6's parent). */
export const oldTable = (t: Table): Table => ({
  ...t, columns: t.columns.filter((c) => !["presentedId", "credentialName"].includes(c.field))
    .map((c) => (c.field === "verifier" ? { ...c, kind: "text" as const } : c)),
});

/** The credentials the store holds that carry no presented id (the build before this one wrote them). */
export async function lackingPresentedId(store: Store, table: Table): Promise<Found[]> {
  const found = await store.reading((snap) => store.readSet(snap, table, []));
  return found.filter((f) => !hasPresentedId(f.record));
}
const hasPresentedId = (r: Rec): boolean => typeof r.presentedId === "string" && r.presentedId !== ""
  || (r.presentedId != null && typeof r.presentedId === "object" && (r.presentedId as any).tag === "given");

export type Carried = { key: string; version: string; old: Rec; new?: Rec; revoke?: boolean };
export type Report = { dryRun: boolean; copy?: string; read: number; carried: number; revoked: number; already: number; position?: number };

export type Options = {
  /** The file the changed credentials are written to before the store is written; required unless dryRun. */
  copy?: string;
  dryRun?: boolean;
  /** How the copy is written (a test hands its own); writeFileSync by default. */
  write?: (path: string, text: string) => void;
  /** Called between the reads and the commit: a test makes another write come between. */
  beforeCommit?: () => Promise<void>;
  /** The clock and the ids of the deployment's own calls (the Revoke's reading of now); the app's own by default. */
  deps?: { clock: () => string; id: () => string };
};

/** Carry every credential with no presented id, as the file's header says. `table` is the app's Credential table
 *  (app.ts ATOMS.Credential.table). */
export async function migrateCredentials(store: Store, table: Table, o: Options = {}): Promise<Report> {
  if (!o.dryRun && !o.copy) throw new Error("migrate-credentials: no --copy file: the old credentials are copied first");
  const { deploymentAction, ATOMS } = await import("./app.js");
  const { run } = await import("../store/runner.js");
  const deps: any = o.deps ?? { clock: () => new Date().toISOString(), id: () => crypto.randomUUID() };
  const providers: readonly string[] = declarations.providers;
  const { all, lacking } = await store.reading(async (snap) => {
    const all = await store.readSet(snap, table, []);
    return { all, lacking: all.filter((f) => !hasPresentedId(f.record)) };
  });
  // which of a provider's credentials without an id are effective-active, as Credential's own Read answers them
  const activeProviders = new Set<string>();
  if (lacking.length) for (const type of providers) {
    const r: any = await run(store, ATOMS.Credential, deps, "read", [{ credentialType: type }]);
    if (r.tag !== "right") throw new Error(`migrate-credentials: Credential's Read of ${type} did not answer: ${JSON.stringify(r)}`);
    for (const x of r.value.answer) if (x.effectiveStatus === "active") activeProviders.add(x.credentialId);
  }
  const plan: Carried[] = lacking.map((f) => {
    const r = f.record, key = keyOf(table, r);
    if (providers.includes(String(r.credentialType)) && activeProviders.has(String(r.credentialId)))
      return { key, version: f.version, old: r, revoke: true };
    return { key, version: f.version, old: r, new: { ...r, presentedId: r.principalRef } };
  });
  const revoke = plan.filter((c) => c.revoke), carry = plan.filter((c) => !c.revoke);
  const report: Report = { dryRun: !!o.dryRun, ...(o.copy ? { copy: o.copy } : {}), read: all.length, carried: carry.length,
                           revoked: revoke.length, already: all.length - plan.length };
  if (o.copy) {
    // the copy first: every credential it will change, with its key and version, before any write
    const copy = { what: "Credential's records with no presented id, before the migration to the id they present",
                   credentials: plan.map((c) => ({ key: c.key, version: c.version, entry: c.old, becomes: c.revoke ? "revoked, replaced" : "presented id: the principal" })) };
    (o.write ?? ((p, t) => writeFileSync(p, t, { flag: "wx" })))(o.copy, JSON.stringify(copy, null, 2) + "\n");
  }
  if (o.dryRun || !plan.length) return report;
  await o.beforeCommit?.();
  const lackingKeys = new Set(plan.map((c) => c.key));
  const own: Write[] = carry.map((c) => ({ kind: "put" as const, table, record: c.new! }));
  const checks: Check[] = carry.map((c) => ({ kind: "version" as const, table, key: c.key, version: c.version }));
  // one commit: the carried puts, and the revocations Credential's own Revoke decides (and the on end calls after them),
  // each credential the revocations write carrying its principal as the id it presents
  const fix = (w: Write): Write => w.kind === "put" && w.table.name === table.name && lackingKeys.has(keyOf(table, w.record)) && !hasPresentedId(w.record)
    ? { ...w, record: { ...w.record, presentedId: w.record.principalRef } } : w;
  const wrapped: Store = new Proxy(store, {
    get: (t, p) => p === "commit" ? (writes: Write[], cs: Check[]) => t.commit([...writes.map(fix), ...own], [...cs, ...checks])
      : typeof (t as any)[p] === "function" ? (t as any)[p].bind(t) : (t as any)[p],
  });
  let position: number | undefined;
  if (!revoke.length) {
    position = (await store.commit(own, checks)).position;
  } else {
    const out: any = await deploymentAction(wrapped, deps, async (call) => {
      for (const c of revoke) await call("Credential", "Revoke", [c.old.credentialId, "shared todo", "replaced"]);
    });
    if (out.tag !== "right") throw new Error(`migrate-credentials: nothing written: ${JSON.stringify(out.value)}`);
  }
  // read back: no credential lacks a presented id, and no provider's credential without one stands effective-active
  const bad = await lackingPresentedId(store, table);
  if (bad.length) throw new Error(`migrate-credentials: committed, but read back wrong: ${bad.map((f) => keyOf(table, f.record)).join("; ")}`);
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
    console.log(JSON.stringify(await migrateCredentials(store, ATOMS.Credential.table, { copy, dryRun }), null, 2));
  } finally {
    await store.close();
  }
}

if (import.meta.url === `file://${process.argv[1]}`) main(process.argv.slice(2)).catch((e) => { console.error(String(e?.message ?? e)); process.exit(1); });
