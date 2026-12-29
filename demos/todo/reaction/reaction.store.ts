// ai-built (reaction.sdd): Reaction's table and the read plan of each action it holds, in the shape
// tools/grace/lower_store.py writes for a lowered atom, so store/runner.ts runs it as it runs one. A reaction is
// identified by its triple (Identity 1), the key's three fields in order; no host allocates it.
import type { Table, Plan } from "../store/store.js";

export const table: Table & { read: { now: string; records: string } } = {
  name: "reactions", record: "reaction", key: ["personReference", "itemReference", "reactionName"],
  columns: [{ field: "personReference", column: "person_reference", kind: "text" },
            { field: "itemReference", column: "item_reference", kind: "text" },
            { field: "reactionName", column: "reaction_name", kind: "text" },
            { field: "firstReactedInstant", column: "first_reacted_instant", kind: "text" },
            { field: "status", column: "status", kind: "member", members: ["held", "withdrawn"] }],
  read: { now: "now", records: "reactions" },
};

const item = { field: "itemReference", from: { input: "itemReference" } };
const pair = [item, { field: "personReference", from: { input: "personReference" } }];
const triple = [...pair, { field: "reactionName", from: { input: "reactionName" } }];
const heldOnItem = [item, { field: "status", from: { member: "held" } }];
export const plans: Record<string, Plan> = {
  // React reads the triple's own reaction (Operation 5 to 9) and every held reaction carrying the item reference: the
  // held ones Operation 36 numbers against the item cap, the rivals among them (Term rival, Term surplus rival)
  react: { inputs: ["personReference", "itemReference", "reactionName"],
           reads: [{ name: "r1", kind: "key", where: triple }, { name: "r2", kind: "set", where: heldOnItem }] },
  withdraw: { inputs: ["personReference", "itemReference", "reactionName"], reads: [{ name: "r1", kind: "key", where: triple }] },
  // Clear reads every held reaction carrying the item reference (Operation 31, Operation 32)
  clear: { inputs: ["itemReference"], reads: [{ name: "r1", kind: "set", where: heldOnItem }] },
  lookUp: { inputs: ["personReference", "itemReference"], reads: [{ name: "r1", kind: "set", where: pair }] },
  count: { inputs: ["itemReference"], reads: [{ name: "r1", kind: "set", where: [item] }] },
};
