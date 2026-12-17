// ai-built (reaction.sdd): Reaction's React, Withdraw, Look Up and Count, where the lowering stops on every action of
// the page (library/atoms/reaction.idd). Each function takes what a lowered one takes (the runtime, the read the runner
// hands it, the call's inputs) and answers as one does: right with its answer and writes, or left with the refusal.

type Status = { tag: "held" } | { tag: "withdrawn" };
type Reaction = { personReference: string; itemReference: string; reactionName: string; firstReactedInstant: string; status: Status };
const left = (tag: string) => ({ tag: "left", value: { tag } });
const right = (answer: unknown, writes: unknown[] = []) => ({ tag: "right", value: { answer, writes } });

/** Term string cap: 1,024 code points where the deployment declares none; Execution Contract Input 2 counts code points. */
const capOf = (rt: any) => (typeof rt?.stringCap === "number" ? rt.stringCap : 1024);
/** Term reaction set: the single name like where the deployment declares none. */
const setOf = (rt: any): string[] => (Array.isArray(rt?.reactionSet) ? rt.reactionSet : ["like"]);
/** Term holding rule: one-per-item where the deployment declares none. */
const ruleOf = (rt: any): string => (rt?.holdingRule === "one-of-each" ? "one-of-each" : "one-per-item");
/** Term blank (GRACE-lang): the empty string or White_Space code points alone. */
const blank = (rt: any, s: string) => (typeof rt?.isBlank === "function" ? rt.isBlank(s) : /^\s*$/u.test(s));
/** Execution Contract Input 1: a reference or a name is malformed where it is no string (or ill-formed text). */
const malformed = (rt: any, s: unknown) => typeof s !== "string" || (typeof rt?.isMalformed === "function" && rt.isMalformed(s));
const over = (rt: any, s: string) => [...s].length > capOf(rt);
/** Operation 1 to 3, 23 to 25: one input's refusal, malformed, blank or over the cap. */
const bad = (rt: any, s: unknown) => malformed(rt, s) || blank(rt, s as string) || over(rt, s as string);
/** Code point order (Execution Contract Logic confinement 10): code point by code point, a prefix first. */
const byCodePoint = (a: string, b: string) => {
  const x = [...a], y = [...b];
  for (let i = 0; i < Math.min(x.length, y.length); i++) { const d = x[i].codePointAt(0)! - y[i].codePointAt(0)!; if (d) return d; }
  return x.length - y.length;
};

/** The refusals every writing action shares, in its refuses line's order (Execution Contract Refusal 1). */
function refusal(rt: any, person: unknown, item: unknown, name: unknown) {
  if (bad(rt, person)) return left("invalidPersonReference");
  if (bad(rt, item)) return left("invalidItemReference");
  if (bad(rt, name)) return left("invalidReactionName");
  return undefined;
}

const recs = (reads: any): Reaction[] => (Array.isArray(reads?.reactions) ? reads.reactions : []);
const held = (r: Reaction) => r.status?.tag === "held";

/** [React] (Operation 4 to 12): the triple's reaction held; under one-per-item every rival withdrawn, in one commit. */
export function react(rt: any, reads: any, personReference: string, itemReference: string, reactionName: string): any {
  const no = refusal(rt, personReference, itemReference, reactionName);
  if (no) return no;
  // Operation 4: a name the reaction set does not offer, compared code point for code point (Identity 7)
  if (!setOf(rt).includes(reactionName)) return left("invalidReactionName");
  const writes: unknown[] = [];
  // Invariant 1.1: two reactions never share a triple: React writes the triple's own reaction where one stands, and a
  // new one only where none does; the store's key is the triple, so a second record under it fails the commit's check
  const mine = recs(reads).find((r) => r.personReference === personReference && r.itemReference === itemReference
    && r.reactionName === reactionName);
  if (!mine) {   // Operation 5, 6, 7: exactly one reaction, the triple of the call, now, held
    writes.push({ tag: "record", value: { personReference, itemReference, reactionName,
                                          firstReactedInstant: reads.now, status: { tag: "held" } } });
  } else if (!held(mine)) {   // Operation 8: a withdrawn one stands held again
    // Invariant 2.1, Invariant 2.2, Invariant 2.3, Invariant 2.4: every write of a standing reaction copies its first
    // reacted instant, person reference, item reference and reaction name from the record read, the status alone new
    writes.push({ tag: "record", value: { ...mine, status: { tag: "held" } } });
  }   // Operation 9: a held one is not changed
  if (ruleOf(rt) === "one-per-item") {   // Operation 10: every rival withdrawn (Term rival); Operation 11 leaves them
    for (const r of recs(reads))
      if (held(r) && r.personReference === personReference && r.itemReference === itemReference && r.reactionName !== reactionName)
        writes.push({ tag: "record", value: { ...r, status: { tag: "withdrawn" } } });
  }
  return right("ok", writes);   // Operation 12
}

/** [Withdraw] (Operation 13 to 16): a held reaction stands withdrawn; a withdrawn one, or none, writes nothing. */
export function withdraw(rt: any, reads: any, personReference: string, itemReference: string, reactionName: string): any {
  const no = refusal(rt, personReference, itemReference, reactionName);
  if (no) return no;
  const mine = recs(reads).find((r) => r.personReference === personReference && r.itemReference === itemReference
    && r.reactionName === reactionName);
  if (mine && held(mine)) return right("ok", [{ tag: "record", value: { ...mine, status: { tag: "withdrawn" } } }]);
  return right("ok");
}

/** [Look Up] (Operation 17 to 19, 26, 27, 29): the names of the held reactions carrying the pair, in code point
 *  order; an empty list for a blank, over-cap or malformed reference (Execution Contract Query 5). */
export function lookUp(rt: any, reads: any, personReference: string, itemReference: string): any {
  if (bad(rt, personReference) || bad(rt, itemReference)) return right([]);
  return right(recs(reads).filter((r) => held(r) && r.personReference === personReference && r.itemReference === itemReference)
    .map((r) => r.reactionName).sort(byCodePoint));
}

/** [Count] (Operation 20 to 22, 28, 30): each reaction name held on the item with its tally, in code point order of
 *  reaction name; an empty list for a blank, over-cap or malformed reference (Execution Contract Query 5). */
export function count(rt: any, reads: any, itemReference: string): any {
  if (bad(rt, itemReference)) return right([]);
  const tally = new Map<string, number>();
  for (const r of recs(reads)) if (held(r) && r.itemReference === itemReference) tally.set(r.reactionName, (tally.get(r.reactionName) ?? 0) + 1);
  return right([...tally.keys()].sort(byCodePoint).map((reactionName) => ({ reactionName, tally: tally.get(reactionName)! })));
}
