// ai-built (calendar-time.sdd): Calendar Time's Open, Read and Day against the page's own rules and examples
// (library/atoms/calendar-time.idd: Operation 1 to 5, 9 to 12, Term day start, Term day end, the section titled
// Midnight that never comes, and a day skipped whole).
import { test } from "node:test";
import assert from "node:assert/strict";
import { change, day, open, read } from "./calendar-time.service.js";

const rt = {};
const place = (placeId: string, timeZone: string) => ({ placeId, timeZone, weekStart: "sunday" });
const reads = (...ps: any[]) => ({ now: "2026-12-09T12:00:00Z", allocatedPlaceId: "p9", places: ps });
const tag = (r: any) => (r.tag === "left" ? `left:${r.value.tag}` : "right");

test("Open records one place under the place id the seam supplies, and answers it (Operation 3, 4)", () => {
  const r: any = open(rt, reads(), "America/Chicago", "sunday");
  assert.equal(tag(r), "right");
  assert.equal(r.value.answer, "p9");
  assert.deepEqual(r.value.writes, [{ tag: "record", value: { placeId: "p9", timeZone: "America/Chicago", weekStart: "sunday" } }]);
});

test("Open of a link to a zone is admitted (Term zone names: US/Central)", () => {
  assert.equal(tag(open(rt, reads(), "US/Central", "monday")), "right");
});

test("Open refuses a time zone no zone name matches, code point for code point (Operation 1; Identity 4)", () => {
  assert.equal(tag(open(rt, reads(), "Mars/Olympus", "sunday")), "left:unknownTimeZone");
  assert.equal(tag(open(rt, reads(), "america/chicago", "sunday")), "left:unknownTimeZone");
  assert.equal(tag(open(rt, reads(), "", "sunday")), "left:unknownTimeZone");
  assert.equal(tag(open(rt, reads(), 7 as any, "sunday")), "left:unknownTimeZone");
});

test("Open refuses a week start that is no day of the week, after the time zone (Operation 2)", () => {
  assert.equal(tag(open(rt, reads(), "America/Chicago", "funday")), "left:invalidWeekStart");
  assert.equal(tag(open(rt, reads(), "Nowhere/Here", "funday")), "left:unknownTimeZone");
});

test("Read answers the place, and not-known for a place id no place carries (Operation 9, 5)", () => {
  const r: any = read(rt, reads(place("p1", "America/Chicago")), "p1");
  assert.deepEqual(r.value.answer, { placeId: "p1", timeZone: "America/Chicago", weekStart: "sunday" });
  assert.deepEqual(r.value.writes, []);
  assert.equal(tag(read(rt, reads(), "p1")), "left:notKnown");
});

test("Day answers the day start and the day end of a date in the place, writing nothing (Operation 12, 38)", () => {
  const r: any = day(rt, reads(place("p1", "America/Chicago")), "p1", "2026-12-09");
  assert.deepEqual(r.value.answer, { dayStart: "2026-12-09T06:00:00Z", dayEnd: "2026-12-10T06:00:00Z" });
  assert.deepEqual(r.value.writes, []);
});

test("Day on the nights the clocks change: 23 hours forward, 25 hours back (Term day end)", () => {
  const p = reads(place("p1", "America/Chicago"));
  assert.deepEqual((day(rt, p, "p1", "2026-03-08") as any).value.answer,
                   { dayStart: "2026-03-08T06:00:00Z", dayEnd: "2026-03-09T05:00:00Z" });
  assert.deepEqual((day(rt, p, "p1", "2026-11-01") as any).value.answer,
                   { dayStart: "2026-11-01T05:00:00Z", dayEnd: "2026-11-02T06:00:00Z" });
});

test("Day of a date the clock skips whole answers a day start equal to the day end (Pacific/Apia, 2011-12-30)", () => {
  const r: any = day(rt, reads(place("p1", "Pacific/Apia")), "p1", "2011-12-30");
  assert.equal(r.value.answer.dayStart, r.value.answer.dayEnd);
});

test("Day where midnight never comes starts when the clock first shows the date (America/Havana, 2026-03-08, 01:00)", () => {
  const r: any = day(rt, reads(place("p1", "America/Havana")), "p1", "2026-03-08");
  // the clocks go from 00:00 to 01:00 on that date in Havana (UTC-5 to UTC-4): 01:00 CDT is 05:00Z
  assert.equal(r.value.answer.dayStart, "2026-03-08T05:00:00Z");
});

test("Day refuses in the refuses line's order: not-known, invalid-date, out-of-range (Operation 5, 10, 11)", () => {
  const p = reads(place("p1", "America/Chicago"));
  assert.equal(tag(day(rt, reads(), "p1", "2026-02-29")), "left:notKnown");
  assert.equal(tag(day(rt, p, "p1", "2026-02-29")), "left:invalidDate");
  assert.equal(tag(day(rt, p, "p1", "not a date")), "left:invalidDate");
  assert.equal(tag(day(rt, p, "p1", "0000-12-31")), "left:outOfRange");
  assert.equal(tag(day(rt, p, "p1", "2028-02-29")), "right");
  assert.equal(tag(day(rt, p, "p1", "9999-12-31")), "right");
  assert.equal(tag(day(rt, p, "p1", "0001-01-01")), "right");
});

test("Change gives a place the call's time zone and week start, its place id standing (Operation 6, 8; Invariant 2.1)", () => {
  const r: any = change(rt, reads(place("p1", "America/Chicago")), "p1", "Europe/Paris", "monday");
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(r.value.writes, [{ tag: "record", value: { placeId: "p1", timeZone: "Europe/Paris", weekStart: "monday" } }]);
});

test("Change writes nothing where both are the place's own (Operation 7)", () => {
  const r: any = change(rt, reads(place("p1", "America/Chicago")), "p1", "America/Chicago", "sunday");
  assert.equal(r.value.answer, "ok");
  assert.deepEqual(r.value.writes, []);
});

test("Change refuses in its refuses line's order: not-known, unknown-time-zone, invalid-week-start (Operation 5, 1, 2)", () => {
  assert.equal(tag(change(rt, reads(), "p1", "Mars/Olympus", "funday")), "left:notKnown");
  assert.equal(tag(change(rt, reads(place("p1", "America/Chicago")), "p1", "Mars/Olympus", "funday")), "left:unknownTimeZone");
  assert.equal(tag(change(rt, reads(place("p1", "America/Chicago")), "p1", "America/Chicago", "funday")), "left:invalidWeekStart");
});
