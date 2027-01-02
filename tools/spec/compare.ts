// The comparison of the interpreter's print with today's printed List (unit `spec-first: the tree's type, the check and the
// interpreter are Hydra modules`, step 6), and the eleven runs of List's table (step 5).
//
// Run by tools/spec/test_interpreter.py from a folder inside a Hydra run folder (node_modules/hydra-kernel is found upward), holding
//   grace/spec_tree.ts, grace/spec_interp.ts   the interpreter, printed by stock Hydra (tools/spec/interpreter.py)
//   list/*.ts                                  demos/todo/list/gen, today's printed List and its shims
//   runtime.ts                                 demos/todo/runtime/runtime.ts, the runtime today's List asks
//   spec.json                                  List's spec term (tools/spec/spec_term.py)
// Writes one JSON object on stdout.
//
// A call is made to both and each outcome is put in one form: a refusal's word, or an answer and its writes; a record by its
// table and key (planning's plan.md: two outcomes are the same where the answers are the same and the writes the same once put in
// one form). The stores are carried forward call by call, each by its own side's writes, and compared after every call.
import * as fs from "node:fs";
import * as I from "./grace/spec_interp.js";
import { rt as shared } from "./runtime.js";
import * as svc from "./list/list_service.js";
import * as S from "./grace/core/overlay/typescript/lib/strings.js";
import { decode } from "./decode.js";

const CAP = 3;
const rt = { ...shared, stringCap: CAP };
const NOT = Symbol("not a string");
const LEFT = Symbol("left out");   // an input the call carries nothing in: blank (GRACE-lang Term blank), beside NOT, a value that is no string
type Val = string | typeof NOT | typeof LEFT;
const show_ = (x: Val) => (x === NOT ? "NOT" : x === LEFT ? "LEFT" : JSON.stringify(x));

// ---- the spec term as Hydra's TypeScript holds it
const spec: I.Spec = decode(JSON.parse(fs.readFileSync(new URL("./spec.json", import.meta.url), "utf8")));

// ---- what the harness reads from the spec only to make calls and to name results: not meaning
const words = (n: any) => n.value;                                   // a Nm: MkNm [words]
const entryOps = spec.entries.filter((e: any) => e.tag === "EntryOp").map((e: any) => e.value);
const snakeWords = (sn: any) => sn.value.map((w: any) => w.value);
const callOf = (op: any) => (op.sig.value.sigc as any).value;
const actionNo = (id: string) => 1 + entryOps.findIndex((op: any) => snakeWords(callOf(op).snake).join("_") === id);
const fieldNames: string[] = ((I as any).declsOf(spec).recs[0].fields as any[]).map((f: any) => {   // the interpreter's own reading of the first record's fields
  const w: string[] = f.words;
  return w.map((x, i) => (i ? x[0].toUpperCase() + x.slice(1) : x)).join("");   // list id -> listId
});
const ACT = { make: `act_${actionNo("make_list")}`, rename: `act_${actionNo("rename_list")}`, del: `act_${actionNo("delete_list")}`, read: `act_${actionNo("read_list")}` };
const REC = "rec_1";
const cellName = (k: number) => `fld_1_${k + 1}`;

// ---- the two sides
const host: I.Host = {
  isBlank: (s: string) => rt.isBlank(s), isMalformed: (s: string) => rt.isMalformed(s), length: (s: string) => S.length(s), bounds: [CAP],
  instantKey: (s: string) => (rt.isMalformedInstant(s) ? { tag: "none" } : { tag: "given", value: rt.instantKey(s) }),
} as any;
const input = (v: Val): I.Input => (v === NOT ? ({ tag: "notText" } as any) : v === LEFT ? ({ tag: "leftOut" } as any) : ({ tag: "text", value: v } as any));
const old = (v: Val): any => (v === NOT || v === LEFT ? undefined : v);
const kebab = (s: string) => s.replace(/[A-Z]/g, (c) => "-" + c.toLowerCase());

type Rec = { listId: string; name: string; author: string };
const show = (r: Rec) => `${r.listId}|${r.name}|${r.author}`;

// today's printed List
function oldStep(kind: keyof typeof ACT, args: Val[], store: Rec[], id: string): { out: any; store: Rec[] } {
  const reads: any = { now: "t", allocatedListId: id, lists: store };
  const a = args.map(old);
  let r: any;
  try {
    r = kind === "make" ? svc.makeList(rt as any, reads, a[0], a[1]) : kind === "rename" ? svc.renameList(rt as any, reads, a[0], a[1])
      : kind === "del" ? svc.deleteList(rt as any, reads, a[0]) : svc.readList(rt as any, reads, a[0]);
  } catch (e: any) { return { out: { threw: String(e.message ?? e).slice(0, 60) }, store }; }
  if (r.tag === "left") return { out: { refused: kebab(r.value.tag) }, store };
  let next = store;
  for (const w of r.value.writes) {
    if (w.tag === "record") next = [...next.filter((x) => x.listId !== w.value.listId), w.value];
    else if (w.tag === "takeOut") next = next.filter((x) => x.listId !== w.value);
  }
  const ans = r.value.answer;
  const answer = typeof ans === "string" ? ans : ans.tag === "none" ? "none" : `found:${ans.value.name},${ans.value.author}`;
  return { out: { answer, writes: r.value.writes.map((w: any) => (w.tag === "record" ? `put ${show(w.value)}` : `remove ${w.value}`)) }, store: next };
}

// the interpreter's print
const fromCells = (s: I.Stored): Rec => {
  const g = (k: number) => (s.cells.find((c) => c.name === cellName(k)) ?? { value: "" }).value;
  return { listId: g(0), name: g(1), author: g(2) };
};
function newStep(kind: keyof typeof ACT, args: Val[], store: I.Stored[], id: string): { out: any; store: I.Stored[] } {
  const o: any = I.interpret(spec, host, { action: ACT[kind], inputs: args.map(input), allocated: id, now: { tag: "none" } } as any, store);
  if (o.tag === "refused") return { out: { refused: o.value }, store };
  if (o.tag === "unreadable") return { out: { unreadable: true }, store };
  const ans = o.value.answer;
  const answer = ans.tag === "found" ? `found:${ans.value.values.join(",")}` : ans.value;
  const rendered = o.value.writes.map((w: any) => (w.tag === "put" ? `put ${show(fromCells(w.value))}` : `remove ${w.value.key}`));
  let next = store;
  for (const w of o.value.writes) {
    if (w.tag === "put") next = [...next.filter((x) => fromCells(x).listId !== fromCells(w.value).listId), w.value];
    else next = next.filter((x) => fromCells(x).listId !== w.value.key);
  }
  return { out: { answer, writes: rendered }, store: next };
}

const sameStore = (a: Rec[], b: Rec[]) => JSON.stringify(a.map(show).sort()) === JSON.stringify(b.map(show).sort());

// ---- the generated calls: every run up to three deep over small fixed values
const TEXTS: Val[] = ["", "a", "b", "abcd", NOT, LEFT];
const CORNERS: Val[] = ["  ", "\u0085", "abc", "\ud83d\ude00\ud83d\ude00\ud83d\ude00", "\ud800", "\u00e9"];
function callsOver(vals: Val[], ids: Val[]): [keyof typeof ACT, Val[]][] {
  const out: [keyof typeof ACT, Val[]][] = [];
  for (const n of vals) for (const a of vals) out.push(["make", [n, a]]);
  for (const i of ids) for (const n of vals) out.push(["rename", [i, n]]);
  for (const i of ids) out.push(["del", [i]]);
  for (const i of ids) out.push(["read", [i]]);
  return out;
}
const reached = new Map<string, number>();
const throws = new Map<string, number>();
const leftOut = new Map<string, number>();   // calls with an input left out: today's print answers or throws as it does, the interpreter as the page says (counted, not compared)
const diffs: any[] = [];
let compared = 0, runs = 0;
function walk(depth: number, calls: [keyof typeof ACT, Val[]][], oldStore: Rec[], newStore: I.Stored[], trail: string[]) {
  if (depth === 0) { runs++; return; }
  for (const [kind, args] of calls) {
    const id = `L${trail.length + 1}`;
    const o = oldStep(kind, args, oldStore, id);
    const n = newStep(kind, args, newStore, id);
    compared++;
    if (args.includes(LEFT)) {
      // the page says a left-out input is blank, so the interpreter answers what the rule on a blank input says (invalid-name, invalid-id) or invalid-request;
      // today's print knows a left-out input as no string: it refuses invalid-request or throws, and leaves at step 5 of the plan
      const k = `${kind}(${args.map(show_).join(",")}): today ${o.out.threw !== undefined ? "throws" : JSON.stringify(o.out)}, interpreter ${JSON.stringify(n.out)}`
        .replace(/[^\x20-\x7e]/g, (c) => "\\u" + c.charCodeAt(0).toString(16).padStart(4, "0"));   // one line: a corner string has U+0085 in it
      leftOut.set(k, (leftOut.get(k) ?? 0) + 1);
      continue;
    }
    if (o.out.threw !== undefined) {   // today's printed code throws where the page answers invalid-request (a non-string id, the strict `or`): counted, and the interpreter must answer as the page says
      throws.set(`${kind}: ${o.out.threw}`, (throws.get(`${kind}: ${o.out.threw}`) ?? 0) + 1);
      if (JSON.stringify(n.out) !== JSON.stringify({ refused: "invalid-request" }) && diffs.length < 20)
        diffs.push({ calls: [...trail, `${kind}(${args.map(show_).join(",")})`], today: o.out, interpreter: n.out, page: "invalid-request" });
      continue;
    }
    const here = [...trail, `${kind}(${args.map(show_).join(",")})`];
    const key = `${kind}: ${"refused" in o.out ? "refused " + o.out.refused : (o.out.writes.length ? "answered, writes " + o.out.writes.map((w: string) => w.split(" ")[0]).join("+") : "answered, no write") + (kind === "read" ? ", " + (o.out.answer === "none" ? "none" : "found") : "")}`;
    reached.set(key, (reached.get(key) ?? 0) + 1);
    const nstore = n.store.map(fromCells);
    if (JSON.stringify(o.out) !== JSON.stringify(n.out) || !sameStore(o.store, nstore)) {
      if (diffs.length < 20) diffs.push({ calls: here, today: o.out, interpreter: n.out, todayStore: o.store.map(show), interpreterStore: nstore.map(show) });
      continue;
    }
    walk(depth - 1, calls, o.store, n.store, here);
  }
}
const t0 = Date.now();
const DEPTH = Number(process.env.SPEC_DEPTH ?? "3");
walk(DEPTH, callsOver(TEXTS, ["", "L1", "L2", "abcd", NOT, LEFT]), [], [], []);
const mainRuns = runs, mainCompared = compared;
walk(2, callsOver([...TEXTS, ...CORNERS], ["", "L1", "abc", ...CORNERS]), [], [], []);

// ---- the eleven runs of List's table, as the page says them (no run reads today's code): tools/spec/rows.json
type Run = { row: number; calls: [keyof typeof ACT, Val[]][]; expect: any[] };
const T: Run[] = JSON.parse(fs.readFileSync(new URL("./rows.json", import.meta.url), "utf8")).map((r: any) => ({   // tools/spec/rows.json: the runs, as calls.ts reads them too
  row: r.row, expect: r.expect, calls: r.calls.map(([k, a]: [keyof typeof ACT, (string | null | false)[]]) => [k, a.map((x) => (x === null ? NOT : x === false ? LEFT : x))]) }));
const table: any[] = [];
for (const r of T) {
  let st: I.Stored[] = []; const got: any[] = []; let makes = 0;   // the host allocates the next id to each make: L1, L2, ...
  r.calls.forEach(([k, a]) => { if (k === "make") makes++; const n = newStep(k, a, st, `L${makes}`); st = n.store; got.push(n.out); });
  table.push({ row: r.row, ok: JSON.stringify(got) === JSON.stringify(r.expect), got: JSON.stringify(got) === JSON.stringify(r.expect) ? undefined : got });
}

// ---- speed (step 8): the same calls to both, over stores of 1, 100 and 10,000 records; microseconds a call, no target.
// The cap is raised to 8 here so that a record's id is one the page lets a call name.
function timed(f: () => void): number {
  const t0 = process.hrtime.bigint(); let reps = 0;
  do { f(); reps++; } while (reps < 3 || Number(process.hrtime.bigint() - t0) < 300e6);     // at least 3 calls and 0.3 s
  return Number(process.hrtime.bigint() - t0) / 1000 / reps;
}
function bench() {
  const out: any = {};
  (rt as any).stringCap = 8; (host as any).bounds = [8];
  for (const n of [1, 100, 10000]) {
    const recs: Rec[] = Array.from({ length: n }, (_, i) => ({ listId: `${i}`, name: "n", author: "a" }));
    const stored: I.Stored[] = recs.map((r) => ({ rec: REC, cells: [{ name: cellName(0), value: r.listId }, { name: cellName(1), value: r.name }, { name: cellName(2), value: r.author }] } as any));
    const mid = `${n >> 1}`;
    for (const [label, kind, args] of [["read, a record there", "read", [mid]], ["read, none there", "read", ["x"]], ["rename, a new name", "rename", [mid, "m"]], ["delete, a record there", "del", [mid]], ["make", "make", ["n", "a"]]] as [string, keyof typeof ACT, Val[]][]) {
      const a = timed(() => oldStep(kind, args, recs, "x"));
      const b = timed(() => newStep(kind, args, stored, "x"));
      out[`${label}, ${n} records`] = { todayUs: +a.toFixed(2), interpreterUs: +b.toFixed(2), times: +(b / a).toFixed(1) };
    }
  }
  return out;
}

const speed = process.env.SPEC_BENCH ? bench() : undefined;
console.log(JSON.stringify({
  speed, actions: ACT, cap: CAP, depth: {depth: DEPTH, calls: callsOver(TEXTS, ["", "L1", "L2", "abcd", NOT, LEFT]).length, runs: mainRuns, compared: mainCompared },
  compared, leftOut: Object.fromEntries([...leftOut.entries()].sort()), differences: diffs, todayThrows: Object.fromEntries([...throws.entries()].sort()), reached: Object.fromEntries([...reached.entries()].sort()), table, ms: Date.now() - t0,
}));
