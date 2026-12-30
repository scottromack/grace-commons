// ai-built (capability.sdd): Capability's table and the read plan of each action it holds (library/atoms/capability.idd), in the shape tools/grace/lower_store.py writes for a lowered atom, so store/runner.ts runs it as it
// runs one. A capability is identified by its token digest (Identity 1), the record carrying the digest in place of
// the token (State 17; Execution Contract Logic confinement 21); the host supplies the digest, the token material and
// the capability id at the seam for an Allocate (Identity 4, 14; Capability requirement 10, 11), and the digest of the
// token a Redeem or a Read's filter carries (Term token digest). The expiry instant is optional: a capability allocated
// with no expiry carries none, its column empty (Operation 81). The revocation fields keep their columns, empty until a
// Revoke Capabilities For Scope stamps them (State 7); Revoke is not held.
import type { Table, Plan } from "../store/store.js";

export const table: Table & { read: { now: string; allocated: string; allocatedMore: string[]; records: string } } = {
  name: "capabilities", record: "capability", key: "tokenDigest",
  columns: [{ field: "tokenDigest", column: "_id", kind: "text" },
            { field: "capabilityId", column: "capability_id", kind: "text" },
            { field: "allocatorRef", column: "allocator_ref", kind: "text" },
            { field: "scope", column: "scope", kind: "text" },
            { field: "maxRedemptions", column: "max_redemptions", kind: "int" },
            { field: "remainingRedemptions", column: "remaining_redemptions", kind: "int" },
            { field: "allocatedAt", column: "allocated_at", kind: "text" },
            { field: "expiresAt", column: "expires_at", kind: "optional" },
            { field: "status", column: "status", kind: "member", members: ["allocated", "redeemed", "revoked"] },
            { field: "redeemedAt", column: "redeemed_at", kind: "optional" },
            { field: "revokedAt", column: "revoked_at", kind: "optional" },
            { field: "revokedByRef", column: "revoked_by_ref", kind: "optional" },
            { field: "revocationReason", column: "revocation_reason", kind: "optional" }],
  read: { now: "now", allocated: "allocatedTokenDigest", allocatedMore: ["allocatedCapabilityId", "allocatedCapabilityToken"],
          records: "capabilities" },
};

/** Every capability, read by its stored status, for a Read's filter (Term filter matches on the record), the whole
 *  match and no cap (Execution Contract Read 6). */
const everyStatus = ["allocated", "redeemed", "revoked"].map((m, i) =>
  ({ name: `r${i + 1}`, kind: "set" as const, where: [{ field: "status", from: { member: m } }] }));
export const plans: Record<string, Plan> = {
  // Allocate reads the token digest the host supplied for the call, so a digest a retained capability carries is
  // refused and a concurrent Allocate of the same digest fails its commit's check (Invariant 12.2)
  allocate: { inputs: ["allocatorRef", "scope", "maxRedemptions", "lifespan"],
              reads: [{ name: "r1", kind: "key", where: [{ field: "tokenDigest", from: { seam: "allocatedTokenDigest" } }] }] },
  // Redeem reads the capability its token's digest names, the digest the host supplied at the seam
  redeem: { inputs: ["capabilityToken"], reads: [{ name: "r1", kind: "key", where: [{ field: "tokenDigest", from: { seam: "tokenDigest" } }] }] },
  read: { inputs: ["filter"], reads: everyStatus, seam: ["tokenDigest"] },
  // Revoke Capabilities For Scope reads the capabilities of the allocator reference and the scope still allocated
  revokeCapabilitiesForScope: { inputs: ["allocatorRef", "scope", "revokedByRef", "reason"],
    reads: [{ name: "r1", kind: "set", where: [{ field: "allocatorRef", from: { input: "allocatorRef" } }, { field: "scope", from: { input: "scope" } },
                                               { field: "status", from: { member: "allocated" } }] }] },
};
