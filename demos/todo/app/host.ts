// ai-built: the host's mechanisms at the seam for the sign-in actions (app.sdd; library/apps/todo/index.md). Credential
// keeps a verifier and never the material, and its derivation and check functions run at the seam (Credential
// Operation 17, Execution Contract Logic confinement 8 and 21). The deployment declares one pair for each of the three
// credential types App permission 14 names: for `password` a slow, salted hash (scrypt, its parameters and salt kept
// in the verifier, checked in constant time); for `sign-up link` and `reset link`, whose material carries a 128-bit
// token, SHA-256 of the material, hex.
// Form that replaces it: the deployment's derivation registry, read from its declaration (App permission 14).
import { createHash, randomBytes, scryptSync, timingSafeEqual } from "node:crypto";

/** The verifier the link types' derivation function derives from the material: SHA-256, hex. */
export const derive = (material: string): string => createHash("sha256").update(material, "utf8").digest("hex");

/** Credential's Register of a link at the seam: the derivation function answers derived, with its verifier. */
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
 *  (App permission 13, App permission 23). */
export const drawLinkToken = (): string => randomBytes(16).toString("base64url");

/** Term link material: the link token, a line feed, then the normalized email the link is for. */
export const linkMaterial = (token: string, normalizedEmail: string): string => `${token}\n${normalizedEmail}`;

/** What the action hands the mail transport at the seam, once the action commits (App answer 19): the link and the
 *  normalized email it is for, never the caller (App answer 6). */
export type Mail = { kind: "sign-up link" | "reset link"; email: string; actorId: string; token: string };
