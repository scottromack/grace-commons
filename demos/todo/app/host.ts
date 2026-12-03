// ai-built: the host's mechanisms at the seam for the sign-in actions (app.sdd; library/apps/todo/index.md). Credential
// keeps a verifier and never the material, and its derivation and check functions run at the seam (Credential
// Operation 17, Execution Contract Logic confinement 8 and 21). The test deployment declares one function for each of
// the three credential types App permission 14 names: SHA-256 of the material, hex. A real deployment declares a
// password hash for `password` (a slow, salted one); that choice is the deployment's, and this file is the test's.
// Form that replaces it: the deployment's derivation registry, read from its declaration (App permission 14).
import { createHash, randomBytes } from "node:crypto";

/** The verifier a derivation function derives from the material. */
export const derive = (material: string): string => createHash("sha256").update(material, "utf8").digest("hex");

/** Credential's Register at the seam: the derivation function answers derived, with its verifier. */
export const registerSeam = (material: string) => ({ derivationFunction: { tag: "derived" }, derivedVerifier: derive(material) });

/** Credential's Verify at the seam: the check function of the presented material, run for the verifier Verify names. */
export const verifySeam = (presented: string) => ({
  checkFunction: (verifier: string) => (derive(presented) === verifier ? { tag: "match" } : { tag: "noMatch" }),
});

/** Term link token: 128 bits from a cryptographically secure source, as 22 characters of unpadded base64url
 *  (App permission 13, App permission 23). */
export const drawLinkToken = (): string => randomBytes(16).toString("base64url");

/** Term link material: the link token, a line feed, then the normalized email the link is for. */
export const linkMaterial = (token: string, normalizedEmail: string): string => `${token}\n${normalizedEmail}`;

/** What the action hands the mail transport at the seam, once the action commits (App answer 19): the link and the
 *  normalized email it is for, never the caller (App answer 6). */
export type Mail = { kind: "sign-up link" | "reset link"; email: string; actorId: string; token: string };
