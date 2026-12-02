// ai-built: the shared runtime pieces for the atoms' generated tests (lowering-task.md, *Runtime pieces every atom
// shares*). Written by hand once per target, not per atom; the form that replaces each piece is listed in
// demos/todo/CORNERS.md. gen_tests.py copies this file beside the generated tests.
const ms = (d: string) => {
  const m = /^P(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?)?$/.exec(d);
  return m && d !== "P" && d !== "PT" ? ((+(m[1] ?? 0) * 24 + +(m[2] ?? 0)) * 60 + +(m[3] ?? 0)) * 60000 : null;
};
const blank = (s: string) => s == null || /^[\s\u0085]*$/u.test(s);
// a sequence of bytes: a Uint8Array, or an array of integers 0 to 255 (Hydra's TypeScript binary)
const isBytes = (b: unknown) => b instanceof Uint8Array ||
  (Array.isArray(b) && b.every((x) => Number.isInteger(x) && x >= 0 && x <= 255));
// Event Log's Term query: a sequence number range, a wall-time range, or both, each `[lower]` or `[lower, upper]`
// (a range with no upper end holds its lower end and everything above it); both ends inside (Execution Contract
// Query 2). Malformed where it carries no range, a range's lower end is above its upper, a sequence number end is
// below one, or it asks for anything beyond those ranges.
type Range = [unknown] | [unknown, unknown];
const RANGES = ["sequenceRange", "wallTimeRange"];
const isRange = (r: unknown, end: (x: unknown) => boolean) => Array.isArray(r) && (r.length === 1 || r.length === 2)
  && r.every(end);
const seqEnd = (x: unknown) => Number.isInteger(x) && (x as number) >= 1;
const timeEnd = (x: unknown) => typeof x === "string" && !Number.isNaN(Date.parse(x));
const inRange = (v: number, r: Range, key: (x: any) => number) =>
  v >= key(r[0]) && (r.length === 1 || v <= key(r[1]));
const queryMalformed = (q: any) => {
  if (q == null || typeof q !== "object" || Array.isArray(q)) return true;
  const keys = Object.keys(q);
  if (!keys.length || keys.some((k) => !RANGES.includes(k))) return true;
  if ("sequenceRange" in q && (!isRange(q.sequenceRange, seqEnd) ||
      (q.sequenceRange.length === 2 && q.sequenceRange[0] > q.sequenceRange[1]))) return true;
  if ("wallTimeRange" in q && (!isRange(q.wallTimeRange, timeEnd) ||
      (q.wallTimeRange.length === 2 && Date.parse(q.wallTimeRange[0]) > Date.parse(q.wallTimeRange[1])))) return true;
  return false;
};
export const rt = {
  // GRACE-lang Term blank: absent, empty, or White_Space only
  isBlank: blank,
  // Execution Contract Input 1 and Input 3: no string, or text that is not well-formed (a lone surrogate)
  isMalformed: (s: string) => typeof s !== "string" ||
    /[\ud800-\udbff](?![\udc00-\udfff])|(?<![\ud800-\udbff])[\udc00-\udfff]/.test(s),
  // the description policy (Term description): trim, then normal form C
  normalize: (s: string) => s.trim().normalize("NFC"),
  descriptionCap: 1024,
  // List's Term string cap: 1,024 code points where a deployment declares none
  stringCap: 1024,
  defaultWindow: "P7D",
  // Term window: not blank and not a duration
  isMalformedWindow: (w: string) => !blank(w) && ms(w) === null,
  // Event Log's Term payload cap: 65,536 bytes where a deployment declares none
  payloadCap: 65536,
  // Term supplied stream: malformed where the seam supplies none, where it is empty, or where it is not bytes
  isMalformedSuppliedStream: (s: unknown) => !isBytes(s) || (s as ArrayLike<number>).length === 0,
  // Shared vocabulary omitted: the call carries no value
  isOmittedBytes: (b: unknown) => b == null,
  // Execution Contract Input 1, by the input's declared type: not a sequence of bytes (absent is omitted, not this)
  isMalformedBytes: (b: unknown) => b != null && !isBytes(b),
  // Execution Contract Input 1, by the input's declared type: not a whole number (Ordering's destination)
  isMalformedInt: (n: unknown) => !Number.isInteger(n),
  // the number of bytes a sequence holds
  byteLength: (b: ArrayLike<number>) => b.length,
  // Event Log's Term query: what makes a query malformed
  isMalformedQuery: queryMalformed,
  // Event Log's Term query: an event matches where it lies inside every range the query carries
  queryMatches: (q: any, e: any) =>
    (!("sequenceRange" in q) || inRange(e.sequenceNumber, q.sequenceRange, (x) => x)) &&
    (!("wallTimeRange" in q) || inRange(Date.parse(e.recordedAt), q.wallTimeRange, (x) => Date.parse(x))),
  instantKey: (i: string) => String(Date.parse(i)).padStart(16, "0"),
  instantMinus: (i: string, d: string) => new Date(Date.parse(i) - (ms(d) ?? 0)).toISOString(),
};
