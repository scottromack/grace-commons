// ai-built: the placing, once, of the lists no person's order holds (place-lists.sdd). Shared Todo's Term caller's order of
// lists says a list granted before list Ordering kept each person's order (2026-12-08) is placed once, at the bottom of
// its subject's order in the order of the list ids, ascending, when this order lands on a deployment. This does it: for
// each person (actor id) with an active grant on the scope `member` of a list that stands, each such list that list
// Ordering's sequence for that person does not hold is placed at the bottom, the lists of one person in list id order,
// by the write list Ordering's own Place Item makes (the generated function, called as the app calls it, each placement
// seeing the ones before it), through the store contract as ./migrate-ordering.ts does it: one snapshot read, a copy of
// what it read and means to write put in a file first, then one commit, all or none (Execution Contract Database 1),
// checked against the records it read (Database 2), so a write that comes between answers Conflict and nothing is placed.
//
//   GRACE_STORE=xtdb XTDB_HOST=<host> XTDB_PORT=<port> npx tsx app/place-lists.ts --copy <file> [--dry-run]
//
// --copy is required: the list Ordering entries as read, and the entries about to be placed, are written to the file before
// the store is written. --dry-run reads, writes the copy where one is named, reports, and writes nothing to the store. A
// second run finds every list placed and writes nothing.
import { writeFileSync } from "node:fs";
import { type Check, type Rec, type Store, type Table, type Write, keyOf } from "../store/store.js";
import type { Atom } from "../store/runner.js";

/** The scope a person's grant on a list names it by (App: the scope `member` of the list, the list id first). */
const MEMBER = ":member";

export type Placed = { actor: string; list: string; place: number };
export type Report = { dryRun: boolean; copy?: string; grants: number; actors: number; already: number; placed: Placed[];
                       position?: number };
/** What the placing reads of the app: the three atoms whose tables it reads (Permissions' grants, List's lists, list
 *  Ordering's entries), list Ordering's service and runtime making the writes. */
export type Atoms = { Permissions: Atom; List: Atom; "list Ordering": Atom };

export type Options = {
  /** The file the copy is written to before the store is written; required unless dryRun. */
  copy?: string;
  dryRun?: boolean;
  /** How the copy is written (a test hands its own); writeFileSync by default, refusing a file that exists. */
  write?: (path: string, text: string) => void;
  /** Called between the reads and the commit: a test makes another write come between. */
  beforeCommit?: () => Promise<void>;
  /** The instant list Ordering's Read is handed as now (Place Item reads none; the app hands one to every call). */
  clock?: () => string;
};

/** The writes of one Place Item: the entry list Ordering's own function writes, or the refusal it answers. */
function place(ordering: Atom, entries: Rec[], now: string, actor: string, list: string): Rec {
  const fn = ordering.service["placeItem"];
  const inj = { [ordering.table.read.now]: now, [ordering.table.read.records]: entries };
  const out = fn(ordering.rt, inj, actor, list);
  if (out.tag !== "right") throw new Error(`place-lists: Place Item of ${list} for ${actor} answered ${JSON.stringify(out.value)}`);
  const ws: any[] = out.value.writes;
  if (ws.length !== 1 || ws[0].tag !== "record") throw new Error(`place-lists: Place Item of ${list} for ${actor} wrote ${JSON.stringify(ws)}, not one entry`);
  return ws[0].value;
}

/** Place every list no person's order holds, as the file's header says. */
export async function placeLists(store: Store, atoms: Atoms, o: Options = {}): Promise<Report> {
  if (!o.dryRun && !o.copy) throw new Error("place-lists: no --copy file: what is read is copied first");
  const ordering = atoms["list Ordering"];
  const tables: Table[] = [atoms.Permissions.table, atoms.List.table, ordering.table];
  const now = (o.clock ?? (() => new Date().toISOString()))();
  const read = await store.reading(async (snap) => {
    const [grants, lists, entries] = await Promise.all(tables.map((t) => store.readSet(snap, t, [])));
    return { grants, lists, entries };
  });
  // An entry that keeps its sequence in the old column (`list_id`, no sequence key) reads with no sequence key, and its row id is the
  // key text of the old fields: the check below would name a key no row has (the commit answers Conflict, check:2, with nothing
  // written in between), and the persons' lists it holds would be counted as not placed. They are carried first (./migrate-ordering.ts).
  const old = read.entries.filter((f) => f.record.sequenceKey == null || f.record.sequenceKey === "");
  if (old.length)
    throw new Error(`place-lists: ${ordering.table.name} holds ${old.length} entr${old.length === 1 ? "y" : "ies"} with no sequence key (kept in the old column list_id), so the lists they place cannot be told from the lists to place; nothing was copied and nothing was placed. Carry them first: npx tsx app/migrate-ordering.ts --copy <file> (deploy.sh does, ahead of this)`);
  // the checks: every record of the three tables as read, and no other (Database 2); a write between fails them
  const checks: Check[] = tables.map((t, i) => ({ kind: "set", table: t, where: [],
    members: [read.grants, read.lists, read.entries][i].map((f) => ({ key: keyOf(t, f.record), version: f.version })) }));
  const standing = new Set(read.lists.map((f) => String(f.record[atoms.List.table.key as string])));
  // each person's lists: an active grant on the scope `member` of a list that stands (a deleted list, an ended grant: none)
  const listsOf = new Map<string, Set<string>>();
  let active = 0;
  for (const { record: g } of read.grants) {
    const scope = String(g.actionScope);
    if (g.status?.tag !== "active" || !scope.endsWith(MEMBER)) continue;
    const list = scope.slice(0, -MEMBER.length);
    if (!standing.has(list)) continue;
    active++;
    (listsOf.get(String(g.subjectRef)) ?? listsOf.set(String(g.subjectRef), new Set()).get(String(g.subjectRef))!).add(list);
  }
  let entries: Rec[] = read.entries.map((f) => f.record);
  const placed: Placed[] = [];
  const writes: Write[] = [];
  let already = 0;
  for (const actor of [...listsOf.keys()].sort()) {
    const held = new Set(entries.filter((e) => e.sequenceKey === actor).map((e) => String(e.itemId)));
    for (const list of [...listsOf.get(actor)!].sort()) {
      if (held.has(list)) { already++; continue; }
      const entry = place(ordering, entries, now, actor, list);
      entries = [...entries, entry];       // the next placement of this person reads this one
      writes.push({ kind: "put", table: ordering.table, record: entry });
      placed.push({ actor, list, place: entry.place });
    }
  }
  const report: Report = { dryRun: !!o.dryRun, ...(o.copy ? { copy: o.copy } : {}), grants: active, actors: listsOf.size, already, placed };
  if (o.copy) {
    // the copy first: what was read of list Ordering, with each record's version, and the entries about to be placed
    const copy = { what: "list Ordering's entries as read, and the entries place-lists is about to place; to go back, take the entries `placed` names out",
                   table: ordering.table.name,
                   read: read.entries.map((f) => ({ key: keyOf(ordering.table, f.record), version: f.version, entry: f.record })),
                   placed: placed.map((p, i) => ({ key: keyOf(ordering.table, (writes[i] as any).record), entry: (writes[i] as any).record })) };
    (o.write ?? ((p, t) => writeFileSync(p, t, { flag: "wx" })))(o.copy, JSON.stringify(copy, null, 2) + "\n");
  }
  if (o.dryRun || !writes.length) return report;
  await o.beforeCommit?.();
  const done = await store.commit(writes, checks);
  // read back: every entry placed stands under its person at its place, and no active grant on a list that stands lacks one
  const bad = await store.reading(async (snap) => {
    const out: string[] = [];
    for (const p of placed) {
      const f = await store.readKey(snap, ordering.table, keyOf(ordering.table, { sequenceKey: p.actor, itemId: p.list }));
      if (!f || f.record.place !== p.place) out.push(`${p.actor} ${p.list}`);
    }
    return out;
  });
  if (bad.length) throw new Error(`place-lists: committed at ${done.position}, but read back wrong: ${bad.join("; ")}`);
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
    console.log(JSON.stringify(await placeLists(store, { Permissions: ATOMS["Permissions"], List: ATOMS["List"], "list Ordering": ATOMS["list Ordering"] },
      { copy, dryRun }), null, 2));
  } finally {
    await store.close();
  }
}

if (import.meta.url === `file://${process.argv[1]}`) main(process.argv.slice(2)).catch((e) => { console.error(String(e?.message ?? e)); process.exit(1); });
