// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/event-log.idd by tools/grace/lower_store.py: the atom's table (Execution
// Contract, Data layer contract) and the read plan of each action, read off the lowered actions' terms.

import type { Table, Plan } from "../../store/store.js";

export const table: Table & { read: { now: string; allocated: string; records: string } } = {"name": "events", "record": "event", "key": "eventId", "columns": [{"field": "stream", "column": "stream", "kind": "bytes"}, {"field": "sequenceNumber", "column": "sequence_number", "kind": "int"}, {"field": "recordedAt", "column": "recorded_at", "kind": "text"}, {"field": "data", "column": "data", "kind": "bytes"}, {"field": "eventId", "column": "_id", "kind": "text"}], "read": {"now": "now", "allocated": "allocatedEventId", "records": "events"}};

export const plans: Record<string, Plan> = {
  append: {"inputs": ["data"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "stream", "from": {"seam": "suppliedStream"}}], "table": "eventLogStream"}]},
  read: {"inputs": ["query"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "stream", "from": {"seam": "suppliedStream"}}]}]},
  readEvent: {"inputs": ["eventId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "eventId", "from": {"input": "eventId"}}]}]},
};

// the atom's other tables, by the tag the generated Write gives a row of each (runner.ts, Atom.tables)
export const tables: Record<string, Table & { read: { records: string } }> = {"eventLogStream": {"name": "event_log_streams", "record": "Event Log stream", "key": "stream", "columns": [{"field": "stream", "column": "_id", "kind": "bytes"}, {"field": "nextSequenceNumber", "column": "next_sequence_number", "kind": "int"}], "read": {"records": "eventLogStreams"}}};
