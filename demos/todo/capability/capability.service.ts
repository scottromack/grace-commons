// ai-built (capability.sdd): Capability's Allocate, Redeem and Read, where the lowering stops on Redeem, Revoke and
// Read of the page (library/atoms/capability.idd). Each function takes what a lowered one takes (the runtime, the read
// the runner hands it, the call's inputs) and answers as one does: right with its answer and writes, or left with the
// refusal. Revoke is left on purpose (Shared Todo calls Allocate, Redeem and Read alone).

type Status = { tag: "allocated" } | { tag: "redeemed" } | { tag: "revoked" };
type Opt<T> = { tag: "given"; value: T } | { tag: "none" };
type Capability = {
  tokenDigest: string; capabilityId: string; allocatorRef: string; scope: string; maxRedemptions: number;
  remainingRedemptions: number; allocatedAt: string; expiresAt: Opt<string>; status: Status; redeemedAt: Opt<string>;
  revokedAt: Opt<string>; revokedByRef: Opt<string>; revocationReason: Opt<string>;
};
const none = { tag: "none" } as const;
const given = <T>(value: T) => ({ tag: "given" as const, value });
const left = (tag: string) => ({ tag: "left", value: { tag } });
const right = (answer: unknown, writes: unknown[] = []) => ({ tag: "right", value: { answer, writes } });

/** Term maximum length: 1,024 code points where the deployment declares none; Execution Contract Input 2 counts code
 *  points. */
const capOf = (rt: any) => (typeof rt?.stringCap === "number" ? rt.stringCap : 1024);
/** Term default capability lifespan: 24 hours, in whole seconds, where the deployment configures none (Capability
 *  requirement 6). */
const defaultLifespanOf = (rt: any) => (typeof rt?.defaultCapabilityLifespan === "number" ? rt.defaultCapabilityLifespan : 86400);
/** Term no expiry: the string `no-expiry`, the one lifespan that is no window length and is not malformed. */
export const NO_EXPIRY = "no-expiry";
/** Term blank (GRACE-lang): the empty string or White_Space code points alone. */
const blank = (rt: any, s: string) => (typeof rt?.isBlank === "function" ? rt.isBlank(s) : /^\s*$/u.test(s));
/** Execution Contract Input 1 and Input 3: a string input is malformed where it is no string (or ill-formed text). */
const malformed = (rt: any, s: unknown) => typeof s !== "string" || (typeof rt?.isMalformed === "function" && rt.isMalformed(s));
const over = (rt: any, s: string) => [...s].length > capOf(rt);
/** GRACE-lang Term blank, of a whole number: the call carries none (Max Redemptions, Lifespan). */
const blankNumber = (n: unknown) => n == null;
/** Term whole count, Term window length: a whole number, carried as a number and never as text. */
const whole = (n: unknown): n is number => typeof n === "number" && Number.isInteger(n);
/** Execution Contract Logic confinement 10: an instant's order. */
const at = (i: string) => Date.parse(i);
const plusSeconds = (rt: any, i: string, n: number) =>
  typeof rt?.instantPlusSeconds === "function" ? rt.instantPlusSeconds(i, n) : new Date(at(i) + n * 1000).toISOString();

/** Term lapsed: stored allocated, carrying an expiry instant, and now DOES NOT PRECEDE it; a capability carrying no
 *  expiry instant never lapses (Invariant 10.1). */
// Invariant 6.3, Invariant 6.4, Invariant 7.3, Invariant 7.4, Invariant 13.1, Invariant 13.2, Invariant 13.3: a lapse is
// derived here and never written: no stored expired status, no stamp, no write, the record standing allocated
const lapsed = (c: Capability, now: string) =>
  c.status.tag === "allocated" && c.expiresAt?.tag === "given" && !(at(now) < at(c.expiresAt.value));
/** Term effective status: expired where the capability is lapsed, the stored status otherwise (Expiry 6, 7). */
// Invariant 13.4: the effective status rests on the stored status, the expiry instant and now alone
const effective = (c: Capability, now: string) => (lapsed(c, now) ? "expired" : c.status.tag);

/** Code point order (Execution Contract Logic confinement 10): code point by code point, a prefix first. */
const byCodePoint = (a: string, b: string) => {
  const x = [...a], y = [...b];
  for (let i = 0; i < Math.min(x.length, y.length); i++) { const d = x[i].codePointAt(0)! - y[i].codePointAt(0)!; if (d) return d; }
  return x.length - y.length;
};

const recs = (reads: any): Capability[] => (Array.isArray(reads?.capabilities) ? reads.capabilities : []);

/** [Allocate] (Operation 1 to 17, 70, 72, 73, 79, 81; String 7): one capability recorded in allocated, carrying the
 *  token digest and the capability id the host supplied at the seam (Identity 4, 14, 17; Operation 72, 79), answering
 *  the token material the seam supplied, unchanged, and the capability id. */
export function allocate(rt: any, reads: any, allocatorRef: string, scope: string, maxRedemptions?: unknown,
                         lifespan?: unknown): any {
  // Operation 4, 5, String 7, Execution Contract Input 1: a blank, over-long or malformed allocator reference or scope
  for (const s of [allocatorRef, scope]) if (malformed(rt, s) || blank(rt, s) || over(rt, s)) return left("invalidRequest");
  // Operation 6 to 9, 70: a supplied max redemptions is a whole number above zero; none applies the single-use default
  if (!blankNumber(maxRedemptions) && (!whole(maxRedemptions) || maxRedemptions <= 0)) return left("invalidRequest");
  // Operation 10, 12, 13, 70, 81: a lifespan is blank (the default), no expiry, or a window length above zero
  const noExpiry = lifespan === NO_EXPIRY;
  if (!blankNumber(lifespan) && !noExpiry && (!whole(lifespan) || lifespan <= 0)) return left("invalidRequest");
  const max = blankNumber(maxRedemptions) ? 1 : (maxRedemptions as number);
  const life = blankNumber(lifespan) ? defaultLifespanOf(rt) : (lifespan as number);
  // Invariant 12.1, Invariant 12.2, Invariant 12.4: Allocate reads the token digest the seam supplied (its plan's key
  // read, checked again at commit); one a retained capability carries is refused, and nothing is written (Term token
  // material: Allocate answers storage-failure)
  if (recs(reads).some((r) => r.tokenDigest === reads.allocatedTokenDigest)) return left("storageFailure");
  // Invariant 5.1: every capability carries the allocator reference; Invariant 10.2: no expiry instant only where the
  // call carried no expiry
  const capability: Capability = {
    tokenDigest: reads.allocatedTokenDigest, capabilityId: reads.allocatedCapabilityId, allocatorRef, scope,
    maxRedemptions: max, remainingRedemptions: max,   // Operation 17; Invariant 2.3: never above the max from here on
    allocatedAt: reads.now,                            // Operation 14
    // Operation 15, Term expiry deadline (allocated_at + lifespan); Operation 81: no expiry instant for no expiry
    expiresAt: noExpiry ? none : given(plusSeconds(rt, reads.now, life)),
    status: { tag: "allocated" },                     // Operation 2
    // Invariant 6.2, Invariant 6.5, Invariant 6.6, Invariant 6.7, Invariant 9.1, Invariant 9.2, Invariant 9.3: no
    // action held here writes a revocation field (Revoke is not held), so no capability stands revoked by this piece
    redeemedAt: none, revokedAt: none, revokedByRef: none, revocationReason: none,
  };
  return right({ tag: "allocated", value: { capabilityToken: reads.allocatedCapabilityToken, capabilityId: reads.allocatedCapabilityId } },
               [{ tag: "record", value: capability }]);   // Operation 1, 73
}

/** [Redeem] (Operation 19 to 33, 69, 71, 75): by the token digest the host supplied at the seam for the token the call
 *  carries; no identity taken or recorded (Operation 21, 22; Invariant 3.4). */
// Invariant 3.1, Invariant 3.2, Invariant 3.3, Invariant 5.3: the token is the whole call; no identity is taken, checked
// or inferred
export function redeem(rt: any, reads: any, capabilityToken: string): any {
  const invalid = (tag: string) => right({ tag: "invalid", value: { tag } });
  // Operation 75: a malformed or over-cap token names no capability
  if (malformed(rt, capabilityToken) || over(rt, capabilityToken)) return invalid("notKnown");
  const c = recs(reads).find((r) => r.tokenDigest === reads.tokenDigest);
  if (!c) return invalid("notKnown");                                   // Operation 23
  // Invariant 7.1, Invariant 7.2: a redeemed or revoked capability is never written again
  if (c.status.tag === "redeemed") return invalid("exhausted");          // Operation 24
  if (c.status.tag === "revoked") return invalid("revoked");             // Operation 25
  if (lapsed(c, reads.now)) return invalid("expired");                   // Operation 26, 27, 31: nothing written
  // Operation 69, 71: the counter falls by one; Operation 32, 33: at zero the capability stands redeemed, stamped now;
  // Invariant 1.1, 8.1: every other recorded field stands as read; Invariant 2.1: the counter only falls; Invariant 2.5:
  // a live capability's counter is above zero (Check 2.4), so it stops at zero; Invariant 4.4: each success lowers it
  // by one, so the successes never exceed the max; Invariant 6.1: at zero it stands redeemed with its instant;
  // Invariant 8.1: the scope stands; Invariant 11.1, Invariant 11.2: no action held here removes a capability
  const remaining = c.remainingRedemptions - 1;
  const after: Capability = remaining === 0
    ? { ...c, remainingRedemptions: 0, status: { tag: "redeemed" }, redeemedAt: given(reads.now) }
    : { ...c, remainingRedemptions: remaining };
  return right({ tag: "redeemed", value: { scope: c.scope, allocatorRef: c.allocatorRef } },   // Operation 29
               [{ tag: "record", value: after }]);
}

/** Term filter: capability id, capability token (matched by its token digest, the one the host supplied at the seam
 *  for the filter's token), allocator reference, any combination or none; a blank value, a value over the cap, a value
 *  that is no string (two values for one field), or any other field matches none (Operation 68, 77, 78). */
function matches(rt: any, filter: unknown, c: Capability, digest: unknown): boolean {
  if (filter == null || typeof filter !== "object" || Array.isArray(filter)) return false;
  for (const [k, v] of Object.entries(filter as Record<string, unknown>)) {
    if (malformed(rt, v) || blank(rt, v as string) || over(rt, v as string)) return false;
    if (k === "capabilityId") { if (c.capabilityId !== v) return false; }
    else if (k === "capabilityToken") { if (typeof digest !== "string" || c.tokenDigest !== digest) return false; }
    else if (k === "allocatorRef") { if (c.allocatorRef !== v) return false; }
    else return false;
  }
  return true;
}

/** [Read] (Operation 50 to 54, 68, 74, 77, 78): every capability the filter matches, each whole with its effective
 *  status and capability id, writing nothing; in the order Execution Contract Read 5 gives a read naming none: the
 *  allocation instant, earliest first, then the capability id ascending. */
export function read(rt: any, reads: any, filter: unknown): any {
  const out = recs(reads).filter((c) => matches(rt, filter, c, reads.tokenDigest))
    .sort((a, b) => at(a.allocatedAt) - at(b.allocatedAt) || byCodePoint(a.capabilityId, b.capabilityId))
    .map((c) => ({ ...c, effectiveStatus: effective(c, reads.now) }));
  return right(out);
}
