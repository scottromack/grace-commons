// The check's TypeScript print run on List's spec and on the specs made wrong on purpose (tools/spec/planted.py): each one's problems; and
// the interpreter's print run on the calls planted.answers gives (specs the check passes and the page's answers to calls on them).
// Run by tools/spec/harness.py inside a Hydra run folder, beside the printed modules, plants.json {name: spec term} and answers.json.
import * as fs from "node:fs";
import * as C from "./grace/spec_check.js";
import * as I from "./grace/spec_interp.js";
import { decode } from "./decode.js";

const plants = JSON.parse(fs.readFileSync(new URL("./plants.json", import.meta.url), "utf8"));
const out: any = {};
const t0 = Date.now();
for (const [name, term] of Object.entries(plants)) {
  const problems: any[] = (C as any).check(decode(term));
  out[name] = problems.map((p) => ({ point: p.point, action: p.action, at: p.at, missing: p.missing }));
}
const checkMs = Date.now() - t0;

// ---- the definitions: for each page's spec (defs.json: [{page, term, names}]), the parts and joiner the interpreter's print gives each name a Term line defines, none for one no line defines
const defsIn = fs.existsSync(new URL("./defs.json", import.meta.url)) ? JSON.parse(fs.readFileSync(new URL("./defs.json", import.meta.url), "utf8")) : [];
const defs: any = {};
for (const d of defsIn) {
  const sp = decode(d.term);
  defs[d.page] = Object.fromEntries(d.names.map((n: string) => {
    const o: any = (I as any).definitionOf(sp.lines, n);
    const b = o === undefined || o === null ? null : (o.value ?? o);
    return [n, b && b.parts ? { andJoin: b.andJoin, parts: b.parts } : null];
  }));
}

// ---- the calls: the host is blank = "", malformed = starts with "!", a length in code points, the case's bounds
const render = (o: any): string => {
  if (o.tag === "refused") return `refused ${o.value}`;
  if (o.tag === "unreadable") return "unreadable";
  const a = o.value.answer;
  const ans = a.tag === "found" ? `found ${a.value.member}(${a.value.values.join(",")})` : `${a.tag} ${a.value}`;
  const w = o.value.writes.map((x: any) => (x.tag === "put" ? `put ${x.value.rec}(${x.value.cells.map((c: any) => `${c.name}=${c.value}`).join(",")})` : `remove ${x.value.rec} ${x.value.key}`));
  return `answered ${ans} [${w.join("; ")}]`;
};
const answers: any = {};
const cases = fs.existsSync(new URL("./answers.json", import.meta.url)) ? JSON.parse(fs.readFileSync(new URL("./answers.json", import.meta.url), "utf8")) : [];
for (const c of cases) {
  const sp = decode(c.term);
  const host: any = { isBlank: (s: string) => s === "", isMalformed: (s: string) => s.startsWith("!"), length: (s: string) => [...s].length, bounds: c.bounds, instantKey: (s: string) => (s.startsWith("t") ? { tag: "given", value: s } : { tag: "none" }) };
  const store = c.store.map((s: any) => ({ rec: s.rec, cells: s.cells.map(([name, value]: string[]) => ({ name, value })) }));
  answers[c.name] = c.calls.map((k: any) =>
    render((I as any).interpret(sp, host, { action: k.action, inputs: k.inputs.map((x: string | null | false) => (x === null ? { tag: "notText" } : x === false ? { tag: "leftOut" } : { tag: "text", value: x })), allocated: k.allocated, now: k.now == null ? { tag: "none" } : { tag: "given", value: k.now } }, store)));
}
console.log(JSON.stringify({ problems: out, answers, defs, ms: checkMs }));
