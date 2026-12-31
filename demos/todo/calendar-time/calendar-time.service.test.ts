// ai-built (calendar-time.sdd): what no table of runs shows, by hand. The page's runs are printed in calendar-time.test.ts
// (tools/grace/gen_tests.py), each through the runner; a call the runner would not make, an input that is no string, is
// made on the function here, and so is the day of the last date of the range, whose day end the page's runs do not write.
import { test } from "node:test";
import assert from "node:assert/strict";
import { day, open } from "./calendar-time.service.js";

const rt = {};
const place = (placeId: string, timeZone: string, weekStart = "sunday") => ({ placeId, timeZone, weekStart });
const reads = (...ps: any[]) => ({ now: "2026-12-09T12:00:00Z", allocatedPlaceId: "p9", places: ps });
const tag = (r: any) => (r.tag === "left" ? `left:${r.value.tag}` : "right");

test("Open refuses a time zone that is no string (Operation 1; Identity 4)", () => {
  assert.equal(tag(open(rt, reads(), 7 as any, "sunday")), "left:unknownTimeZone");
});

test("Day answers for the first and the last date of the range (Operation 11)", () => {
  const p = reads(place("p1", "America/Chicago"));
  assert.equal(tag(day(rt, p, "p1", "9999-12-31")), "right");
  assert.equal(tag(day(rt, p, "p1", "0001-01-01")), "right");
});
