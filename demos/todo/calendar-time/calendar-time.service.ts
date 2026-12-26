// ai-built (calendar-time.sdd): Calendar Time's Open, Change, Read and Day, where the lowering stops on the page
// (library/atoms/calendar-time.idd at 35a994e2: Open and Change at Operation 2, Read at Operation 39). Each function takes
// what a lowered one takes (the runtime, the read the runner hands it, the call's inputs) and answers as one does: right
// with its answer and writes, or left with the refusal. The time zone rules are the runtime's ICU (the IANA Time Zone
// Database), a stand-in counted in CORNERS.md. The default place is a setting on the runtime, `defaultPlace`, its
// `timeZone` and `weekStart`; the page's own where the deployment declares none (Term default place).

type Place = { placeId: string; timeZone: string; weekStart: string };
const left = (tag: string) => ({ tag: "left", value: { tag } });
const right = (answer: unknown, writes: unknown[] = []) => ({ tag: "right", value: { answer, writes } });

/** Term day of the week (Operation 2). */
const DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"];
const isDayOfWeek = (s: unknown) => typeof s === "string" && DAYS.includes(s);

/** Term zone names: a name the time zone rules carry, a zone's own or a link, compared code point for code point with
 *  what the call carries (Identity 4): the runtime opens a calendar in it, and gives it back under the same spelling
 *  or names it as one of its own zones in another case of letters never. */
const ZONES = new Set((Intl as any).supportedValuesOf?.("timeZone") ?? []);
const LOWER = new Map([...ZONES].map((z: any) => [String(z).toLowerCase(), String(z)]));
export function inZoneNames(tz: unknown): boolean {
  if (typeof tz !== "string" || tz === "" || /\s/.test(tz)) return false;
  try { new Intl.DateTimeFormat("en-US", { timeZone: tz }); } catch { return false; }
  // a zone the rules spell in another case is not this name (Identity 4: code point for code point)
  const own = LOWER.get(tz.toLowerCase());
  return own === undefined || own === tz;
}

/** Term default place: the time zone and the week start Read and Day answer in for a place id no Open answered; the
 *  time zone UTC and the week start sunday where a deployment declares none. A declared one is admitted only where
 *  its time zone is among the zone names and its week start a day of the week (Capability requirement 6; Term bounds:
 *  default place); a declaration outside it is the deployment's fault, raised, never an answer of the atom. */
const PAGE_DEFAULT_PLACE = { timeZone: "UTC", weekStart: "sunday" };
export function defaultPlaceOf(rt: any): { timeZone: string; weekStart: string } {
  const declared = rt?.defaultPlace;
  if (declared === undefined || declared === null) return PAGE_DEFAULT_PLACE;
  if (!inZoneNames(declared.timeZone) || !isDayOfWeek(declared.weekStart))
    throw new Error(`Calendar Time Capability requirement 6: the declared default place ${JSON.stringify(declared)} ` +
                    "carries a time zone outside the zone names or a week start that is no day of the week");
  return { timeZone: declared.timeZone, weekStart: declared.weekStart };
}

/** Term calendar date as written, ISO 8601's extended form, of the Gregorian calendar run back (Term calendar): a year
 *  of four digits, or of more with no leading zero, as the page's own 10000-01-01 is written (Operation 11's example
 *  and the conformance table's row, a calendar date outside the date range), then the month and the day of two. */
const readDate = (s: unknown) => {
  const m = typeof s === "string" ? /^(\d{4}|[1-9]\d{4,})-(\d{2})-(\d{2})$/.exec(s) : null;
  return m ? { y: +m[1], m: +m[2], d: +m[3] } : null;
};
/** Term month length. */
const monthLength = (y: number, m: number) =>
  m === 2 ? (y % 4 === 0 && (y % 100 !== 0 || y % 400 === 0) ? 29 : 28) : [4, 6, 9, 11].includes(m) ? 30 : 31;
/** Term calendar date (Operation 10). */
const isCalendarDate = (s: unknown) => { const v = readDate(s); return !!v && v.m >= 1 && v.m <= 12 && v.d >= 1 && v.d <= monthLength(v.y, v.m); };
/** Term date range (Operation 11): 0001-01-01 through 9999-12-31, compared by the year (0000 and five digits outside). */
const inDateRange = (s: string) => { const y = readDate(s)!.y; return y >= 1 && y <= 9999; };

/** The local date the clock of a time zone shows at an instant (seconds since the epoch), as y*10000 + m*100 + d. */
function localKey(tz: string, sec: number): number {
  const parts = new Intl.DateTimeFormat("en-US", { timeZone: tz, era: "short", year: "numeric", month: "2-digit", day: "2-digit" })
    .formatToParts(new Date(sec * 1000));
  const get = (t: string) => parts.find((p) => p.type === t)?.value ?? "";
  const y = Number(get("year")) * (get("era").startsWith("B") ? -1 : 1);
  return y * 10000 + Number(get("month")) * 100 + Number(get("day"));
}
/** The instant (seconds) of 00:00:00 UTC on a calendar date; a year under 100 kept as written (no 1900s shift). */
function utcMidnight(y: number, m: number, d: number): number {
  const t = new Date(0); t.setUTCFullYear(y, m - 1, d); t.setUTCHours(0, 0, 0, 0);
  return Math.floor(t.getTime() / 1000);
}
const iso = (sec: number) => new Date(sec * 1000).toISOString().replace(/\.000Z$/, "Z");

/** Term day start: the earliest instant at which the clock shows the date or a later date. Every offset lies within a
 *  day of UTC, so the instant lies within a day and a half of the date's UTC midnight; found to the second by halving. */
function dayStart(tz: string, mid: number): number {
  const t = new Date(mid * 1000);
  const want = t.getUTCFullYear() * 10000 + (t.getUTCMonth() + 1) * 100 + t.getUTCDate();
  let lo = mid - 36 * 3600, hi = mid + 36 * 3600;   // localKey(lo) < want <= localKey(hi)
  while (hi - lo > 1) {
    const at = Math.floor((lo + hi) / 2);
    if (localKey(tz, at) >= want) hi = at; else lo = at;
  }
  return hi;
}

/** [Open] (Operation 1, 2, 3, 4): the place id the seam supplies, one place recorded, in the refuses line's order
 *  (unknown-time-zone, invalid-week-start; storage-failure is the runner's, Execution Contract Read 4). */
export function open(_rt: any, reads: any, timeZone: string, weekStart: string): any {
  // Operation 1 (Invariant 1.1: no place records a time zone outside the zone names)
  if (!inZoneNames(timeZone)) return left("unknownTimeZone");
  // Operation 2 (Invariant 1.2: no place records a week start that is no day of the week)
  if (!isDayOfWeek(weekStart)) return left("invalidWeekStart");
  // Operation 3: exactly one place, carrying the seam's place id (Capability requirement 1; Identity 1, Identity 2) and
  // the call's time zone and week start, held as the call carries them (Execution Contract Input 5); State 1.
  // Invariant 2.1: a place id is written once, here; Change writes the place again under the same place id, and Read
  // and Day write nothing (Execution Contract Primitive 1), so no place's place id changes.
  const place: Place = { placeId: reads.allocatedPlaceId, timeZone, weekStart };
  // Operation 4
  return right(place.placeId, [{ tag: "record", value: place }]);
}

/** Identity 1: a place found by its place id; State 2: none is ever taken out, so none is written here. */
const placeOf = (reads: any, placeId: unknown): Place | undefined =>
  (reads.places as Place[]).find((p) => p.placeId === placeId);

/** [Change] (Operation 1, 2, 5, 6, 7, 8), a zone action and a known place action, in the refuses line's order:
 *  not-known, unknown-time-zone, invalid-week-start (storage-failure is the runner's). */
export function change(_rt: any, reads: any, placeId: string, timeZone: string, weekStart: string): any {
  const p = placeOf(reads, placeId);
  // Operation 5 (Term known place action)
  if (!p) return left("notKnown");
  // Operation 1, Operation 2
  if (!inZoneNames(timeZone)) return left("unknownTimeZone");
  if (!isDayOfWeek(weekStart)) return left("invalidWeekStart");
  // Operation 7: both equal the place's own (Identity 4: code point for code point), no write; Operation 8
  if (p.timeZone === timeZone && p.weekStart === weekStart) return right("ok");
  // Operation 6: the place carries the call's time zone and week start, its place id standing (Invariant 2.1)
  return right("ok", [{ tag: "record", value: { placeId: p.placeId, timeZone, weekStart } }]);
}

/** [Read] (Operation 9, 39): refuses nothing, writes nothing (Term query action). */
export function read(rt: any, reads: any, placeId: string): any {
  const p = placeOf(reads, placeId);
  // Operation 9: a place exists for the place id, its place id, time zone and week start
  if (p) return right({ placeId: p.placeId, timeZone: p.timeZone, weekStart: p.weekStart });
  // Operation 39: no place for the place id, the place id with the default place's time zone and week start
  const d = defaultPlaceOf(rt);
  return right({ placeId, timeZone: d.timeZone, weekStart: d.weekStart });
}

/** [Day] (Operation 10, 11, 12, 40), a date action, in the refuses line's order: invalid-date, out-of-range; writes
 *  nothing (Term query action). */
export function day(rt: any, reads: any, placeId: string, localDate: string): any {
  // Operation 10, Operation 11
  if (!isCalendarDate(localDate)) return left("invalidDate");
  if (!inDateRange(localDate)) return left("outOfRange");
  // Operation 12 on the place's clock; Operation 40 on the default place's where no place exists for the place id
  const p = placeOf(reads, placeId);
  const timeZone = p ? p.timeZone : defaultPlaceOf(rt).timeZone;
  const v = readDate(localDate)!;
  const mid = utcMidnight(v.y, v.m, v.d);
  // Term day start
  const start = dayStart(timeZone, mid);
  // Term day end: the day start of the date that follows (9999-12-31's follower lies past the range, its day start
  // computed the same way); Term day span: computed here, never stored
  const end = dayStart(timeZone, mid + 86400);
  return right({ dayStart: iso(start), dayEnd: iso(end) });
}
