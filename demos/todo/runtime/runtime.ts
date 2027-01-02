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
// GRACE-lang Term blank's White_Space, taken off both ends; an absent value trims to the empty string, which is blank
const trim = (s: string) => s == null ? "" : String(s).replace(/^[\s\u0085]+|[\s\u0085]+$/gu, "");
// Profile's Term valid emails: the HTML Living Standard's valid email address (the input element's E-mail state)
const VALID_EMAIL = /^[a-zA-Z0-9.!#$%&'*+\/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$/;
export const rt = {
  // GRACE-lang Term blank: absent, empty, or White_Space only
  isBlank: blank,
  // Execution Contract Input 1 and Input 3: no string, or text that is not well-formed (a lone surrogate); and, where the
  // runtime it is called on holds a string cap, a string over it (Term malformed, over a cap: Input 2)
  isMalformed(this: any, s: string) {
    return typeof s !== "string" ||
      /[\ud800-\udbff](?![\udc00-\udfff])|(?<![\ud800-\udbff])[\udc00-\udfff]/.test(s) ||
      (typeof this?.stringCap === "number" && [...s].length > this.stringCap);
  },
  // the description policy (Term description): trim, then normal form C
  normalize: (s: string) => s.trim().normalize("NFC"),
  descriptionCap: 1024,
  // Task Term note cap: 4096 code points where the deployment declares none (Capability requirement 6)
  noteCap: 4096,
  // List's Term string cap: 1,024 code points where a deployment declares none
  stringCap: 1024,
  defaultWindow: "P7D",
  // Term window: not blank and not a duration
  isMalformedWindow: (w: string) => !blank(w) && ms(w) === null,
  // Event Log's Term max payload size: 65,536 bytes where a deployment declares none
  maxPayloadSize: 65536,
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
  // Session: an instant and a whole number of seconds after it (Term expiry deadline, `(issued_at + session_duration)`)
  instantPlusSeconds: (i: string, n: number) => new Date(Date.parse(i) + n * 1000).toISOString(),
  // GRACE-lang Term blank, of a whole number: the call carries none (Session's session duration)
  isBlankInt: (n: unknown) => n == null,
  // Session's Term filter: a filter names principal reference, issued by reference, both or no field, each with one
  // value; a session matches where it carries every value the filter names, and no session matches a filter naming a
  // blank value, a value over the maximum length (1,024 code points), more than one value on a field, or another field
  filterMatches: (f: any, s: any) => {
    if (f == null || typeof f !== "object" || Array.isArray(f)) return false;
    for (const [k, v0] of Object.entries(f)) {
      if (k !== "principalRef" && k !== "issuedByRef") return false;
      let v = v0;
      if (Array.isArray(v)) { if (v.length !== 1) return false; v = v[0]; }
      if (typeof v !== "string" || blank(v) || [...v].length > 1024 || s[k] !== v) return false;
    }
    return true;
  },
  // Session's bounds at the page's own defaults: Term default session duration (*Default:* 12 hours, in whole seconds),
  // Term token entropy (128 bits), Term zero duration (no length), Term bounds' maximum length (1,024 code points)
  defaultSessionDuration: 43200,
  tokenEntropy: 128,
  zeroDuration: 0,
  maximumLength: 1024,
  // Profile: GRACE-lang Term blank, the leading and trailing White_Space taken off (Term trimmed user name)
  trim,
  // Profile's Term normalized email: trimmed, and every letter A to Z made the matching letter a to z
  normalizeEmail: (s: string) => trim(s).replace(/[A-Z]/g, (c) => c.toLowerCase()),
  // Profile's Term valid emails
  inValidEmails: (s: string) => VALID_EMAIL.test(s),
  // Profile's bounds at the page's own defaults: Term email cap (254 code points), Term user name cap (64)
  emailCap: 254,
  userNameCap: 64,
  // Credential's Term empty material: absent, or of size zero (code points, for material the call carries as a string)
  inEmptyMaterial: (s: string) => s == null || [...s].length === 0,
  // Credential's Term filter: principal reference, credential type, presented id, credential id or any combination, each one value; a
  // credential matches where it carries every value the filter names and the filter names no other field; a filter
  // naming a blank value or one over the length bound (1,024 code points) matches none (Operation 73, 83)
  credentialFilterMatches: (f: any, c: any) => {
    if (f == null || typeof f !== "object" || Array.isArray(f)) return false;
    for (const [k, v] of Object.entries(f)) {
      if (k !== "principalRef" && k !== "credentialType" && k !== "presentedId" && k !== "credentialId") return false;
      if (typeof v !== "string" || blank(v) || [...v].length > 1024 || c[k] !== v) return false;
    }
    return true;
  },
  // Credential's Term length bound at the page's default (1,024 code points)
  lengthBound: 1024,
  // Credential's Term default validity: the test deployment declares 30 days, in whole seconds (Capability requirement
  // 7: the deployment declares it; the page gives no default); none would be unbounded
  defaultValidity: { tag: "given", value: 2592000 } as { tag: "given"; value: number } | { tag: "none" },
  // Credential's Term default validity as a setting per credential type (Capability requirement 7, PER credential type):
  // the test deployment declares 30 days for every type but one, gen_tests.py's NO_SETTING, for which it declares none
  defaultValidityFor: (t: unknown) => (t === "a type with no default" ? { tag: "none" } : { tag: "given", value: 2592000 }) as
    { tag: "given"; value: number } | { tag: "none" },
  // Credential's Term no expiry: the value a Register or Rotate carries as its expiry instant to ask for none, whatever
  // the default validity (Operation 85, 86); not blank and no instant, so no supplied expiry instant (Term supplied
  // expiry instant)
  noExpiry: "no expiry",
  // Invitation's bounds at the page's own defaults: Term default lifespan (*Default:* 7 days) and Term lifespan bounds
  // (*Default:* 1 hour through 90 days), in whole seconds
  defaultLifespan: 604800,
  // Idempotency Result Memo's Term memo window at the page's own default (*Default:* 24 hours), in whole seconds
  memoWindow: 86400,
  inLifespanBounds: (n: unknown) => Number.isInteger(n) && (n as number) >= 3600 && (n as number) <= 7776000,
  // the token digest the test deployment computes at the seam (Invitation's Term token digest): a token `tok <d>`
  // digests to <d>, any other to `d <token>`, as the generated tests' seam supplies it
  tokenDigest: (t: string) => (typeof t === "string" && t.startsWith("tok ") ? t.slice(4) : `d ${t}`),
  // Invitation's Term filter: invitation token (matched by its token digest), context, status, accepting identity
  // reference, any combination or none; an invitation matches where it carries every value the filter names, a status
  // against the stored status; a blank value, a status outside the four, or any other field matches none
  // Deletion Record's Term recognized kinds: retention-purge, erasure-request and every kind the deployment declares
  // (the test deployment declares none)
  inRecognizedKinds: (k: string) => k === "retention-purge" || k === "erasure-request",
  // Deletion Record's bounds at the page's own defaults: Term pattern name cap (128 code points), Term reference cap
  // (256), Term page size (1,000 deletion records)
  patternNameCap: 128,
  referenceCap: 256,
  pageSize: 1000,
  // an input whose Term says it is malformed where it is not an instant (Deletion Record's window start and end)
  isMalformedInstant: (i: unknown) => typeof i !== "string" || !/^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?Z$/.test(i) || Number.isNaN(Date.parse(i)),
  // Deletion Record's Term continuation key: an instant paired with a destroyed id that is not blank and does not
  // exceed the reference cap, carried as one structured value; malformed otherwise
  isMalformedContinuationKey: (k: any) => k == null || typeof k !== "object" || Array.isArray(k)
    || rt.isMalformedInstant(k.destructionInstant) || typeof k.destroyedId !== "string" || blank(k.destroyedId)
    || [...k.destroyedId].length > 256,
  // Deletion Record's Term key value cap at the page's own default (16 key values), and Term key values: a list of key
  // word and value pairs, each an object carrying exactly those two; malformed otherwise (a delimited string, an object,
  // a list holding anything else). A part that is no string is Operation 28's, by isMalformed.
  keyValueCap: 16,
  isMalformedKeyValues: (kv: unknown) => !Array.isArray(kv) || kv.some((p: any) => p == null || typeof p !== "object"
    || Array.isArray(p) || Object.keys(p).length !== 2 || !("keyWord" in p) || !("value" in p)),
  // GRACE-lang Term blank, of a continuation key (Deletion Record's Term matching deletion record: `where the
  // continuation key DOES NOT EQUAL blank`): the call carries none
  isBlankContinuationKey: (k: unknown) => k == null,
  // Term listing key: a record's listing key (its instant, then its id in code point order) comes after the key's
  listingKeyAfter: (k: any, instant: string, id: string) => {
    const a = rt.instantKey(instant), b = rt.instantKey(k.destructionInstant);
    return a > b || (a === b && id > k.destroyedId);
  },
  // (the token digest is the one the runtime its caller holds supplies, `this.tokenDigest`: the stand-in above for an atom's
  // own tests, the host's derivation for the app, whose declared runtime of Invitation carries it)
  invitationFilterMatches(this: any, f: any, i: any) {
    if (f == null || typeof f !== "object" || Array.isArray(f)) return false;
    for (const [k, v] of Object.entries(f)) {
      if (typeof v !== "string" || blank(v)) return false;
      if (k === "invitationToken") { if (i.tokenDigest !== (this?.tokenDigest ?? rt.tokenDigest)(v)) return false; }
      else if (k === "invitationId") { if (i.invitationId !== v) return false; }
      else if (k === "context") { if (i.context !== v) return false; }
      else if (k === "status") { if (i.status?.tag !== v) return false; }
      else if (k === "acceptingIdentityRef") {
        if (!(i.acceptingIdentityRef?.tag === "given" && i.acceptingIdentityRef.value === v)) return false;
      }
      else return false;
    }
    return true;
  },
  // Permissions' Term filter: subject reference, action scope and status, any combination or none, each one value; a
  // grant matches where it carries every value the filter names, its action scope as the seam leaves it (the canonical
  // value, Execution Contract Logic confinement 13), its status against the stored status; a filter naming a blank
  // value, a value over the string cap, more than one value or any other field is malformed (Execution Contract Query 1,
  // Query 5) and matches no grant
  grantFilterMatches: (f: any, g: any) => {
    if (f == null || typeof f !== "object" || Array.isArray(f)) return false;
    for (const [k, v] of Object.entries(f)) {
      if (typeof v !== "string" || blank(v) || [...v].length > rt.stringCap) return false;
      if (k === "subjectRef" || k === "actionScope") { if (g[k] !== v) return false; }
      else if (k === "status") { if (g.status?.tag !== v) return false; }
      else return false;
    }
    return true;
  },
  // Due Date's Term calendar date: the year, the month and the day a value names, read from it as written, ISO 8601's
  // extended calendar date form `YYYY-MM-DD` (four digits, two, two); a value in no such form names no month (month 0),
  // so whether it makes a date of the date range (generated: inDateRange) answers no
  readDate: (s: unknown) => {
    const m = typeof s === "string" ? /^(\d{4})-(\d{2})-(\d{2})$/.exec(s) : null;
    return m ? { year: +m[1], month: +m[2], day: +m[3] } : { year: 0, month: 0, day: 0 };
  },
};

/** The runtime pieces an app's printed steps read values through (tools/grace/lower_app.py --step; the seam's Runtime
 *  of app/gen/shared_todo_seam.ts): an atom's call takes and answers values the steps hold opaque. Written once for the
 *  target, as rt is, and holding no word of any app. */
export const stepRt = {
  // the arm an answer is in (`{ tag }`), the text of an answer that is one word (Permitted's `permitted`), or `refused`
  // for a refusal a call answered (`{ refused }`, the runner's `refusal: "answer"`)
  tagOf: (v: any) => (v !== null && typeof v === "object" ? ("refused" in v ? "refused" : v.tag) : typeof v === "string" ? v : ""),
  // what an answer's arm carries, or the refusal a call answered
  valueOf: (v: any) => (v !== null && typeof v === "object" ? ("refused" in v ? v.refused : v.value) : undefined),
  // a field of a value by the name it is held under: an input of the call by the page's name, an answer's by the target's
  field: (name: string, v: any) => (v !== null && typeof v === "object" ? v[name] : undefined),
  // an optional input of the call, blank where the call omits it (GRACE-lang Term blank: absent)
  omitted: (name: string, v: any) => (v !== null && typeof v === "object" ? v[name] : undefined) ?? "",
  text: (s: string) => s,
  arm: (tag: string) => ({ tag }),
  isText: (v: unknown) => typeof v === "string",
  isWhole: (v: unknown) => Number.isInteger(v),
  isAbsent: (v: unknown) => v === undefined,
  // the value is blank: nothing, empty text, or an optional field not given (GRACE-lang Term blank: absent)
  isBlank: (v: any) => v === undefined || v === null || v === "" || (typeof v === "object" && v.tag === "none"),
  same: (a: unknown, b: unknown) => a === b,
  // Credential's Term no expiry, as a Register or Rotate carries it
  noExpiry: rt.noExpiry,
  // Profile's Term normalized email and Term trimmed user name, of a value a call carries
  normalizedEmail: (v: unknown) => rt.normalizeEmail(String(v ?? "")),
  trimmed: (v: unknown) => rt.trim(String(v ?? "")),
  // the text of an email after its last at sign, blank where it holds none
  domainOf: (v: unknown) => { const e = String(v ?? ""); return e.includes("@") ? e.slice(e.lastIndexOf("@") + 1) : ""; },
  // Profile's Term valid emails
  inValidEmails: (v: unknown) => rt.inValidEmails(String(v ?? "")),
  // a value's length in code points against a bound, as Execution Contract Input 2 counts a string's (blank is none)
  longerThan: (v: unknown, n: number) => [...String(v ?? "")].length > n,
  shorterThan: (v: unknown, n: number) => [...String(v ?? "")].length < n,
  // a filter naming fields' values (an atom's Term filter)
  filter: (names: readonly string[], values: readonly unknown[]) => Object.fromEntries(names.map((n, i) => [n, values[i]])),
  // an answer of named values, each by the name it is held under (the form `answer none where`'s items: who am I)
  record: (names: readonly string[], values: readonly unknown[]) => Object.fromEntries(names.map((n, i) => [n, values[i]])),
  // an answer that is the values one after another, in their order (the form `the answer carries each <record> of <a call's answer> with its <field>`: read invitations)
  listOf: (vs: readonly unknown[]): unknown[] => [...vs],
  // the values that are not blank, the first of equals kept, an optional one as the value it holds (a list worked out
  // from earlier answers: each actor id once, Term person on the list)
  once: (vs: readonly any[]): unknown[] => {
    const out: unknown[] = [];
    for (const v of vs) {
      const x = v !== null && typeof v === "object" && v.tag === "given" ? v.value : v;
      if (x !== undefined && x !== null && x !== "" && !(typeof x === "object" && (x as any).tag === "none") && !out.includes(x)) out.push(x);
    }
    return out;
  },
  // the first instant is before the second, instants compared as instants (Term overdue, Term due today)
  precedes: (a: string, b: string) => rt.instantKey(a) < rt.instantKey(b),
  // a yes or a no as a value an answer carries (the marks overdue and due today)
  truth: (b: boolean) => b,
  // a whole number as a value (a place in a sequence)
  number: (n: number) => n,
  // the blank value an answer carries for a field that holds none (GRACE-lang Term blank)
  blank: null,
  // the records an answer holds, in its order
  items: (v: unknown): unknown[] => (Array.isArray(v) ? v : []),
  // the value's text with the suffix taken off where it ends in it (Term scope length)
  dropSuffix: (suffix: string, v: unknown) => (String(v).endsWith(suffix) ? String(v).slice(0, -suffix.length) : String(v)),
  // the values in code-point order of their text (Bonds Key 32; Execution Contract Logic confinement 10)
  ordered: (vs: readonly unknown[]): unknown[] => [...vs].sort((a, b) => {
    const x = [...String(a)], y = [...String(b)];
    for (let i = 0; i < Math.min(x.length, y.length); i++) {
      const d = x[i].codePointAt(0)! - y[i].codePointAt(0)!;
      if (d) return d;
    }
    return x.length - y.length;
  }),
  // the values' text, one after another (Term list scope: `<list id>:<standing>`)
  join: (vs: readonly unknown[]) => vs.map(String).join(""),
  // the record of a list an answer holds whose field is the value, or nothing
  find: (field: string, list: unknown, v: unknown) => (Array.isArray(list) ? list.find((r) => r?.[field] === v) : undefined),
  // a duration of that many seconds, in the form Term window takes (whole days, hours and minutes)
  seconds: (n: number) => {
    if (n % 60) throw new Error(`a duration of ${n} seconds is not whole minutes, which Term window takes`);
    const d = Math.floor(n / 86400), h = Math.floor((n % 86400) / 3600), m = (n % 3600) / 60;
    return `P${d ? `${d}D` : ""}${h || m ? `T${h ? `${h}H` : ""}${m ? `${m}M` : ""}` : ""}` || "PT0M";
  },
  // a length of time as its whole number of seconds, the form Capability's lifespan takes (Term lifespan, Term window length)
  wholeSeconds: (n: number) => n,
  // the value's text before, or after, its last such character, blank where it holds none (Term bearer key)
  beforeLast: (ch: string, v: unknown) => { const s = String(v ?? ""), i = s.lastIndexOf(ch); return i < 0 ? "" : s.slice(0, i); },
  afterLast: (ch: string, v: unknown) => { const s = String(v ?? ""), i = s.lastIndexOf(ch); return i < 0 ? "" : s.slice(i + ch.length); },
  nothing: undefined,
};
