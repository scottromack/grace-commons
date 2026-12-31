// ai-built: the XTDB store (xtdb.sdd), the store contract on XTDB 2.2.1 over its Postgres wire port, with the
// statements proved in ./proof/ (rounds/escalations.md, 2026-11-30, step 1 of the unit). XTDB keeps every version
// by nature (Database 5) and runs write transactions one at a time in one order (Order 1). The store is the boring
// baseline (unit `build: the XTDB store passes ten runs in a row`): one store, one
// connection; a call's reads in one READ ONLY transaction on it, so they share the snapshot fixed at its first query;
// its commit a plain synchronous COMMIT on the same connection, carrying one ASSERT per read. XTDB guarantees a query
// on a connection sees every transaction submitted through that connection, so no token is set by hand.
import postgres from "postgres";
import {
  Conflict, NoAnswer, StorageFailure, Unavailable, cellOf, fromRow, toRow,
  type Check, type Committed, type Eq, type Found, type Snapshot, type Store, type Table, type Version, type Write,
} from "./store.js";

export type XtdbOptions = {
  host?: string;
  port?: number;
  /** A prefix on every table name: one instance of a specification in one database (Database 7). */
  prefix?: string;
  /** A client whose host and port the store connects to. The store never shares its connection: it opens its own. */
  sql?: postgres.Sql;
};

const NAME = /^[a-z_][a-z0-9_]*$/;
// a lone surrogate: text UTF-8 has no form for
const LONE = /[\ud800-\udbff](?![\udc00-\udfff])|(?<![\ud800-\udbff])[\udc00-\udfff]/;
const TOKEN = /^[A-Za-z0-9+/=_-]+$/;
const VERSION = "CAST(_system_from AS VARCHAR)";
/** The most writes one commit may send (store/xtdb.sdd, unit `build: a commit writes each record once, so a list of hundreds of
 *  tasks can be deleted`). A commit past what the database's heap takes does not fail as a refusal: ingestion stops, and the database
 *  takes no write from anyone until it is started again. Found on a fresh container of the live heap (768 MB): delete list of 200
 *  tasks, 10,580 writes and 1,009 checks, landed; of 225, 13,227 writes and 1,134 checks, stopped the database. The bound is half of
 *  the largest that landed, to the thousand. */
export const MAX_WRITES = 5000;
/** The members one ASSERT of a set check names (a part of it); XTDB 2.2.1 compiles ~160 and not ~200 (store/xtdb.sdd). */
const PART = 100;
/** Every read is at the end of valid time (./proof/09). The store writes no valid time of its own, so a record's valid
 *  time starts at its commit's system time, and that time ran ahead of XTDB's own clock at a later query (unit `build:
 *  the XTDB store passes ten runs in a row, two atoms`, 2026-12-01: a commit stamped 42 ms after the next query's
 *  CURRENT_TIMESTAMP): at the valid time now, a fresh write read as absent and a fresh delete as standing. At the end of
 *  valid time a read answers what the commits up to its snapshot wrote, and waits for nothing. XTDB's own list of
 *  commits, xt.txs, is a table like the others, so it is read there too (./proof/11). */
export const VALID = "FOR VALID_TIME AS OF TIMESTAMP '9999-12-31T23:59:59Z'";
/** A connection that broke: the database's answer never reached us. */
const LOST = /CONNECTION_(CLOSED|ENDED|DESTROYED)|ECONNRESET|EPIPE|ETIMEDOUT|ECONNREFUSED/;

/** A call's reads (the open READ ONLY transaction they share), the latest commit, or a past commit (Database 8). */
type XSnap = Snapshot & { conn?: postgres.ReservedSql; live?: boolean; asOf?: string };
type Exec = Pick<postgres.Sql, "unsafe" | "typed">;

export const connect = (o: { host?: string; port?: number } = {}): postgres.Sql =>
  postgres({ host: o.host ?? "127.0.0.1", port: o.port ?? 5432, database: "xtdb", fetch_types: false, prepare: false,
             onnotice: () => {}, max: 8, connect_timeout: 5, idle_timeout: 2 });

export class XtdbStore implements Store {
  /** The store's one connection (max 1): every statement of every call runs on it, one call's at a time. */
  readonly sql: postgres.Sql;
  private readonly prefix: string;

  constructor(o: XtdbOptions = {}) {
    const opt = (o.sql as any)?.options;
    this.sql = postgres({ host: o.host ?? opt?.host?.[0] ?? "127.0.0.1", port: o.port ?? opt?.port?.[0] ?? 5432,
      database: "xtdb", fetch_types: false, prepare: false, onnotice: () => {}, max: 1, connect_timeout: 5, idle_timeout: 2 });
    this.prefix = o.prefix ?? "";
    if (this.prefix && !NAME.test(this.prefix)) throw new Error(`not a table prefix: ${this.prefix}`);
  }

  private t(table: Table | string): string {
    const n = this.prefix + (typeof table === "string" ? table : table.name);
    if (!NAME.test(n)) throw new Error(`not a table name: ${n}`);
    return n;
  }
  private col(table: Table, field: string): string {
    const c = table.columns.find((x) => x.field === field);
    if (!c || !NAME.test(c.column)) throw new Error(`no column for ${field}`);
    return c.column;
  }
  private bind(s: Exec, v: string | null) {
    return v === null ? null : s.typed(v as any, 25);
  }

  async declare(table: Table): Promise<void> {
    try {
      await this.sql.unsafe(`SELECT _id FROM ${this.t(table)} LIMIT 1`);
      return;
    } catch (e) {
      if (!/Table not found/.test(String((e as Error).message))) throw new Unavailable(String((e as Error).message));
    }
    // XTDB plans a check only over a table that exists. A placeholder carrying every column is written and erased in
    // one transaction, so no commit ever shows it (Database 4, 5, 8) and the table keeps its columns.
    const cols = table.columns.filter((c) => c.column !== "_id").map((c) => `${c.column}: ''`).join(", ");
    const n = this.t(table);
    await this.sql.begin(async (tx) => {
      await tx.unsafe(`INSERT INTO ${n} RECORDS {_id: '_declare'${cols ? ", " + cols : ""}}`);
      await tx.unsafe(`ERASE FROM ${n} WHERE _id = '_declare'`);
    });
  }

  /** The latest commit: a read at it reads, on the store's connection, every transaction submitted through it. The
   *  database is asked once, so a store it does not answer throws Unavailable here (Read 1). */
  async snapshot(): Promise<Snapshot> {
    await this.read(this.sql, `SELECT 1 AS up`, [], true);
    return { name: "latest" };
  }

  /** A call's reads, at one snapshot: one READ ONLY transaction on the store's connection, open while `reads` runs
   *  and closed after, whatever it answers. No other call's statement runs on the connection meanwhile. A reader on
   *  another connection than a commit's is handed that commit's token (`after`) and sets it first, so XTDB waits
   *  until the commit is indexed before the first read fixes the snapshot (./proof/01); the store itself never waits. */
  async reading<T>(reads: (snap: Snapshot) => Promise<T>, after?: string): Promise<T> {
    if (after !== undefined && !TOKEN.test(after)) throw new Unavailable(`not an await token: ${after}`);
    let conn: postgres.ReservedSql | undefined;
    try {
      conn = await this.sql.reserve();
      if (after !== undefined) await conn.unsafe(`SET AWAIT_TOKEN = '${after}'`);
      await conn.unsafe(`BEGIN READ ONLY`);
    } catch (e) {
      conn?.release();
      throw new Unavailable(String((e as Error).message));
    }
    const snap: XSnap = { name: "reads", conn, live: true };
    try {
      return await reads(snap);
    } finally {
      snap.live = false;
      await conn.unsafe(`COMMIT`).catch(() => {});
      conn.release();
    }
  }

  async snapshotAt(position: number): Promise<Snapshot> {
    if (!Number.isSafeInteger(position)) throw new Unavailable(`not a commit position: ${position}`);
    const rows = await this.read(this.sql, `SELECT CAST(system_time AS VARCHAR) AS t FROM xt.txs ${VALID} WHERE _id = ${position} AND committed = true`, [], true);
    if (!rows.length) throw new Unavailable(`no commit at ${position}`);
    const asOf = String(rows[0].t).replace(/\[UTC\]$/, "");
    return { name: `asof:${asOf}`, asOf } as XSnap;
  }

  /** A read at a snapshot: a call's in its open READ ONLY transaction, the latest on the store's connection, a past
   *  commit by FOR SYSTEM_TIME AS OF. */
  private async at(snap: Snapshot, table: Table, cols: string, where: string, params: (string | null)[], order = "") {
    const s = snap as XSnap;
    const on: Exec = s.conn && s.live ? s.conn : this.sql;
    if (s.asOf !== undefined)
      return this.read(on, `SELECT ${cols} FROM ${this.t(table)} FOR SYSTEM_TIME AS OF CAST($${params.length + 1} AS TIMESTAMP WITH TIME ZONE) ${VALID} AS t${where}${order}`,
        [...params, s.asOf]);
    return this.read(on, `SELECT ${cols} FROM ${this.t(table)} ${VALID} AS t${where}${order}`, params);
  }

  private async read(on: Exec, text: string, params: (string | null)[], system = false): Promise<any[]> {
    try {
      const rows = await on.unsafe(text, params.map((p) => this.bind(on, p)) as any[]);
      return rows.map((r: any) => ({ ...r }));
    } catch (e) {
      // A table no record has carried reads as empty: no record of it stands at any commit.
      if (!system && /Table not found/.test(String((e as Error).message))) return [];
      throw new Unavailable(String((e as Error).message));
    }
  }

  async readKey(snap: Snapshot, table: Table, key: string): Promise<Found | null> {
    const rows = await this.at(snap, table, `*, ${VERSION} AS _version`, ` WHERE _id = $1`, [key]);
    return rows.length ? { record: fromRow(table, rows[0]), version: rows[0]._version } : null;
  }

  async readSet(snap: Snapshot, table: Table, where: Eq[]): Promise<Found[]> {
    const params = where.map((w) => cellOf(table, w.field, w.value));
    const cond = where.map((w, i) => `t.${this.col(table, w.field)} = $${i + 1}`).join(" AND ");
    // Read 5's order: by the commit that first wrote the record, then by key.
    const first = `(SELECT MIN(h._system_from) FROM ${this.t(table)} FOR ALL SYSTEM_TIME ${VALID} AS h WHERE h._id = t._id)`;
    const rows = await this.at(snap, table, `t.*, CAST(t._system_from AS VARCHAR) AS _version, ${first} AS _first`,
      cond ? ` WHERE ${cond}` : "", params, ` ORDER BY _first, t._id`);
    return rows.map((r) => ({ record: fromRow(table, r), version: r._version }));
  }

  /** The ASSERTs of one check (./proof/02 to 05), each labelled by its place, `check:<i>`, so a failure names the read. A version
   *  or an absent check is one. A set check of n members is asked in parts of PART members: the first ASSERT holds that the rows
   *  of the condition are n and that the rows which are one of its part at its version are as many as the part holds, each later
   *  one the second for its part (a set of none is the count alone). The members are distinct keys, so the rows are n and every
   *  member stands at its version exactly where one ASSERT naming all of them holds. XTDB 2.2.1 does not compile an ASSERT that
   *  names ~200 members (a list of that many tasks answered storage-failure); and a statement of its own for the count made the
   *  runs of the store's and the app's tests run the container out of heap (store/xtdb.sdd), so it rides in the first part's. */
  private check(c: Check, i: number): { text: string; params: (string | null)[] }[] {
    const n = this.t(c.table);
    if (c.kind === "absent") return [{ text: `ASSERT NOT EXISTS (SELECT 1 FROM ${n} WHERE _id = $1), 'check:${i}'`, params: [c.key] }];
    if (c.kind === "version")
      return [{ text: `ASSERT EXISTS (SELECT 1 FROM ${n} WHERE _id = $1 AND ${VERSION} = $2), 'check:${i}'`, params: [c.key, c.version] }];
    const where = c.where.map((w) => cellOf(c.table, w.field, w.value));
    const cond = c.where.map((w, j) => `${this.col(c.table, w.field)} = $${j + 1}`).join(" AND ") || "TRUE";
    const count = `(SELECT COUNT(*) FROM ${n} WHERE ${cond}) = ${c.members.length}`;
    if (!c.members.length) return [{ text: `ASSERT ${count}, 'check:${i}'`, params: where }];
    const out: { text: string; params: (string | null)[] }[] = [];
    for (let k = 0; k < c.members.length; k += PART) {
      const part = c.members.slice(k, k + PART);
      const params = [...where];
      const members = part.map((m) => {
        params.push(m.key, m.version);
        return `(_id = $${params.length - 1} AND ${VERSION} = $${params.length})`;
      });
      const stand = `(SELECT COUNT(*) FROM ${n} WHERE ${cond} AND (${members.join(" OR ")})) = ${part.length}`;
      out.push({ text: `ASSERT ${k ? stand : `${count} AND ${stand}`}, 'check:${i}'`, params });
    }
    return out;
  }

  private write(w: Write): { text: string; params: (string | null)[] } {
    if (w.kind === "append") {
      const n = this.t(w.journal);
      return { text: `INSERT INTO ${n} RECORDS {_id: $1, event: $2}`, params: [w.id, JSON.stringify(w.event)] };
    }
    const n = this.t(w.table);
    if (w.kind === "remove") return { text: `DELETE FROM ${n} WHERE _id = $1`, params: [w.key] };
    if (w.kind === "erase") return { text: `ERASE FROM ${n} WHERE _id = $1`, params: [w.key] };
    const row = toRow(w.table, w.record);
    const params: (string | null)[] = [];
    const fields = Object.entries(row).map(([c, v]) => {
      if (!NAME.test(c)) throw new StorageFailure(`not a column name: ${c}`);
      if (v === null) return `${c}: NULL`;
      // a string the wire cannot carry as written (a lone surrogate) is refused, never stored as another value
      if (typeof v === "string" && LONE.test(v)) throw new StorageFailure(`not well-formed text in ${c}`);
      params.push(v);
      return `${c}: $${params.length}`;
    });
    return { text: `INSERT INTO ${n} RECORDS {${fields.join(", ")}}`, params };
  }

  async commit(writes: Write[], checks: Check[]): Promise<Committed> {
    if (writes.length > MAX_WRITES) {
      console.error(`xtdb store: refused a commit of ${writes.length} writes (the bound is ${MAX_WRITES}); nothing was sent`);
      throw new StorageFailure(`a commit of ${writes.length} writes is over the bound of ${MAX_WRITES}`);
    }
    let c: postgres.ReservedSql;
    try {
      c = await this.sql.reserve();
    } catch (e) {
      throw new StorageFailure(String((e as Error).message));
    }
    let sent = false;
    try {
      await c.unsafe(`BEGIN READ WRITE`);
      for (const [i, k] of checks.entries())
        for (const s of this.check(k, i)) await c.unsafe(s.text, s.params.map((p) => this.bind(c, p)) as any[]);
      for (const w of writes) { const s = this.write(w); await c.unsafe(s.text, s.params.map((p) => this.bind(c, p)) as any[]); }
      sent = true;
      await c.unsafe(`COMMIT`);
      const [tx] = await c.unsafe(`SHOW LATEST_SUBMITTED_TX`);
      if (!tx || tx.committed !== true) throw new StorageFailure(`the commit did not commit: ${tx?.error ?? "no answer"}`);
      if (typeof tx.await_token !== "string" || !TOKEN.test(tx.await_token)) throw new StorageFailure(`no await token for commit ${tx.tx_id}`);
      return { position: Number(tx.tx_id), token: tx.await_token };
    } catch (e) {
      const err = e as any;
      // the connection goes back to the pool outside any transaction, whatever failed
      await c.unsafe(`ROLLBACK`).catch(() => {});
      if (err instanceof StorageFailure) throw err;
      if (err?.code === "P0004") throw new Conflict(String(err.message));
      // A connection lost once COMMIT was sent may or may not have committed (Error model 1).
      if (sent && LOST.test(`${err?.code ?? ""} ${err?.message ?? ""}`)) throw new NoAnswer(String(err.message));
      throw new StorageFailure(String(err?.message ?? err));
    } finally {
      c.release();
    }
  }

  async history(table: Table, key: string): Promise<Version[]> {
    // Every system-time version, read at the end of valid time: each version as its commit wrote it. A version whose
    // commit took the record out reads as no row; the gap between two rows' system times shows it.
    const rows = await this.read(this.sql, `SELECT *, ${VERSION} AS _version, CAST(_system_to AS VARCHAR) AS _until FROM ${this.t(table)} ` +
      `FOR ALL SYSTEM_TIME ${VALID} WHERE _id = $1 ORDER BY _system_from`, [key]);
    const out: Version[] = [];
    for (const [i, r] of rows.entries()) {
      out.push({ record: fromRow(table, r), version: r._version });
      const next = rows[i + 1];
      if (r._until && (!next || next._version !== r._until)) out.push({ record: null, version: r._until });
    }
    return out;
  }

  async positions(): Promise<number[]> {
    const rows = await this.read(this.sql, `SELECT _id FROM xt.txs ${VALID} WHERE committed = true ORDER BY _id`, [], true);
    return rows.map((r) => Number(r._id));
  }

  async close(): Promise<void> {
    await this.sql.end();
  }
}
