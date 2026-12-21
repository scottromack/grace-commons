// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/ordering.idd by tools/grace/lower_store.py: the atom's table (Execution
// Contract, Data layer contract) and the read plan of each action, read off the lowered actions' terms.

import type { Table, Plan } from "../../store/store.js";

export const table: Table & { read: { now: string; records: string } } = {"name": "entries", "record": "entry", "key": ["sequenceKey", "itemId"], "columns": [{"field": "itemId", "column": "item_id", "kind": "text"}, {"field": "place", "column": "place", "kind": "int"}, {"field": "sequenceKey", "column": "sequence_key", "kind": "text"}], "read": {"now": "now", "records": "entries"}};

export const plans: Record<string, Plan> = {
  placeItem: {"inputs": ["sequenceKey", "itemId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "itemId", "from": {"input": "itemId"}}, {"field": "sequenceKey", "from": {"input": "sequenceKey"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "sequenceKey", "from": {"input": "sequenceKey"}}]}]},
  moveItem: {"inputs": ["sequenceKey", "itemId", "destination"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "itemId", "from": {"input": "itemId"}}, {"field": "sequenceKey", "from": {"input": "sequenceKey"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "sequenceKey", "from": {"input": "sequenceKey"}}]}, {"name": "r3", "kind": "set", "where": [{"field": "sequenceKey", "from": {"read": "r1", "field": "sequenceKey"}}], "after": ["r1"]}]},
  removeItem: {"inputs": ["sequenceKey", "itemId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "itemId", "from": {"input": "itemId"}}, {"field": "sequenceKey", "from": {"input": "sequenceKey"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "sequenceKey", "from": {"read": "r1", "field": "sequenceKey"}}], "after": ["r1"]}]},
  removeItemEverywhere: {"inputs": ["itemId"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "itemId", "from": {"input": "itemId"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "sequenceKey", "from": {"read": "r1", "field": "sequenceKey"}}], "after": ["r1"], "each": "r1"}]},
  removeListSequence: {"inputs": ["sequenceKey"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "sequenceKey", "from": {"input": "sequenceKey"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "sequenceKey", "from": {"read": "r1", "field": "sequenceKey"}}], "after": ["r1"], "each": "r1"}]},
  readOrder: {"inputs": ["sequenceKey"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "sequenceKey", "from": {"input": "sequenceKey"}}]}]},
};
