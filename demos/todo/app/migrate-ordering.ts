// ai-built: the migration of Ordering's live entries to the sequence key (migrate-ordering.sdd). Ordering's Final
// Critique 9 named a sequence by a sequence key the app supplies, in place of the list id (Identity 1, Identity 2,
// State 1), so the column an entry keeps its sequence in is `sequence_key`, where the build before kept `list_id`. This
// carries every entry of both instances the app holds (task Ordering's `entries`, list Ordering's `list_entries`) from
// the old column to the new, its item id and place as they stood, through the store contract: one snapshot read, a
// copy of what it read written to a file first, then one commit, all or none (Execution Contract Database 1), checked
// against the versions it read (Database 2), so a write that comes between answers Conflict and nothing is written.
// An entry's key text is the same before and after (keyOf: the JSON text of its two fields, in order), so each entry
// keeps its row id and its history (Database 5); the earlier versions read with the old column and no sequence key.
//
//   GRACE_STORE=xtdb XTDB_HOST=<host> XTDB_PORT=<port> npx tsx app/migrate-ordering.ts --copy <file> [--dry-run]
//
// --copy is required: the old entries, every table's, are written to the file before the store is written. --dry-run
// reads, writes the copy where one is named, reports, and writes nothing to the store. A second run finds every entry
// carried and writes nothing.
import { writeFileSync } from "node:fs";
import { type Check, type Found, type Rec, type Store, type Table, type Write, keyOf } from "../store/store.js";

/** The instances of Ordering the app holds, by the name the page gives them (app.ts ATOMS). */
export const INSTANCES = ["task Ordering", "list Ordering"] as const;

/** The table the build before this one kept an instance's entries in: the same name and record, keyed by list id and
 *  item id, the list id in the column `list_id` (the generated ordering_store.ts as Ordering stood at 9bac437e). */
export const oldTable = (t: Table): Table => ({
  name: t.name, record: t.record, key: ["listId", "itemId"],
  columns: [{ field: "itemId", column: "item_id", kind: "text" }, { field: "place", column: "place", kind: "int" },
            { field: "listId", column: "list_id", kind: "text" }],
});

export type Carried = { key: string; version: string; old: Rec; new: Rec };
export type TablePlan = { instance: string; table: string; read: number; carry: Carried[]; already: number;
                          mixed: string[] };
export type Report = { dryRun: boolean; copy?: string; tables: { instance: string; table: string; read: number;
                       carried: number; already: number }[]; position?: number };

/** One instance's entries at the snapshot: each old-form entry (a list id, no sequence key) with the record it becomes,
 *  each already carried (a sequence key), and each sequence key that holds both forms, which the migration refuses: a
 *  build that read the new column wrote entries beside old ones, and carrying them would put two entries at one place. */
async function planOf(store: Store, snap: any, instance: string, table: Table & { read?: unknown }): Promise<TablePlan> {
  const old = oldTable(table);
  const asOld = await store.readSet(snap, old, []);
  const asNew = await store.readSet(snap, table, []);
  const carried = new Set(asNew.filter((f) => f.record.sequenceKey != null).map((f) => f.record.sequenceKey as string));
  const carry: Carried[] = asOld.filter((f) => f.record.listId != null).map((f: Found) => ({
    key: keyOf(old, f.record), version: f.version, old: f.record,
    new: { sequenceKey: f.record.listId, itemId: f.record.itemId, place: f.record.place },
  }));
  const mixed = [...new Set(carry.map((c) => c.old.listId as string).filter((k) => carried.has(k)))];
  return { instance, table: table.name, read: asOld.length, carry, already: asOld.length - carry.length, mixed };
}

export type Options = {
  /** The file the old entries are written to before the store is written; required unless dryRun. */
  copy?: string;
  dryRun?: boolean;
  /** How the copy is written (a test hands its own); writeFileSync by default. */
  write?: (path: string, text: string) => void;
  /** Called between the reads and the commit: a test makes another write come between. */
  beforeCommit?: () => Promise<void>;
};

/** Carry every old-form entry of both instances to the sequence key, as the file's header says. `tables` names each
 *  instance's table as the app declares it (app.ts ATOMS[instance].table). */
export async function migrateOrdering(store: Store, tables: Record<string, Table>, o: Options = {}): Promise<Report> {
  if (!o.dryRun && !o.copy) throw new Error("migrate-ordering: no --copy file: the old entries are copied first");
  const plans = await store.reading(async (snap) => {
    const out: TablePlan[] = [];
    for (const i of INSTANCES) out.push(await planOf(store, snap, i, tables[i]));
    return out;
  });
  const mixed = plans.filter((p) => p.mixed.length);
  if (mixed.length)
    throw new Error(`migrate-ordering: sequences holding entries of both forms, nothing written: ${
      mixed.map((p) => `${p.table}: ${p.mixed.join(", ")}`).join("; ")}`);
  const report: Report = { dryRun: !!o.dryRun, ...(o.copy ? { copy: o.copy } : {}),
    tables: plans.map((p) => ({ instance: p.instance, table: p.table, read: p.read, carried: p.carry.length, already: p.already })) };
  if (o.copy) {
    // the copy first: every old entry read, with its key and version, before any write
    const copy = { what: "Ordering's entries in the list id form, before the migration to the sequence key",
                   tables: Object.fromEntries(plans.map((p) => [p.table, p.carry.map((c) => ({ key: c.key, version: c.version, entry: c.old }))])) };
    (o.write ?? ((p, t) => writeFileSync(p, t, { flag: "wx" })))(o.copy, JSON.stringify(copy, null, 2) + "\n");
  }
  if (o.dryRun || plans.every((p) => !p.carry.length)) return report;
  await o.beforeCommit?.();
  const writes: Write[] = [];
  const checks: Check[] = [];
  for (const p of plans) {
    const t = tables[p.instance];
    for (const c of p.carry) {
      writes.push({ kind: "put", table: t, record: c.new });
      checks.push({ kind: "version", table: oldTable(t), key: c.key, version: c.version });
    }
  }
  const done = await store.commit(writes, checks);
  // read back: every carried entry stands under its sequence key, at its place, and no entry keeps the list id
  const after = await store.reading(async (snap) => {
    const bad: string[] = [];
    for (const p of plans) {
      const t = tables[p.instance];
      for (const c of p.carry) {
        const f = await store.readKey(snap, t, keyOf(t, c.new));
        if (!f || f.record.sequenceKey !== c.new.sequenceKey || f.record.place !== c.new.place) bad.push(`${p.table} ${c.key}`);
      }
      for (const f of await store.readSet(snap, oldTable(t), [])) if (f.record.listId != null) bad.push(`${p.table} ${keyOf(oldTable(t), f.record)} keeps list_id`);
    }
    return bad;
  });
  if (after.length) throw new Error(`migrate-ordering: committed at ${done.position}, but read back wrong: ${after.join("; ")}`);
  return { ...report, position: done.position };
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
    const tables = Object.fromEntries(INSTANCES.map((i) => [i, ATOMS[i].table]));
    console.log(JSON.stringify(await migrateOrdering(store, tables, { copy, dryRun }), null, 2));
  } finally {
    await store.close();
  }
}

if (import.meta.url === `file://${process.argv[1]}`) main(process.argv.slice(2)).catch((e) => { console.error(String(e?.message ?? e)); process.exit(1); });
