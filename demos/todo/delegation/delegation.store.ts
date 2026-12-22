// ai-built (delegation.sdd): Delegation's two tables and the read plan of each action it holds, in the shape
// tools/grace/lower_store.py writes for a lowered atom, so store/runner.ts runs it as it runs one. A delegation is
// identified by the delegation id the host allocates at the seam (Identity 1, 2), a token by its capability id
// (Identity 4); a write tagged `token` stands in the tokens table, and one commit spans both (Execution Contract
// Database 1), as Event Log's streams do.
import type { Table, Plan } from "../store/store.js";

export const table: Table & { read: { now: string; allocated: string; records: string } } = {
  name: "delegations", record: "delegation", key: "delegationId",
  columns: [{ field: "delegationId", column: "_id", kind: "text" },
            { field: "personReference", column: "person_reference", kind: "text" },
            { field: "credentialId", column: "credential_id", kind: "text" },
            { field: "scope", column: "scope", kind: "text" },
            { field: "grantInstant", column: "grant_instant", kind: "text" },
            { field: "status", column: "status", kind: "member", members: ["granted", "revoked"] },
            { field: "revocationInstant", column: "revocation_instant", kind: "optional" }],
  read: { now: "now", allocated: "allocatedDelegationId", records: "delegations" },
};

export const tables: Record<string, Table & { read: { records: string } }> = {
  token: { name: "tokens", record: "token", key: "capabilityId",
           columns: [{ field: "capabilityId", column: "_id", kind: "text" },
                     { field: "delegationId", column: "delegation_id", kind: "text" }],
           read: { records: "tokens" } },
};

export const plans: Record<string, Plan> = {
  grant: { inputs: ["personReference", "credentialId", "scope"], reads: [] },
  // Add Token reads the delegation the call names and the token carrying the capability id, in the transaction that
  // writes the token (the section titled Concurrency)
  addToken: { inputs: ["delegationId", "capabilityId"],
              reads: [{ name: "r1", kind: "key", where: [{ field: "delegationId", from: { input: "delegationId" } }] },
                      { name: "r2", kind: "key", table: "token", where: [{ field: "capabilityId", from: { input: "capabilityId" } }] }] },
  // Validate Token reads the token carrying the capability id, then the delegation it was recorded under
  validateToken: { inputs: ["capabilityId"],
                   reads: [{ name: "r1", kind: "key", table: "token", where: [{ field: "capabilityId", from: { input: "capabilityId" } }] },
                           { name: "r2", kind: "key", where: [{ field: "delegationId", from: { read: "r1", field: "delegationId" } }] }] },
  revokeDelegationsForClient: { inputs: ["credentialId"],
                                reads: [{ name: "r1", kind: "set", where: [{ field: "credentialId", from: { input: "credentialId" } },
                                                                          { field: "status", from: { member: "granted" } }] }] },
};
