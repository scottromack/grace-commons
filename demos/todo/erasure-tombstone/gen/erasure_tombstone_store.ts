// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/erasure-tombstone.idd by tools/grace/lower_store.py: the atom's table (Execution
// Contract, Data layer contract) and the read plan of each action, read off the lowered actions' terms.

import type { Table, Plan } from "../../store/store.js";

export const table: Table & { read: { now: string; records: string } } = {"name": "erasure_tombstones", "record": "erasure tombstone", "key": ["destroyedPattern", "destroyedId"], "columns": [{"field": "destroyedId", "column": "destroyed_id", "kind": "text"}, {"field": "destroyedPattern", "column": "destroyed_pattern", "kind": "text"}, {"field": "destructionInstant", "column": "destruction_instant", "kind": "text"}, {"field": "authorityKind", "column": "authority_kind", "kind": "text"}, {"field": "authorityRef", "column": "authority_ref", "kind": "text"}, {"field": "actorRef", "column": "actor_ref", "kind": "text"}], "read": {"now": "now", "records": "erasureTombstones"}};

export const plans: Record<string, Plan> = {
  recordDestruction: {"inputs": ["destroyedPattern", "destroyedId", "authorityKind", "authorityRef", "actorRef"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "destroyedId", "from": {"input": "destroyedId"}}, {"field": "destroyedPattern", "from": {"input": "destroyedPattern"}}]}]},
  readTombstone: {"inputs": ["destroyedPattern", "destroyedId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "destroyedId", "from": {"input": "destroyedId"}}, {"field": "destroyedPattern", "from": {"input": "destroyedPattern"}}]}]},
  listDestroyed: {"inputs": ["destroyedPattern", "windowStart", "windowEnd", "continuationKey"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "destroyedPattern", "from": {"input": "destroyedPattern"}}]}]},
};
