// ai-built (calendar-time.sdd): Calendar Time's Open, Change, Read and Day against the page's own rules, case tables and
// examples (library/atoms/calendar-time.idd at 35a994e2: Operation 1 to 12, 39, 40, Term day start, Term day end, Term
// default place, Capability requirement 6, the conformance table's Day rows, the section titled Midnight that never
// comes, and a day skipped whole).
import { test } from "node:test";
import assert from "node:assert/strict";
import { change, day, defaultPlaceOf, open, read } from "./calendar-time.service.js";

const rt = {};
const place = (placeId: string, timeZone: string, weekStart = "sunday") => ({ placeId, timeZone, weekStart });
const reads = (...ps: any[]) => ({ now: "2026-12-09T12:00:00Z", allocatedPlaceId: "p9", places: ps });
const tag = (r: any) => (r.tag === "left" ? `left:${r.value.tag}` : "right");

test("Open records one place under the place id the seam supplies, and answers it (Operation 3, 4)", () => {
  const r: any = open(rt, reads(), "America/Chicago", "sunday");
  assert.equal(tag(r), "right");
  assert.equal(r.value.answer, "p9");
  assert.deepEqual(r.value.writes, [{ tag: "record", value: { placeId: "p9", timeZone: "America/Chicago", weekStart: "sunday" } }]);
});

test("Open of a link to a zone is admitted, held as the call carries it (Term zone names: US/Central)", () => {
  const r: any = open(rt, reads(), "US/Central", "monday");
  assert.equal(tag(r), "right");
  assert.equal(r.value.writes[0].value.timeZone, "US/Central");
});

test("Open refuses a time zone no zone name matches, code point for code point (Operation 1; Identity 4)", () => {
  assert.equal(tag(open(rt, reads(), "America/Chicag", "sunday")), "left:unknownTimeZone");
  assert.equal(tag(open(rt, reads(), "america/chicago", "sunday")), "left:unknownTimeZone");
  assert.equal(tag(open(rt, reads(), "Mars/Olympus", "sunday")), "left:unknownTimeZone");
  assert.equal(tag(open(rt, reads(), "", "sunday")), "left:unknownTimeZone");
  assert.equal(tag(open(rt, reads(), 7 as any, "sunday")), "left:unknownTimeZone");
});

test("Open refuses a week start that is no day of the week, after the time zone (Operation 2; refuses line)", () => {
  assert.equal(tag(open(rt, reads(), "America/Chicago", "someday")), "left:invalidWeekStart");
  assert.equal(tag(open(rt, reads(), "Nowhere/Here", "someday")), "left:unknownTimeZone");
});

test("Read answers the place that exists, writing nothing (Operation 9)", () => {
  const r: any = read(rt, reads(place("p1", "America/Chicago")), "p1");
  assert.deepEqual(r.value.answer, { placeId: "p1", timeZone: "America/Chicago", weekStart: "sunday" });
  assert.deepEqual(r.value.writes, []);
});

test("Read of a place id no Open answered answers it in the default place, UTC and sunday where none is declared (Operation 39; Term default place)", () => {
  const r: any = read(rt, reads(), "p404");
  assert.equal(tag(r), "right");
  assert.deepEqual(r.value.answer, { placeId: "p404", timeZone: "UTC", weekStart: "sunday" });
  assert.deepEqual(r.value.writes, []);
});

test("Read of a place id no Open answered answers the deployment's declared default place (Operation 39; Capability requirement 6)", () => {
  const declared = { defaultPlace: { timeZone: "Europe/Berlin", weekStart: "monday" } };
  assert.deepEqual((read(declared, reads(), "p404") as any).value.answer,
                   { placeId: "p404", timeZone: "Europe/Berlin", weekStart: "monday" });
  // a place that exists reads as its own, whatever the default place (Operation 9)
  assert.deepEqual((read(declared, reads(place("p1", "America/Chicago")), "p1") as any).value.answer,
                   { placeId: "p1", timeZone: "America/Chicago", weekStart: "sunday" });
});

test("A declared default place outside the zone names or the days of the week is not admitted (Capability requirement 6)", () => {
  assert.throws(() => defaultPlaceOf({ defaultPlace: { timeZone: "Mars/Olympus", weekStart: "monday" } }), /Capability requirement 6/);
  assert.throws(() => defaultPlaceOf({ defaultPlace: { timeZone: "UTC", weekStart: "someday" } }), /Capability requirement 6/);
  assert.deepEqual(defaultPlaceOf({}), { timeZone: "UTC", weekStart: "sunday" });
});

test("Day answers the day start and the day end of a date in the place, writing nothing (Operation 12)", () => {
  const r: any = day(rt, reads(place("p1", "America/Chicago")), "p1", "2026-12-09");
  assert.deepEqual(r.value.answer, { dayStart: "2026-12-09T06:00:00Z", dayEnd: "2026-12-10T06:00:00Z" });
  assert.deepEqual(r.value.writes, []);
});

test("Day on the nights the clocks change: 23 hours forward, 25 hours back (conformance table; Term day end)", () => {
  const p = reads(place("p1", "America/Chicago"));
  assert.deepEqual((day(rt, p, "p1", "2026-03-08") as any).value.answer,
                   { dayStart: "2026-03-08T06:00:00Z", dayEnd: "2026-03-09T05:00:00Z" });
  assert.deepEqual((day(rt, p, "p1", "2026-11-01") as any).value.answer,
                   { dayStart: "2026-11-01T05:00:00Z", dayEnd: "2026-11-02T06:00:00Z" });
});

test("Day of a date the clock skips whole answers a day start equal to the day end (Pacific/Apia, 2011-12-30)", () => {
  const r: any = day(rt, reads(place("p1", "Pacific/Apia")), "p1", "2011-12-30");
  assert.deepEqual(r.value.answer, { dayStart: "2011-12-30T10:00:00Z", dayEnd: "2011-12-30T10:00:00Z" });
});

test("Day where midnight never comes starts when the clock first shows the date (America/Havana, 2026-03-08, 01:00)", () => {
  const r: any = day(rt, reads(place("p1", "America/Havana")), "p1", "2026-03-08");
  // the conformance table's row: 2026-03-08T05:00Z to 2026-03-09T04:00Z
  assert.deepEqual(r.value.answer, { dayStart: "2026-03-08T05:00:00Z", dayEnd: "2026-03-09T04:00:00Z" });
});

test("Day of a place id no Open answered answers on the default place's clock, UTC where none is declared (Operation 40)", () => {
  const r: any = day(rt, reads(), "p404", "2026-12-09");
  assert.equal(tag(r), "right");
  assert.deepEqual(r.value.answer, { dayStart: "2026-12-09T00:00:00Z", dayEnd: "2026-12-10T00:00:00Z" });
  assert.deepEqual(r.value.writes, []);
});

test("Day of a place id no Open answered answers on a declared default place's clock (Operation 40)", () => {
  const declared = { defaultPlace: { timeZone: "America/Chicago", weekStart: "sunday" } };
  assert.deepEqual((day(declared, reads(), "p404", "2026-03-08") as any).value.answer,
                   { dayStart: "2026-03-08T06:00:00Z", dayEnd: "2026-03-09T05:00:00Z" });
  // a place that exists reads on its own clock (Operation 12)
  assert.deepEqual((day(declared, reads(place("p1", "Pacific/Apia")), "p1", "2011-12-30") as any).value.answer,
                   { dayStart: "2011-12-30T10:00:00Z", dayEnd: "2011-12-30T10:00:00Z" });
});

test("Day refuses in the refuses line's order, invalid-date then out-of-range, for a place or none (Operation 10, 11)", () => {
  const p = reads(place("p1", "America/Chicago"));
  assert.equal(tag(day(rt, p, "p1", "2026-02-29")), "left:invalidDate");
  assert.equal(tag(day(rt, reads(), "p1", "2026-02-29")), "left:invalidDate");
  assert.equal(tag(day(rt, p, "p1", "not a date")), "left:invalidDate");
  // the page's example and its conformance table's row: `day(p1, 10000-01-01)` is out-of-range
  assert.equal(tag(day(rt, p, "p1", "10000-01-01")), "left:outOfRange");
  assert.equal(tag(day(rt, p, "p1", "10000-02-30")), "left:invalidDate");
  assert.equal(tag(day(rt, p, "p1", "0000-12-31")), "left:outOfRange");
  assert.equal(tag(day(rt, reads(), "p404", "0000-12-31")), "left:outOfRange");
  assert.equal(tag(day(rt, p, "p1", "2028-02-29")), "right");
  assert.equal(tag(day(rt, p, "p1", "9999-12-31")), "right");
  assert.equal(tag(day(rt, p, "p1", "0001-01-01")), "right");
});

test("Change gives a place the call's time zone and week start, its place id standing (Operation 6, 8; Invariant 2.1)", () => {
  const r: any = change(rt, reads(place("p1", "America/Chicago")), "p1", "Europe/Paris", "monday");
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(r.value.writes, [{ tag: "record", value: { placeId: "p1", timeZone: "Europe/Paris", weekStart: "monday" } }]);
  const ws: any = change(rt, reads(place("p1", "America/Chicago")), "p1", "America/Chicago", "monday");
  assert.deepEqual(ws.value.writes, [{ tag: "record", value: { placeId: "p1", timeZone: "America/Chicago", weekStart: "monday" } }]);
});

test("Change writes nothing where both are the place's own (Operation 7)", () => {
  const r: any = change(rt, reads(place("p1", "America/Chicago")), "p1", "America/Chicago", "sunday");
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(r.value.writes, []);
});

test("Change refuses in its refuses line's order: not-known, unknown-time-zone, invalid-week-start (Operation 5, 1, 2)", () => {
  assert.equal(tag(change(rt, reads(), "p1", "Mars/Olympus", "someday")), "left:notKnown");
  // a known place action: the default place does not answer for Change (Term known place action)
  assert.equal(tag(change({ defaultPlace: { timeZone: "UTC", weekStart: "sunday" } }, reads(), "p1", "UTC", "sunday")), "left:notKnown");
  assert.equal(tag(change(rt, reads(place("p1", "America/Chicago")), "p1", "Mars/Olympus", "someday")), "left:unknownTimeZone");
  assert.equal(tag(change(rt, reads(place("p1", "America/Chicago")), "p1", "america/chicago", "sunday")), "left:unknownTimeZone");
  assert.equal(tag(change(rt, reads(place("p1", "America/Chicago")), "p1", "America/Chicago", "someday")), "left:invalidWeekStart");
});
