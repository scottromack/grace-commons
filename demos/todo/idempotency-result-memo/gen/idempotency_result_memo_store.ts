// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/idempotency-result-memo.idd by tools/grace/lower_store.py: the atom's table (Execution
// Contract, Data layer contract) and the read plan of each action, read off the lowered actions' terms.

import type { Table, Plan } from "../../store/store.js";

export const table: Table & { read: { now: string; allocated: string; records: string } } = {"name": "memos", "record": "memo", "key": "memoId", "columns": [{"field": "memoId", "column": "_id", "kind": "text"}, {"field": "idempotencyKey", "column": "idempotency_key", "kind": "text"}, {"field": "requestDigest", "column": "request_digest", "kind": "text"}, {"field": "result", "column": "result", "kind": "text"}, {"field": "keptAt", "column": "kept_at", "kind": "text"}, {"field": "memoEnd", "column": "memo_end", "kind": "text"}], "read": {"now": "now", "allocated": "allocatedMemoId", "records": "memos"}};

export const plans: Record<string, Plan> = {
  keepResult: {"inputs": ["key", "requestDigest", "result"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "idempotencyKey", "from": {"input": "key"}}]}]},
  readResult: {"inputs": ["key", "requestDigest"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "idempotencyKey", "from": {"input": "key"}}]}]},
  readMemo: {"inputs": ["memoId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "memoId", "from": {"input": "memoId"}}]}]},
};
