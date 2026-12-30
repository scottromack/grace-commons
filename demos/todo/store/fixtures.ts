// ai-built: what the store's tests share (store.test.sdd): a fresh store instance of the kind GRACE_STORE names
// (memory, the default, or xtdb on XTDB_PORT), a small table, and a way to count a journal's records.
import { MemoryStore } from "./memory.js";
import { VALID, XtdbStore, connect } from "./xtdb.js";
import type { Rec, Store, Table } from "./store.js";

export const kind = process.env.GRACE_STORE === "xtdb" ? "xtdb" : "memory";
export const port = Number(process.env.XTDB_PORT ?? 5439);
const sql = kind === "xtdb" ? connect({ port }) : null;
let n = 0;

/** A store over a new, empty instance (Database 7: its own tables). */
export function fresh(): Store & { prefix?: string } {
  n++;
  if (!sql) return new MemoryStore();
  const prefix = `s${process.pid}_${n}_`;
  return Object.assign(new XtdbStore({ sql, prefix }), { prefix });
}

/** The store a generated run of the app starts from, with `tables` declared (unit `tests: the app's runs on XTDB share
 *  one set of tables, emptied between tests`). On memory, a new one each time. On XTDB the process declares the tables
 *  once and every later call erases every row of every table it holds, in one transaction, so a container's heap is
 *  spent on one set of tables and not on one for each test (a container holds ~1,400 tables, and a test declares 23). */
let world: (Store & { prefix: string }) | undefined;
export async function shared(tables: readonly Table[]): Promise<Store & { prefix?: string }> {
  if (!sql) { const m = new MemoryStore(); for (const t of tables) await m.declare(t); return m; }
  if (world) { await wipe(world); return world; }
  const prefix = `w${process.pid}_`;
  const w = Object.assign(new XtdbStore({ sql, prefix }), { prefix });
  for (const t of tables) await w.declare(t);
  return (world = w);
}

/** Every row of every table the store holds, erased in one transaction: the tables stay declared, and an ASSERT over one
 *  still plans. `keep` names tables to leave out, for the test that plants the bug of one table left out of the erase. */
export async function wipe(store: Store & { prefix: string }, keep: readonly string[] = []): Promise<void> {
  const s = store as XtdbStore & { prefix: string };
  const names = (await s.sql.unsafe(`SELECT table_name FROM information_schema.tables`)).map((r: any) => String(r.table_name))
    .filter((n: string) => n.startsWith(s.prefix) && !keep.includes(n.slice(s.prefix.length)));
  await s.sql.begin(async (tx) => { for (const n of names) await tx.unsafe(`ERASE FROM ${n}`); });
}

/** A second handle on the same instance: memory over the same image, XTDB over its own connections. */
export function again(s: Store & { prefix?: string }): Store {
  return s instanceof MemoryStore ? new MemoryStore(s.image) : new XtdbStore({ port, prefix: s.prefix });
}

/** A store that answers no read: memory set to fail, XTDB on a port where nothing listens. */
export function unreachable(): Store {
  if (!sql) { const m = new MemoryStore(); m.failReads = true; return m; }
  return new XtdbStore({ port: 1, prefix: "nowhere_" });
}

export async function journalCount(s: Store, journal: string): Promise<number> {
  if (s instanceof MemoryStore) return s.journal(journal).length;
  const x = s as XtdbStore & { prefix?: string };
  try {
    const [r] = await x.sql.unsafe(`SELECT COUNT(*) AS n FROM ${x.prefix}${journal} ${VALID}`);
    return Number(r.n);
  } catch (e) {
    if (/Table not found/.test(String((e as Error).message))) return 0;
    throw e;
  }
}

export const T: Table = { name: "things", record: "thing", key: "id", columns: [
  { field: "id", column: "_id", kind: "text" },
  { field: "list", column: "list", kind: "text" },
  { field: "note", column: "note", kind: "optional" },
  { field: "state", column: "state", kind: "member", members: ["open", "shut"] }] };

export const thing = (id: string, list = "l1", state = "open", note?: string): Rec =>
  ({ id, list, note: note === undefined ? { tag: "none" } : { tag: "given", value: note }, state: { tag: state } });

export const end = async () => { if (sql) await sql.end(); };
