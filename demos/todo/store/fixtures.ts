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
