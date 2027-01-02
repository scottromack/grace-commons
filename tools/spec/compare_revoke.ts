// The interpreter's print of Credential beside today's printed [Revoke] (unit `spec-first: [Revoke] of Credential has its meaning, and both theorems are said of it`, step 9).
//
// Run by tools/spec/harness.py inside a Hydra run folder, holding
//   grace/spec_tree.ts, grace/spec_interp.ts   the interpreter, printed by stock Hydra (tools/spec/interpreter.py)
//   credential/*.ts                            demos/todo/credential/gen, today's printed Credential and its shims
//   runtime.ts                                 demos/todo/runtime/runtime.ts, the runtime today's Credential asks
//   spec.json                                  Credential's spec term (tools/spec/spec_term.py)
// Every call of [Revoke] over a small fixed set, each from a store of one credential made by hand: the credential active, rotated or revoked; its expiry
// absent, blank, before now, equal to now, after now, or no instant; the id known, unknown, blank, over the bound, malformed, no string or left out; each of the other
// two inputs good, blank, over the bound, malformed, no string or left out. Each outcome is put in one form (an answer or a refusal's word, and the record it writes
// by its fields), and the store after the call is put in the same form. One JSON object on stdout.
import * as fs from "node:fs";
import * as I from "./grace/spec_interp.js";
import { rt as shared } from "./runtime.js";
import * as svc from "./credential/credential_service.js";
import * as S from "./grace/core/overlay/typescript/lib/strings.js";
import { decode } from "./decode.js";

const CAP = 3;
const rt = { ...shared, lengthBound: CAP } as any;
const NOT = Symbol("not a string");
const LEFT = Symbol("left out");
type Val = string | typeof NOT | typeof LEFT;
const show_ = (x: Val) => (x === NOT ? "NOT" : x === LEFT ? "LEFT" : JSON.stringify(x));
const spec: I.Spec = decode(JSON.parse(fs.readFileSync(new URL("./spec.json", import.meta.url), "utf8")));
const ds: any = (I as any).declsOf(spec);
const act = ds.acts.find((a: any) => a.name && a.words && a.words.join("_") === "revoke") ?? ds.acts[3];
const ACT: string = act.name;
const FIELDS = ["credentialId", "principalRef", "credentialType", "presentedId", "credentialName", "verifier", "status", "registeredAt", "expiresAt", "rotatedAt",
                "successorCredentialId", "revokedAt", "revokedByRef", "revocationReason", "effectiveStatus"];
const REC = "rec_1";
const cellName = (k: number) => `fld_1_${k + 1}`;
const NOW = "2026-11-30T12:00:00Z";

const host: I.Host = {
  isBlank: (s: string) => rt.isBlank(s), isMalformed: (s: string) => rt.isMalformed(s), length: (s: string) => S.length(s), bounds: ds.bounds.map(() => CAP),
  instantKey: (s: string) => (rt.isMalformedInstant(s) ? { tag: "none" } : { tag: "given", value: rt.instantKey(s) }),
} as any;
const input = (v: Val): I.Input => (v === NOT ? ({ tag: "notText" } as any) : v === LEFT ? ({ tag: "leftOut" } as any) : ({ tag: "text", value: v } as any));
const old = (v: Val): any => (v === NOT || v === LEFT ? undefined : v);
const kebab = (s: string) => s.replace(/[A-Z]/g, (c) => "-" + c.toLowerCase());

// a credential, in the one form both sides are put in: field -> its text, a field the record lacks left out
type Cred = Record<string, string>;
const render = (c: Cred) => FIELDS.filter((f) => c[f] !== undefined).map((f) => `${f}=${JSON.stringify(c[f])}`).join(" ");
const fromOld = (r: any): Cred => {
  const c: Cred = {};
  for (const f of FIELDS) {
    const v = r[f];
    if (v === undefined) continue;
    if (typeof v === "string") c[f] = v;
    else if (v.tag === "given") c[f] = v.value;
    else if (v.tag === "none") continue;
    else c[f] = v.tag;      // a member: its word
  }
  return c;
};
const toOld = (c: Cred): any => {
  const r: any = {};
  for (const f of FIELDS) {
    const v = c[f];
    if (f === "status") r[f] = { tag: v };
    else if (["credentialName", "verifier", "expiresAt", "rotatedAt", "successorCredentialId", "revokedAt", "revokedByRef", "revocationReason", "effectiveStatus"].includes(f)) r[f] = v === undefined ? { tag: "none" } : { tag: "given", value: v };
    else r[f] = v;
  }
  return r;
};
const toNew = (c: Cred): I.Stored => ({ rec: REC, cells: FIELDS.map((f, k) => [f, k] as const).filter(([f]) => c[f] !== undefined).map(([f, k]) => ({ name: cellName(k), value: c[f] })) } as any);
const fromNew = (s: any): Cred => { const c: Cred = {}; for (const cell of s.cells) { const k = Number(cell.name.slice("fld_1_".length)) - 1; c[FIELDS[k]] = cell.value; } return c; };

function oldStep(args: Val[], store: Cred[]): { out: any; store: Cred[] } {
  const reads: any = { now: NOW, allocatedCredentialId: "c9", credentials: store.map(toOld) };
  let r: any;
  try { r = (svc as any).revoke(rt, reads, ...args.map(old)); } catch (e: any) { return { out: { threw: String(e.message ?? e).slice(0, 60) }, store }; }
  if (r.tag === "left") return { out: { refused: kebab(r.value.tag) }, store };
  let next = store;
  for (const w of r.value.writes) if (w.tag === "record") { const c = fromOld(w.value); next = [...next.filter((x) => x.credentialId !== c.credentialId), c]; }
  return { out: { answer: r.value.answer, writes: r.value.writes.map((w: any) => (w.tag === "record" ? `put ${render(fromOld(w.value))}` : `${w.tag}`)) }, store: next };
}
function newStep(args: Val[], store: Cred[]): { out: any; store: Cred[] } {
  const o: any = I.interpret(spec, host, { action: ACT, inputs: args.map(input), allocated: "c9", now: { tag: "given", value: NOW } } as any, store.map(toNew));
  if (o.tag === "refused") return { out: { refused: o.value }, store };
  if (o.tag === "unreadable") return { out: { unreadable: true }, store };
  const ans = o.value.answer;
  const answer = ans.tag === "found" ? `found:${ans.value.member}` : ans.value;
  let next = store;
  const rendered: string[] = [];
  for (const w of o.value.writes) {
    if (w.tag === "put") { const c = fromNew(w.value); rendered.push(`put ${render(c)}`); next = [...next.filter((x) => x.credentialId !== c.credentialId), c]; }
    else { rendered.push("remove"); next = next.filter((x) => x.credentialId !== w.value.key); }
  }
  return { out: { answer, writes: rendered }, store: next };
}

const STATUS = ["active", "rotated", "revoked"];
const EXPIRY: [string, string | undefined][] = [["absent", undefined], ["blank", ""], ["before now", "2026-11-29T12:00:00Z"], ["equal to now", NOW], ["after now", "2026-12-31T09:00:00Z"], ["no instant", "soon"]];
const IDS: Val[] = ["c1", "c2", "  ", "cccc", "\ud800", NOT, LEFT];
const OTHERS: Val[] = ["r", "  ", "rrrr", "\ud800", NOT, LEFT];
const cred = (status: string, expiry: string | undefined): Cred => {
  const c: Cred = { credentialId: "c1", principalRef: "p", credentialType: "t", presentedId: "pi", status, registeredAt: "2026-11-01T00:00:00Z" };
  if (expiry !== undefined) c.expiresAt = expiry;
  if (status === "rotated") { c.rotatedAt = "2026-11-15T00:00:00Z"; c.successorCredentialId = "c5"; }
  if (status === "revoked") { c.revokedAt = "2026-11-15T00:00:00Z"; c.revokedByRef = "q"; c.revocationReason = "old"; }
  return c;
};
const diffs: any[] = [];
const groups = new Map<string, { n: number; example: any }>();
const known: Record<string, number> = {};
const reached = new Map<string, number>();
let compared = 0, same = 0;
const threw = new Map<string, number>();
for (const st of STATUS) for (const [en, ev] of EXPIRY) for (const id of IDS) for (const by of OTHERS) for (const rs of OTHERS) {
  const store = [cred(st, ev)];
  const args: Val[] = [id, by, rs];
  const o = oldStep(args, store), n = newStep(args, store);
  compared++;
  const here = `${st}, expiry ${en}: revoke(${args.map(show_).join(", ")})`;
  const key = "refused" in n.out ? "refused " + n.out.refused : n.out.answer !== undefined ? "answered " + n.out.answer + (n.out.writes.length ? `, ${n.out.writes.length} write` : "") : "unreadable";
  reached.set(key, (reached.get(key) ?? 0) + 1);
  const a = JSON.stringify(o.out) + "|" + JSON.stringify(o.store.map(render).sort()), b = JSON.stringify(n.out) + "|" + JSON.stringify(n.store.map(render).sort());
  if (a === b) { same++; continue; }
  // a malformed id, or no string for one: today's print looks the record up by it and answers not-known, the page has the contract refuse it first (Input 10, Refusal 2)
  if (o.out.refused === "not-known" && (n.out as any).refused === "invalid-request" && (id === NOT || id === "\ud800") && JSON.stringify(o.store.map(render)) === JSON.stringify(n.store.map(render))) {
    const k = `id ${show_(id)}`; known[k] = (known[k] ?? 0) + 1; continue;
  }
  const kind = (x: any) => x.threw !== undefined ? "threw" : x.refused !== undefined ? "refused " + x.refused : x.unreadable ? "unreadable" : `answered ${x.answer}${x.writes.length ? ", " + x.writes.length + " write" : ""}`;
  // the writes differ where the outcome is the same kind: name the fields by which the two records differ
  const fieldsOf = (w: string) => Object.fromEntries((w.match(/(\w+)=("(?:[^"\\]|\\.)*")/g) ?? []).map((s) => [s.split("=")[0], s.slice(s.indexOf("=") + 1)]));
  let why = "";
  if (o.out.writes && n.out.writes && o.out.writes.length && n.out.writes.length) {
    const fo = fieldsOf(o.out.writes[0]), fn = fieldsOf(n.out.writes[0]);
    why = " [fields: " + [...new Set([...Object.keys(fo), ...Object.keys(fn)])].filter((f) => fo[f] !== fn[f]).join(",") + "]";
  }
  const g = `${st}, expiry ${en}: today ${kind(o.out)}; interpreter ${kind(n.out)}${why}`;
  const ex = groups.get(g) ?? { n: 0, example: { call: here, today: o.out, interpreter: n.out } };
  ex.n++; groups.set(g, ex);
}
const groupsOut = Object.fromEntries([...groups.entries()].sort().map(([k, v]) => [k, { calls: v.n, example: v.example }]));
console.log(JSON.stringify({ action: ACT, compared, same, knownDifferences: known, todayThrows: Object.fromEntries([...threw.entries()].sort()), differenceGroups: groupsOut, differenceCount: compared - same - Object.values(known).reduce((a, b) => a + b, 0), reached: Object.fromEntries([...reached.entries()].sort()) }));
