// The check's TypeScript print run on List's spec and on the specs made wrong on purpose (tools/spec/planted.py): each one's problems.
// Run by tools/spec/harness.py inside a Hydra run folder, beside the printed modules and plants.json: {name: spec term}.
import * as fs from "node:fs";
import * as C from "./grace/spec_check.js";
import { decode } from "./decode.js";

const plants = JSON.parse(fs.readFileSync(new URL("./plants.json", import.meta.url), "utf8"));
const out: any = {};
const t0 = Date.now();
for (const [name, term] of Object.entries(plants)) {
  const problems: any[] = (C as any).check(decode(term));
  out[name] = problems.map((p) => ({ point: p.point, action: p.action, at: p.at }));
}
console.log(JSON.stringify({ problems: out, ms: Date.now() - t0 }));
