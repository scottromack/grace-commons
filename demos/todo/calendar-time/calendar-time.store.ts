// ai-built (calendar-time.sdd): Calendar Time's table and the read plan of each action it holds, in the shape
// tools/grace/lower_store.py writes for a lowered atom, so store/runner.ts runs it as it runs one
// (library/atoms/calendar-time.idd at 35a994e2). The place id is the key the seam supplies at Open (Calendar Time
// Capability requirement 1; Identity 1); State 1: every place carries place id, time zone and week start. Change, Read
// and Day read the place by its key, which may find none: Change then refuses not-known (Operation 5), Read and Day
// answer in the default place (Operation 39, Operation 40). A day span is never stored (Term day span).
import type { Table, Plan } from "../store/store.js";

export const table: Table & { read: { now: string; allocated: string; records: string } } = {
  name: "places", record: "place", key: "placeId",
  columns: [{ field: "timeZone", column: "time_zone", kind: "text" }, { field: "weekStart", column: "week_start", kind: "text" },
            { field: "placeId", column: "_id", kind: "text" }],
  read: { now: "now", allocated: "allocatedPlaceId", records: "places" },
};

const byKey = [{ name: "r1", kind: "key" as const, where: [{ field: "placeId", from: { input: "placeId" } }] }];
export const plans: Record<string, Plan> = {
  open: { inputs: ["timeZone", "weekStart"], reads: [] },
  change: { inputs: ["placeId", "timeZone", "weekStart"], reads: byKey },
  read: { inputs: ["placeId"], reads: byKey },
  day: { inputs: ["placeId", "localDate"], reads: byKey },
};
