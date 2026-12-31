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
// A sequence that holds both forms (a build that read the new column wrote entries beside old ones) is carried too: each
// entry with a sequence key keeps its place, and the old entries follow them at the bottom, in the order they stood among
// themselves (by their old place, then by item id), as a list no order holds is placed once at the bottom of its subject's
// order (the page's Term caller's order of lists; Ordering 2). The place of each is the one Ordering's own Place Item answers,
// each placement seeing the ones before it, as place-lists.ts makes its own: no arithmetic here. An item with an entry of each
// form cannot stand, since both would have one key text and so one row: no branch is made for it.
//
//   GRACE_STORE=xtdb XTDB_HOST=<host> XTDB_PORT=<port> npx tsx app/migrate-ordering.ts --copy <file> [--dry-run]
//
// --copy is required: the old entries, every table's, are written to the file before the store is written. --dry-run
// reads, writes the copy where one is named, reports, and writes nothing to the store. A second run finds every entry
// carried and writes nothing.
//
// A carry of more writes than one commit takes (MAX_WRITES of store/xtdb.ts, since 78b268cf) is refused as soon as it is
// planned, dry run or not, naming both numbers, before any copy is written: the store would refuse the commit before
// sending it, and deploy.sh would meet that with the credentials carried and the app stopped, while the dry run stands
// before them.
import { writeFileSync } from "node:fs";
import { type Check, type Found, type Rec, type Store, type Table, type Write, keyOf } from "../store/store.js";
import type { Atom } from "../store/runner.js";
import { MAX_WRITES } from "../store/xtdb.js";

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
/** A sequence that holds both forms: how many of its entries hold a sequence key (kept, each at its place) and how many old
 *  entries went to the bottom after them. */
export type Mixed = { sequence: string; kept: number; toBottom: number };
export type TablePlan = { instance: string; table: string; read: number; carry: Carried[]; already: number;
                          mixed: Mixed[]; kept: Found[] };
export type Report = { dryRun: boolean; copy?: string; tables: { instance: string; table: string; read: number;
                       carried: number; already: number; mixed: Mixed[] }[]; position?: number };

/** The entry one Place Item of the instance writes: Ordering's own function, called as the app calls it, over the entries it
 *  is handed (each placement sees the ones before it), or the refusal it answers. */
function place(atom: Atom, entries: Rec[], now: string, sequence: string, item: string): Rec {
  const fn = atom.service["placeItem"];
  const inj = { [atom.table.read.now]: now, [atom.table.read.records]: entries };
  const out = fn(atom.rt, inj, sequence, item);
  if (out.tag !== "right") throw new Error(`migrate-ordering: Place Item of ${item} in ${sequence} answered ${JSON.stringify(out.value)}`);
  const ws: any[] = out.value.writes;
  if (ws.length !== 1 || ws[0].tag !== "record") throw new Error(`migrate-ordering: Place Item of ${item} in ${sequence} wrote ${JSON.stringify(ws)}, not one entry`);
  return ws[0].value;
}

/** One instance's entries at the snapshot: each old-form entry (a list id, no sequence key) with the record it becomes, and
 *  each already carried (a sequence key). Where a sequence holds entries of both forms, the old ones become the entries
 *  Place Item writes after the ones that hold a sequence key; elsewhere an old entry keeps its place as it stood. */
async function planOf(store: Store, snap: any, instance: string, atom: Atom, now: string): Promise<TablePlan> {
  const table = atom.table;
  const old = oldTable(table);
  const asOld = await store.readSet(snap, old, []);
  const asNew = (await store.readSet(snap, table, [])).filter((f) => f.record.sequenceKey != null);
  const held = new Set(asNew.map((f) => f.record.sequenceKey as string));
  const entry = (f: Found) => ({ key: keyOf(old, f.record), version: f.version, old: f.record });
  const olds = asOld.filter((f) => f.record.listId != null);
  const mixedKeys = [...new Set(olds.map((f) => f.record.listId as string).filter((k) => held.has(k)))].sort();
  const carry: Carried[] = olds.filter((f) => !mixedKeys.includes(f.record.listId as string)).map((f) => ({
    ...entry(f), new: { sequenceKey: f.record.listId, itemId: f.record.itemId, place: f.record.place },
  }));
  const mixed: Mixed[] = [];
  const kept: Found[] = [];
  let seen: Rec[] = asNew.map((f) => f.record);   // what each placement sees: every entry with a sequence key, and the ones placed before it
  const before = (x: Found, y: Found) => (x.record.place as number) - (y.record.place as number)
    || (String(x.record.itemId) < String(y.record.itemId) ? -1 : String(x.record.itemId) > String(y.record.itemId) ? 1 : 0);
  for (const k of mixedKeys) {
    const bottom = olds.filter((f) => f.record.listId === k).sort(before);
    for (const f of bottom) {
      const placed = place(atom, seen, now, k, String(f.record.itemId));
      seen = [...seen, placed];
      carry.push({ ...entry(f), new: placed });
    }
    const own = asNew.filter((f) => f.record.sequenceKey === k);
    kept.push(...own);
    mixed.push({ sequence: k, kept: own.length, toBottom: bottom.length });
  }
  return { instance, table: table.name, read: asOld.length, carry, already: asOld.length - olds.length, mixed, kept };
}

export type Options = {
  /** The file the old entries are written to before the store is written; required unless dryRun. */
  copy?: string;
  dryRun?: boolean;
  /** How the copy is written (a test hands its own); writeFileSync by default. */
  write?: (path: string, text: string) => void;
  /** Called between the reads and the commit: a test makes another write come between. */
  beforeCommit?: () => Promise<void>;
  /** The instant Ordering's Place Item is handed as now (it reads none; the app hands one to every call). */
  clock?: () => string;
};

/** Carry every old-form entry of both instances to the sequence key, as the file's header says. `atoms` names each
 *  instance as the app declares it (app.ts ATOMS[instance]): its table, and the service and runtime of its Place Item. */
export async function migrateOrdering(store: Store, atoms: Record<string, Atom>, o: Options = {}): Promise<Report> {
  if (!o.dryRun && !o.copy) throw new Error("migrate-ordering: no --copy file: the old entries are copied first");
  const tables: Record<string, Table> = Object.fromEntries(INSTANCES.map((i) => [i, atoms[i].table]));
  const now = (o.clock ?? (() => new Date().toISOString()))();
  const plans = await store.reading(async (snap) => {
    const out: TablePlan[] = [];
    for (const i of INSTANCES) out.push(await planOf(store, snap, i, atoms[i], now));
    return out;
  });
  const carried = plans.reduce((n, p) => n + p.carry.length, 0);
  if (carried > MAX_WRITES)
    throw new Error(`migrate-ordering: the carry is ${carried} writes, and one commit takes ${MAX_WRITES} (MAX_WRITES of store/xtdb.ts): nothing was copied or written`);
  const report: Report = { dryRun: !!o.dryRun, ...(o.copy ? { copy: o.copy } : {}),
    tables: plans.map((p) => ({ instance: p.instance, table: p.table, read: p.read, carried: p.carry.length, already: p.already, mixed: p.mixed })) };
  if (o.copy) {
    // the copy first: every old entry read, with its key and version, before any write
    const copy = { what: "Ordering's entries in the list id form, before the migration to the sequence key (`becomes`: the entry each is written as); where a sequence holds both forms, `mixed` names it and how many of its old entries went to the bottom, and `kept` the entries with a sequence key it keeps",
                   tables: Object.fromEntries(plans.map((p) => [p.table, p.carry.map((c) => ({ key: c.key, version: c.version, entry: c.old, becomes: c.new }))])),
                   mixed: Object.fromEntries(plans.filter((p) => p.mixed.length).map((p) => [p.table, p.mixed])),
                   kept: Object.fromEntries(plans.filter((p) => p.kept.length).map((p) => [p.table,
                     p.kept.map((f) => ({ key: keyOf(tables[p.instance], f.record), version: f.version, entry: f.record }))])) };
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
    // a mixed sequence: each entry with a sequence key it read is checked too, so a write that moves one between the read and
    // the commit answers Conflict, and no place is chosen over a place that has since changed
    for (const f of p.kept) checks.push({ kind: "version", table: t, key: keyOf(t, f.record), version: f.version });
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
      // Ordering 1: a mixed sequence's places run from 1 with none missing
      const all = await store.readSet(snap, t, []);
      for (const m of p.mixed) {
        const places = all.filter((f) => f.record.sequenceKey === m.sequence).map((f) => f.record.place as number).sort((x, y) => x - y);
        if (places.some((v, i) => v !== i + 1)) bad.push(`${p.table} ${m.sequence} places ${places.join(",")} do not run from 1`);
      }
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
    console.log(JSON.stringify(await migrateOrdering(store, ATOMS, { copy, dryRun }), null, 2));
  } finally {
    await store.close();
  }
}

if (import.meta.url === `file://${process.argv[1]}`) main(process.argv.slice(2)).catch((e) => { console.error(String(e?.message ?? e)); process.exit(1); });
