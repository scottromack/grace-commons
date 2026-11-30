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

type Instance = { store: Store; state: Map<string, Rec> };

const canon = (atom: Pick<Atom, "table">, recs: Rec[]) =>
  JSON.stringify([...recs].sort((a, b) => (keyOf(atom.table, a) < keyOf(atom.table, b) ? -1 : 1)));

export function stored(atom: Omit<Atom, "rt" | "journal">, names: string[]) {
  const kind = process.env.GRACE_STORE ?? "memory";
  const sql = kind === "xtdb" ? connect({ port: Number(process.env.XTDB_PORT ?? 5432) }) : null;
  const free = new Map<string, Instance[]>();
  let made = 0;

  const open = async (recs: Rec[]): Promise<Instance> => {
    const k = canon(atom, recs);
    const reuse = free.get(k)?.pop();
    if (reuse) return reuse;
    // Any free instance is seeded again: its records erased (every version) and the call's records put, in one
    // commit, so the tables a run makes stay as few as the calls running at once.
    for (const [fk, list] of free) {
      const inst = list.pop();
      if (!list.length) free.delete(fk);
      if (!inst) continue;
      await inst.store.commit([
        ...[...inst.state.keys()].map((key) => ({ kind: "erase" as const, table: atom.table, key })),
        ...recs.map((r) => ({ kind: "put" as const, table: atom.table, record: r }))], []);
      inst.state = new Map(recs.map((r) => [keyOf(atom.table, r), r]));
      return inst;
    }
    made++;
    const store: Store = sql ? new XtdbStore({ sql, prefix: `i${process.pid}_${made}_` }) : new MemoryStore();
    await store.declare(atom.table);
    if (recs.length) await store.commit(recs.map((r) => ({ kind: "put", table: atom.table, record: r })), []);
    return { store, state: new Map(recs.map((r) => [keyOf(atom.table, r), r])) };
  };

  const call = (name: string) => async (rt: unknown, inj: Record<string, any>, ...args: unknown[]) => {
    const { read } = atom.table as Atom["table"];
    const inst = await open(inj[read.records]);
    const out = await run(inst.store, { ...atom, rt, journal: `${atom.table.name}_journal` } as Atom,
      { clock: () => inj[read.now], id: () => inj[read.allocated] }, name, args);
    if (out.tag === "noAnswer") throw new Error(`${name}: the store gave no answer`);
    if (out.tag === "right")
      for (const w of out.value.writes) {
        if (w.tag === "record") inst.state.set(keyOf(atom.table, w.value), w.value);
        else if (w.tag === "takeOut") inst.state.delete(String(w.value));
      }
    // The store holds what the writes say, and nothing a refusal asked (Database 1, Read 4).
    const now = await inst.store.readSet(await inst.store.snapshot(), atom.table, []);
    assert.equal(canon(atom, now.map((f) => f.record)), canon(atom, [...inst.state.values()]),
      `${name}: the store does not hold what the call's writes say`);
    const k = canon(atom, [...inst.state.values()]);
    free.set(k, [...(free.get(k) ?? []), inst]);
    return out;
  };

  return Object.fromEntries(names.map((n) => [n, call(n)]));
}
