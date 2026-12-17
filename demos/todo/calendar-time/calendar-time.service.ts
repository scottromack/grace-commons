// ai-built (calendar-time.sdd): Calendar Time's Open, Change, Read and Day, where the lowering stops on every action of the
// page (library/atoms/calendar-time.idd). Each function takes what a lowered one takes (the runtime, the read the
// runner hands it, the call's inputs) and answers as one does: right with its answer and writes, or left with the
// refusal. The time zone rules are the runtime's ICU (the IANA Time Zone Database), a stand-in counted in CORNERS.md.

type Place = { placeId: string; timeZone: string; weekStart: string };
const left = (tag: string) => ({ tag: "left", value: { tag } });
const right = (answer: unknown, writes: unknown[] = []) => ({ tag: "right", value: { answer, writes } });

/** Term day of the week (Operation 2). */
const DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"];

/** Term zone names: a name the time zone rules carry, a zone's own or a link, compared code point for code point with
 *  what the call carries (Identity 3, Identity 4): the runtime opens a calendar in it, and gives it back under the same
 *  spelling or names it as one of its own zones in another case of letters never. */
const ZONES = new Set((Intl as any).supportedValuesOf?.("timeZone") ?? []);
const LOWER = new Map([...ZONES].map((z: any) => [String(z).toLowerCase(), String(z)]));
export function inZoneNames(tz: unknown): boolean {
  if (typeof tz !== "string" || tz === "" || /\s/.test(tz)) return false;
  try { new Intl.DateTimeFormat("en-US", { timeZone: tz }); } catch { return false; }
  // a zone the rules spell in another case is not this name (Identity 4: code point for code point)
  const own = LOWER.get(tz.toLowerCase());
  return own === undefined || own === tz;
}

/** Term calendar date as written, ISO 8601's extended form, of the Gregorian calendar run back (Term calendar). */
const readDate = (s: unknown) => {
  const m = typeof s === "string" ? /^(\d{4})-(\d{2})-(\d{2})$/.exec(s) : null;
  return m ? { y: +m[1], m: +m[2], d: +m[3] } : null;
};
const monthLength = (y: number, m: number) =>
  m === 2 ? (y % 4 === 0 && (y % 100 !== 0 || y % 400 === 0) ? 29 : 28) : [4, 6, 9, 11].includes(m) ? 30 : 31;
/** Term calendar date (Operation 10). */
const isCalendarDate = (s: unknown) => { const v = readDate(s); return !!v && v.m >= 1 && v.m <= 12 && v.d >= 1 && v.d <= monthLength(v.y, v.m); };
/** Term date range (Operation 11): 0001-01-01 through 9999-12-31; a calendar date read as written compares as text. */
const inDateRange = (s: string) => s >= "0001-01-01" && s <= "9999-12-31";

/** The local date the place's clock shows at an instant (seconds since the epoch), as a number y*10000 + m*100 + d. */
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

/** Term day start: the earliest instant at which the place's clock shows the date or a later date. Every offset
 *  lies within a day of UTC, so the instant lies within a day and a half of the date's UTC midnight; found to the
 *  second by halving. */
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

/** [Open] (Operation 1, 2, 3, 4): the place id the seam supplies, one place recorded. */
export function open(_rt: any, reads: any, timeZone: string, weekStart: string): any {
  // Invariant 1.1: no place records a time zone outside the zone names (Operation 1 refuses first)
  if (!inZoneNames(timeZone)) return left("unknownTimeZone");
  // Invariant 1.2: no place records a week start that is no day of the week (Operation 2 refuses first)
  if (typeof weekStart !== "string" || !DAYS.includes(weekStart)) return left("invalidWeekStart");
  // Invariant 2.1: a place id is written once, here, the seam's fresh one; Change writes the place again under the same
  // place id (Read and Day write nothing), so no place's place id changes
  const place: Place = { placeId: reads.allocatedPlaceId, timeZone, weekStart };
  return right(place.placeId, [{ tag: "record", value: place }]);
}

const placeOf = (reads: any, placeId: unknown): Place | undefined =>
  (reads.places as Place[]).find((p) => p.placeId === placeId);

/** [Change] (Operation 1, 2, 5, 6, 7, 8): the place carries the call's time zone and week start, its place id
 *  standing; a call carrying the place's own two writes nothing; in the refuses line's order (not-known first). */
export function change(_rt: any, reads: any, placeId: string, timeZone: string, weekStart: string): any {
  const p = placeOf(reads, placeId);
  if (!p) return left("notKnown");
  if (!inZoneNames(timeZone)) return left("unknownTimeZone");
  if (typeof weekStart !== "string" || !DAYS.includes(weekStart)) return left("invalidWeekStart");
  if (p.timeZone === timeZone && p.weekStart === weekStart) return right("ok");
  return right("ok", [{ tag: "record", value: { placeId: p.placeId, timeZone, weekStart } }]);
}

/** [Read] (Operation 5, 9): the place, writing nothing (Operation 38). */
export function read(_rt: any, reads: any, placeId: string): any {
  const p = placeOf(reads, placeId);
  return p ? right({ placeId: p.placeId, timeZone: p.timeZone, weekStart: p.weekStart }) : left("notKnown");
}

/** [Day] (Operation 5, 10, 11, 12): the day start and the day end of the local date in the place, in the refuses
 *  line's order, writing nothing (Operation 38). */
export function day(_rt: any, reads: any, placeId: string, localDate_: string): any {
  const p = placeOf(reads, placeId);
  if (!p) return left("notKnown");
  if (!isCalendarDate(localDate_)) return left("invalidDate");
  if (!inDateRange(localDate_)) return left("outOfRange");
  const v = readDate(localDate_)!;
  const mid = utcMidnight(v.y, v.m, v.d);
  const start = dayStart(p.timeZone, mid);
  // Term day end: the day start of the date that follows (9999-12-31's follower lies past the range, its day start
  // computed the same way)
  const end = dayStart(p.timeZone, mid + 86400);
  return right({ dayStart: iso(start), dayEnd: iso(end) });
}
