// ai-built: the memory store (memory.sdd), the store contract kept in one process's memory, for the fast rule tests.
// Each commit takes the next position; a record keeps every version, each stamped with the position of the commit
// that wrote it, so a snapshot is a position and a version is a position too.
import {
  Conflict, StorageFailure, Unavailable, cellOf, fromRow, toRow,
  type Check, type Committed, type Eq, type Found, type Rec, type Row, type Snapshot, type Store, type Table,
  type Version, type Write,
  keyOf,
} from "./store.js";

type Entry = { position: number; row: Row | null };
/** What the store keeps: every table's versions and the journal. A store reopened over the same image keeps what
 *  was committed (Database 3, as far as one process's memory can). */
export type Image = { position: number; tables: Map<string, Map<string, Entry[]>>; journals: Map<string, Map<string, Rec>> };
export const newImage = (): Image => ({ position: 0, tables: new Map(), journals: new Map() });

type MemSnap = Snapshot & { position: number };

export class MemoryStore implements Store {
  /** Set by a test to make the next reads fail, as a database that does not answer (Read 1). */
  failReads = false;
  constructor(readonly image: Image = newImage()) {}

  async declare(table: Table): Promise<void> {
    if (!this.image.tables.has(table.name)) this.image.tables.set(table.name, new Map());
  }

  async snapshot(): Promise<Snapshot> {
    this.reachable();
    const position = this.image.position;
    return { name: `m${position}`, position } as MemSnap;
  }

  /** One image answers every handle, so every snapshot is after every commit and a token waits for nothing. */
  async reading<T>(reads: (snap: Snapshot) => Promise<T>, _after?: string): Promise<T> {
    return reads(await this.snapshot());
  }

  async snapshotAt(position: number): Promise<Snapshot> {
    this.reachable();
    if (!Number.isInteger(position) || position < 0 || position > this.image.position) throw new Unavailable(`no commit at ${position}`);
    return { name: `m${position}`, position } as MemSnap;
  }

  async readKey(snap: Snapshot, table: Table, key: string): Promise<Found | null> {
    this.reachable();
    const e = this.at((snap as MemSnap).position, this.image.tables.get(table.name)?.get(key));
    return e && e.row ? { record: fromRow(table, e.row), version: String(e.position) } : null;
  }

  async readSet(snap: Snapshot, table: Table, where: Eq[]): Promise<Found[]> {
    this.reachable();
    const p = (snap as MemSnap).position;
    const cells = where.map((w) => [table.columns.find((c) => c.field === w.field)!.column, cellOf(table, w.field, w.value)] as const);
    const out: { found: Found; first: number; key: string }[] = [];
    for (const [key, entries] of this.image.tables.get(table.name) ?? []) {
      const e = this.at(p, entries);
      if (!e || !e.row || !cells.every(([c, v]) => e.row![c] === v)) continue;
      out.push({ found: { record: fromRow(table, e.row), version: String(e.position) }, first: this.first(p, entries), key });
    }
    out.sort((a, b) => a.first - b.first || (a.key < b.key ? -1 : a.key > b.key ? 1 : 0));
    return out.map((x) => x.found);
  }

  async commit(writes: Write[], checks: Check[]): Promise<Committed> {
    // One synchronous block: no other commit can come between the checks and the writes (Order 1, Database 2).
    const now = this.image.position;
    for (const [i, c] of checks.entries()) if (!this.holds(now, c)) throw new Conflict(`check:${i}`);
    for (const w of writes) {
      if (w.kind === "put" && [w.table.key].flat().some((k) => w.record[k] == null))
        throw new StorageFailure(`a record with no ${[w.table.key].flat().join(" and ")}`);
      if (w.kind === "append" && !w.id) throw new StorageFailure("a journal record with no id");
    }
    const position = now + 1;
    const staged = new Map<string, Map<string, Entry[]>>();
    const tableOf = (name: string) => {
      if (!staged.has(name)) staged.set(name, new Map(this.image.tables.get(name) ?? []));
      return staged.get(name)!;
    };
    const journals = new Map<string, Map<string, Rec>>();
    for (const w of writes) {
      if (w.kind === "append") {
        const j = journals.get(w.journal) ?? new Map(this.image.journals.get(w.journal) ?? []);
        if (j.has(w.id)) throw new StorageFailure(`journal record ${w.id} already stands`);
        j.set(w.id, w.event);
        journals.set(w.journal, j);
        continue;
      }
      const t = tableOf(w.table.name);
      const key = w.kind === "put" ? keyOf(w.table, w.record) : w.key;
      const entries = [...(t.get(key) ?? [])].filter((e) => e.position !== position);
      if (w.kind === "erase") { t.delete(key); continue; }
      entries.push({ position, row: w.kind === "put" ? toRow(w.table, w.record) : null });
      t.set(key, entries);
    }
    for (const [name, t] of staged) this.image.tables.set(name, t);
    for (const [name, j] of journals) this.image.journals.set(name, j);
    this.image.position = position;
    return { position, token: String(position) };
  }

  async history(table: Table, key: string): Promise<Version[]> {
    this.reachable();
    return (this.image.tables.get(table.name)?.get(key) ?? []).map((e) => ({
      record: e.row ? fromRow(table, e.row) : null, version: String(e.position) }));
  }

  async positions(): Promise<number[]> {
    this.reachable();
    return Array.from({ length: this.image.position }, (_, i) => i + 1);
  }

  /** The journal records a stand-in journal keeps, for an atom's own generated tests run alone (`run`). */
  journal(name: string): Rec[] {
    return [...(this.image.journals.get(name)?.values() ?? [])];
  }

  async close(): Promise<void> {}

  private reachable() {
    if (this.failReads) throw new Unavailable("the memory store is set to answer no read");
  }
  private at(p: number, entries?: Entry[]): Entry | undefined {
    let found: Entry | undefined;
    for (const e of entries ?? []) if (e.position <= p) found = e;
    return found;
  }
  /** The position of the commit that first wrote the record standing at p (after it was last taken out). */
  private first(p: number, entries: Entry[]): number {
    let first = 0;
    for (const e of entries) {
      if (e.position > p) break;
      if (e.row === null) first = 0;
      else if (!first) first = e.position;
    }
    return first;
  }
  private holds(p: number, c: Check): boolean {
    const t = this.image.tables.get(c.table.name);
    const cur = (key: string) => this.at(p, t?.get(key));
    if (c.kind === "absent") { const e = cur(c.key); return !e || !e.row; }
    if (c.kind === "version") { const e = cur(c.key); return !!e && !!e.row && String(e.position) === c.version; }
    const cells = c.where.map((w) => [c.table.columns.find((x) => x.field === w.field)!.column, cellOf(c.table, w.field, w.value)] as const);
    const now = new Map<string, string>();
    for (const [key, entries] of t ?? []) {
      const e = this.at(p, entries);
      if (e && e.row && cells.every(([col, v]) => e.row![col] === v)) now.set(key, String(e.position));
    }
    return now.size === c.members.length && c.members.every((m) => now.get(m.key) === m.version);
  }
}
