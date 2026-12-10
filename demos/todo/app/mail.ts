// ai-built: the to-do app's mail transport (mail.sdd), built from Beacon's (demos/clinical-trial-portal/lib/mailer.ts):
// SMTP through nodemailer, never throws, answers sent, skipped or failed. With SMTP_HOST unset, or SMTP_USER set and
// SMTP_PASS not, it prints the link, as the local deployment does. The email is plain text: a subject and the link.
// Form that replaces it: a pattern that sends mail and records each notification's outcome (CORNERS.md, stand-in).
import nodemailer from "nodemailer";
import type { Mail } from "./host.js";

export type Delivery =
  | { status: "sent" }
  | { status: "skipped"; reason: "smtp not configured" | "smtp password not set" }
  | { status: "failed"; error: string };

export type MailSettings = {
  host?: string; port: number; secure: boolean; user?: string; pass?: string; from: string;
};

/** The settings by environment: SMTP_HOST, SMTP_PORT (587), SMTP_SECURE ("true": TLS from the connect), SMTP_USER,
 *  SMTP_PASS, SMTP_FROM. */
export const settingsFromEnv = (env: Record<string, string | undefined> = process.env): MailSettings => ({
  host: env.SMTP_HOST || undefined,
  port: Number(env.SMTP_PORT ?? 587),
  secure: env.SMTP_SECURE === "true",
  user: env.SMTP_USER || undefined,
  pass: env.SMTP_PASS || undefined,
  from: env.SMTP_FROM || "Grace To-do <todo@localhost>",
});

/** The titles of the pages each link opens (screen.sdd). */
const SUBJECT: Record<Mail["kind"], string> = { "sign-up link": "Set your password", "reset link": "Choose a new password",
                                               "list invitation": "Join a shared list" };

/** The email for one link: plain text, the subject and the link alone. */
export const message = (m: Mail, link: string, from: string) => ({ from, to: m.email, subject: SUBJECT[m.kind], text: `${link}\n` });

type Log = { log: (s: string) => void; error: (s: string) => void };
type Transport = { sendMail: (msg: ReturnType<typeof message>) => Promise<unknown> };

/** The transport: a function of a Mail and the link it opens, answering a Delivery and never throwing. A test hands
 *  its own `transport` in place of SMTP. */
export const mailer = (s: MailSettings = settingsFromEnv(), o: { log?: Log; transport?: Transport } = {}) => {
  const log = o.log ?? console;
  const transport: Transport | undefined = o.transport ?? (s.host
    ? nodemailer.createTransport({
        host: s.host, port: s.port, secure: s.secure,
        ...(s.user && s.pass ? { auth: { user: s.user, pass: s.pass } } : {}),
        connectionTimeout: 5_000, greetingTimeout: 5_000,
      })
    : undefined);
  return async (m: Mail, link: string): Promise<Delivery> => {
    const skip = !transport ? "smtp not configured" : !o.transport && s.user && !s.pass ? "smtp password not set" : undefined;
    if (skip) {
      log.log(`[mail to ${m.email}] your ${m.kind} (not sent: ${skip}): ${link}`);
      return { status: "skipped", reason: skip };
    }
    try {
      await transport!.sendMail(message(m, link, s.from));
      log.log(`[mail] ${m.kind} sent to ${m.email}`);
      return { status: "sent" };
    } catch (err) {
      const error = err instanceof Error ? err.message : String(err);
      log.error(`[mail] ${m.kind} to ${m.email} failed: ${error}`);
      return { status: "failed", error };
    }
  };
};
