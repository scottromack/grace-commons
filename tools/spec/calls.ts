// The calls the Rocq print is run on (unit `spec-first: what no build can keep is refused by the check, and each refusal answers in its place`,
// step 6): every run up to two deep over List's four actions, the corner strings among the values, and the eleven runs of List's table, each
// call's outcome as the interpreter's TypeScript print gives it, and the host's four judgments of each string the calls use.
//
// Run by tools/spec/harness.py from a folder inside a Hydra run folder, as compare.ts is. Writes one JSON object on stdout:
//   strings   [{s, blank, malformed, length}]   the host's judgments, from the real host (runtime.ts) and the print's own `strings.length`, by token
//   calls     [[action, [token | null | false]]] the calls, an input that is no string is null, one left out is false
//   exp       [string]                          the outcomes' words, each once
//   first     [number]                          call i, as the first of a run, on the empty store: its outcome (an index of exp)
//   second    [[number]]                        call j after call i: its outcome
//   rows      [{row, calls, exp, ok}]           the eleven runs of the table: the calls with their ids, the outcomes, and whether they are the page's
// A string is its own token where it is printable ASCII without `"` and else `~` and its UTF-16 code units in hex: Rocq's strings are bytes.
import * as fs from "node:fs";
import * as I from "./grace/spec_interp.js";
import { rt as shared } from "./runtime.js";
import * as S from "./grace/core/overlay/typescript/lib/strings.js";
import { decode } from "./decode.js";

const CAP = 3;
const rt = { ...shared, stringCap: CAP };
const spec: I.Spec = decode(JSON.parse(fs.readFileSync(new URL("./spec.json", import.meta.url), "utf8")));
const entryOps = spec.entries.filter((e: any) => e.tag === "EntryOp").map((e: any) => e.value);
const snakeWords = (sn: any) => sn.value.map((w: any) => w.value);
const actionNo = (id: string) => 1 + entryOps.findIndex((op: any) => snakeWords((op.sig.value.sigc as any).value.snake).join("_") === id);
const ACT = { make: `act_${actionNo("make_list")}`, rename: `act_${actionNo("rename_list")}`, del: `act_${actionNo("delete_list")}`, read: `act_${actionNo("read_list")}` };
type Kind = keyof typeof ACT;
const NOT = Symbol("not a string");
const LEFT = Symbol("left out");   // an input the call carries nothing in (blank, GRACE-lang Term blank): beside NOT, a value that is no string
type Val = string | typeof NOT | typeof LEFT;

const host: I.Host = { isBlank: (s: string) => rt.isBlank(s), isMalformed: (s: string) => rt.isMalformed(s), length: (s: string) => S.length(s), bounds: [CAP], instantKey: (s: string) => (rt.isMalformedInstant(s) ? { tag: "none" } : { tag: "given", value: rt.instantKey(s) }) } as any;
const tok = (s: string): string => {
  if (/^[\x20-\x7e]*$/.test(s) && !s.includes('"')) { if (s.startsWith("~")) throw new Error("a string starts with ~"); return s; }
  return "~" + [...Array(s.length).keys()].map((i) => s.charCodeAt(i).toString(16)).join(".");
};
const seen = new Map<string, string>();
const note = (s: string): string => { seen.set(tok(s), s); return tok(s); };
const input = (v: Val): I.Input => (v === NOT ? ({ tag: "notText" } as any) : v === LEFT ? ({ tag: "leftOut" } as any) : ({ tag: "text", value: v } as any));
const out = (x: Val) => (x === NOT ? null : x === LEFT ? false : tok(x as string));   // a call's input in the JSON: null is no string, false is left out

// the outcome in words, as the Rocq test renders it (tools/spec/rocq_run.py): strings the calls carry by their tokens
const render = (o: any): string => {
  if (o.tag === "refused") return `refused ${o.value}`;
  if (o.tag === "unreadable") return "unreadable";
  const a = o.value.answer;
  const ans = a.tag === "found" ? `found ${a.value.member}(${a.value.values.map(note).join(",")})` : a.tag === "value" ? `value ${note(a.value)}` : `member ${a.value}`;
  const w = o.value.writes.map((x: any) => (x.tag === "put" ? `put ${x.value.rec}(${x.value.cells.map((c: any) => `${c.name}=${note(c.value)}`).join(",")})` : `remove ${x.value.rec} ${note(x.value.key)}`));
  return `answered ${ans} [${w.join("; ")}]`;
};
const keyOf = (s: I.Stored) => (s.cells.find((c) => c.name === "fld_1_1") ?? { value: "" }).value;
function step(kind: Kind, args: Val[], store: I.Stored[], id: string): { word: string; store: I.Stored[] } {
  args.forEach((a) => { if (a !== NOT && a !== LEFT) note(a); });
  note(id);
  const o: any = I.interpret(spec, host, { action: ACT[kind], inputs: args.map(input), allocated: id, now: { tag: "none" } } as any, store);
  let next = store;
  if (o.tag === "answered") {
    for (const w of o.value.writes) {
      if (w.tag === "put") next = [...next.filter((x) => keyOf(x) !== keyOf(w.value)), w.value];
      else next = next.filter((x) => keyOf(x) !== w.value.key);
    }
  }
  return { word: render(o), store: next };
}

const TEXTS: Val[] = ["", "a", "b", "abcd", NOT, LEFT];
const CORNERS: Val[] = ["  ", "\u0085", "abc", "\ud83d\ude00\ud83d\ude00\ud83d\ude00", "\ud800", "\u00e9"];
function callsOver(vals: Val[], ids: Val[]): [Kind, Val[]][] {
  const out: [Kind, Val[]][] = [];
  for (const n of vals) for (const a of vals) out.push(["make", [n, a]]);
  for (const i of ids) for (const n of vals) out.push(["rename", [i, n]]);
  for (const i of ids) out.push(["del", [i]]);
  for (const i of ids) out.push(["read", [i]]);
  return out;
}
const calls = callsOver([...TEXTS, ...CORNERS], ["", "L1", "abc", ...CORNERS]);
const exp: string[] = [];
const at = (w: string) => { let i = exp.indexOf(w); if (i < 0) { i = exp.length; exp.push(w); } return i; };
const first: number[] = [], second: number[][] = [];
const t0 = Date.now();
for (const [k1, a1] of calls) {
  const r1 = step(k1, a1, [], "L1");
  first.push(at(r1.word));
  second.push(calls.map(([k2, a2]) => at(step(k2, a2, r1.store, "L2").word)));
}
// the eleven runs of List's table, as the page says them (compare.ts holds the same table with the page's expected answers)
const T: { row: number; calls: [Kind, Val[]][] }[] = JSON.parse(fs.readFileSync(new URL("./rows.json", import.meta.url), "utf8")).map((r: any) => ({ row: r.row, calls: r.calls.map(([k, a]: [Kind, (string | null | false)[]]) => [k, a.map((x) => (x === null ? NOT : x === false ? LEFT : x))]) }));
const rows = T.map((r) => {
  let st: I.Stored[] = []; let makes = 0; const cs: any[] = [], es: number[] = [];
  for (const [k, a] of r.calls) {
    if (k === "make") makes++;
    const id = `L${makes}`;
    const n = step(k, a, st, id); st = n.store;
    cs.push({ kind: k, inputs: a.map(out), allocated: tok(id) }); es.push(at(n.word));
  }
  return { row: r.row, calls: cs, exp: es };
});
const strings = [...seen.entries()].sort().map(([t, s]) => ({ s: t, blank: host.isBlank(s), malformed: host.isMalformed(s), length: host.length(s) }));
console.log(JSON.stringify({
  actions: ACT, strings, exp, first, second, ms: Date.now() - t0,
  calls: calls.map(([k, a]) => [ACT[k], a.map(out)]),
  rows,
}));
