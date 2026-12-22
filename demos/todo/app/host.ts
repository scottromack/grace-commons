// ai-built: the host's mechanisms at the seam for the sign-in actions (app.sdd; library/apps/todo/index.md). Credential
// keeps a verifier and never the material, and its derivation and check functions run at the seam (Credential
// Operation 17, Execution Contract Logic confinement 8 and 21). The deployment declares one pair for each of the three
// credential types App permission 14 names: for `password` a slow, salted hash (scrypt, its parameters and salt kept
// in the verifier, checked in constant time); for `sign-up link`, `list invitation` and `reset link`, whose material
// carries a 128-bit token, SHA-256 of the material, hex. An invitation's token digest, Invitation's key, is the same
// SHA-256 of the token alone, drawn at the seam (Shared Todo App permission 29, 30).
// Form that replaces it: the deployment's derivation registry, read from its declaration (App permission 14).
import { createHash, randomBytes, scryptSync, timingSafeEqual } from "node:crypto";

/** The verifier the link types' derivation function derives from the material: SHA-256, hex. */
export const derive = (material: string): string => createHash("sha256").update(material, "utf8").digest("hex");

/** Credential's Register of a link at the seam: the derivation function answers derived, with its verifier. The
 *  derivation registry (App permission 14): `password` by derivePassword and checkPassword, and `sign-up link`,
 *  `list invitation` and `reset link` by derive and its comparison. */
export const registerSeam = (material: string) => ({ derivationFunction: { tag: "derived" }, derivedVerifier: derive(material) });

/** Credential's Verify of a link at the seam: the check function of the presented material, run for the verifier
 *  Verify names. */
export const verifySeam = (presented: string) => ({
  checkFunction: (verifier: string) => (derive(presented) === verifier ? { tag: "match" } : { tag: "noMatch" }),
});

/** The password type's scrypt parameters: N 2^15, r 8, p 3 (OWASP's equal-strength row to N 2^17, r 8, p 1), 32 MiB a
 *  derivation. */
const SCRYPT = { N: 2 ** 15, r: 8, p: 3, maxmem: 64 * 1024 * 1024 };
const KEY_BYTES = 32;

/** The verifier the password type's derivation function derives: `scrypt$N$r$p$salt$key`, salt and key unpadded
 *  base64url, a fresh 16-byte salt each time, so one password registered twice gives two verifiers. */
export const derivePassword = (material: string): string => {
  const salt = randomBytes(16);
  const key = scryptSync(material, salt, KEY_BYTES, SCRYPT);
  return `scrypt$${SCRYPT.N}$${SCRYPT.r}$${SCRYPT.p}$${salt.toString("base64url")}$${key.toString("base64url")}`;
};

/** The password type's check function: the presented material derived again with the verifier's own parameters and
 *  salt, compared in constant time; a verifier not of this form matches nothing. */
export const checkPassword = (presented: string, verifier: string): boolean => {
  const parts = verifier.split("$");
  if (parts.length !== 6 || parts[0] !== "scrypt") return false;
  const [N, r, p] = parts.slice(1, 4).map(Number);
  const salt = Buffer.from(parts[4], "base64url"), key = Buffer.from(parts[5], "base64url");
  if (![N, r, p].every(Number.isSafeInteger) || key.length !== KEY_BYTES || salt.length === 0) return false;
  try {
    return timingSafeEqual(scryptSync(presented, salt, KEY_BYTES, { N, r, p, maxmem: SCRYPT.maxmem }), key);
  } catch {
    return false;   // parameters scrypt refuses
  }
};

/** Credential's Register of a password at the seam. */
export const registerPasswordSeam = (material: string) => ({ derivationFunction: { tag: "derived" }, derivedVerifier: derivePassword(material) });

/** Credential's Verify of a password at the seam. */
export const verifyPasswordSeam = (presented: string) => ({
  checkFunction: (verifier: string) => (checkPassword(presented, verifier) ? { tag: "match" } : { tag: "noMatch" }),
});

/** Term link token: 128 bits from a cryptographically secure source, as 22 characters of unpadded base64url
 *  (App permission 13, App permission 23); an invitation's token material is drawn the same way (App permission 29,
 *  App permission 30), and so is every token material the host supplies for Capability's Allocate, a code's and an
 *  access token's (App permission 82; Term code, Term access token), and a token's link material, 22 code points, a line feed and an email of Profile's email cap,
 *  meets no material bound, since the runtime declares none (App permission 16, App permission 31). */
export const drawLinkToken = (): string => randomBytes(16).toString("base64url");

/** Term link material: the link token, a line feed, then the normalized email the link is for. */
export const linkMaterial = (token: string, normalizedEmail: string): string => `${token}\n${normalizedEmail}`;

/** What the action hands the mail transport at the seam, once the action commits (App answer 19): the link and the
 *  normalized email it is for, never the caller (App answer 6). */
export type Mail = { kind: "sign-up link" | "reset link" | "list invitation"; email: string; actorId: string; token: string;
                     /** of a list invitation: the invitee was minted by the invite, so the link opens accept and sign up */
                     minted?: boolean };

/** The deployment's declarations the app's rules bound (Shared Todo App permission 4, 5, 7, 9, 11, 17, 18, 19, 20, 21,
 *  22, 24, 25, 26, 27, 28, 31, 36, 40, 55, 56, 57, 58, 59, 61, 62, 63, 65, 92, 93; Term code life), each held against the runtime's declared bounds: the host checks them at start
 *  and refuses to serve where one fails. The runtime declares no material bound of Credential, so no link material, no
 *  password and no provider's id for a person exceeds one (App permission 17, 27, 31, 64). Form that replaces it: a deployment declaration read and checked
 *  against the rules that bound it. */
export const declarations = {
  /** App permission 25, App permission 24: the canonical form of a reference is the identity, so it leaves every scope
   *  and every id as minted (Execution Contract Logic confinement 13). */
  canonical: (ref: string) => ref,
  /** App permission 55 (Notification Capability requirement 8): the fail-versus-expire policy names no delivery outcome,
   *  so no outcome is recorded and every notification stands pending. */
  notificationPolicy: { fail: [] as string[], expire: [] as string[] },
  /** Term sign-up link life, Term reset link life, in seconds (App permission 18). */
  signUpLinkLife: 604800, resetLinkLife: 3600,
  /** Term provider (App permission 35): the sign-in providers the deployment declares; a provider's value is its credential
   *  type, its material the provider's id for the person, derived as a link's is (SHA-256, hex). */
  providers: ["google", "github"],
  /** Term password minimum, in code points (App permission 26). */
  passwordMinimum: 15,
  /** The longest id the host mints (Actor Identity's, List's, Task's and Credential's: a UUID, 36 code points). */
  idLength: 36,
  /** Term app place (App permission 38, 39): the one place, opened by Calendar Time's Open before the app's first action,
   *  in whose calendar the app reads which day is today; its place id is the one the deployment supplies at the seam to
   *  that Open, and its time zone America/Chicago, the council's (the design's question 5, Scott's yes of 2026-12-07),
   *  its weeks starting on Sunday as in the United States (Calendar Time Term week start). */
  appPlace: { placeId: "app place", timeZone: "America/Chicago", weekStart: "sunday" },
  /** Reaction's reaction set (App permission 58; Reaction Term reaction set): the six names the render draws as
   *  ♥ 🔥 🧊 👍 👎 👀. */
  reactionSet: ["heart", "fire", "ice", "thumbs-up", "thumbs-down", "eyes"],
  /** Reaction's holding rule (App permission 59; Reaction Term holding rule). */
  holdingRule: "one-per-item",
  /** Delegation's scope set (App permission 92; Delegation Term scope set): the single scope `all` (Term scope all). */
  delegationScopeSet: ["all"],
  /** Term code life: 600 seconds, the lifespan App permission 87 passes Capability's Allocate for a code. */
  codeLife: 600,
  /** The length of a code challenge App permission 87 passes Capability's Allocate as scope: 43 characters (App
   *  permission 93). */
  codeChallengeLength: 43,
};
/** An actor id as the host mints it (Mint Actor Id's seam: a UUID in its lower-case text form, App permission 47). */
const ACTOR_ID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;
/** Each declaration against the rule that bounds it: the labels of the rules that fail, none where every one holds. */
export function deploymentFails(rt: { stringCap: number; maximumLength: number; lengthBound: number; patternNameCap: number;
                                       payloadCap: number; descriptionCap: number; noteCap: number; emailCap: number }): string[] {
  const len = (s: string) => [...s].length;
  // App permission 56: the bytes an events record the three journals append carries as data, at most: each text field
  // at its cap, six bytes a code point (UTF-8's four, or JSON's `\uXXXX` escape of a control character), each id and
  // instant 64 bytes, and 1,024 bytes of field names and punctuation
  const text = (cp: number) => cp * 6, id = 64, frame = 1024;
  const taskEvents = text(rt.descriptionCap) + text(rt.noteCap) + 6 * id + frame;                        // Task's record
  const assignmentEvents = 8 * id + frame;                                                                 // ids and instants
  const invitationEvents = text(rt.emailCap) + 5 * text(rt.stringCap) + 8 * id + frame;                   // Invitation's record
  const scope = declarations.idLength + len(":member");        // Term scope length: the list id's length plus 7
  const checks: [string, boolean][] = [
    ["App permission 4", scope <= rt.stringCap],                   // Permissions' string cap
    ["App permission 28", scope <= rt.stringCap],                  // Invitation's string cap (one runtime cap)
    ["App permission 7", declarations.idLength <= rt.stringCap && declarations.idLength <= rt.maximumLength],
    ["App permission 9", scope <= rt.stringCap],
    ["App permission 5", typeof rt.stringCap === "number"],   // a constant of the runtime module: nothing changes it
    ["App permission 11", len("shared todo") <= rt.maximumLength],
    ["App permission 19", len("signed out") <= rt.maximumLength],
    ["App permission 20", len("list invitation") <= rt.lengthBound],
    ["App permission 21", len("account deleted") <= rt.lengthBound],
    ["App permission 22", len("shared todo") <= rt.lengthBound],
    ["App permission 36", len("profile") <= rt.patternNameCap],
    ["App permission 18", declarations.signUpLinkLife > 0 && declarations.resetLinkLife > 0],
    ["App permission 26", declarations.passwordMinimum >= 15],
    ["App permission 24", declarations.canonical("a1:member") === "a1:member"],
    ["App permission 25", declarations.canonical("a1:author") === "a1:author"],
    ["App permission 55", declarations.notificationPolicy.fail.length === 0 && declarations.notificationPolicy.expire.length === 0],
    ["App permission 56", Math.max(taskEvents, assignmentEvents, invitationEvents) <= rt.payloadCap],
    ["App permission 57", rt.emailCap <= rt.stringCap],                     // Profile's email cap within Invitation's string cap
    ["App permission 58", declarations.reactionSet.join(",") === "heart,fire,ice,thumbs-up,thumbs-down,eyes"],
    ["App permission 59", declarations.holdingRule === "one-per-item"],
    // App permission 61, 62: the app place's place id is no actor id the host mints (a UUID), so no person's place id,
    // the person's actor id (App permission 60), equals it, and the host never mints it
    ["App permission 61", !ACTOR_ID.test(declarations.appPlace.placeId)],
    ["App permission 62", !ACTOR_ID.test(declarations.appPlace.placeId)],
    ["App permission 63", len("invitation cancelled") <= rt.stringCap],     // cancel invitation's reason
    ["App permission 65", 22 <= rt.stringCap],                             // an invitation's token material, 22 code points
    ["App permission 92", declarations.delegationScopeSet.join(",") === "all"],
    // App permission 93: Capability's maximum length is the runtime's string cap (capability.service.ts), so a code
    // challenge of 43 characters, counted in code points (Execution Contract Input 2), fits
    ["App permission 93", declarations.codeChallengeLength <= rt.stringCap],
    // Term code life: a window length above zero, as Capability's Allocate takes a lifespan (Capability Operation 10)
    ["Term code life", Number.isInteger(declarations.codeLife) && declarations.codeLife === 600],
  ];
  return checks.filter(([, ok]) => !ok).map(([label]) => label);
}
