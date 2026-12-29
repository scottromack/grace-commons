// ai-built: the store contract (store.sdd), written once for every atom: what a store reads, writes and checks,
// and the errors it answers. Every atom's table and read plans are generated (tools/grace/lower_store.py); this
// file and the stores under it are not. Execution Contract, The Database contract: Database 1 to 8, Order 1 and 2,
// Read 1 to 7 (assets/design/database-layer.md).

/** A column of an atom's table, one per field of its record (Execution Contract, Data layer contract). */
export type Column = { field: string; column: string; kind: "text" | "optional" | "member" | "int" | "bytes" | "pairs"; members?: string[] };

/** An atom's table: one per record type; `key` is the field that identifies a record, or the fields, in order,
 *  where the atom identifies a record by several (Ordering's entry: list id and item id). A key of several fields
 *  has no column of its own: the store keeps its key text (keyOf) as the row's id. */
export type Table = { name: string; record: string; key: string | string[]; columns: Column[] };

/** Where a read's condition takes its value: an input of the call, a member of a union, a field of a record
 *  another read of the same call found, a value the app supplies at the seam, or a runtime piece applied to an input
 *  (Profile's normalized email, `rt.normalizeEmail(email)`), the value the generated code compares with. */
export type Source = { input: string } | { member: string } | { read: string; field: string } | { seam: string }
  | { rt: string; input: string };
/** `table` names another table of the atom by its record (Atom.tables); none reads the atom's own. */
export type ReadSpec = { name: string; kind: "key" | "set"; where: { field: string; from: Source }[]; after?: string[]; table?: string;
  /** A set read made once for each record the named set read found, its `{ read, field }` conditions taken from
   *  that record (Ordering's Remove Item Everywhere reads each list a taken entry stood in). */
  each?: string };
/** The reads one action makes, generated from the atom (lower_store.py). */
export type Plan = { inputs: string[]; reads: ReadSpec[];
  /** the values the app supplies at the seam that the action takes and no read's condition names (Actor Identity's
   *  registry answer), by the generated Read's field names */
  seam?: string[] };

/** A record as the generated code holds it: optional fields `{tag: "given", value}` or `{tag: "none"}`, a union
 *  member `{tag}`. */
export type Rec = Record<string, any>;
/** A condition of a set read: the field EQUALS the value, given as the generated code holds it. */
export type Eq = { field: string; value: any };
/** A record as one read found it, and its version: what the commit checks it is still. */
export type Found = { record: Rec; version: string };

/** A named moment of the database: every read of one call is made at one (Database 2). */
export interface Snapshot { readonly name: string }

/** What a commit checks still holds, one per read the call made (Database 2). */
export type Check =
  | { kind: "version"; table: Table; key: string; version: string }
  | { kind: "absent"; table: Table; key: string }
  | { kind: "set"; table: Table; where: Eq[]; members: { key: string; version: string }[] };

/** What a commit writes. `remove` takes a record out (a new version saying it is gone; earlier versions stay
 *  readable, Database 5); `erase` removes every version, and only an action a specification declares calls it
 *  (Database 4, Database 5). `append` is a journal record a stand-in table keeps, for an atom's own generated tests run alone (`run`); an app
 *  action's journal records are Event Log's own events (`runApp`). */
export type Write =
  | { kind: "put"; table: Table; record: Rec }
  | { kind: "remove"; table: Table; key: string }
  | { kind: "erase"; table: Table; key: string }
  | { kind: "append"; journal: string; id: string; event: Rec };

/** A commit's position in the one order every reader reads (Order 1), which only increases, and its token: handed to
 *  a reader on another connection than the commit's (a page's next read, through the reply), it makes that reader's
 *  snapshot at or after this commit (Database 3). */
export type Committed = { position: number; token: string };

/** A version of a record as it stood at the commit that wrote it (Database 5); `record` is null where that commit
 *  took the record out. */
export type Version = { record: Rec | null; version: string };

/** A read the database did not answer (Read 1): the call answers state-unavailable and writes nothing (Read 3). */
export class Unavailable extends Error { readonly name = "Unavailable"; }
/** A check that no longer holds: another commit came between the read and this commit (Database 2). */
export class Conflict extends Error {
  readonly name = "Conflict";
  constructor(readonly check: string) { super(`a check no longer holds: ${check}`); }
}
/** A commit the database refused: none of its writes is visible (Database 1, Database 3). */
export class StorageFailure extends Error { readonly name = "StorageFailure"; }
/** A commit whose answer never came: it may or may not have committed (Execution Contract Error model 1). */
export class NoAnswer extends Error { readonly name = "NoAnswer"; }

/** The store contract (store.sdd). Two stores keep it: memory.ts and xtdb.ts, held to store.test.ts. */
export interface Store {
  /** Make the table exist, with no record in any version (a table is declared before its first action). */
  declare(table: Table): Promise<void>;
  /** Name the current moment, at or after every commit this store has acknowledged (Database 2, Database 3). */
  snapshot(): Promise<Snapshot>;
  /** Make a call's reads at one snapshot: `reads` is handed it and every read it makes is at that one moment; the
   *  snapshot holds only while `reads` runs (Database 2), and is at or after the commit whose token `after` is, where
   *  one is handed (Database 3). Throws Unavailable where the database does not answer. */
  reading<T>(reads: (snap: Snapshot) => Promise<T>, after?: string): Promise<T>;
  /** Name the moment of a past commit, to read the state as it stood there (Database 8). */
  snapshotAt(position: number): Promise<Snapshot>;
  /** The record with this key at the snapshot, and its version, or null where none stands. */
  readKey(snap: Snapshot, table: Table, key: string): Promise<Found | null>;
  /** Every record at the snapshot whose fields EQUAL the conditions, the whole match with no cap (Read 6), in one
   *  order: by the commit that first wrote the record, then by key (Read 5). No condition answers every record. */
  readSet(snap: Snapshot, table: Table, where: Eq[]): Promise<Found[]>;
  /** Commit the writes, all or none (Database 1), only where every check still holds (Database 2); answers the
   *  commit's position (Order 1) once it is kept (Database 3). Throws Conflict, StorageFailure or NoAnswer. */
  commit(writes: Write[], checks: Check[]): Promise<Committed>;
  /** Every version of the record, oldest first, each as its commit wrote it (Database 5). */
  history(table: Table, key: string): Promise<Version[]>;
  /** Every commit's position, in the one order (Order 1). */
  positions(): Promise<number[]>;
  close(): Promise<void>;
}

// ---- the record and its row: one column per field (Data layer contract) ------------------------------------
export type Row = Record<string, string | null>;

export function toRow(table: Table, rec: Rec): Row {
  const row: Row = {};
  for (const c of table.columns) {
    const v = rec[c.field];
    if (c.kind === "text") row[c.column] = v == null ? null : String(v);
    else if (c.kind === "optional") row[c.column] = v && v.tag === "given" ? String(v.value) : null;
    else if (c.kind === "int") row[c.column] = v == null ? null : String(v);
    else if (c.kind === "bytes") row[c.column] = v == null ? null : hexOf(v);
    else if (c.kind === "pairs") row[c.column] = JSON.stringify(v ?? []);
    else row[c.column] = v && typeof v === "object" ? v.tag : v ?? null;
  }
  if (Array.isArray(table.key)) row._id = keyOf(table, rec); // a key of several fields: its key text is the id
  return row;
}

export function fromRow(table: Table, row: Record<string, any>): Rec {
  const rec: Rec = {};
  for (const c of table.columns) {
    const v = row[c.column] ?? null;
    if (c.kind === "text") rec[c.field] = v;
    else if (c.kind === "optional") rec[c.field] = v == null ? { tag: "none" } : { tag: "given", value: v };
    else if (c.kind === "int") rec[c.field] = v == null ? null : Number(v);
    // a list of pairs (Deletion Record's key values) as its JSON text; a row written before the column was declared
    // carries none, which reads as the empty list, as the call that wrote it supplied none
    else if (c.kind === "bytes") rec[c.field] = v == null ? null : bytesOf(v);
    else if (c.kind === "pairs") rec[c.field] = v == null || v === "" ? [] : JSON.parse(v);
    else rec[c.field] = { tag: v };
  }
  return rec;
}

/** A condition's value as its column holds it. */
export function cellOf(table: Table, field: string, value: any): string | null {
  const c = table.columns.find((x) => x.field === field);
  if (!c) throw new Error(`no column for the field ${field} of ${table.name}`);
  return toRow({ ...table, columns: [c] }, { [field]: value })[c.column];
}

/** A byte sequence as text: two lowercase hex digits a byte, so equal text is equal bytes, byte for byte. */
const hexOf = (b: ArrayLike<number>): string => Array.from(b, (x) => x.toString(16).padStart(2, "0")).join("");
const bytesOf = (h: string): number[] => Array.from({ length: h.length / 2 }, (_, i) => parseInt(h.slice(2 * i, 2 * i + 2), 16));

/** A record's key as its key column holds it (a byte sequence as its hex, so two equal byte sequences share one key). */
export const keyOf = (table: Table, rec: Rec): string => {
  // a key of several fields: the JSON text of each field's text, in the key's order, so two records share a key text
  // exactly when they share every field of the key (store/proof/10-key-of-parts.test.ts)
  if (Array.isArray(table.key)) return JSON.stringify(table.key.map((k) => String(rec[k] ?? "")));
  const c = table.columns.find((x) => x.field === table.key);
  return c && c.kind === "bytes" ? hexOf(rec[table.key]) : String(rec[table.key]);
};
