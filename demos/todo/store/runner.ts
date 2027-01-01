// ai-built: the runner (runner.sdd), one small machine every action of every atom runs through: read at one named
// snapshot, decide with the generated pure function, commit its writes with one check per read, all or none
// (assets/design/database-layer.md, *Rules of the runner*).
import { randomUUID } from "node:crypto";
import {
  Conflict, NoAnswer, StorageFailure, Unavailable, keyOf,
  type Check, type Eq, type Found, type Plan, type Rec, type ReadSpec, type Snapshot, type Store, type Table, type Write,
} from "./store.js";

/** What an atom hands the runner: its generated service, table and read plans, and the runtime pieces. The table
 *  names the fields of the generated Read: the clock reading, the allocated id and the records read. */
export type Atom = {
  service: Record<string, (...a: any[]) => any>;
  table: Table & { read: { now: string; allocated?: string; allocatedMore?: string[]; records: string } };
  plans: Record<string, Plan>;
  rt: unknown;
  /** The journal table a stand-in keeps the records in when the atom's own generated tests run it alone (`run`): an app
   *  action does not use it. */
  journal?: string;
  /** Where the atom's journal need is served in an app action (`runApp`): Event Log's atom, and the stream the app
   *  supplies at the seam on every append of the need (Bonds journal 8, Event Log Term supplied stream). An `append`
   *  write of the atom is one call of Event Log's `append`; an atom with no stream has no journal need. */
  stream?: { log: Atom; name: string };
  /** The atom's other tables, by the tag the generated Write gives a row of it (Event Log's one row per stream,
   *  `eventLogStream`): a read names its table by that tag, the generated Read holds each table's records under its
   *  own `read.records`, and a write so tagged stands as given in that table. One commit spans them all
   *  (Database 1). */
  tables?: Record<string, Table & { read: { records: string } }>;
};

/** What a call answers: the generated function's own Either, a failed read (Read 1), a failed commit (Read 4),
 *  or no answer at all (Error model 1). */
export type Outcome =
  | { tag: "right"; value: { answer: any; writes: any[] } }
  | { tag: "left"; value: { tag: string } }
  | { tag: "noAnswer" };

export type Deps = {
  /** The clock and the id source, each read once per call and handed in (the pipeline's injection rule). */
  clock: () => string;
  id: () => string;
  /** Tries before a call whose checks keep failing answers storage-failure. Five by default. */
  tries?: number;
  /** Called between the decision and the commit: tests use it to make another call commit in between. */
  beforeCommit?: (attempt: number) => Promise<void>;
  /** Values the app supplies at the seam for this call (Event Log's supplied stream), by the Read's field name: handed
   *  to the generated function, and a read's condition may take one (`{ seam: <name> }`). */
  seam?: Record<string, unknown>;
};

const refusal = (tag: string): Outcome => ({ tag: "left", value: { tag } });
export const STATE_UNAVAILABLE = "stateUnavailable";
export const STORAGE_FAILURE = "storageFailure";

/** The service function for a plan's name: Hydra writes a reserved word with a trailing underscore. */
const fnOf = (atom: Atom, action: string) => atom.service[action] ?? atom.service[action + "_"];

export async function run(store: Store, atom: Atom, deps: Deps, action: string, args: unknown[]): Promise<Outcome> {
  const plan = atom.plans[action];
  const fn = fnOf(atom, action);
  if (!plan || !fn) throw new Error(`no action ${action} in the atom`);
  const id = deps.id();
  const more = (atom.table.read.allocatedMore ?? []).map(() => deps.id());
  const tries = deps.tries ?? 5;
  for (let attempt = 1; attempt <= tries; attempt++) {
    // 1. Read, at one moment of the database.
    let read: { records: Rec[]; checks: Check[] };
    try {
      read = await readPlan(store, atom.table, plan, args, atom.tables, deps.seam, atom.rt);
    } catch (e) {
      if (e instanceof Unavailable) return refusal(STATE_UNAVAILABLE); // Read 1, Read 3: nothing is written
      throw e;
    }
    // 2. Decide: the generated function, on what was read and what was handed in, at a clock reading of this try taken
    // after its read (Logic confinement 3: the clock at the top of Step 2; a retry reads the clock again as it reads the
    // database again, Logic confinement 20), so a grant that lands between a reading and the snapshot is never stamped
    // after the call that revokes it. Logic confinement 20 places a read-only action's reading before its read; a plan
    // says nothing of whether its action writes, so the reading is after the read for every action (left.md).
    const now = deps.clock();
    // an atom whose key no host allocates (a key of several fields, each an input) has no allocated id in its Read
    const inj = { ...deps.seam, [atom.table.read.now]: now,
                  ...(atom.table.read.allocated ? { [atom.table.read.allocated]: id } : {}),
                  // a field the host allocates beside the key (Session's session id): each its own fresh value
                  ...Object.fromEntries((atom.table.read.allocatedMore ?? []).map((n, i) => [n, more[i]])),
                  [atom.table.read.records]: read.records, ...read.others };
    const out = fn(atom.rt, inj, ...args);
    if (out.tag !== "right") return out; // Read 4: a refusal never reaches commit
    const writes = toWrites(atom, out.value.writes);
    if (!writes.length) return out; // nothing to commit: the answer stands on the snapshot it was decided on
    // 3. Commit, all or none, only where what was read is still there.
    if (deps.beforeCommit) await deps.beforeCommit(attempt);
    try {
      await store.commit(writes, read.checks);
      return out;
    } catch (e) {
      if (e instanceof Conflict) continue; // Database 2: read again and decide again, never overwrite
      if (e instanceof NoAnswer) return { tag: "noAnswer" }; // Error model 1: no answer it cannot stand behind
      if (e instanceof StorageFailure) return refusal(STORAGE_FAILURE); // Database 1, 3: nothing is visible
      throw e;
    }
  }
  return refusal(STORAGE_FAILURE); // the checks failed every try
}

/** The questions an app action has put to the store, each with its answer (see readAt). */
type Asked = Map<string, Promise<unknown>>;
function once<T>(asked: Asked | undefined, name: unknown[], ask: () => Promise<T>): Promise<T> {
  if (!asked) return ask();
  const k = JSON.stringify(name);
  if (!asked.has(k)) asked.set(k, ask());
  return asked.get(k) as Promise<T>;
}

/** What a commit sends (Database 1, Database 5): each row's last write and each check once. A put or a remove is left out
 *  where a later write of the same commit names the same row (the table's name and keyOf); an erase always stays, and so
 *  does an append; the order of what stays is the order it was in. No reader can tell: the writes of one commit are seen
 *  together, and a row's version is the record as its commit left it. Two checks are the same where the kind, the table, the
 *  key, the version, the condition and the members are: all of an action's reads are at one snapshot, so the same question
 *  has the same answer. */
export function sentOnce(writes: Write[], checks: Check[]): { writes: Write[]; checks: Check[] } {
  const row = (w: Write) => w.kind === "append" ? null : `${w.table.name}\u0000${w.kind === "put" ? keyOf(w.table, w.record) : w.key}`;
  const last = new Map<string, number>();
  writes.forEach((w, i) => { const r = row(w); if (r !== null) last.set(r, i); });
  const seen = new Set<string>();
  return {
    writes: writes.filter((w, i) => w.kind === "append" || w.kind === "erase" || last.get(row(w)!) === i),
    checks: checks.filter((c) => {
      const k = JSON.stringify(c.kind === "set" ? [c.kind, c.table.name, c.where, c.members]
        : c.kind === "version" ? [c.kind, c.table.name, c.key, c.version] : [c.kind, c.table.name, c.key]);
      return seen.has(k) ? false : (seen.add(k), true);
    }),
  };
}

/** Make the reads a plan names, at one snapshot, in the plan's order; a read that depends on a record another read
 *  did not find is not made (its condition names nothing). Answers the records, each once, and a check per read. */
export async function readPlan(store: Store, table: Table, plan: Plan, args: unknown[],
                               tables?: Atom["tables"], seam?: Record<string, unknown>, rt?: unknown) {
  return store.reading((snap) => readAt(store, snap, table, plan, args, tables, seam, rt));
}

async function readAt(store: Store, snap: Snapshot, main: Table, plan: Plan, args: unknown[],
                      tables: Atom["tables"] = {}, seam: Record<string, unknown> = {}, rt: unknown = {}, asked?: Asked) {
  // an app action's reads are all at one snapshot, so a question it has asked has the same answer: the table and the key, or
  // the table and the condition, name it, and the store is not asked again (`asked` is the action's, handed in by runApp)
  const readKey = (t: Table, key: string) => once(asked, ["key", t.name, key], () => store.readKey(snap, t, key));
  const readSet = (t: Table, where: Eq[]) => once(asked, ["set", t.name, where], () => store.readSet(snap, t, where));
  const input = Object.fromEntries(plan.inputs.map((n, i) => [n, args[i]]));
  const found = new Map<string, Found | null>();
  const sets = new Map<string, Found[]>();
  const checks: Check[] = [];
  const byTable = new Map<string, Map<string, Rec>>();
  for (const r of plan.reads) {
    if (r.each) {
      // one set read for each record the named set read found, each distinct condition read once
      const table = r.table ? tables[r.table] : main;
      if (!table) throw new Error(`a read of a table the atom has not: ${r.table}`);
      if (!byTable.has(table.name)) byTable.set(table.name, new Map());
      const records = byTable.get(table.name)!;
      const seen = new Set<string>();
      const all: Found[] = [];
      for (const each of sets.get(r.each) ?? []) {
        const where = conditions(r, input, found, seam, each, rt);
        if (!where || seen.has(JSON.stringify(where))) continue;
        seen.add(JSON.stringify(where));
        const fs = await readSet(table, where);
        checks.push({ kind: "set", table, where, members: fs.map((f) => ({ key: keyOf(table, f.record), version: f.version })) });
        for (const f of fs) { records.set(keyOf(table, f.record), f.record); all.push(f); }
      }
      sets.set(r.name, all);
      continue;
    }
    const where = conditions(r, input, found, seam, undefined, rt);
    if (!where) continue;
    const table = r.table ? tables[r.table] : main;
    if (!table) throw new Error(`a read of a table the atom has not: ${r.table}`);
    if (!byTable.has(table.name)) byTable.set(table.name, new Map());
    const records = byTable.get(table.name)!;
    if (r.kind === "key") {
      // the key from every key condition (one, or each field of a key of several fields)
      const key = keyOf(table, Object.fromEntries(where.map((w) => [w.field, w.value ?? ""])));
      const f = await readKey(table, key);
      found.set(r.name, f);
      checks.push(f ? { kind: "version", table, key, version: f.version } : { kind: "absent", table, key });
      if (f) records.set(keyOf(table, f.record), f.record);
    } else {
      const fs = await readSet(table, where);
      sets.set(r.name, fs);
      checks.push({ kind: "set", table, where, members: fs.map((f) => ({ key: keyOf(table, f.record), version: f.version })) });
      for (const f of fs) records.set(keyOf(table, f.record), f.record);
    }
  }
  const others = Object.fromEntries(Object.values(tables).map((t) => [t.read.records, [...(byTable.get(t.name)?.values() ?? [])]]));
  return { records: [...(byTable.get(main.name)?.values() ?? [])], others, checks };
}

function conditions(r: ReadSpec, input: Record<string, unknown>, found: Map<string, Found | null>,
                    seam: Record<string, unknown>, each?: Found, rt: unknown = {}): Eq[] | null {
  const out: Eq[] = [];
  for (const c of r.where) {
    const f = c.from;
    if ("rt" in f) out.push({ field: c.field, value: (rt as Record<string, (x: unknown) => unknown>)[f.rt](input[f.input]) });
    else if ("input" in f) out.push({ field: c.field, value: input[f.input] ?? "" });
    else if ("seam" in f) out.push({ field: c.field, value: seam[f.seam] ?? "" });
    else if ("member" in f) out.push({ field: c.field, value: { tag: f.member } });
    else {
      const rec = each && f.read === r.each ? each : found.get(f.read);
      if (!rec) return null;
      out.push({ field: c.field, value: rec.record[f.field] });
    }
  }
  return out;
}

/** The generated writes as the store's: a record stands, a record is taken out, every version of one is erased, a
 *  journal record is appended. */
function toWrites(atom: Atom, ws: any[]): Write[] {
  return ws.map((w): Write => {
    // a row of another of the atom's tables, tagged with that table, stands as given (Event Log State 6)
    const other = atom.tables?.[w.tag];
    if (other) return { kind: "put", table: other, record: w.value };
    const table = atom.table;
    if (w.tag === "record") return { kind: "put", table, record: w.value };
    // a key of several fields: the generated write carries the record taken out, and its key is read from it
    if (w.tag === "takeOut")
      return { kind: "remove", table, key: Array.isArray(table.key) ? keyOf(table, w.value) : keyOf(table, { [table.key]: w.value }) };
    // every version of the record taken out (Execution Contract Database 5, Undo 1): Profile's Destroy; the write
    // carries the record where the atom's key is no allocated id, its key read from it
    if (w.tag === "erase")
      return { kind: "erase", table, key: typeof w.value === "object" && w.value !== null ? keyOf(table, w.value) : keyOf(table, { [table.key as string]: w.value }) };
    // the stand-in journal, for an atom's own generated tests run alone; an app action's appends go to Event Log (runApp)
    if (w.tag === "append") {
      if (!atom.journal) throw new Error("an append of an atom with no stand-in journal");
      return { kind: "append", journal: atom.journal, id: randomUUID(), event: w.value };
    }
    throw new Error(`a write the store does not know: ${w.tag}`);
  });
}

/** One atom call inside an app action: the atom, its action, its arguments. A refusal ends the action, unless the
 *  call asks to see it (`{ refusal: "answer" }`: the call answers `{ refused: <the refusal> }` and writes nothing, as
 *  App answer 1 maps Session's Validate's not-known). */
/** `seam`: values the host supplies at the seam for this one call (Credential's derived verifier and check function),
 *  laid over the action's `deps.seam`. */
export type AppCall = (atom: Atom, action: string, args: unknown[],
                       opts?: { refusal?: "answer"; seam?: Record<string, unknown> }) => Promise<any>;
/** A refusal of the app's own (denied, not-known, invalid): ends the action, nothing commits. */
export type AppRefuse = (tag: string, value?: unknown) => never;
/** An app action's flow: its atom calls, in the row's order, each answered by `call`; what the flow returns is the
 *  app action's answer. */
export type AppFlow = (call: AppCall, args: unknown[], refuse: AppRefuse) => Promise<any>;

/** A refusal one atom call answered, ending the app action: nothing of it commits (Read 4, Database 1). */
class CallRefused extends Error {
  constructor(readonly outcome: Outcome) { super("an atom call refused"); }
}

/** A string's bytes in UTF-8, the encoding Execution Contract Logic confinement 10 names (App permission 56 counts the
 *  record's JSON in it). */
const bytesOf = (s: string): number[] => Array.from(new TextEncoder().encode(s));

/** The writes of the calls before, laid over what a call read (a put replaces by key, a remove or erase drops), so
 *  each call decides on the records as the action has left them so far (database-layer.md, *Rules of the runner*). */
function overlay(table: Table, recs: Rec[], pending: Write[]): Rec[] {
  const byKey = new Map(recs.map((r) => [keyOf(table, r), r]));
  for (const w of pending) {
    if ((w.kind === "put") && w.table.name === table.name) byKey.set(keyOf(table, w.record), w.record);
    else if ((w.kind === "remove" || w.kind === "erase") && w.table.name === table.name) byKey.delete(w.key);
  }
  return [...byKey.values()];
}

/** An app action (Execution Contract, *The pipeline applies to app actions*): its atom calls run in the flow's
 *  order at one snapshot, each its atom's whole pipeline (read by its own plan, decide by its generated function),
 *  each seeing the writes of the calls before it; a refusal ends the action and commits nothing; every write of every
 *  call commits in one transaction with every call's checks, or none does (Database 1), read again and decided again
 *  where a check fails (Database 2), storage-failure where the commit fails (Constituent failure 1). */
export async function runApp(store: Store, deps: Deps, flow: AppFlow, args: unknown[]): Promise<Outcome> {
  const tries = deps.tries ?? 5;
  for (let attempt = 1; attempt <= tries; attempt++) {
    let now: string | undefined; // read once a try, after its first read is answered
    let decided: { answer: any; writes: Write[]; checks: Check[] } | Outcome;
    try {
      decided = await store.reading(async (snap) => {
        const asked: Asked = new Map();
        const writes: Write[] = [];
        const checks: Check[] = [];
        const refuse: AppRefuse = (tag, value) => {
          throw new CallRefused({ tag: "left", value: (value === undefined ? { tag } : { tag, value }) as any });
        };
        const call: AppCall = async (atom, action, cargs, opts) => {
          const plan = atom.plans[action];
          const fn = fnOf(atom, action);
          if (!plan || !fn) throw new Error(`no action ${action} in the atom`);
          const read = await readAt(store, snap, atom.table, plan, cargs, atom.tables, { ...deps.seam, ...opts?.seam }, atom.rt, asked);
          checks.push(...read.checks);
          now ??= deps.clock();
          const others = Object.fromEntries(Object.entries(read.others).map(([n, rs]) => {
            const t = Object.values(atom.tables ?? {}).find((x) => x.read.records === n);
            return [n, t ? overlay(t, rs as Rec[], writes) : rs];
          }));
          // a value the host supplies at the seam for this one call stands in place of a fresh id the atom's Read names
          // as allocated (Invitation's token material and its digest, App permission 29 and 30): the host draws it
          const own = opts?.seam ?? {};
          const inj = { ...deps.seam, [atom.table.read.now]: now,
                        ...(atom.table.read.allocated ? { [atom.table.read.allocated]: deps.id() } : {}),
                        ...Object.fromEntries((atom.table.read.allocatedMore ?? []).map((n) => [n, deps.id()])),
                        ...own, [atom.table.read.now]: now,
                        [atom.table.read.records]: overlay(atom.table, read.records, writes), ...others };
          const out = fn(atom.rt, inj, ...cargs);
          if (out.tag !== "right" && opts?.refusal === "answer") return { refused: out.value };
          if (out.tag !== "right") throw new CallRefused(out);
          // each append is one call of Event Log's `append`, in the writes' order, by this same path: its own read plan,
          // the writes before it laid over what it read, its checks beside the others, its writes in this commit
          for (const w of out.value.writes) {
            if (w.tag !== "append") { writes.push(...toWrites(atom, [w])); continue; }
            if (!atom.stream) throw new Error("an append of an atom the app gives no stream");
            const sent = await call(atom.stream.log, "append", [bytesOf(JSON.stringify(w.value))],
                                    { refusal: "answer", seam: { suppliedStream: bytesOf(atom.stream.name) } });
            // an append Event Log refuses is a declaration App permission 56 forbids: nothing of the action commits
            if (sent?.refused) throw new Error(`Event Log refused an append to ${atom.stream.name}: ${sent.refused.tag}`);
          }
          return out.value.answer;
        };
        try {
          return { answer: await flow(call, args, refuse), writes, checks };
        } catch (e) {
          if (e instanceof CallRefused) return e.outcome; // Read 4: the refusal stands, nothing commits
          throw e;
        }
      });
    } catch (e) {
      if (e instanceof Unavailable) return refusal(STATE_UNAVAILABLE); // Constituent failure 3
      throw e;
    }
    if ("tag" in decided) return decided;
    const out: Outcome = { tag: "right", value: { answer: decided.answer, writes: [] } };
    if (!decided.writes.length) return out;
    if (deps.beforeCommit) await deps.beforeCommit(attempt);
    try {
      const sent = sentOnce(decided.writes, decided.checks);
      await store.commit(sent.writes, sent.checks);
      return out;
    } catch (e) {
      if (e instanceof Conflict) continue; // Database 2: read again and decide again
      if (e instanceof NoAnswer) return { tag: "noAnswer" };
      if (e instanceof StorageFailure) return refusal(STORAGE_FAILURE); // Constituent failure 1
      throw e;
    }
  }
  return refusal(STORAGE_FAILURE);
}
