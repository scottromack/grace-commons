// ai-built: the to-do app's pages rendered thin, 1.0's and Shared Todo's sharing on them (screen.sdd): plain HTML from
// Hono's own JSX on the backend, every
// page calling the app's actions (../app/app.ts, `act`) and nothing else, each change shown only in the reply that follows
// its commit. Built to assets/design/design.md and sketch-todo-1.0.md (Scott, 2026-12-03 to 2026-12-04), the list card
// to assets/design/list-card-comp.md (Scott, 2026-12-09 10:12 PM Central). No React.
import { Hono } from "hono";
import type { Context } from "hono";
import type { Child } from "hono/jsx";
import { deleteCookie, getCookie, setCookie } from "hono/cookie";
import { act, callerOf } from "../app/app.js";
import type { Mail } from "../app/host.js";
import type { Provider, Providers } from "../app/provider.js";
import { randomUUID } from "node:crypto";
import type { Deps, Outcome } from "../store/runner.js";
import type { Store } from "../store/store.js";

/** The store, the seam's clock and ids, and the mail transport: what the app hands it once an action commits (App
 *  answer 19), with the address the link opens. The deployment's transport sends it; a test's keeps it. */
export type Screen = { store: Store; deps: () => Deps; mail?: (m: Mail, link: string) => void; secure?: boolean;
                       providers?: Providers; origin?: string };

/** The cookie that carries the session the app's actions are called with (App answer 1): what Session's Validate takes,
 *  as the slices' tests hand it. HttpOnly, SameSite Lax, so no other site's page can post with it. */
export const COOKIE = "todo_session";

// shadcn/ui's class recipes (new-york, Tailwind v4), copied down for the static pieces these pages need.
const ui = {
  button: "inline-flex items-center justify-center gap-2 whitespace-nowrap rounded-md text-sm font-medium transition-all disabled:pointer-events-none disabled:opacity-50 outline-none focus-visible:border-ring focus-visible:ring-ring/50 focus-visible:ring-[3px] touch-manipulation cursor-pointer",
  primary: "bg-primary text-primary-foreground shadow-xs hover:bg-primary/90 h-9 px-4 py-2",
  destructive: "bg-destructive text-white shadow-xs hover:bg-destructive/90 h-9 px-4 py-2",
  outline: "border bg-background shadow-xs hover:bg-accent hover:text-accent-foreground dark:bg-input/30 dark:border-input dark:hover:bg-input/50 h-9 px-4 py-2",
  ghost: "hover:bg-accent hover:text-accent-foreground dark:hover:bg-accent/50 h-9 px-3",
  ghostIcon: "hover:bg-accent hover:text-accent-foreground dark:hover:bg-accent/50 size-11",
  link: "underline-offset-4 hover:underline text-foreground font-medium rounded-sm outline-none focus-visible:ring-ring/50 focus-visible:ring-[3px]",
  // Checkbox's box, drawn inside a 44px button (the touch target): its focus and off variants read the button
  // (group-), and data-state sits on the box as Radix puts it on the Indicator.
  checkTarget: "group inline-flex size-11 shrink-0 items-center justify-center rounded-md outline-none touch-manipulation disabled:cursor-not-allowed cursor-pointer",
  checkbox: "border-input dark:bg-input/30 data-[state=checked]:bg-primary data-[state=checked]:text-primary-foreground dark:data-[state=checked]:bg-primary data-[state=checked]:border-primary group-focus-visible:border-ring group-focus-visible:ring-ring/50 group-focus-visible:ring-[3px] flex items-center justify-center size-4 shrink-0 rounded-[4px] border shadow-xs transition-shadow group-disabled:opacity-50",
  input: "placeholder:text-muted-foreground selection:bg-primary selection:text-primary-foreground dark:bg-input/30 border-input h-9 w-full min-w-0 rounded-md border bg-transparent px-3 py-1 text-base shadow-xs transition-[color,box-shadow] outline-none disabled:pointer-events-none disabled:cursor-not-allowed disabled:opacity-50 md:text-sm focus-visible:border-ring focus-visible:ring-ring/50 focus-visible:ring-[3px] aria-invalid:ring-destructive/20 dark:aria-invalid:ring-destructive/40 aria-invalid:border-destructive touch-manipulation",
  label: "flex items-center gap-2 text-sm leading-none font-medium select-none",
  card: "bg-card text-card-foreground flex flex-col gap-6 rounded-xl border py-6 shadow-sm",
  cardHeader: "grid auto-rows-min items-start gap-1.5 px-6",
  cardTitle: "leading-none font-semibold",
  cardDescription: "text-muted-foreground text-sm",
  cardContent: "px-6",
  // a menu's panel (DropdownMenu's look), the browser's own popover, placed under its button by the page script
  menu: "fixed inset-auto m-0 min-w-40 gap-0.5 rounded-md border bg-card p-1 text-card-foreground shadow-md [&:popover-open]:grid",
  menuItem: "flex w-full items-center rounded-sm px-2 py-1.5 text-sm outline-none hover:bg-accent focus-visible:bg-accent cursor-pointer text-left",
  // the X where the device hovers: shown while its row is hovered or holds focus (Tailwind's group-hover is itself
  // under @media (hover: hover)); always shown where the device does not hover
  hoverShown: "[@media(hover:hover)]:opacity-0 group-hover/row:opacity-100 group-focus-within/row:opacity-100",
};

/** What a refusal says (Execution Contract: a failure says what happened and what to do next). */
const SAID: Record<string, string> = {
  notPending: "Task already completed",
  notDone: "Task already open",
  duplicateActive: "Another open task already says that.",
  notKnown: "That task is gone. The list shows what is there now.",
  notRemoved: "That task is already back.",
  invalidDescription: "A task needs a few words, and no more than the cap. Write it again.",
  invalidNote: "That note is longer than the cap. Shorten it.",
  invalidName: "That name is longer than the cap. Shorten it.",
  invalidListId: "That list is not there. Go back to your lists.",
  passwordTooShort: "At least 15 characters.",
  failedVerification: "That is not your current password.",
  notEditable: "That task can no longer change.",
  denied: "That list is not yours. Your lists are below.",
  alreadyAssigned: "Someone is already on that task.",
  invalidEmail: "Enter an email address, like name@example.com.",
  alreadyResolved: "This invitation has expired or was already answered.",
  expired: "This invitation has expired or was already answered.",
  invalidRequest: "That was not done. Try again.",
  stateUnavailable: "That could not be read just now. Try again in a moment.",
  storageFailure: "That was not saved. Try again in a moment.",
  noAnswer: "No connection. That may not have gone through. Your words are still here.",
  invalidDate: "That date will not work. Pick a day on the calendar.",
  // move to list's refusals, where its words differ from the shared ones (the design draft's table)
  moveDuplicateActive: "The other list already has that task.",
  moveDenied: "Only the author of both lists can move a task between them.",
  moveNotKnown: "That list or task is gone. The lists show what is there now.",
};

const said = (tag: string | undefined) => (tag ? SAID[tag] ?? "That was not done. Try again." : undefined);
const refusalOf = (o: Outcome) => (o.tag === "left" ? o.value.tag : o.tag === "noAnswer" ? "noAnswer" : undefined);
const answerOf = (o: Outcome): any => (o.tag === "right" ? o.value.answer : undefined);
const fx = (c: Context) => c.req.header("FX-Request") === "true";

/** The wrapper-div rule (Scott, 2026-11-30 11:01 AM Central): a div in a template carries `why="..."`, its reason,
 *  in the source; the reason is left out of what the browser is sent. */
export const stripWhy = (html: string) => html.replace(/(<div\b[^>]*?)\s+why="[^"]*"/g, "$1");

/** A blank list name takes the next free letter: List A, then List B (design.md; Scott, 2026-12-03 4:16 PM Central). */
export function nextFreeName(names: string[]): string {
  const taken = new Set(names);
  for (let n = 1; ; n++) {
    let s = "", k = n;
    while (k > 0) { s = String.fromCharCode(65 + ((k - 1) % 26)) + s; k = Math.floor((k - 1) / 26); }
    if (!taken.has(`List ${s}`)) return `List ${s}`;
  }
}

// ---------------------------------------------------------------------------------------------------------------------
// The frame

const Icon = {
  x: () => <svg viewBox="0 0 24 24" class="size-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12" /></svg>,
  check: () => <svg viewBox="0 0 24 24" class="size-3.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5" /></svg>,
  plus: () => <svg viewBox="0 0 24 24" class="size-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14" /></svg>,
  dots: () => <svg viewBox="0 0 24 24" class="size-4" fill="currentColor" aria-hidden="true"><circle cx="5" cy="12" r="1.75" /><circle cx="12" cy="12" r="1.75" /><circle cx="19" cy="12" r="1.75" /></svg>,
  chevron: () => <svg viewBox="0 0 24 24" class="size-4 transition-transform -rotate-90 group-open/list:rotate-0" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6" /></svg>,
  down: () => <svg viewBox="0 0 24 24" class="size-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6" /></svg>,
  heart: (filled: boolean) => <svg viewBox="0 0 24 24" class="size-4" fill={filled ? "currentColor" : "none"} stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z" /></svg>,
  eye: () => <svg viewBox="0 0 24 24" class="size-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12Z" /><circle cx="12" cy="12" r="3" /></svg>,
};

/** The words a page shows where its script does not run, and nothing else (Contact Layer Term script notice, Operation
 *  90; Scott, 2026-12-06 8:21 AM Central: JavaScript is required). */
export const SCRIPT_NOTICE = "Javascript Required";

/** The meta description of every page: the app's own sentence of what it is (screen.sdd, the layout). */
const DESCRIPTION = "Your own to-do lists: add tasks, put them in your order and check them off.";

/** The layout every page and the not-found screen sit in (Scott, 2026-12-06 11:45 AM Central: the notice belongs in the
 *  root template). Where script does not run, the browser reads the `noscript` parts: one style that hides every part of
 *  the body but the notice, and the notice, one `p`. Where script runs it reads neither. */
function Page({ title, children }: { title: string; children: Child }) {
  return (
    <html lang="en">
      <head>
        <meta charset="utf-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <meta name="color-scheme" content="light dark" />
        <meta name="description" content={DESCRIPTION} />
        <title>{title}</title>
        <link rel="manifest" href="/manifest.webmanifest" />
        <link rel="icon" href="/icon.svg" type="image/svg+xml" />
        <link rel="apple-touch-icon" href="/icon-192.png" />
        <link rel="stylesheet" href="/screen.css" />
        <noscript><style dangerouslySetInnerHTML={{ __html: "body > :not(noscript) { display: none !important; }" }} /></noscript>
        <script src="/fixi.js" defer></script>
        <script src="/paxi.js" defer></script>
        <script src="/guard.js" defer></script>
      </head>
      <body class="min-h-dvh bg-background text-foreground antialiased">
        <noscript><p id="script-notice" class="grid min-h-dvh place-items-center p-4 text-lg font-semibold">{SCRIPT_NOTICE}</p></noscript>
        {children}
      </body>
    </html>
  );
}

// ---------------------------------------------------------------------------------------------------------------------
// Signed out: the gateway, the two request-link pages, the two pages an emailed link opens (sketch-todo-1.0.md, the
// sign-in pages; the gateway on the kit's auth form 2 without its social buttons, Scott 2026-12-04 1:30 PM Central)

/** A signed-out page: the layout and one centred main holding one card. A reply to the card's form is the card alone,
 *  drawn in its place, never this main again (screen.sdd; Scott, 2026-12-07 8:42 AM Central). */
function AuthPage({ title, children }: { title: string; children: Child }) {
  return (
    <Page title={title}>
      <main class="grid min-h-dvh place-items-center p-4">{children}</main>
    </Page>
  );
}

/** One centred card, the kit's auth form 2: a title, one line under it, the fields, the button; every heading and line
 *  of text left-aligned in it (Scott, 2026-12-04 3:24 PM Central). */
function AuthCard({ id, title, line, children, below }: { id: string; title: string; line: string; children: Child; below?: Child }) {
  return (
    <section id={id} class={`${ui.card} w-full max-w-sm`} aria-labelledby={`${id}-title`}>
      <header class={ui.cardHeader}>
        <h1 id={`${id}-title`} class="text-2xl font-semibold tracking-tight">{title}</h1>
        <p class={ui.cardDescription}>{line}</p>
      </header>
      <section class={`${ui.cardContent} grid gap-4`} aria-label={title}>{children}</section>
      {below ? <footer class={`${ui.cardContent} flex flex-wrap items-center justify-between gap-2 text-sm text-muted-foreground`}>{below}</footer> : ""}
    </section>
  );
}

/** A password field with its show/hide eye (G's review, Scott 2026-12-04 12:53 PM Central: the eye replaces a confirm
 *  field), which the page script works. A refusal of the password itself (password-too-short, App answer 22, 23) is said
 *  beside the field, under it, and the field names it as its description. */
function PasswordField({ id, name, autocomplete, autofocus, label = "Password", message }:
  { id: string; name: string; autocomplete: string; autofocus?: boolean; label?: string; message?: string }) {
  return (
    <p class="grid gap-2">
      <label class={ui.label} for={id}>{label}</label>
      <span class="relative block">
        <input id={id} name={name} type="password" class={`${ui.input} pr-11`} autocomplete={autocomplete} autofocus={autofocus} value=""
               aria-invalid={message ? "true" : undefined} aria-describedby={message ? `${id}-said` : undefined} />
        <button type="button" id={`${id}-eye`} data-eye={id} aria-pressed="false" aria-label="Show password"
                class={`${ui.button} ${ui.ghost} absolute inset-y-0 right-0 h-9 px-3 text-muted-foreground`}>{Icon.eye()}</button>
      </span>
      {message ? <span id={`${id}-said`} role="status" class="text-sm text-destructive">{message}</span> : ""}
    </p>
  );
}

const EmailField = ({ value, autofocus }: { value: string; autofocus?: boolean }) => (
  <p class="grid gap-2">
    <label class={ui.label} for="email">Email</label>
    <input id="email" name="email" type="email" class={ui.input} autocomplete="username" value={value} autofocus={autofocus} />
  </p>
);

/** A message beside the control that caused it (design.md), announced. */
const Said = ({ id, text, good }: { id: string; text?: string; good?: boolean }) => (
  <p id={id} role="status" class={`text-sm ${text ? (good ? "text-muted-foreground" : "text-destructive") : "sr-only"}`}>{text ?? ""}</p>
);

/** The form of a signed-out page: fixi posts it and swaps the card's answer in, and a success the page leaves says where
 *  to go (FX-Location, which the guard follows). */
const authForm = (action: string, card: string) =>
  ({ method: "post", action, "fx-action": action, "fx-method": "post", "fx-target": `#${card}`, "fx-swap": "outerHTML", novalidate: true, class: "grid gap-4" });

const PROVIDER_NAME: Record<Provider, string> = { google: "Google", github: "GitHub" };

/** One button for each provider the deployment has settings for, above the email form; none where none is set (App
 *  permission 35). A plain link: the provider's own page opens, and its answer comes back to /auth/<provider>/callback. */
const ProviderButtons = ({ offered }: { offered: Provider[] }) => offered.length ? (
  <>
    {offered.map((p) => <a id={`provider-${p}`} class={`${ui.button} ${ui.outline} w-full`} href={`/auth/${p}`}>Continue with {PROVIDER_NAME[p]}</a>)}
    <p class="text-center text-sm text-muted-foreground">Or continue with your email</p>
  </>
) : "";

function Gateway({ email = "", message, next = "/lists", offered = [] }:
  { email?: string; message?: string; next?: string; offered?: Provider[] }) {
  return (
    <AuthCard id="signin" title="Todo" line="Sign in with your email and password." below={<>
      <a class={ui.link} href="/reset">Forgot password?</a>
      <span>New here? <a class={ui.link} href="/signup">Sign up</a></span>
    </>}>
      <ProviderButtons offered={offered} />
      <form {...authForm("/signin", "signin")}>
        <input type="hidden" name="next" value={next} />
        <EmailField value={email} autofocus={!email} />
        <PasswordField id="password" name="password" autocomplete="current-password" autofocus={!!email} />
        <button id="signin-go" class={`${ui.button} ${ui.primary} w-full`}>Sign in</button>
        <Said id="signin-said" text={message} />
      </form>
    </AuthCard>
  );
}

/** Sign up and Forgot password: one page, one field, one button; the same words whether or not the address has an
 *  account (App answer 5). */
function RequestLink({ kind, email = "", message, sent }: { kind: "signup" | "reset"; email?: string; message?: string; sent?: boolean }) {
  const title = kind === "signup" ? "Create your account" : "Reset your password";
  const line = kind === "signup" ? "Enter your email and we will send you a link to set your password."
    : "Enter your email and we will send you a link to choose a new password.";
  return (
    <AuthCard id={kind} title={title} line={line} below={<a class={ui.link} href="/signin">← Back to sign in</a>}>
      <form {...authForm(`/${kind}`, kind)}>
        <EmailField value={email} autofocus />
        <button id={`${kind}-go`} class={`${ui.button} ${ui.primary} w-full`}>Email me a link</button>
        <Said id={`${kind}-said`} text={sent ? "Check your email for a link." : message} good={sent} />
      </form>
    </AuthCard>
  );
}

/** The page an emailed link opens: it stands alone, no menu (design.md). The link's actor id, token and email ride in
 *  the form as the link gave them. */
function SetPassword({ kind, link, message, expired, short }: { kind: "signup" | "reset"; link: Link; message?: string; expired?: boolean; short?: boolean }) {
  const id = `${kind}-finish`;
  return (
    <AuthCard id={id} title={kind === "signup" ? "Set your password" : "Choose a new password"}
              line={kind === "signup" ? `For ${link.email}.` : `For ${link.email}. Every other session of yours ends.`}>
      <form {...authForm(`/${kind}/finish`, id)}>
        <input type="hidden" name="a" value={link.actorId} />
        <input type="hidden" name="t" value={link.token} />
        <input type="hidden" name="e" value={link.email} />
        <PasswordField id="password" name="password" autocomplete="new-password" autofocus label={kind === "signup" ? "Password" : "New password"}
                       message={short ? SAID.passwordTooShort : undefined} />
        <button id={`${id}-go`} class={`${ui.button} ${ui.primary} w-full`}>Save and sign in</button>
        {expired
          ? <p id={`${id}-said`} role="status" class="text-sm text-destructive">This link has expired. <a class={ui.link} href={`/${kind}`}>Get a new one.</a></p>
          : <Said id={`${id}-said`} text={message} />}
      </form>
    </AuthCard>
  );
}
type Link = { actorId: string; token: string; email: string };

/** The page the link of an invitation to an email no person holds opens (the invite minted its invitee): it stands
 *  alone, as the sign-up link's page does; one password field and Join, which is accept and sign up. */
function Join({ link, message, expired, short }: { link: Link; message?: string; expired?: boolean; short?: boolean }) {
  return (
    <AuthCard id="join" title="Join a shared list" line={`Set a password to join, for ${link.email}.`}>
      <form {...authForm("/join", "join")}>
        <input type="hidden" name="a" value={link.actorId} />
        <input type="hidden" name="t" value={link.token} />
        <input type="hidden" name="e" value={link.email} />
        <PasswordField id="password" name="password" autocomplete="new-password" autofocus message={short ? SAID.passwordTooShort : undefined} />
        <button id="join-go" class={`${ui.button} ${ui.primary} w-full`}>Join</button>
        {expired
          ? <p id="join-said" role="status" class="text-sm text-destructive">This invitation has expired or was already used. Ask for a new one.</p>
          : <Said id="join-said" text={message} />}
      </form>
    </AuthCard>
  );
}

/** The page the link of an invitation to a person who holds an account opens, signed in: Accept and Decline. */
function Invited({ token, message, declined }: { token: string; message?: string; declined?: boolean }) {
  const form = (verb: string) => ({ method: "post", action: `/invite/${verb}`, "fx-action": `/invite/${verb}`, "fx-method": "post",
                                     "fx-target": "#invited", "fx-swap": "outerHTML" });
  return (
    <AuthCard id="invited" title="Join a shared list" line={declined ? "You declined. The list stays off your lists." : "You were invited to a shared list."}
              below={<a class={ui.link} href="/lists">← Your lists</a>}>
      {declined ? "" : (
        <p class="flex gap-2">
          <form {...form("accept")} class="flex-1"><input type="hidden" name="t" value={token} />
            <button id="invited-accept" class={`${ui.button} ${ui.primary} w-full`} autofocus>Accept</button></form>
          <form {...form("decline")} class="flex-1"><input type="hidden" name="t" value={token} />
            <button id="invited-decline" class={`${ui.button} ${ui.outline} w-full`}>Decline</button></form>
        </p>
      )}
      <Said id="invited-said" text={message} />
    </AuthCard>
  );
}

// ---------------------------------------------------------------------------------------------------------------------
// Signed in: the main page, every list on it, each one collapsible (sketch-todo-1.0.md, the main page)

/** What a reply shows besides the reads (screen.sdd): which list's name is being changed, which task is being
 *  edited, which list's delete asks first, the task a delete just removed (its "Task removed." and Undo), the control
 *  that takes focus, and a refusal's words on the list that met it. The request says it (the page's own request for a
 *  piece, or the page's address, which draws the page the same, Contact Layer Operation 87); the server keeps nothing
 *  between requests, and no clock. */
type Shown = { rename?: string; edit?: string; confirm?: string; removed?: string; focus?: string; said?: string; on?: string;
               sharing?: string; invitecheck?: string; email?: string };
const shown = (c: Context): Shown => {
  const q = (k: string) => c.req.query(k) || undefined;
  return { rename: q("rename"), edit: q("edit"), confirm: q("confirm"), removed: q("removed"), focus: q("focus"), said: q("said"), on: q("on"),
           sharing: q("sharing"), invitecheck: q("invitecheck"), email: q("email") };
};
/** The fragment a page loaded whole at a piece's address opens at: none where the page marks a control autofocus, since
 *  a browser skips autofocus on a page whose address names a fragment (HTML, the autofocus candidates' flush). */
const at = (s: Shown, hash: string) => (s.focus || s.removed || s.rename || s.edit || s.confirm || s.invitecheck ? "" : hash);
const query = (s: Shown) => {
  const p = new URLSearchParams(Object.entries(s).filter(([, v]) => v) as [string, string][]).toString();
  return p ? `?${p}` : "";
};

type ListMeta = { listId: string; name: string; pendingTaskCount: number; author?: string; authorShownName?: string };

/** The reader: Term caller, the actor id Session's Validate answers for the session (app.ts callerOf). The card tells
 *  the reader among the persons on a list by it, and the list's author by read my lists' author (screen.sdd). */
const readerOf = (s: Screen, session: string) => callerOf(s.store, s.deps(), session);

/** The warning invite's confirm step and its form show (Contact Layer Copy 9, Check 8, Term warning): what cannot be
 *  undone. Invite is irreversible (App answer 21): the mail cannot be unsent, though the invitation can be cancelled. */
const INVITE_WARNING = "An invitation email can't be unsent. You can cancel the invitation later, which stops its link.";

/** The render's own palette for the people's circles (comp rule 1): one colour a person, picked by the person's actor
 *  id, the same on every list; white letters, readable on each in light and in dark. */
const PALETTE = ["bg-rose-600", "bg-orange-600", "bg-amber-700", "bg-lime-700", "bg-emerald-600", "bg-teal-600", "bg-sky-600",
                 "bg-indigo-600", "bg-violet-600", "bg-fuchsia-600"];
const colourOf = (actorId: string) => {
  let h = 0;
  for (const ch of actorId) h = (h * 31 + ch.codePointAt(0)!) >>> 0;
  return PALETTE[h % PALETTE.length];
};
const letterOf = (name: string) => ([...String(name ?? "").trim()][0] ?? "?").toUpperCase();
type Person = { actorId: string; shownName: string };
type Pending = { invitationId: string; invitedEmail: string };
type ListRead = { tasks: any[]; persons: Person[]; author?: string; authorShownName?: string; invitations?: Pending[] };

/** One circle: a person on the list (solid edge, the person's colour) or a pending invitation (dashed edge). */
function Circle({ letter, colour, dashed, size = "size-7" }: { letter: string; colour?: string; dashed?: boolean; size?: string }) {
  return (
    <span aria-hidden="true" class={`inline-grid ${size} shrink-0 place-items-center rounded-full border-2 text-xs font-semibold ${dashed
      ? "border-dashed border-muted-foreground bg-card text-foreground" : `border-card ${colour} text-white`}`}>{letter}</span>
  );
}

/** The lists piece: every list read my lists answers, in its order, each list's card from its own handler. */
async function listsPiece(s: Screen, session: string, show: Shown) {
  const out = await act(s.store, s.deps(), "read my lists", session, {});
  if (refusalOf(out) === "invalid") return null;
  const lists: ListMeta[] = answerOf(out) ?? [];
  // a warned tap of Send invite with a blank email shows no confirm step: the field says what is missing
  if (show.invitecheck && !show.email?.trim())
    show = { ...show, sharing: show.invitecheck, invitecheck: undefined, said: "invalidEmail", on: show.invitecheck, focus: `invite-email-${show.invitecheck}` };
  const message = out.tag === "right" ? (show.on === "lists" ? said(show.said) : undefined) : said(refusalOf(out));
  const confirming = lists.find((l) => l.listId === show.confirm);
  // invite's confirm step (a warned tap of Send invite): only for an email the field holds, on the author's own list
  const reader = await readerOf(s, session);
  const checking = show.email?.trim() ? lists.find((l) => l.listId === show.invitecheck && l.author === reader) : undefined;
  const cards = [];
  for (const l of lists) cards.push(await listCard(s, session, l, show, !!confirming || !!checking, reader, lists));
  return (
    <section id="lists" aria-label="Your lists" class="grid gap-4">
      <Said id="lists-said" text={message} />
      {lists.length === 0 ? <p class="text-muted-foreground text-sm">No lists yet. Make one with New list.</p> : ""}
      {cards}
      {confirming ? <ConfirmDelete l={confirming} /> : ""}
      {checking ? <ConfirmInvite l={checking} email={show.email!.trim()} /> : ""}
    </section>
  );
}

/** One list's card, an island of its own (`list-<list id>`), as the list card's comp draws it: the top row (the
 *  progress circle holding the open count, the name, the people's circles, ⋯), Sharing where it stands open, the tasks,
 *  New task…. */
async function listCard(s: Screen, session: string, l: ListMeta, show: Shown, inert = false, reader?: string, lists?: ListMeta[]) {
  reader ??= await readerOf(s, session);
  // the lists a task of this one may move to: the other lists the reader is the author of (App permission 1, 37)
  lists ??= answerOf(await act(s.store, s.deps(), "read my lists", session, {})) ?? [];
  const targets = (lists ?? []).filter((x) => x.listId !== l.listId && x.author === reader);
  const own = l.author !== undefined && l.author === reader;
  const out = await act(s.store, s.deps(), "read list", session, { "list id": l.listId });
  const read: ListRead = answerOf(out) ?? { tasks: [], persons: [] };
  const tasks: any[] = read.tasks ?? [];
  const mine = show.on === l.listId;
  const message = out.tag === "right" ? (mine && show.said !== "invalidEmail" ? said(show.said) : undefined) : said(refusalOf(out));
  const id = `list-${l.listId}`;
  // the task a delete just removed: the one the reply names that read list no longer shows (read list answers no
  // removed task); Restore answers what it is (App check 17), so a stale name's Undo says so
  const removed = show.removed && out.tag === "right" && !tasks.some((t) => t.taskId === show.removed) ? { taskId: show.removed } : undefined;
  const done = tasks.filter((t) => t.state.tag === "done").length;
  const renaming = show.rename === l.listId;
  const sharing = show.sharing === l.listId || show.invitecheck === l.listId;
  // the circles: everyone on the list but the reader, then, to the author, each pending invitation (comp rules 1 to 4)
  const others = (read.persons ?? []).filter((p) => p.actorId !== reader);
  const pending = own ? read.invitations ?? [] : [];
  const circles = [...others.map((p) => ({ key: p.actorId, letter: letterOf(p.shownName), colour: colourOf(p.actorId), dashed: false, words: p.shownName })),
                   ...pending.map((x) => ({ key: x.invitationId, letter: letterOf(x.invitedEmail), colour: undefined, dashed: true, words: `${x.invitedEmail}, invited` }))];
  const shownCircles = circles.slice(0, 3);
  const rest = circles.length - shownCircles.length;
  const toggle = `/lists/${l.listId}/card${sharing ? "" : `?sharing=${l.listId}`}`;
  const rows = (
    <ol id={`tasks-${l.listId}`} class="grid gap-1 px-2">
      {tasks.map((t) => show.edit === t.taskId
        ? <EditRow t={t} listId={l.listId} targets={targets} />
        : <TaskRow t={t} listId={l.listId} focus={show.focus === `check-${t.taskId}`} own={own} reader={reader} />)}
    </ol>
  );
  const right = (circles.length ? 12 + 30 * Math.min(circles.length, 3) + (rest ? 28 : 0) : 0) + 48;
  return (
    <section id={id} data-list={l.listId} aria-labelledby={`name-${l.listId}`} inert={inert}
             class="relative rounded-xl border bg-card text-card-foreground shadow-sm">
      {renaming ? (
        <>
          <form id={`rename-${l.listId}`} method="post" action={`/lists/${l.listId}/rename`} class="flex items-center gap-2 p-2 pl-4"
                fx-action={`/lists/${l.listId}/rename`} fx-method="post" fx-target={`#${id}`} fx-swap="morph">
            <label class="sr-only" for={`name-input-${l.listId}`}>List name</label>
            <input id={`name-input-${l.listId}`} name="name" class={ui.input} value={l.name} autofocus autocomplete="off" />
            <button id={`rename-go-${l.listId}`} class={`${ui.button} ${ui.primary}`}>Save</button>
            <a id={`rename-cancel-${l.listId}`} class={`${ui.button} ${ui.ghost}`} href={`/lists#${id}`}
               fx-action={`/lists/${l.listId}/card`} fx-method="get" fx-target={`#${id}`} fx-swap="morph">Cancel</a>
          </form>
          <h2 id={`name-${l.listId}`} class="sr-only">{l.name}</h2>
          <Said id={`said-${l.listId}`} text={message} />
          <section class="pb-2" aria-label="Tasks">{rows}</section>
        </>
      ) : (
        <details id={`open-${l.listId}`} open class="group/list">
          <summary class="flex cursor-pointer list-none items-center gap-3 rounded-xl py-3 pl-3 outline-none focus-visible:ring-[3px] focus-visible:ring-ring/50 [&::-webkit-details-marker]:hidden"
                   style={`padding-right: ${right + 16}px`}>
            <Ring done={done} total={tasks.length} open={l.pendingTaskCount} listId={l.listId} />
            <h2 id={`name-${l.listId}`} class="min-w-0 truncate font-semibold">{l.name}</h2>
            {Icon.chevron()}
          </summary>
          {own ? "" : <p id={`by-${l.listId}`} class="-mt-2 pb-2 pl-13 text-sm text-muted-foreground">Shared by {l.authorShownName}</p>}
          {sharing ? <Sharing l={l} others={others} pending={pending} own={own} show={show} /> : ""}
          <Said id={`said-${l.listId}`} text={message} />
          {rows}
          {own ? (
            <form id={`add-form-${l.listId}`} class="px-4 pt-2 pb-4" method="post" action={`/lists/${l.listId}/tasks`}
                  fx-action={`/lists/${l.listId}/tasks`} fx-method="post" fx-target={`#${id}`} fx-swap="outerHTML">
              <input id={`add-${l.listId}`} name="description" class={ui.input} placeholder="New task…" autocomplete="off"
                     aria-label={`New task in ${l.name}`} autofocus={show.focus === `add-${l.listId}`} />
            </form>
          ) : <p class="pb-2" />}
        </details>
      )}
      {renaming || (!own && !circles.length) ? "" : (
        <div why="the circles and the list's menu sit over the summary's row, outside the summary, so a tap on them never opens or closes the list"
             class="absolute right-2 top-1.5 flex items-center gap-1">
          {circles.length ? (
            <a id={`people-${l.listId}`} href={`/lists?sharing=${l.listId}`} aria-expanded={sharing ? "true" : "false"}
               aria-label={`Sharing: ${circles.map((x) => x.words).join(", ")}`}
               fx-action={toggle} fx-method="get" fx-target={`#${id}`} fx-swap="morph"
               class="flex h-11 items-center gap-0.5 rounded-full px-1 outline-none focus-visible:ring-[3px] focus-visible:ring-ring/50">
              {shownCircles.map((x) => <Circle letter={x.letter} colour={x.colour} dashed={x.dashed} />)}
              {rest ? <span class="pl-1 text-xs font-medium text-muted-foreground tabular-nums" aria-hidden="true">+{rest}</span> : ""}
            </a>
          ) : ""}
          {own ? (
            <>
              <button id={`menu-button-${l.listId}`} popovertarget={`menu-${l.listId}`} class={`${ui.button} ${ui.ghostIcon}`}
                      aria-label={`List actions: ${l.name}`}>{Icon.dots()}</button>
              <menu id={`menu-${l.listId}`} popover="auto" class={ui.menu}>
                <li><a id={`rename-${l.listId}-go`} class={ui.menuItem} href={`/lists?rename=${l.listId}`}
                       fx-action={`/lists/${l.listId}/card?rename=${l.listId}`} fx-method="get" fx-target={`#${id}`} fx-swap="morph">Rename</a></li>
                <li><a id={`sharing-${l.listId}-go`} class={ui.menuItem} href={`/lists?sharing=${l.listId}`}
                       fx-action={toggle} fx-method="get" fx-target={`#${id}`} fx-swap="morph">Sharing</a></li>
                <li><a id={`completed-${l.listId}-go`} class={ui.menuItem} href={`/lists/${l.listId}/completed`}>Completed</a></li>
                <li><a id={`delete-${l.listId}`} class={`${ui.menuItem} text-destructive`} href={`/lists?confirm=${l.listId}`}
                       fx-action={`/lists/piece?confirm=${l.listId}`} fx-method="get" fx-target="#lists" fx-swap="morph">Delete</a></li>
              </menu>
            </>
          ) : <span class="size-11 shrink-0" aria-hidden="true" />}
        </div>
      )}
      {removed ? <Removed t={removed} listId={l.listId} /> : ""}
    </section>
  );
}

/** Sharing, inside the card (comp rule 5): each person the circles stand for by their full shown name; to the author,
 *  each pending invitation by its invited email, the word invited and Cancel (cancel invitation), then the email field
 *  and Send invite, the warning above it. Send invite is a warned tap: it asks for the lists piece with invite's confirm
 *  step over it, the typed email kept, and calls nothing (Contact Layer Operation 28). A member's is the names alone. */
function Sharing({ l, others, pending, own, show }: { l: ListMeta; others: Person[]; pending: Pending[]; own: boolean; show: Shown }) {
  const card = `#list-${l.listId}`;
  const bad = show.on === l.listId && show.said === "invalidEmail";
  return (
    <section id={`sharing-${l.listId}`} aria-label="Sharing" class="grid gap-2 px-4 pb-3">
      <h3 class="text-sm font-semibold">Sharing</h3>
      {others.length || pending.length ? (
        <ul class="grid gap-1.5">
          {others.map((p) => (
            <li id={`person-${l.listId}-${p.actorId}`} class="flex items-center gap-2 text-sm">
              <Circle letter={letterOf(p.shownName)} colour={colourOf(p.actorId)} size="size-6" />
              <span class="min-w-0 truncate">{p.shownName}</span>
            </li>
          ))}
          {pending.map((x) => (
            <li id={`invitation-${x.invitationId}`} class="flex items-center gap-2 text-sm">
              <Circle letter={letterOf(x.invitedEmail)} dashed size="size-6" />
              <span class="min-w-0 truncate">{x.invitedEmail} <span class="text-muted-foreground">· invited</span></span>
              <form class="ml-auto" method="post" action={`/invitations/${x.invitationId}/cancel?list=${l.listId}`}
                    fx-action={`/invitations/${x.invitationId}/cancel?list=${l.listId}`} fx-method="post" fx-target={card} fx-swap="morph">
                <button id={`cancel-${x.invitationId}`} class={`${ui.button} ${ui.ghost} h-8 text-xs`}
                        aria-label={`Cancel the invitation to ${x.invitedEmail}`}>Cancel</button>
              </form>
            </li>
          ))}
        </ul>
      ) : ""}
      {own ? (
        <form id={`invite-${l.listId}`} method="get" action="/lists" class="grid gap-1.5"
              fx-action="/lists/piece" fx-method="get" fx-target="#lists" fx-swap="morph" novalidate>
          <input type="hidden" name="invitecheck" value={l.listId} />
          <input type="hidden" name="sharing" value={l.listId} />
          <p id={`invite-warning-${l.listId}`} class="text-xs text-muted-foreground">{INVITE_WARNING}</p>
          <p class="flex items-center gap-2">
            <label class="sr-only" for={`invite-email-${l.listId}`}>Invite by email</label>
            <input id={`invite-email-${l.listId}`} name="email" type="email" class={ui.input} autocomplete="off" placeholder="name@example.com"
                   value={show.sharing === l.listId || show.invitecheck === l.listId ? show.email ?? "" : ""}
                   aria-invalid={bad ? "true" : undefined} aria-describedby={bad ? `invite-said-${l.listId}` : `invite-warning-${l.listId}`}
                   autofocus={show.focus === `invite-email-${l.listId}`} />
            <button id={`invite-send-${l.listId}`} class={`${ui.button} ${ui.primary}`}
                    autofocus={show.focus === `invite-send-${l.listId}`}>Send invite</button>
          </p>
          {bad ? <p id={`invite-said-${l.listId}`} role="status" class="text-sm text-destructive">{SAID.invalidEmail}</p> : ""}
        </form>
      ) : ""}
    </section>
  );
}

/** Invite's confirm step (Contact Layer Term confirm step, Operation 28, 95, 96): the warning, Cancel and Send invite,
 *  server state the request names, as delete list's is; open, not modal, the lists behind it inert, Cancel taking focus.
 *  Cancel puts focus back on Send invite with the typed email kept (Operation 46, 91); Send invite calls invite. */
function ConfirmInvite({ l, email }: { l: ListMeta; email: string }) {
  const back = new URLSearchParams({ sharing: l.listId, email, focus: `invite-send-${l.listId}` }).toString();
  return (
    <dialog id={`invite-confirm-${l.listId}`} open aria-labelledby={`invite-confirm-title-${l.listId}`}
            class="fixed inset-0 z-30 m-auto grid h-fit w-[min(28rem,calc(100%-2rem))] gap-4 rounded-lg border bg-card p-6 text-card-foreground shadow-[0_0_0_100vmax_rgb(0_0_0/0.5)]">
      <h2 id={`invite-confirm-title-${l.listId}`} class="text-lg font-semibold break-words">Invite {email} to {l.name}?</h2>
      <p class="text-sm text-muted-foreground">{INVITE_WARNING}</p>
      <footer class="flex justify-end gap-2">
        <a id={`invite-confirm-cancel-${l.listId}`} class={`${ui.button} ${ui.outline}`} href={`/lists?${back}`} autofocus
           fx-action={`/lists/piece?${back}`} fx-method="get" fx-target="#lists" fx-swap="morph">Cancel</a>
        <form method="post" action={`/lists/${l.listId}/invite`}
              fx-action={`/lists/${l.listId}/invite`} fx-method="post" fx-target="#lists" fx-swap="morph">
          <input type="hidden" name="email" value={email} />
          <button id={`invite-confirm-go-${l.listId}`} class={`${ui.button} ${ui.primary}`}>Send invite</button>
        </form>
      </footer>
    </dialog>
  );
}

/** The list's progress circle (comp rule 13): its ring fills as its tasks are done, of the tasks read list shows, and it
 *  holds the count of the list's pending tasks read my lists answers; a screen reader hears "<n> open" once. */
function Ring({ done, total, open, listId }: { done: number; total: number; open: number; listId: string }) {
  const c = 2 * Math.PI * 12, part = total ? (done / total) * c : 0;
  return (
    <span id={`count-${listId}`} role="img" aria-label={`${open} open`} title={`${open} open`}
          class="relative grid size-8 shrink-0 place-items-center text-[0.7rem] font-semibold tabular-nums">
      <svg viewBox="0 0 28 28" class="absolute inset-0 size-8 -rotate-90" aria-hidden="true">
        <circle cx="14" cy="14" r="12" fill="none" stroke="currentColor" stroke-width="2.5" class="text-border" />
        {done ? <circle cx="14" cy="14" r="12" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"
                        class="text-primary" stroke-dasharray={`${part.toFixed(2)} ${c.toFixed(2)}`} /> : ""}
      </svg>
      <span aria-hidden="true">{open}</span>
    </span>
  );
}

/** A task's row (its id, and its checkbox's and X's, built from its task id: the island rule): a checkbox, the task's
 *  words and its note, the circle of the person on it or of its completer, Claim or Unclaim, an X. The words are the way
 *  to edit the task (sketch-todo-1.0.md: "clicking the text edits it and its note"): a redraw of the card, and a plain
 *  link to the page's address of it. */
function TaskRow({ t, listId, focus, own = true, reader }: { t: any; listId: string; focus: boolean; own?: boolean; reader?: string }) {
  const done = t.state.tag === "done";
  const verb = done ? "reopen" : "complete";
  const card = `#list-${listId}`;
  // who holds it (App check 24, 25) and who checked it off (App check 26): a circle on the row, the sentence its words
  // (comp rule 7)
  const whoId = done ? (t.completedBy?.tag === "given" ? t.completedBy.value : typeof t.completedBy === "string" ? t.completedBy : undefined)
    : t.assignment?.assigneeRef;
  const whoName = done ? t.completedByShownName : t.assignment?.assigneeShownName;
  const who = whoName ? (done ? `Done by ${whoName}` : `${whoName} is on it`) : "";
  // Claim where no one holds it; Unclaim to the person on it and to the author where someone does (comp rule 10)
  const hold = done ? undefined : !t.assignment ? "claim" : own || t.assignment.assigneeRef === reader ? "unclaim" : undefined;
  const words = (
    <>
      <span class={done ? "line-through text-muted-foreground" : ""}>{t.description}</span>
      {t.note?.tag === "given" ? <span id={`note-${t.taskId}`} class="block text-sm text-muted-foreground">{t.note.value}</span> : ""}
      <Due t={t} />
    </>
  );
  const hearted = t.heart === "marked";
  return (
    <li id={`task-${t.taskId}`} class="group/row flex items-center gap-1 rounded-md text-sm" data-task={t.taskId}>
      <form method="post" action={`/tasks/${t.taskId}/${verb}?list=${listId}`}
            fx-action={`/tasks/${t.taskId}/${verb}?list=${listId}`} fx-method="post" fx-target={card} fx-swap="morph">
        <button id={`check-${t.taskId}`} role="checkbox" aria-checked={done ? "true" : "false"} aria-label={`${done ? "Reopen" : "Complete"}: ${t.description}`}
                class={ui.checkTarget} autofocus={focus}>
          <span data-state={done ? "checked" : "unchecked"} class={ui.checkbox} aria-hidden="true">{done ? Icon.check() : ""}</span>
        </button>
      </form>
      {own ? (
        <a id={`words-${t.taskId}`} href={`/lists?edit=${t.taskId}`} aria-label={`Edit: ${t.description}`}
           fx-action={`/lists/${listId}/card?edit=${t.taskId}`} fx-method="get" fx-target={card} fx-swap="morph"
           class="min-w-0 flex-1 break-words rounded-sm py-2 outline-none focus-visible:ring-[3px] focus-visible:ring-ring/50 cursor-text">
          {words}
        </a>
      ) : <span id={`words-${t.taskId}`} class="min-w-0 flex-1 break-words py-2">{words}</span>}
      <form method="post" action={`/tasks/${t.taskId}/${hearted ? "unimportant" : "important"}?list=${listId}`}
            fx-action={`/tasks/${t.taskId}/${hearted ? "unimportant" : "important"}?list=${listId}`} fx-method="post" fx-target={card} fx-swap="morph">
        <button id={`heart-${t.taskId}`} aria-pressed={hearted ? "true" : "false"} aria-label={`Important: ${t.description}`}
                class={`${ui.button} ${ui.ghostIcon} ${hearted ? "text-rose-600 dark:text-rose-400" : "text-muted-foreground"}`}>{Icon.heart(hearted)}</button>
      </form>
      {who ? (
        <span id={`who-${t.taskId}`} tabindex={0} role="img" aria-label={who} title={who}
              class="group/who relative rounded-full outline-none focus-visible:ring-[3px] focus-visible:ring-ring/50">
          <Circle letter={letterOf(whoName)} colour={whoId ? colourOf(whoId) : "bg-muted-foreground"} size="size-6" />
          <span aria-hidden="true" class="pointer-events-none absolute right-0 bottom-full z-10 mb-1 hidden whitespace-nowrap rounded-md border bg-card px-2 py-1 text-xs text-card-foreground shadow-md group-hover/who:block group-focus/who:block">{who}</span>
        </span>
      ) : ""}
      <div why="the row's button sits in a column of its own width, with or without a button, so each row's circle stands in one column as the comp draws it"
           class="flex w-20 shrink-0 justify-end">
        {hold ? (
          <form method="post" action={`/tasks/${t.taskId}/${hold}?list=${listId}`}
                fx-action={`/tasks/${t.taskId}/${hold}?list=${listId}`} fx-method="post" fx-target={card} fx-swap="morph">
            <button id={`${hold}-${t.taskId}`} class={`${ui.button} ${ui.ghost} h-8 text-xs`} aria-label={`${hold === "claim" ? "Claim" : "Unclaim"}: ${t.description}`}>
              {hold === "claim" ? "Claim" : "Unclaim"}</button>
          </form>
        ) : ""}
      </div>
      {own ? (
        <form method="post" action={`/tasks/${t.taskId}/delete?list=${listId}`}
              fx-action={`/tasks/${t.taskId}/delete?list=${listId}`} fx-method="post" fx-target={card} fx-swap="morph">
          <button id={`delete-${t.taskId}`} class={`${ui.button} ${ui.ghostIcon} ${ui.hoverShown}`} aria-label={`Delete: ${t.description}`}>{Icon.x()}</button>
        </form>
      ) : ""}
    </li>
  );
}

/** A task's row while it is edited: its words and its note, Save and Cancel (edit task). */
function EditRow({ t, listId, targets = [] }: { t: any; listId: string; targets?: ListMeta[] }) {
  const card = `#list-${listId}`;
  const pending = t.state?.tag === "pending";
  return (
    <li id={`task-${t.taskId}`} class="grid gap-2 rounded-md border p-2 text-sm" data-task={t.taskId}>
      <form id={`edit-${t.taskId}`} method="post" action={`/tasks/${t.taskId}/edit?list=${listId}`} class="grid gap-2"
            fx-action={`/tasks/${t.taskId}/edit?list=${listId}`} fx-method="post" fx-target={card} fx-swap="morph">
        <label class="sr-only" for={`edit-words-${t.taskId}`}>Task</label>
        <input id={`edit-words-${t.taskId}`} name="description" class={ui.input} value={t.description} autofocus autocomplete="off" />
        <label class="sr-only" for={`edit-note-${t.taskId}`}>Note</label>
        <input id={`edit-note-${t.taskId}`} name="note" class={ui.input} value={t.note?.tag === "given" ? t.note.value : ""} placeholder="Note" autocomplete="off" />
        <p class="flex justify-end gap-2">
          <a id={`edit-cancel-${t.taskId}`} class={`${ui.button} ${ui.ghost}`} href={`/lists#task-${t.taskId}`}
             fx-action={`/lists/${listId}/card?focus=check-${t.taskId}`} fx-method="get" fx-target={card} fx-swap="morph">Cancel</a>
          <button id={`edit-go-${t.taskId}`} class={`${ui.button} ${ui.primary}`}>Save</button>
        </p>
      </form>
      {pending ? (
        <div why="the due day and the move are actions of their own (set due date, clear due date, move to list), each its own form beside the edit's"
             class="grid gap-2 border-t pt-2">
          <form id={`due-form-${t.taskId}`} method="post" action={`/tasks/${t.taskId}/due?list=${listId}`} class="flex items-center gap-2"
                fx-action={`/tasks/${t.taskId}/due?list=${listId}`} fx-method="post" fx-target={card} fx-swap="morph">
            <label class={`${ui.label} w-16 shrink-0`} for={`due-${t.taskId}`}>Due</label>
            <input id={`due-${t.taskId}`} name="due day" type="date" class={ui.input} value={t.dueDay ?? ""} min="0001-01-01" max="9999-12-31" />
            <button id={`due-go-${t.taskId}`} class={`${ui.button} ${ui.outline}`}>Set date</button>
          </form>
          {t.dueDay ? (
            <form method="post" action={`/tasks/${t.taskId}/due/clear?list=${listId}`} class="flex justify-end"
                  fx-action={`/tasks/${t.taskId}/due/clear?list=${listId}`} fx-method="post" fx-target={card} fx-swap="morph">
              <button id={`due-clear-${t.taskId}`} class={`${ui.button} ${ui.ghost} h-8 text-xs`}>Clear due date</button>
            </form>
          ) : ""}
          {targets.length ? (
            <form id={`move-form-${t.taskId}`} method="post" action={`/tasks/${t.taskId}/move?list=${listId}`} class="flex items-center gap-2"
                  fx-action={`/tasks/${t.taskId}/move?list=${listId}`} fx-method="post" fx-target="#lists" fx-swap="morph">
              <label class={`${ui.label} w-16 shrink-0`} for={`move-to-${t.taskId}`}>Move to</label>
              <select id={`move-to-${t.taskId}`} name="to" class={ui.input}>
                {targets.map((x) => <option value={x.listId}>{x.name}</option>)}
              </select>
              <button id={`move-go-${t.taskId}`} class={`${ui.button} ${ui.outline}`}>Move</button>
            </form>
          ) : ""}
        </div>
      ) : ""}
    </li>
  );
}

const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
/** A due day as a person reads it, `Dec 12, 2026`: the calendar date as written, with no time and no place. */
const dayWords = (day: string) => {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(day);
  return m ? `${MONTHS[+m[2] - 1]} ${+m[3]}, ${+m[1]}` : day;
};
/** A task's due day and its mark (App check 29, 31, 32): `Due Dec 12, 2026`, then Overdue or Due today where read list
 *  marks it; none where the task has no due day. */
function Due({ t, id = `due-line-${t.taskId}` }: { t: any; id?: string }) {
  if (!t.dueDay) return <></>;
  return (
    <span id={id} class="block text-xs text-muted-foreground">
      Due <time datetime={t.dueDay}>{dayWords(t.dueDay)}</time>
      {t.overdue ? <span id={`overdue-${t.taskId}`} class="ml-1.5 font-semibold text-destructive">Overdue</span>
        : t.dueToday ? <span id={`today-${t.taskId}`} class="ml-1.5 font-semibold text-amber-700 dark:text-amber-400">Due today</span> : ""}
    </span>
  );
}

/** "Task removed." with its Undo, a small toast (design.md: undo in a toast, not a confirm), posting Restore. Undo
 *  takes focus, since the X that had it went with its row. */
function Removed({ t, listId }: { t: { taskId: string }; listId: string }) {
  return (
    <form id={`removed-${t.taskId}`} method="post" action={`/tasks/${t.taskId}/restore?list=${listId}`}
          fx-action={`/tasks/${t.taskId}/restore?list=${listId}`} fx-method="post" fx-target={`#list-${listId}`} fx-swap="morph"
          class="fixed inset-x-0 bottom-6 z-20 mx-auto flex w-fit items-center gap-3 rounded-md border bg-card py-2 pl-4 pr-2 text-sm text-card-foreground shadow-lg">
      <span role="status">Task removed.</span>
      <button id={`undo-${t.taskId}`} class={`${ui.button} ${ui.ghost} h-8 font-semibold`} autofocus>Undo</button>
    </form>
  );
}

/** Delete list asks first: no action of the app brings a deleted list back, so it is the one confirm (design.md: a
 *  confirm only where undo cannot exist). The server renders it open (eda06640's polarity): not modal, the lists
 *  behind it inert, Cancel taking focus. */
function ConfirmDelete({ l }: { l: ListMeta }) {
  return (
    <dialog id={`confirm-${l.listId}`} open aria-labelledby={`confirm-title-${l.listId}`}
            class="fixed inset-0 z-30 m-auto grid h-fit w-[min(28rem,calc(100%-2rem))] gap-4 rounded-lg border bg-card p-6 text-card-foreground shadow-[0_0_0_100vmax_rgb(0_0_0/0.5)]">
      <h2 id={`confirm-title-${l.listId}`} class="text-lg font-semibold">Delete {l.name}?</h2>
      <p class="text-sm text-muted-foreground">The list and its tasks go for good. This cannot be undone.</p>
      <footer class="flex justify-end gap-2">
        <a id={`confirm-cancel-${l.listId}`} class={`${ui.button} ${ui.outline}`} href={`/lists#list-${l.listId}`} autofocus
           fx-action="/lists/piece" fx-method="get" fx-target="#lists" fx-swap="morph">Cancel</a>
        <form method="post" action={`/lists/${l.listId}/delete`}
              fx-action={`/lists/${l.listId}/delete`} fx-method="post" fx-target="#lists" fx-swap="morph">
          <button id={`confirm-go-${l.listId}`} class={`${ui.button} ${ui.destructive}`}>Delete list</button>
        </form>
      </footer>
    </dialog>
  );
}

/** The you menu (sketch: "your email, Change password, Sign out"). The email is read my email's answer (App check 20),
 *  a line of text above the two controls, none where the read answers none; the menu takes the email's width, up to
 *  the line's 16rem, past which the email is cut short with an ellipsis and whole in its title. Change password reuses the reset flow (G's
 *  review): its page asks for the email. */
/** Your account: set user name, change password and delete account, each its own card (the you menu's page). */
function AccountPage({ email, name }: { email?: string; name?: string }) {
  return (
    <Page title="Your account · Todo">
      <header class="mx-auto flex max-w-2xl items-center gap-2 px-4 pt-6 pb-4">
        <h1 class="mr-auto text-xl font-semibold tracking-tight">Your account</h1>
        <a id="account-back" class={`${ui.button} ${ui.ghost}`} href="/lists">← Your lists</a>
      </header>
      <main class="mx-auto grid max-w-2xl gap-6 px-4 pb-24">
        {email ? <p id="account-email" class="text-sm text-muted-foreground">{email}</p> : ""}
        <AccountCard card="name" name={name} />
        <AccountCard card="password" />
        <AuthCard id="delete" title="Delete account" line="Your lists, your sign-ins and your profile are erased. This cannot be undone.">
          <a id="delete-account" class={`${ui.button} ${ui.destructive} w-full`} href="/account/delete">Delete account…</a>
        </AuthCard>
      </main>
    </Page>
  );
}

/** The confirm step of an irreversible action (App answer 21; Contact Layer Copy 9, Operation 28): what is lost, a way
 *  out that is the page's default, and the destructive button named for what it does. */
function DeleteConfirm({ message }: { message?: string }) {
  return (
    <AuthPage title="Delete account · Todo">
      <AuthCard id="delete-confirm" title="Delete your account?" line="Your lists, your claims on others' tasks, your sign-ins and your profile are erased for good. A task you finished stays, shown as done by a former member. The same email can sign up again as a new person.">
        <form method="post" action="/account/delete" class="grid gap-4">
          <button id="delete-go" class={`${ui.button} ${ui.destructive} w-full`}>Delete my account</button>
          <Said id="delete-said" text={message} />
        </form>
        <a id="delete-cancel" class={`${ui.button} ${ui.outline} w-full`} href="/account" autofocus>Keep my account</a>
      </AuthCard>
    </AuthPage>
  );
}

const YouMenu = ({ email }: { email?: string }) => (
  <>
    <button id="you-button" popovertarget="you" class={`${ui.button} ${ui.ghost}`} aria-label="You">you {Icon.down()}</button>
    <menu id="you" popover="auto" class={`${ui.menu} w-max`}>
      {email ? <li id="you-email" class="mb-0.5 max-w-64 truncate border-b px-2 pt-1.5 pb-2 text-sm text-muted-foreground" title={email}>{email}</li> : ""}
      <li><a id="you-account" class={ui.menuItem} href="/account">Your account</a></li>
      <li><form method="post" action="/signout"><button id="you-signout" class={ui.menuItem}>Sign out</button></form></li>
    </menu>
  </>
);

function MainPage({ lists, email }: { lists: Child; email?: string }) {
  return (
    <Page title="Todo">
      <header class="mx-auto flex max-w-2xl items-center gap-2 px-4 pt-6 pb-4">
        <h1 class="mr-auto text-xl font-semibold tracking-tight">Todo</h1>
        <a id="today-go" class={`${ui.button} ${ui.ghost}`} href="/today">Today</a>
        <a id="completed-go" class={`${ui.button} ${ui.ghost}`} href="/completed">Completed</a>
        <form method="post" action="/lists" fx-action="/lists" fx-method="post" fx-target="#lists" fx-swap="morph">
          <button id="new-list" class={`${ui.button} ${ui.outline}`}>{Icon.plus()} New list</button>
        </form>
        <YouMenu email={email} />
      </header>
      <main class="mx-auto max-w-2xl px-4 pb-24">{lists}</main>
    </Page>
  );
}

/** One card of the account page, whole on the page and alone in its form's answer, drawn in place of itself. */
function AccountCard({ card, name, done, message }: { card: "name" | "password"; name?: string; done?: boolean; message?: string }) {
  return card === "name"
    ? <AuthCard id="name" title="Your name" line="The name other people see beside what you do.">
        <form {...authForm("/account/name", "name")}>
          <p class="grid gap-2"><label class={ui.label} for="user-name">User name</label>
            <input id="user-name" name="user name" class={ui.input} autocomplete="nickname" value={name ?? ""} /></p>
          <button id="name-go" class={`${ui.button} ${ui.primary} w-full`}>Save name</button>
          <Said id="name-said" text={done ? "Saved." : message} good={done} />
        </form>
      </AuthCard>
    : <AuthCard id="password" title="Change password" line="Your other sessions end, and you stay signed in here.">
        <form {...authForm("/account/password", "password")}>
          <PasswordField id="current-password" name="current password" autocomplete="current-password" label="Current password" />
          <PasswordField id="new-password" name="new password" autocomplete="new-password" label="New password" message={message === "At least 15 characters." ? message : undefined} />
          <button id="password-go" class={`${ui.button} ${ui.primary} w-full`}>Change password</button>
          <Said id="password-said" text={done ? "Password changed." : message === "At least 15 characters." ? undefined : message} good={done} />
        </form>
      </AuthCard>;
}

/** The row actions whose refusal keeps the row's editor open, the refusal said in it. */
const EDITOR = ["edit task", "set due date", "clear due date"];

/** A read-only page of the signed-in app (Today, Completed): the header with the way back, then its sections. */
function ReadPage({ title, h1, children }: { title: string; h1: string; children: Child }) {
  return (
    <Page title={title}>
      <header class="mx-auto flex max-w-2xl items-center gap-2 px-4 pt-6 pb-4">
        <h1 class="mr-auto text-xl font-semibold tracking-tight">{h1}</h1>
        <a id="back-to-lists" class={`${ui.button} ${ui.ghost}`} href="/lists">← Your lists</a>
      </header>
      <main class="mx-auto grid max-w-2xl gap-4 px-4 pb-24">{children}</main>
    </Page>
  );
}

/** Today (read today, App check 33 to 37): every open task due today or overdue of every list the person may read, the
 *  earliest due first, each with its list's name, its due day, Overdue where it is, and the person's heart. Read-only:
 *  a task's list is a link to the list. */
function TodayPage({ tasks, message }: { tasks: any[]; message?: string }) {
  return (
    <ReadPage title="Today · Todo" h1="Today">
      <Said id="today-said" text={message} />
      {tasks.length ? (
        <ol id="today" class="grid gap-1 rounded-xl border bg-card p-2 text-card-foreground shadow-sm">
          {tasks.map((t) => (
            <li id={`today-task-${t.taskId}`} class="flex items-center gap-3 rounded-md px-2 py-2 text-sm">
              <span class="min-w-0 flex-1 break-words">
                <span>{t.description}</span>
                <Due t={{ ...t, dueToday: !t.overdue }} id={`today-due-${t.taskId}`} />
              </span>
              {t.heart === "marked" ? <span id={`today-heart-${t.taskId}`} role="img" aria-label="Important" class="text-rose-600 dark:text-rose-400">{Icon.heart(true)}</span> : ""}
              <a id={`today-list-${t.taskId}`} class={`${ui.link} text-xs text-muted-foreground`} href={`/lists#list-${t.listId}`}>{t.listName}</a>
            </li>
          ))}
        </ol>
      ) : <p id="today-none" class="text-sm text-muted-foreground">Nothing is due today or overdue.</p>}
    </ReadPage>
  );
}

/** Completed (read completed, App check 38 to 41): each list's tasks checked off in the completed reach, the latest
 *  first, each with who did it and when. Read-only. `one`: a single list's page. */
function CompletedPage({ parts, one }: { parts: { l: ListMeta; tasks: any[] }[]; one?: boolean }) {
  const when = (t: any) => {
    const at = t.completedAt?.tag === "given" ? t.completedAt.value : t.completedAt;
    return typeof at === "string" ? at.slice(0, 10) : "";
  };
  return (
    <ReadPage title={one ? `${parts[0].l.name} · Completed · Todo` : "Completed · Todo"} h1={one ? `Completed in ${parts[0].l.name}` : "Completed"}>
      <p class="text-sm text-muted-foreground">Tasks checked off in the last 30 days, the latest first.</p>
      {parts.map(({ l, tasks }) => (
        <section id={`completed-${l.listId}`} aria-labelledby={`completed-name-${l.listId}`} class="rounded-xl border bg-card p-2 text-card-foreground shadow-sm">
          <h2 id={`completed-name-${l.listId}`} class={`px-2 pt-1 pb-2 font-semibold ${one ? "sr-only" : ""}`}>
            {one ? l.name : <a class={ui.link} href={`/lists/${l.listId}/completed`}>{l.name}</a>}</h2>
          {tasks.length ? (
            <ol class="grid gap-1">
              {tasks.map((t) => (
                <li id={`done-${t.taskId}`} class="flex items-center gap-3 rounded-md px-2 py-2 text-sm">
                  <span class="min-w-0 flex-1 break-words line-through text-muted-foreground">{t.description}</span>
                  <span id={`done-by-${t.taskId}`} class="text-xs text-muted-foreground">Done by {t.completedByShownName}{when(t) ? <>, <time datetime={when(t)}>{dayWords(when(t))}</time></> : ""}</span>
                </li>
              ))}
            </ol>
          ) : <p id={`completed-none-${l.listId}`} class="px-2 pb-2 text-sm text-muted-foreground">Nothing checked off in the last 30 days.</p>}
        </section>
      ))}
    </ReadPage>
  );
}

function NotFound() {
  return (
    <AuthPage title="Not here · Todo">
      <AuthCard id="lost" title="That page is not here" line="The address may be old, or mistyped.">
        <a id="lost-back" class={`${ui.button} ${ui.primary} w-full`} href="/lists" autofocus>Back to your lists</a>
      </AuthCard>
    </AuthPage>
  );
}

// ---------------------------------------------------------------------------------------------------------------------
// The handlers

export function screen(s: Screen) {
  const app = new Hono();
  const html = async (c: Context, node: any, status = 200) =>
    c.html(stripWhy("<!doctype html>" + (await node).toString()), status as any);
  const piece = async (c: Context, node: any) => c.html(stripWhy((await node).toString()));
  /** Where a success that shows another page sends the browser, to that page's own address (Contact Layer Operation
   *  86): FX-Location for the page's own request, which the guard follows; a redirect for a plain post (sign out). */
  const go = (c: Context, to: string) => (fx(c) ? c.body(null, 204, { "FX-Location": to }) : c.redirect(to, 303));
  const sessionOf = (c: Context) => getCookie(c, COOKIE) ?? null;
  const offered: Provider[] = s.providers?.offered ?? [];
  const originOf = (c: Context) => s.origin ?? new URL(c.req.url).origin;
  // the session token of the Issue the action answers, handed to its caller in the session's cookie (App answer 24)
  const signIn = (c: Context, issued: any) =>
    setCookie(c, COOKIE, issued.value.sessionTokenDigest, { httpOnly: true, sameSite: "Lax", path: "/", secure: !!s.secure });
  const signedOut = (c: Context, next = "/lists") => {
    deleteCookie(c, COOKIE, { path: "/" });
    return fx(c) ? go(c, "/signin") : html(c, <AuthPage title="Sign in · Todo"><Gateway offered={offered} next={next} /></AuthPage>);
  };
  const safeNext = (n: unknown) => (typeof n === "string" && /^\/(?!\/)/.test(n) ? n : "/lists");
  const formOf = async (c: Context) =>
    /form/.test(c.req.header("content-type") ?? "") ? await c.req.formData() : new FormData();
  const str = (f: FormData, k: string) => String(f.get(k) ?? "");

  // `/` goes to the lists for a signed-in person and to sign in for anyone else
  app.get("/", (c) => c.redirect(sessionOf(c) ? "/lists" : "/signin", 303));

  // ---- signed out
  app.get("/signin", (c) => html(c, <AuthPage title="Sign in · Todo"><Gateway offered={offered} next={safeNext(c.req.query("next"))}
    message={c.req.query("said") === "provider" ? "Signing in with that provider did not work. Try again, or use your email and password." : undefined} /></AuthPage>));

  // ---- sign in with a provider (App permission 15, 34, 35): the provider's page, then its answer, checked at the seam
  // before the action is called, which is handed only the checked answer's email, id and name
  const isProvider = (p: string): p is Provider => (offered as string[]).includes(p);
  app.get("/auth/:provider", (c) => {
    const p = c.req.param("provider");
    if (!isProvider(p)) return c.redirect("/signin", 303);
    const state = randomUUID();
    setCookie(c, "todo_oauth", state, { httpOnly: true, sameSite: "Lax", path: "/auth", maxAge: 600, secure: !!s.secure });
    return c.redirect(s.providers!.authorizeUrl(p, `${originOf(c)}/auth/${p}/callback`, state)!, 303);
  });
  app.get("/auth/:provider/callback", async (c) => {
    const p = c.req.param("provider");
    const state = getCookie(c, "todo_oauth");
    deleteCookie(c, "todo_oauth", { path: "/auth" });
    if (!isProvider(p) || !state || state !== c.req.query("state") || !c.req.query("code")) return c.redirect("/signin?said=provider", 303);
    const checked = await s.providers!.check(p, c.req.query("code")!, `${originOf(c)}/auth/${p}/callback`);
    if (!checked) return c.redirect("/signin?said=provider", 303);
    const out = await act(s.store, s.deps(), "sign in with a provider", null,
      { provider: p, email: checked.email, "provider id": checked.id, "provider name": checked.name });
    if (out.tag !== "right") return c.redirect("/signin?said=provider", 303);
    signIn(c, answerOf(out));
    return c.redirect("/lists", 303);
  });
  app.post("/signin", async (c) => {
    const f = await formOf(c);
    const email = str(f, "email").trim(), password = str(f, "password"), next = safeNext(f.get("next"));
    const missing = !email && !password ? "Enter your email and password." : !email ? "Enter your email." : !password ? "Enter your password." : undefined;
    let message = missing;
    if (!missing) {
      const out = await act(s.store, s.deps(), "sign in", null, { email, password });
      if (out.tag === "right") { signIn(c, answerOf(out)); return go(c, next); }
      message = refusalOf(out) === "failedVerification" ? "Wrong email or password." : said(refusalOf(out));
    }
    // after a refusal the email stays and the password blanks (Scott, 2026-12-04)
    return piece(c, <Gateway offered={offered} email={email} message={message} next={next} />);
  });

  for (const kind of ["signup", "reset"] as const) {
    const title = kind === "signup" ? "Sign up · Todo" : "Reset password · Todo";
    app.get(`/${kind}`, (c) => html(c, <AuthPage title={title}><RequestLink kind={kind} /></AuthPage>));
    app.post(`/${kind}`, async (c) => {
      const email = str(await formOf(c), "email").trim();
      let card;
      if (!email) card = <RequestLink kind={kind} message="Enter your email." />;
      else {
        let mail: Mail | undefined;
        const out = await act(s.store, s.deps(), kind === "signup" ? "request sign up" : "request reset", null, { email }, (m) => { mail = m; });
        if (out.tag === "right") {
          if (mail) s.mail?.(mail, linkOf(c, mail));
          card = <RequestLink kind={kind} email={email} sent />;
        } else card = <RequestLink kind={kind} email={email}
                                   message={refusalOf(out) === "invalidEmail" ? "Enter an email address, like name@example.com." : said(refusalOf(out))} />;
      }
      return piece(c, card);
    });
    const finishTitle = kind === "signup" ? "Set your password · Todo" : "Choose a new password · Todo";
    app.get(`/${kind}/finish`, (c) => {
      const link = { actorId: c.req.query("a") ?? "", token: c.req.query("t") ?? "", email: c.req.query("e") ?? "" };
      return html(c, <AuthPage title={finishTitle}><SetPassword kind={kind} link={link} /></AuthPage>);
    });
    app.post(`/${kind}/finish`, async (c) => {
      const f = await formOf(c);
      const link = { actorId: str(f, "a"), token: str(f, "t"), email: str(f, "e") };
      const password = str(f, "password");
      let card;
      if (!password) card = <SetPassword kind={kind} link={link} message="Enter a password." />;
      else {
        const base = { "actor id": link.actorId, "link token": link.token, email: link.email };
        const out = kind === "signup"
          ? await act(s.store, s.deps(), "finish sign up", null, { ...base, password })
          : await act(s.store, s.deps(), "finish reset", null, { ...base, "new password": password });
        if (out.tag === "right") {
          // after setting a password you land signed in on the main page (G's review): finish sign up answers the
          // session it issued (App answer 15); finish reset answers ok and ends every session, so sign in follows
          const issued = kind === "signup" ? answerOf(out)
            : answerOf(await act(s.store, s.deps(), "sign in", null, { email: link.email, password }));
          if (issued?.tag === "issued") { signIn(c, issued); return go(c, "/lists"); }
          return go(c, "/signin");
        }
        // a password under the minimum is said beside its field (App answer 22, 23), ahead of the link's own answer
        card = refusalOf(out) === "passwordTooShort" ? <SetPassword kind={kind} link={link} short />
          : refusalOf(out) === "failedVerification" || refusalOf(out) === "notKnown"
          ? <SetPassword kind={kind} link={link} expired /> : <SetPassword kind={kind} link={link} message={said(refusalOf(out))} />;
      }
      return piece(c, card);
    });
  }

  app.post("/signout", async (c) => {
    const session = sessionOf(c);
    if (session) await act(s.store, s.deps(), "sign out", session, {});
    deleteCookie(c, COOKIE, { path: "/" });
    return go(c, "/signin");
  });

  // ---- your account: set user name, change password, delete account (the you menu's page)
  app.get("/account", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c, "/account");
    const mine = await act(s.store, s.deps(), "read my email", session, {});
    if (refusalOf(mine) === "invalid") return signedOut(c, "/account");
    const email = answerOf(mine);
    return html(c, <AccountPage email={typeof email === "string" ? email : undefined} />);
  });
  app.post("/account/name", async (c) => {
    const session = sessionOf(c); if (!session) return signedOut(c, "/account");
    const name = str(await formOf(c), "user name").trim();
    const out = await act(s.store, s.deps(), "set user name", session, { "user name": name });
    if (refusalOf(out) === "invalid") return signedOut(c, "/account");
    return piece(c, <AccountCard card="name" name={name} done={out.tag === "right"} message={out.tag === "right" ? undefined : said(refusalOf(out))} />);
  });
  app.post("/account/password", async (c) => {
    const session = sessionOf(c); if (!session) return signedOut(c, "/account");
    const f = await formOf(c);
    const out = await act(s.store, s.deps(), "change password", session, { "current password": str(f, "current password"), "new password": str(f, "new password") });
    if (refusalOf(out) === "invalid") return signedOut(c, "/account");
    if (out.tag === "right") { signIn(c, answerOf(out)); return piece(c, <AccountCard card="password" done />); }
    return piece(c, <AccountCard card="password" message={said(refusalOf(out))} />);
  });
  app.get("/account/delete", (c) => (sessionOf(c) ? html(c, <DeleteConfirm />) : signedOut(c, "/account")));
  app.post("/account/delete", async (c) => {
    const session = sessionOf(c); if (!session) return signedOut(c, "/account");
    const out = await act(s.store, s.deps(), "delete account", session, {});
    if (out.tag !== "right") return refusalOf(out) === "invalid" ? signedOut(c, "/account") : html(c, <DeleteConfirm message={said(refusalOf(out))} />);
    deleteCookie(c, COOKIE, { path: "/" });
    return c.redirect("/signin", 303);
  });

  // ---- signed in: the main page, its lists piece, a list's card
  app.get("/lists", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c);
    const lists = await listsPiece(s, session, shown(c));
    if (!lists) return signedOut(c);
    // the you menu's email: read my email's answer, a string where Profile's Read Profile found the caller's profile
    const email = answerOf(await act(s.store, s.deps(), "read my email", session, {}));
    return html(c, <MainPage lists={lists} email={typeof email === "string" ? email : undefined} />);
  });
  app.get("/lists/piece", async (c) => {
    const session = sessionOf(c);
    const lists = session ? await listsPiece(s, session, shown(c)) : null;
    if (!lists) return signedOut(c);
    return fx(c) ? piece(c, lists) : c.redirect(`/lists${query(shown(c))}`, 303);
  });
  // a list's own address opens the main page at that list
  app.get("/lists/:listId", (c) => c.redirect(`/lists#list-${c.req.param("listId")}`, 303));

  /** One list's card at its own address: the reads for it (read my lists for its name and open count, read list for
   *  its tasks), alone for the page's own requests, the whole page otherwise. */
  const card = async (c: Context, session: string, listId: string, show: Shown) => {
    const out = await act(s.store, s.deps(), "read my lists", session, {});
    if (refusalOf(out) === "invalid") return signedOut(c);
    const l = (answerOf(out) ?? []).find((x: ListMeta) => x.listId === listId);
    // a list gone or not the caller's: the lists piece, which says so
    if (!l) return fx(c) ? piece(c, listsPiece(s, session, { said: "invalidListId", on: "lists" }))
                         : c.redirect(`/lists?said=invalidListId&on=lists`, 303);
    return fx(c) ? piece(c, listCard(s, session, l, show, false, undefined, answerOf(out))) : c.redirect(`/lists${query(show)}${at(show, `#list-${listId}`)}`, 303);
  };
  app.get("/lists/:listId/card", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c);
    return card(c, session, c.req.param("listId"), shown(c));
  });
  /** A call's reply on the main page: the piece it drew again, the list's card read again, or the lists piece where the
   *  list is gone or not the caller's (drawn again in place, so no address is sent, Contact Layer Operation 86). */
  const cardPiece = async (c: Context, session: string, listId: string, show: Shown) => {
    const out = await act(s.store, s.deps(), "read my lists", session, {});
    if (refusalOf(out) === "invalid") return signedOut(c);
    const l = (answerOf(out) ?? []).find((x: ListMeta) => x.listId === listId);
    return piece(c, l ? listCard(s, session, l, show, false, undefined, answerOf(out)) : listsPiece(s, session, { said: "invalidListId", on: "lists" }));
  };

  // make list: a blank name takes the next free letter; the new list's add field takes focus
  app.post("/lists", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c);
    let name = str(await formOf(c), "name").trim();
    if (!name) name = nextFreeName((answerOf(await act(s.store, s.deps(), "read my lists", session, {})) ?? []).map((l: ListMeta) => l.name));
    const out = await act(s.store, s.deps(), "make list", session, { name });
    if (refusalOf(out) === "invalid") return signedOut(c);
    const show: Shown = out.tag === "right" ? { focus: `add-${answerOf(out)}` } : { said: refusalOf(out), on: "lists" };
    return piece(c, listsPiece(s, session, show));
  });

  // rename list: a blank name takes the next free letter, as a new list's does
  app.post("/lists/:listId/rename", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c);
    const listId = c.req.param("listId");
    let name = str(await formOf(c), "name").trim();
    const mine: ListMeta[] = answerOf(await act(s.store, s.deps(), "read my lists", session, {})) ?? [];
    if (!name) name = nextFreeName(mine.filter((l) => l.listId !== listId).map((l) => l.name));
    const out = await act(s.store, s.deps(), "rename list", session, { "list id": listId, name });
    if (refusalOf(out) === "invalid") return signedOut(c);
    return cardPiece(c, session, listId, out.tag === "right" ? {} : { rename: listId, said: refusalOf(out), on: listId });
  });

  // delete list, from its confirm: the lists piece read again
  app.post("/lists/:listId/delete", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c);
    const out = await act(s.store, s.deps(), "delete list", session, { "list id": c.req.param("listId") });
    if (refusalOf(out) === "invalid") return signedOut(c);
    return piece(c, listsPiece(s, session, out.tag === "right" ? {} : { said: refusalOf(out), on: "lists" }));
  });

  // a task's change, then the list's card read again: the reply shows only what the commit made (pessimistic). A
  // delete's reply names the task it removed, for its Undo; Undo's and an edit's name the task's checkbox, for focus.
  const change = (path: string, action: string, input: (c: Context, f: FormData) => Record<string, unknown>,
                  listOf: (c: Context) => string, after?: (c: Context) => Shown) =>
    app.post(path, async (c) => {
      const session = sessionOf(c);
      if (!session) return signedOut(c);
      const f = await formOf(c);
      const listId = listOf(c);
      const out = await act(s.store, s.deps(), action, session, { "list id": listId, ...input(c, f) });
      const tag = refusalOf(out);
      if (tag === "invalid") return signedOut(c);
      const show: Shown = tag ? { said: tag, on: listId, ...(EDITOR.includes(action) ? { edit: c.req.param("taskId") } : {}) }
        : after?.(c) ?? (action === "add task" ? { focus: `add-${listId}` } : {});
      return cardPiece(c, session, listId, show);
    });
  const task = (c: Context) => ({ "task id": c.req.param("taskId") });
  change("/lists/:listId/tasks", "add task", (_c, f) => ({ description: str(f, "description") }), (c) => c.req.param("listId"));
  change("/tasks/:taskId/complete", "complete", task, (c) => c.req.query("list") ?? "");
  change("/tasks/:taskId/reopen", "reopen task", task, (c) => c.req.query("list") ?? "");
  change("/tasks/:taskId/delete", "delete task", task, (c) => c.req.query("list") ?? "", (c) => ({ removed: c.req.param("taskId") }));
  change("/tasks/:taskId/restore", "restore task", task, (c) => c.req.query("list") ?? "", (c) => ({ focus: `check-${c.req.param("taskId")}` }));
  change("/tasks/:taskId/edit", "edit task", (c, f) => ({ ...task(c), "new description": str(f, "description"), "new note": str(f, "note") }),
         (c) => c.req.query("list") ?? "", (c) => ({ focus: `check-${c.req.param("taskId")}` }));
  change("/tasks/:taskId/claim", "claim", task, (c) => c.req.query("list") ?? "");
  change("/tasks/:taskId/unclaim", "unclaim", task, (c) => c.req.query("list") ?? "");
  // the due-dates module: a heart (mark important, unmark important), anyone on the list's; the due day, from the
  // row's editor (set due date, clear due date), the author's
  change("/tasks/:taskId/important", "mark important", task, (c) => c.req.query("list") ?? "", (c) => ({ focus: `heart-${c.req.param("taskId")}` }));
  change("/tasks/:taskId/unimportant", "unmark important", task, (c) => c.req.query("list") ?? "", (c) => ({ focus: `heart-${c.req.param("taskId")}` }));
  change("/tasks/:taskId/due", "set due date", (c, f) => ({ ...task(c), "due day": str(f, "due day") }), (c) => c.req.query("list") ?? "",
         (c) => ({ focus: `check-${c.req.param("taskId")}` }));
  change("/tasks/:taskId/due/clear", "clear due date", task, (c) => c.req.query("list") ?? "", (c) => ({ focus: `check-${c.req.param("taskId")}` }));

  // move to list, from the row's editor: the lists piece read again, since two cards change; a refusal keeps the editor
  // open on the task's own list and says why in move's words
  app.post("/tasks/:taskId/move", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c);
    const listId = c.req.query("list") ?? "", taskId = c.req.param("taskId");
    const to = str(await formOf(c), "to");
    const out = await act(s.store, s.deps(), "move to list", session, { "list id": listId, "task id": taskId, "new list id": to });
    const tag = refusalOf(out);
    if (tag === "invalid") return signedOut(c);
    const word = tag && `move${tag[0].toUpperCase()}${tag.slice(1)}`;
    const show: Shown = tag ? { edit: taskId, said: SAID[word!] ? word : tag, on: listId } : { focus: `check-${taskId}` };
    const lists = await listsPiece(s, session, show);
    return lists ? piece(c, lists) : signedOut(c);
  });

  // read today and read completed: pages of their own, read-only
  app.get("/today", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c, "/today");
    const out = await act(s.store, s.deps(), "read today", session, {});
    if (refusalOf(out) === "invalid") return signedOut(c, "/today");
    return html(c, <TodayPage tasks={answerOf(out) ?? []} message={out.tag === "right" ? undefined : said(refusalOf(out))} />);
  });
  app.get("/completed", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c, "/completed");
    const mine = await act(s.store, s.deps(), "read my lists", session, {});
    if (refusalOf(mine) === "invalid") return signedOut(c, "/completed");
    const lists: ListMeta[] = answerOf(mine) ?? [];
    const parts = [];
    for (const l of lists) parts.push({ l, tasks: answerOf(await act(s.store, s.deps(), "read completed", session, { "list id": l.listId })) ?? [] });
    return html(c, <CompletedPage parts={parts} />);
  });
  app.get("/lists/:listId/completed", async (c) => {
    const session = sessionOf(c), listId = c.req.param("listId");
    if (!session) return signedOut(c, `/lists/${listId}/completed`);
    const mine = await act(s.store, s.deps(), "read my lists", session, {});
    if (refusalOf(mine) === "invalid") return signedOut(c, `/lists/${listId}/completed`);
    const l = ((answerOf(mine) ?? []) as ListMeta[]).find((x) => x.listId === listId);
    const out = await act(s.store, s.deps(), "read completed", session, { "list id": listId });
    if (!l || out.tag !== "right") return html(c, <NotFound />, 404);
    return html(c, <CompletedPage parts={[{ l, tasks: answerOf(out) ?? [] }]} one />);
  });

  // invite, from its confirm step: the lists piece read again, the list's Sharing open, where the dashed circle and the
  // invitation's line now show (comp rule 6); a refusal keeps the email in the field and says so. The link goes to the
  // mail transport once the invite commits (App answer 19), never into the page
  app.post("/lists/:listId/invite", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c);
    const listId = c.req.param("listId");
    const email = str(await formOf(c), "email").trim();
    let mail: Mail | undefined;
    const out = await act(s.store, s.deps(), "invite", session, { "list id": listId, email }, (m) => { mail = m; });
    const tag = refusalOf(out);
    if (tag === "invalid") return signedOut(c);
    if (out.tag === "right" && mail) s.mail?.(mail, linkOf(c, mail));
    const show: Shown = tag ? { sharing: listId, email, said: tag, on: listId, focus: `invite-email-${listId}` } : { sharing: listId };
    const lists = await listsPiece(s, session, show);
    return lists ? piece(c, lists) : signedOut(c);
  });

  // cancel invitation, from Sharing: the list's card read again, Sharing left open (the dashed circle and the line gone)
  app.post("/invitations/:invitationId/cancel", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c);
    const listId = c.req.query("list") ?? "";
    const out = await act(s.store, s.deps(), "cancel invitation", session, { "list id": listId, "invitation id": c.req.param("invitationId") });
    const tag = refusalOf(out);
    if (tag === "invalid") return signedOut(c);
    return cardPiece(c, session, listId, tag ? { sharing: listId, said: tag, on: listId } : { sharing: listId });
  });

  // ---- the links of an invitation (Shared Todo's invite row): to an email no person holds, accept and sign up; to a
  // person who holds an account, accept or decline, signed in
  app.get("/join", (c) => {
    const link = { actorId: c.req.query("a") ?? "", token: c.req.query("t") ?? "", email: c.req.query("e") ?? "" };
    return html(c, <AuthPage title="Join a shared list · Todo"><Join link={link} /></AuthPage>);
  });
  app.post("/join", async (c) => {
    const f = await formOf(c);
    const link = { actorId: str(f, "a"), token: str(f, "t"), email: str(f, "e") };
    const password = str(f, "password");
    if (!password) return piece(c, <Join link={link} message="Enter a password." />);
    const out = await act(s.store, s.deps(), "accept and sign up", null,
      { "actor id": link.actorId, "invitation token": link.token, email: link.email, password });
    if (out.tag === "right") { signIn(c, answerOf(out)); return go(c, "/lists"); }
    const tag = refusalOf(out);
    return piece(c, tag === "passwordTooShort" ? <Join link={link} short />
      : tag === "failedVerification" || tag === "notKnown" || tag === "expired" || tag === "alreadyResolved"
      ? <Join link={link} expired /> : <Join link={link} message={said(tag)} />);
  });
  app.get("/invite", (c) => {
    const token = c.req.query("t") ?? "";
    if (!sessionOf(c)) return signedOut(c, `/invite?${new URLSearchParams({ t: token })}`);
    return html(c, <AuthPage title="Join a shared list · Todo"><Invited token={token} /></AuthPage>);
  });
  for (const verb of ["accept", "decline"] as const) {
    app.post(`/invite/${verb}`, async (c) => {
      const session = sessionOf(c);
      const token = str(await formOf(c), "t");
      if (!session) return signedOut(c, `/invite?${new URLSearchParams({ t: token })}`);
      const out = await act(s.store, s.deps(), verb, session, { "invitation token": token });
      const tag = refusalOf(out);
      if (tag === "invalid") return signedOut(c, `/invite?${new URLSearchParams({ t: token })}`);
      if (!tag && verb === "accept") return go(c, "/lists");
      return piece(c, tag ? <Invited token={token} message={said(tag)} /> : <Invited token={token} declined />);
    });
  }

  // an address the app does not know answers a page in the app's look, with a way back to the lists
  app.notFound((c) => html(c, <NotFound />, 404));
  return app;
}

/** The address an emailed link opens: the link's actor id, token and email (Term link material), on the page's own
 *  origin. */
export const linkOf = (c: Context, m: Mail) => {
  const origin = new URL(c.req.url).origin;
  // an invitation's link: accept and sign up where the invite minted the invitee, accept or decline where not
  if (m.kind === "list invitation")
    return m.minted ? `${origin}/join?${new URLSearchParams({ a: m.actorId, t: m.token, e: m.email })}`
      : `${origin}/invite?${new URLSearchParams({ t: m.token })}`;
  const kind = m.kind === "sign-up link" ? "signup" : "reset";
  return `${origin}/${kind}/finish?${new URLSearchParams({ a: m.actorId, t: m.token, e: m.email })}`;
};
