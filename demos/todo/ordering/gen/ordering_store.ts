// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/ordering.idd by tools/grace/lower_store.py: the atom's table (Execution
// Contract, Data layer contract) and the read plan of each action, read off the lowered actions' terms.

import type { Table, Plan } from "../../store/store.js";

export const table: Table & { read: { now: string; records: string } } = {"name": "entries", "record": "entry", "key": ["listId", "itemId"], "columns": [{"field": "itemId", "column": "item_id", "kind": "text"}, {"field": "place", "column": "place", "kind": "int"}, {"field": "listId", "column": "list_id", "kind": "text"}], "read": {"now": "now", "records": "entries"}};

export const plans: Record<string, Plan> = {
  placeItem: {"inputs": ["listId", "itemId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "itemId", "from": {"input": "itemId"}}, {"field": "listId", "from": {"input": "listId"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "listId", "from": {"input": "listId"}}]}]},
  moveItem: {"inputs": ["listId", "itemId", "destination"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "itemId", "from": {"input": "itemId"}}, {"field": "listId", "from": {"input": "listId"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "listId", "from": {"input": "listId"}}]}, {"name": "r3", "kind": "set", "where": [{"field": "listId", "from": {"read": "r1", "field": "listId"}}], "after": ["r1"]}]},
  removeItem: {"inputs": ["listId", "itemId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "itemId", "from": {"input": "itemId"}}, {"field": "listId", "from": {"input": "listId"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "listId", "from": {"read": "r1", "field": "listId"}}], "after": ["r1"]}]},
  removeItemEverywhere: {"inputs": ["itemId"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "itemId", "from": {"input": "itemId"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "listId", "from": {"read": "r1", "field": "listId"}}], "after": ["r1"], "each": "r1"}]},
  removeListSequence: {"inputs": ["listId"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "listId", "from": {"input": "listId"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "listId", "from": {"read": "r1", "field": "listId"}}], "after": ["r1"], "each": "r1"}]},
  readOrder: {"inputs": ["listId"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "listId", "from": {"input": "listId"}}]}]},
};
