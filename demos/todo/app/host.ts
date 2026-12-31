// ai-built: the host's mechanisms at the seam for the sign-in actions (app.sdd; library/apps/shared-todo/index.md). Credential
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

/** A record's verifier as the printed code passes it: an option, `given` with the verifier or `none` (a connected account's). */
const verifierOf = (v: any): string | undefined => (v && v.tag === "given" ? String(v.value) : undefined);
const NONE_OPT = { tag: "none" };
const given = (value: string) => ({ tag: "given", value });

/** Credential's Register of a link at the seam: the derivation function answers derived, with its verifier. The
 *  emailed links are not credentials: Capability's digest of the link material is `derive` too (CALL_SEAM in app.ts). */
export const registerSeam = (material: string) => ({ checkFunctionNamed: true, derivationFunction: { tag: "derived" }, derivedVerifier: derive(material) });

/** Credential's Verify of an `agent key` at the seam: the check function of the presented material, run for the
 *  verifier Verify names; the type declares no renewal test, so no verifier of it is outdated. */
export const verifySeam = (presented: string) => ({
  checkFunctionNamed: true,
  checkFunction: (verifier: any) => (verifierOf(verifier) !== undefined && derive(presented) === verifierOf(verifier) ? { tag: "match" } : { tag: "noMatch" }),
  renewalTest: (_verifier: any) => false,
  derivedVerifierFromPresentedMaterial: (m: string) => given(derive(m)),
});

/** A connected account's credential type at the seam (a provider's, `google` or `github`): the provider's own check
 *  names no derivation function, so Register takes no material and the credential carries no verifier; the check
 *  matches only where the credential carries none and the material presented is the presented id (the provider
 *  having proved the id to the host, App permission 15, 34). */
export const registerProviderSeam = () => ({ checkFunctionNamed: true, derivationFunction: { tag: "noFunction" }, derivedVerifier: "" });
export const verifyProviderSeam = (presentedId: string, presented: string) => ({
  checkFunctionNamed: true,
  checkFunction: (verifier: any) => (verifierOf(verifier) === undefined && presented === presentedId ? { tag: "match" } : { tag: "noMatch" }),
  renewalTest: (_verifier: any) => false,
  derivedVerifierFromPresentedMaterial: (_m: string) => NONE_OPT,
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

/** The renewal test of `password` (Credential Operation 89): outdated for a verifier today's derivation function did not
 *  make at today's cost, a verifier of another form or other parameters. It reads the recorded verifier alone. */
export const passwordOutdated = (verifier: string | undefined): boolean => {
  if (verifier === undefined) return false;
  const parts = verifier.split("$");
  if (parts.length !== 6 || parts[0] !== "scrypt") return true;
  const [N, r, p] = parts.slice(1, 4).map(Number);
  return !(N === SCRYPT.N && r === SCRYPT.r && p === SCRYPT.p);
};

/** The password type's derivation function over the presented material: the verifier derived, or none where the
 *  material is shorter than the deployment's minimum (the function refuses it). */
const derivePasswordFrom = (material: string) => ([...material].length < declarations.passwordMinimum ? NONE_OPT : given(derivePassword(material)));

/** Credential's Register of a password at the seam. */
export const registerPasswordSeam = (material: string) => ({ checkFunctionNamed: true, derivationFunction: { tag: "derived" }, derivedVerifier: derivePassword(material) });

/** Credential's Verify of a password at the seam. */
export const verifyPasswordSeam = (presented: string) => ({
  checkFunctionNamed: true,
  checkFunction: (verifier: any) => (verifierOf(verifier) !== undefined && checkPassword(presented, verifierOf(verifier)!) ? { tag: "match" } : { tag: "noMatch" }),
  renewalTest: (verifier: any) => passwordOutdated(verifierOf(verifier)),
  derivedVerifierFromPresentedMaterial: derivePasswordFrom,
});

/** Register and Verify by the credential type the call carries (the deployment's derivation registry, App permission 14):
 *  `password`, `agent key`, and a provider's own value for a connected account. */
export const registerSeamOf = (type: string, material: string) =>
  type === "password" ? registerPasswordSeam(material) : type === "agent key" ? registerSeam(material) : registerProviderSeam();
export const verifySeamOf = (type: string, presentedId: string, presented: string) =>
  type === "password" ? verifyPasswordSeam(presented) : type === "agent key" ? verifySeam(presented) : verifyProviderSeam(presentedId, presented);

/** Term link token: 128 bits from a cryptographically secure source, as 22 characters of unpadded base64url
 *  (App permission 13, App permission 23); an invitation's token material is drawn the same way (App permission 29,
 *  App permission 30), and so is every token material the host supplies for Capability's Allocate, a code's and an
 *  access token's (App permission 82; Term code, Term access token), and a token's link material, 22 code points, a line feed and an email of Profile's email cap,
 *  stay within Capability's maximum length (Capability requirement 12, checked by `deploymentFails`). */
export const drawLinkToken = (): string => randomBytes(16).toString("base64url");

/** What the host draws at the seam for one attempt of an action, by each draw's own name (gen/shared_todo_draws.ts: the
 *  link token, the invitation token and the key token, App permission 13, 29 and 44), the `injected` argument of a
 *  printed step. A step reads one as an opaque value; it is drawn when first read and stays the same through the
 *  attempt, so an attempt that reads none draws none, and a retried attempt draws afresh. It holds no action's name. */
export const injection = (draws: readonly string[]): Record<string, string> => {
  const held: Record<string, string> = {};
  const out: Record<string, string> = {};
  for (const n of draws) Object.defineProperty(out, n, { enumerable: true, get: () => (held[n] ??= drawLinkToken()) });
  return out;
};

/** Term link material: the link token, a line feed, then the normalized email the link is for. */
export const linkMaterial = (token: string, normalizedEmail: string): string => `${token}\n${normalizedEmail}`;

/** What the action hands the mail transport at the seam, once the action commits (App answer 19): the link and the
 *  normalized email it is for, never the caller (App answer 6); the person the notification was made for rides along, and
 *  neither the address of the link nor the mail's text carries it. */
export type Mail = { kind: "sign-up link" | "reset link" | "list invitation"; email: string; actorId: string; token: string;
                     /** of a list invitation: the invitee was minted by the invite, so the link opens accept and sign up */
                     minted?: boolean };

/** The deployment's declarations the app's rules bound (Shared Todo App permission 4, 5, 7, 9, 11, 19, 20, 21,
 *  24, 25, 27, 28, 36, 40, 56, 57, 63, 65, 93, 107; Term code life), each held against the runtime's declared bounds; the
 *  settings table's values (the link lives, the reaction set and person cap, the scope set, the fail-versus-expire policy)
 *  are the printed SETTINGS (gen/shared_todo_atoms.ts), App permission 18, 55, 58, 59 and 92 deleted for them, and no
 *  place of the app's own stands (App permission 61 and 62 deleted): the host checks them at start
 *  and refuses to serve where one fails. The runtime declares no material bound of Credential, so no password and no
 *  provider's id for a person exceeds one (App permission 27, 64). Form that replaces it: a deployment declaration read and checked
 *  against the rules that bound it. */
export const declarations = {
  /** App permission 25, App permission 24: the canonical form of a reference is the identity, so it leaves every scope
   *  and every id as minted (Execution Contract Logic confinement 13). */
  canonical: (ref: string) => ref,
  /** Term provider (App permission 35): the sign-in providers the deployment declares; a provider's value is its credential
   *  type, its material the provider's id for the person, derived as a link's is (SHA-256, hex). */
  providers: ["google", "github"],
  /** Term password minimum, in code points: a fixed 15, which no deployment declares another of (App permission 26
   *  deleted). */
  passwordMinimum: 15,
  /** The longest id the host mints (Actor Identity's, List's, Task's and Credential's: a UUID, 36 code points). */
  idLength: 36,
  /** Reaction's item cap (App permission 107; Reaction Capability requirement 11, Term item cap): one emoji a task. */
  reactionItemCap: 1,
  /** Term code life: 600 seconds, the lifespan App permission 87 passes Capability's Allocate for a code. */
  codeLife: 600,
  /** The length of a code challenge App permission 87 passes Capability's Allocate as scope: 43 characters (App
   *  permission 93). */
  codeChallengeLength: 43,
};
/** Each declaration against the rule that bounds it: the labels of the rules that fail, none where every one holds. */
export function deploymentFails(rt: { stringCap: number; maximumLength: number; lengthBound: number; patternNameCap: number;
                                       maxPayloadSize: number; descriptionCap: number; noteCap: number; emailCap: number }): string[] {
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
    ["App permission 48", declarations.idLength + len(":keeper") <= rt.stringCap],   // an actor id's scope `keeper` (Term scope length): the id's length plus 7
    ["App permission 5", typeof rt.stringCap === "number"],   // a constant of the runtime module: nothing changes it
    ["App permission 11", len("shared todo") <= rt.maximumLength],
    ["App permission 19", len("signed out") <= rt.maximumLength],
    ["App permission 20", len("agent key") <= rt.lengthBound],           // Credential's length bound holds the credential type `agent key`
    ["App permission 21", len("account deleted") <= rt.lengthBound],
    ["App permission 36", len("profile") <= rt.patternNameCap],
    ["App permission 24", declarations.canonical("a1:member") === "a1:member"],
    ["App permission 25", declarations.canonical("a1:author") === "a1:author"],
    ["App permission 56", Math.max(taskEvents, assignmentEvents, invitationEvents) <= rt.maxPayloadSize],
    ["App permission 57", rt.emailCap <= rt.stringCap],                     // Profile's email cap within Invitation's string cap
    ["App permission 107", declarations.reactionItemCap === 1],
    ["App permission 63", len("invitation cancelled") <= rt.stringCap],     // cancel invitation's reason
    ["App permission 65", 22 <= rt.stringCap],                             // an invitation's token material, 22 code points
    // Capability requirement 12: the token material the deployment holds, a link's among it (the 22-character token, a line
    // feed, and a normalized email of Profile's email cap: 23 code points and the email), within Capability's maximum length
    ["Capability requirement 12", 23 + rt.emailCap <= rt.maximumLength],
    // App permission 93: Capability's maximum length is the runtime's string cap (capability.service.ts), so a code
    // challenge of 43 characters, counted in code points (Execution Contract Input 2), fits
    ["App permission 93", declarations.codeChallengeLength <= rt.stringCap],
    // Term code life: a window length above zero, as Capability's Allocate takes a lifespan (Capability Operation 10)
    ["Term code life", Number.isInteger(declarations.codeLife) && declarations.codeLife === 600],
  ];
  return checks.filter(([, ok]) => !ok).map(([label]) => label);
}
