// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/due-date.idd by tools/grace/lower_store.py: the atom's table (Execution
// Contract, Data layer contract) and the read plan of each action, read off the lowered actions' terms.

import type { Table, Plan } from "../../store/store.js";

export const table: Table & { read: { now: string; records: string } } = {"name": "due_dates", "record": "due date", "key": ["itemReference"], "columns": [{"field": "itemReference", "column": "item_reference", "kind": "text"}, {"field": "dueDay", "column": "due_day", "kind": "text"}], "read": {"now": "now", "records": "dueDates"}};

export const plans: Record<string, Plan> = {
  inDateRange: {"inputs": ["date"], "reads": []},
  set: {"inputs": ["itemReference", "dueDay"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "itemReference", "from": {"input": "itemReference"}}]}]},
  clear: {"inputs": ["itemReference"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "itemReference", "from": {"input": "itemReference"}}]}]},
  read: {"inputs": ["itemReference"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "itemReference", "from": {"input": "itemReference"}}]}]},
};
