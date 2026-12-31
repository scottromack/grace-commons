// A Hydra JSON term (as tools/spec/carry.py writes it) as the value Hydra's TypeScript print holds: a variant is {tag, value}
// (a variant of no value is {tag}), a record an object of its fields, a list an array, a literal string a string.
export function decode(t: any): any {
  if (t === "unit") return undefined;
  if (t.inject) { const f = t.inject.field; return f.term === "unit" ? { tag: f.name } : { tag: f.name, value: decode(f.term) }; }
  if (t.record) return Object.fromEntries(t.record.fields.map((f: any) => [f.name, decode(f.term)]));
  if (t.list) return t.list.map(decode);
  if (t.literal) return t.literal.string;
  throw new Error("a term of no form: " + JSON.stringify(t).slice(0, 80));
}
