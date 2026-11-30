// ai-built: the XTDB store (xtdb.sdd), the store contract on XTDB 2.2.1 over its Postgres wire port, with the
// statements proved in ./proof/ (rounds/escalations.md, 2026-11-30, step 1 of the unit). XTDB keeps every version
// by nature (Database 5) and runs write transactions one at a time in one order (Order 1), so the store reads at a
// named snapshot, the runner decides, and the commit carries one ASSERT per read: what was read is still there.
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
  /** A client to share, so many instances use one pool of connections. */
  sql?: postgres.Sql;
};

const NAME = /^[a-z_][a-z0-9_]*$/;
const TOKEN = /^[A-Za-z0-9+/=_-]+$/;
const VERSION = "CAST(_system_from AS VARCHAR)";
/** A connection that broke: the database's answer never reached us. */
const LOST = /CONNECTION_(CLOSED|ENDED|DESTROYED)|ECONNRESET|EPIPE|ETIMEDOUT|ECONNREFUSED/;

type XSnap = Snapshot & ({ token: string } | { asOf: string });

export const connect = (o: { host?: string; port?: number } = {}): postgres.Sql =>
  postgres({ host: o.host ?? "127.0.0.1", port: o.port ?? 5432, database: "xtdb", fetch_types: false, prepare: false,
             onnotice: () => {}, max: 8, connect_timeout: 5, idle_timeout: 2 });

export class XtdbStore implements Store {
  readonly sql: postgres.Sql;
  private readonly own: boolean;
  private readonly prefix: string;
  /** The await token of the latest commit this store acknowledged: a later snapshot is at or after it. */
  private await: { position: number; token: string } | null = null;

  constructor(o: XtdbOptions = {}) {
    this.own = !o.sql;
    this.sql = o.sql ?? connect(o);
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
  private bind(s: any, v: string | null) {
    return v === null ? null : s.typed(v, 25);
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

  async snapshot(): Promise<Snapshot> {
    try {
      const c = await this.sql.reserve();
      try {
        if (this.await) await c.unsafe(`SET AWAIT_TOKEN = '${this.await.token}'`);
        const [{ snapshot_token: token }] = await c.unsafe(`SHOW SNAPSHOT_TOKEN`);
        if (!TOKEN.test(token)) throw new Error(`an unexpected snapshot token ${token}`);
        return { name: token, token } as XSnap;
      } finally {
        c.release();
      }
    } catch (e) {
      throw new Unavailable(String((e as Error).message));
    }
  }

  async snapshotAt(position: number): Promise<Snapshot> {
    if (!Number.isSafeInteger(position)) throw new Unavailable(`not a commit position: ${position}`);
    const rows = await this.read(`SELECT CAST(system_time AS VARCHAR) AS t FROM xt.txs WHERE _id = ${position} AND committed = true`, [], true);
    if (!rows.length) throw new Unavailable(`no commit at ${position}`);
    const asOf = String(rows[0].t).replace(/\[UTC\]$/, "");
    return { name: `asof:${asOf}`, asOf } as XSnap;
  }

  /** A read at a snapshot: a token reads by SETTING, a past commit by FOR SYSTEM_TIME AS OF. */
  private async at(snap: Snapshot, table: Table, cols: string, where: string, params: (string | null)[], order = "") {
    const s = snap as XSnap;
    if ("token" in s) {
      if (!TOKEN.test(s.token)) throw new Unavailable("not a snapshot token");
      return this.read(`SETTING SNAPSHOT_TOKEN = '${s.token}' SELECT ${cols} FROM ${this.t(table)} AS t${where}${order}`, params);
    }
    return this.read(`SELECT ${cols} FROM ${this.t(table)} FOR SYSTEM_TIME AS OF CAST($${params.length + 1} AS TIMESTAMP WITH TIME ZONE) AS t${where}${order}`,
      [...params, s.asOf]);
  }

  private async read(text: string, params: (string | null)[], system = false): Promise<any[]> {
    try {
      const rows = await this.sql.unsafe(text, params.map((p) => this.bind(this.sql, p)) as any[]);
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
    const first = `(SELECT MIN(h._system_from) FROM ${this.t(table)} FOR ALL SYSTEM_TIME AS h WHERE h._id = t._id)`;
    const rows = await this.at(snap, table, `t.*, CAST(t._system_from AS VARCHAR) AS _version, ${first} AS _first`,
      cond ? ` WHERE ${cond}` : "", params, ` ORDER BY _first, t._id`);
    return rows.map((r) => ({ record: fromRow(table, r), version: r._version }));
  }

  /** One ASSERT per check (./proof/02 to 04), labelled by its place so a failure names it. */
  private check(c: Check, i: number): { text: string; params: (string | null)[] } {
    const n = this.t(c.table);
    if (c.kind === "absent") return { text: `ASSERT NOT EXISTS (SELECT 1 FROM ${n} WHERE _id = $1), 'check:${i}'`, params: [c.key] };
    if (c.kind === "version")
      return { text: `ASSERT EXISTS (SELECT 1 FROM ${n} WHERE _id = $1 AND ${VERSION} = $2), 'check:${i}'`, params: [c.key, c.version] };
    const params = c.where.map((w) => cellOf(c.table, w.field, w.value));
    const cond = c.where.map((w, j) => `${this.col(c.table, w.field)} = $${j + 1}`).join(" AND ") || "TRUE";
    const members = c.members.map((m) => {
      params.push(m.key, m.version);
      return `(_id = $${params.length - 1} AND ${VERSION} = $${params.length})`;
    });
    return {
      text: `ASSERT (SELECT COUNT(*) FROM ${n} WHERE ${cond}) = ${c.members.length} AND NOT EXISTS (SELECT 1 FROM ${n} ` +
            `WHERE ${cond} AND NOT (${members.join(" OR ") || "FALSE"})), 'check:${i}'`,
      params,
    };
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
      params.push(v);
      return `${c}: $${params.length}`;
    });
    return { text: `INSERT INTO ${n} RECORDS {${fields.join(", ")}}`, params };
  }

  async commit(writes: Write[], checks: Check[]): Promise<Committed> {
    let c: postgres.ReservedSql;
    try {
      c = await this.sql.reserve();
    } catch (e) {
      throw new StorageFailure(String((e as Error).message));
    }
    let sent = false;
    try {
      await c.unsafe(`BEGIN READ WRITE`);
      for (const [i, k] of checks.entries()) { const s = this.check(k, i); await c.unsafe(s.text, s.params.map((p) => this.bind(c, p)) as any[]); }
      for (const w of writes) { const s = this.write(w); await c.unsafe(s.text, s.params.map((p) => this.bind(c, p)) as any[]); }
      sent = true;
      await c.unsafe(`COMMIT`);
      const [tx] = await c.unsafe(`SHOW LATEST_SUBMITTED_TX`);
      if (!tx || tx.committed !== true) throw new StorageFailure(`the commit did not commit: ${tx?.error ?? "no answer"}`);
      const position = Number(tx.tx_id);
      if (!this.await || position > this.await.position) this.await = { position, token: tx.await_token };
      return { position };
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
    // Every system-time version, read at the valid time now: each version as its commit wrote it. A version whose
    // commit took the record out reads as no row; the gap between two rows' system times shows it.
    const rows = await this.read(`SELECT *, ${VERSION} AS _version, CAST(_system_to AS VARCHAR) AS _until FROM ${this.t(table)} ` +
      `FOR ALL SYSTEM_TIME WHERE _id = $1 ORDER BY _system_from`, [key]);
    const out: Version[] = [];
    for (const [i, r] of rows.entries()) {
      out.push({ record: fromRow(table, r), version: r._version });
      const next = rows[i + 1];
      if (r._until && (!next || next._version !== r._until)) out.push({ record: null, version: r._until });
    }
    return out;
  }

  async positions(): Promise<number[]> {
    const rows = await this.read(`SELECT _id FROM xt.txs WHERE committed = true ORDER BY _id`, [], true);
    return rows.map((r) => Number(r._id));
  }

  async close(): Promise<void> {
    if (this.own) await this.sql.end();
  }
}
