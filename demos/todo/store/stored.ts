// ai-built: the generated tests' calls, run through the runner against a store (stored.sdd). The generated tests hand
// each call the records it stands on; this module gives the call a store instance holding exactly those records
// (seeded from them, Execution Contract, The seeding rule: a real database, never a mock), runs it through the runner
// with the test's clock reading and id, and checks the store holds afterwards what the call's writes say.
// GRACE_STORE picks the store: memory (the default) or xtdb (XTDB_PORT, default 5432).
import assert from "node:assert/strict";
import { run, type Atom } from "./runner.js";
import { MemoryStore } from "./memory.js";
import { XtdbStore, connect } from "./xtdb.js";
import { keyOf, type Rec, type Store } from "./store.js";

type Instance = { store: Store; state: Map<string, Map<string, Rec>> };
type Tab = Atom["table"] | NonNullable<Atom["tables"]>[string];

// every table the atom keeps: its own, then its other tables (Event Log's one row per stream), each read under its
// own field of the generated Read
const tablesOf = (atom: Pick<Atom, "table" | "tables">): Tab[] => [atom.table, ...Object.values(atom.tables ?? {})];
const sorted = (t: Tab, recs: Rec[]) => [...recs].sort((a, b) => (keyOf(t, a) < keyOf(t, b) ? -1 : 1));
const canon = (atom: Pick<Atom, "table" | "tables">, recs: Map<string, Rec[]>) =>
  JSON.stringify(tablesOf(atom).map((t) => sorted(t, recs.get(t.name) ?? [])));
// the values the app supplies at the seam, by the names the read plans take them under (runner.ts, Deps.seam)
const seamNames = (atom: Pick<Atom, "plans">) =>
  [...new Set(Object.values(atom.plans).flatMap((p) => [...p.reads.flatMap((r) =>
    r.where.flatMap((c) => ("seam" in c.from ? [c.from.seam] : []))), ...(p.seam ?? [])]))];

export function stored(atom: Omit<Atom, "rt" | "journal">, names: string[]) {
  const kind = process.env.GRACE_STORE ?? "memory";
  const sql = kind === "xtdb" ? connect({ port: Number(process.env.XTDB_PORT ?? 5432) }) : null;
  const free = new Map<string, Instance[]>();
  const seam = seamNames(atom);
  let made = 0;

  const stateOf = (recs: Map<string, Rec[]>) =>
    new Map(tablesOf(atom).map((t) => [t.name, new Map((recs.get(t.name) ?? []).map((r) => [keyOf(t, r), r]))]));
  const values = (state: Map<string, Map<string, Rec>>) =>
    new Map([...state].map(([n, m]) => [n, [...m.values()]]));

  const open = async (recs: Map<string, Rec[]>): Promise<Instance> => {
    const k = canon(atom, recs);
    const reuse = free.get(k)?.pop();
    if (reuse) return reuse;
    // Any free instance is seeded again: its records erased (every version) and the call's records put, in one
    // commit, so the tables a run makes stay as few as the calls running at once.
    for (const [fk, list] of free) {
      const inst = list.pop();
      if (!list.length) free.delete(fk);
      if (!inst) continue;
      await inst.store.commit(tablesOf(atom).flatMap((t) => [
        ...[...(inst.state.get(t.name)?.keys() ?? [])].map((key) => ({ kind: "erase" as const, table: t, key })),
        ...(recs.get(t.name) ?? []).map((r) => ({ kind: "put" as const, table: t, record: r }))]), []);
      inst.state = stateOf(recs);
      return inst;
    }
    made++;
    const store: Store = sql ? new XtdbStore({ sql, prefix: `i${process.pid}_${made}_` }) : new MemoryStore();
    for (const t of tablesOf(atom)) await store.declare(t);
    const puts = tablesOf(atom).flatMap((t) => (recs.get(t.name) ?? []).map((r) => ({ kind: "put" as const, table: t, record: r })));
    if (puts.length) await store.commit(puts, []);
    return { store, state: stateOf(recs) };
  };

  const call = (name: string) => async (rt: unknown, inj: Record<string, any>, ...args: unknown[]) => {
    const { read } = atom.table as Atom["table"];
    const inst = await open(new Map(tablesOf(atom).map((t) => [t.name, inj[t.read.records] ?? []])));
    // the ids the test's Read names, in the order the runner draws them: the key's, then each further allocation's
    // (Session's session id beside its digest)
    const ids = [read.allocated, ...(read.allocatedMore ?? [])].map((n) => inj[n as string]);
    let drawn = 0;
    const out = await run(inst.store, { ...atom, rt, journal: `${atom.table.name}_journal` } as Atom,
      { clock: () => inj[read.now], id: () => ids[Math.min(drawn++, ids.length - 1)],
        seam: Object.fromEntries(seam.map((s) => [s, inj[s]])) }, name, args);
    if (out.tag === "noAnswer") throw new Error(`${name}: the store gave no answer`);
    if (out.tag === "right")
      for (const w of out.value.writes) {
        const other = atom.tables?.[w.tag];
        const main = inst.state.get(atom.table.name)!;
        if (other) inst.state.get(other.name)!.set(keyOf(other, w.value), w.value);
        else if (w.tag === "record") main.set(keyOf(atom.table, w.value), w.value);
        else if (w.tag === "takeOut") main.delete(Array.isArray(atom.table.key) ? keyOf(atom.table, w.value) : String(w.value));
        // every version of the record erased (Profile's Destroy): the record, or its key, as takeOut carries it
        else if (w.tag === "erase") main.delete(typeof w.value === "object" && w.value !== null ? keyOf(atom.table, w.value) : String(w.value));
      }
    // The store holds what the writes say, in every table, and nothing a refusal asked (Database 1, Read 4).
    const snap = await inst.store.snapshot();
    const now = new Map<string, Rec[]>();
    for (const t of tablesOf(atom)) now.set(t.name, (await inst.store.readSet(snap, t, [])).map((f) => f.record));
    assert.equal(canon(atom, now), canon(atom, values(inst.state)),
      `${name}: the store does not hold what the call's writes say`);
    const k = canon(atom, values(inst.state));
    free.set(k, [...(free.get(k) ?? []), inst]);
    return out;
  };

  return Object.fromEntries(names.map((n) => [n, call(n)]));
}
