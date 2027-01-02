// ai-built: the to-do app's pages rendered thin, 1.0's and Shared Todo's sharing on them (screen.sdd): plain HTML from
// Hono's own JSX on the backend, every
// page calling the app's actions (../app/app.ts, `act`) and nothing else, each change shown only in the reply that follows
// its commit. Built to assets/design/design.md and sketch-todo-1.0.md, the list card
// to assets/design/list-card-comp.md, the task row, the lists and the top menu to
// library/apps/shared-todo/index.md at 1b6778f3 and assets/design/task-row-comp.md, the page standing where the two
// differ; its second pass to rule 22 and its third (Sharing a popover,
// nothing opened inside a card but a refusal's words) to rule 23. No React.
import { Hono } from "hono";
import type { Context } from "hono";
import type { Child } from "hono/jsx";
import { deleteCookie, getCookie, setCookie } from "hono/cookie";
import { act } from "../app/app.js";
import { ANSWER_PATH, relayAnswer, signInRouter } from "../app/oauth.js";
import { mountConnector } from "../app/connector.js";
import { SETTINGS } from "../app/gen/shared_todo_atoms.js";
import { rt } from "../runtime/runtime.js";
import type { Mail } from "../app/host.js";
import type { Provider, Providers } from "../app/provider.js";
import { randomUUID } from "node:crypto";
import type { Deps, Outcome } from "../store/runner.js";
import type { Store } from "../store/store.js";

/** The store, the seam's clock and ids, and the mail transport: what the app hands it once an action commits (App
 *  answer 19), with the address the link opens. The deployment's transport sends it; a test's keeps it. */
export type Screen = { store: Store; deps: () => Deps; mail?: (m: Mail, link: string) => void; secure?: boolean;
                       providers?: Providers; origin?: string;
                       /** The reply window in seconds, for a test that sets it short; the app's is the settings table's row */
                       replyWindow?: number };

/** How long a call waits for its answer before the page counts it as having met no answer: the settings table's row of
 *  Dropped Connection's reply window, printed in SETTINGS. The one place the number is read; every page carries it in a
 *  `meta` and the guard hands it to each call (`AbortSignal.timeout`), so it is typed nowhere else (screen.sdd). */
export const REPLY_WINDOW = SETTINGS["Dropped Connection"]["reply window"] as number;

/** The cookie that carries the session the app's actions are called with (App answer 1): what Session's Validate takes,
 *  as the slices' tests hand it. HttpOnly, SameSite Lax, so no other site's page can post with it. */
export const COOKIE = "todo_session";

// shadcn/ui's class recipes (new-york, Tailwind v4), copied down for the static pieces these pages need, sized by the
// design round's component picks (council assets/design/component-picks.md and task-row-comp.md rule 26): every
// button one height, 40px, with 16px text
// and its side padding twice its top (16 against 8), never a small-text button; an icon button the same 40px square;
// a field 40px too, so a field and its button line up. The primary is solid, one a screen; a row's action (an invitation's Cancel,
// Add AI) is the soft secondary; outline only where a secondary sits beside a primary.
const ui = {
  button: "inline-flex items-center justify-center gap-2 whitespace-nowrap rounded-md text-base transition-all disabled:pointer-events-none disabled:opacity-50 outline-none focus-visible:border-ring focus-visible:ring-muted-foreground dark:focus-visible:ring-ring focus-visible:ring-[3px] touch-manipulation cursor-pointer",
  primary: "bg-primary text-primary-foreground shadow-xs hover:bg-primary/90 px-4 py-2",
  // shadcn/ui's own dark fill for a solid destructive, so its white words keep 4.5:1 on dark (design round pass 2)
  destructive: "bg-destructive text-white shadow-xs hover:bg-destructive/90 dark:bg-destructive/60 px-4 py-2",
  // the soft background (the picks' Option A), shadcn/ui's secondary variant
  secondary: "bg-secondary text-secondary-foreground shadow-xs hover:bg-secondary/80 px-4 py-2",
  outline: "border bg-background shadow-xs hover:bg-accent hover:text-accent-foreground dark:bg-input/30 dark:border-input dark:hover:bg-input/50 px-4 py-2",
  ghost: "hover:bg-accent hover:text-accent-foreground dark:hover:bg-accent/50 px-4 py-2",
  ghostIcon: "hover:bg-accent hover:text-accent-foreground dark:hover:bg-accent/50 p-2.5",
  // the X keeps the page's touch target of 44 by 44 (screen.sdd), past the picks' 40px square: the page wins
  ghostTarget: "hover:bg-accent hover:text-accent-foreground dark:hover:bg-accent/50 p-2.5",
  link: "underline-offset-4 hover:underline text-foreground rounded-sm outline-none focus-visible:ring-muted-foreground dark:focus-visible:ring-ring focus-visible:ring-[3px]",
  // Checkbox's box, drawn inside a 44px button (the touch target): its focus and off variants read the button
  // (group-), and data-state sits on the box as Radix puts it on the Indicator.
  checkTarget: "group inline-flex size-11 shrink-0 items-center justify-center rounded-md outline-none touch-manipulation disabled:cursor-not-allowed cursor-pointer",
  checkbox: "border-muted-foreground dark:border-ring dark:bg-input/30 data-[state=checked]:bg-primary data-[state=checked]:text-primary-foreground dark:data-[state=checked]:bg-primary data-[state=checked]:border-primary group-focus-visible:border-ring group-focus-visible:ring-muted-foreground dark:group-focus-visible:ring-ring group-focus-visible:ring-[3px] flex items-center justify-center size-4 shrink-0 rounded-[4px] border shadow-xs transition-shadow group-disabled:opacity-50",
  input: "placeholder:text-muted-foreground selection:bg-primary selection:text-primary-foreground dark:bg-input/30 border-input w-full min-w-0 rounded-md border bg-transparent px-3 py-2 text-base shadow-xs transition-[color,box-shadow] outline-none disabled:pointer-events-none disabled:cursor-not-allowed disabled:opacity-50 focus-visible:border-ring focus-visible:ring-muted-foreground dark:focus-visible:ring-ring focus-visible:ring-[3px] aria-invalid:ring-destructive/20 dark:aria-invalid:ring-destructive/40 aria-invalid:border-destructive aria-invalid:rounded-b-none touch-manipulation",
  // a field's refusal (the picks' error validation, "inline connected to input"): a tinted bar joined to the bottom
  // of its field, its words lined up with the field's own (global rule 11; the comp's rule 21)
  errorBar: "rounded-b-md border border-t-0 border-destructive bg-destructive/10 px-3 py-2 text-base text-destructive",
  label: "flex items-center gap-2 text-base leading-none select-none",
  card: "bg-card text-card-foreground flex flex-col gap-6 rounded-xl border py-6 shadow-sm",
  cardHeader: "grid auto-rows-min items-start gap-2 px-6",
  cardTitle: "leading-none font-semibold",
  cardDescription: "text-muted-foreground text-base",
  cardContent: "px-6",
  // shadcn/ui's PopoverContent as Vega ships it (the design round's pass 4, global rule 20a): the popover's surface and a
  // ring, not a border; its motion is screen.css's `pop`. The widths are the contents' own, as shadcn's own date picker
  // sets `w-auto`
  // (Vega's gap-4 p-4 on Sharing; the date picker's p-3 is shadcn/ui Calendar's own, inside a `p-0` content)
  popover: "pop rounded-md bg-popover text-sm text-popover-foreground shadow-md ring-1 ring-foreground/10 outline-hidden",
  // a menu's panel (DropdownMenu's look), the browser's own popover, placed under its button by the browser (`pop`,
  // screen.css: CSS anchor positioning)
  // (Vega's DropdownMenuContent: the popover's surface and a ring, rounded-md, p-1, shadow-md; the design round's pass 4)
  menu: "pop min-w-48 gap-1 rounded-md bg-popover p-1 text-popover-foreground shadow-md ring-1 ring-foreground/10 [&:popover-open]:grid",
  menuItem: "flex w-full items-center rounded-sm px-4 py-2 text-base outline-none hover:bg-accent focus-visible:bg-accent cursor-pointer text-left",
  // the X where the device hovers: shown while its row is hovered or holds focus (Tailwind's group-hover is itself
  // under @media (hover: hover)); always shown where the device does not hover
  hoverShown: "[@media(hover:hover)]:opacity-0 group-hover/row:opacity-100 group-focus-within/row:opacity-100",
  // a row's X where the device hovers: at 30% until its row is hovered or holds focus (the task row comp's rule 23c);
  // full where the device does not hover, since no row is ever hovered there (rule 8: always shown)
  faint: "[@media(hover:hover)]:opacity-30 group-hover/row:opacity-100 group-focus-within/row:opacity-100",
};

/** What a refusal says (Execution Contract: a failure says what happened and what to do next). */
const SAID: Record<string, string> = {
  notPending: "Task already completed",
  notDone: "Task already open",
  duplicateActive: "Another open task already says that.",
  notKnown: "That task is gone. The list shows what is there now.",
  notRemoved: "That task is already back.",
  // only words over the cap are refused from the page (an empty New task… sends nothing), and the words say the number
  // (the task row comp's rule 21)
  invalidDescription: `Keep a task under ${rt.descriptionCap} characters.`,
  invalidNote: "That note is longer than the cap. Shorten it.",
  invalidName: "That name is longer than the cap. Shorten it.",
  invalidUserName: "Give your AI a name.",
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
  // App answer 39: the request key of a New list, Add AI or Send invite was sent before with another request: the first went through
  mismatch: "That went through the first time. Here is how it stands.",
  stateUnavailable: "That could not be read just now. Try again in a moment.",
  storageFailure: "That was not saved. Try again in a moment.",
  noAnswer: "No connection. That may not have gone through. Your words are still here.",
  invalidDate: "That date will not work. Pick a day on the calendar.",
  alreadyReacted: "Someone already set this task's emoji.",
  invalidReactionName: "That emoji is not one of the six.",
  unknownTimeZone: "Your device's time zone was not recognised; dates read in the app's.",
  invalidWeekStart: "Your device's week start was not recognised; dates read in the app's.",
  // move to list's refusals, where its words differ from the shared ones (the design draft's table)
  moveDuplicateActive: "The other list already has that task.",
  moveDenied: "Only the author of both lists can move a task between them.",
  moveNotKnown: "That list or task is gone. The lists show what is there now.",
  // leave list's refusals, in Contact Layer's words (Shared Todo's Example, the message table): App permission 2, App
  // check 81 (the caller holds author of the list) and App check 8
  leaveDenied: "Only people on this list can do that. Ask the author to invite you.",
  leaveAuthor: "The list's author cannot leave it. Delete the list, or keep it.",
  leaveNotKnown: "That list is gone. Make a new list.",
  // the Assignee control's reassign, the author's: App check 22 refuses a person who left the list a moment before
  reassignDenied: "They are not on this list any more.",
};

const said = (tag: string | undefined) => (tag ? SAID[tag] ?? "That was not done. Try again." : undefined);
/** The request key a form carries (Idempotency Result Memo; the make list, make agent and invite rows): a random id drawn when the
 *  form is drawn, so a reply or Check again that draws the page again draws a new one, and a call sent again from the same form
 *  (its answer lost) sends the same one. */
const RequestKey = () => <input type="hidden" name="request key" value={randomUUID()} />;
const refusalOf = (o: Outcome) => (o.tag === "left" ? o.value.tag : o.tag === "noAnswer" ? "noAnswer" : undefined);
const answerOf = (o: Outcome): any => (o.tag === "right" ? o.value.answer : undefined);
const fx = (c: Context) => c.req.header("FX-Request") === "true";

/** The wrapper-div rule: a div in a template carries `why="..."`, its reason,
 *  in the source; the reason is left out of what the browser is sent. */
export const stripWhy = (html: string) => html.replace(/(<div\b[^>]*?)\s+why="[^"]*"/g, "$1");

/** A blank list name takes the next free letter: List A, then List B (design.md). */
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
  x: () => <svg viewBox="0 0 24 24" class="size-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12" /></svg>,
  check: () => <svg viewBox="0 0 24 24" class="size-3.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5" /></svg>,
  // Lucide's face-slightly-smiling-plus (lucide.dev/icons/face-slightly-smiling-plus), the add-reaction button (comp rule 31)
  faceSmilingPlus: () => <svg viewBox="0 0 24 24" class="size-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" data-add-reaction=""><path d="M13.267 2.08a10 10 0 1 0 8.653 8.653" /><path d="M15 10V9" /><path d="M16 5h6" /><path d="M16.472 15a6 6 0 0 1-8.943 0" /><path d="M19 2v6" /><path d="M9 10V9" /></svg>,
  // Lucide's bot (lucide.dev/icons/bot), an AI member's mark in place of an initial (ai-member-comp)
  bot: () => <svg viewBox="0 0 24 24" class="size-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" data-bot=""><path d="M12 8V4H8" /><rect width="16" height="12" x="4" y="8" rx="2" /><path d="M2 14h2" /><path d="M20 14h2" /><path d="M15 13v2" /><path d="M9 13v2" /></svg>,
  plus: () => <svg viewBox="0 0 24 24" class="size-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14" /></svg>,
  dots: () => <svg viewBox="0 0 24 24" class="size-5" fill="currentColor" aria-hidden="true"><circle cx="5" cy="12" r="1.75" /><circle cx="12" cy="12" r="1.75" /><circle cx="19" cy="12" r="1.75" /></svg>,
  chevron: () => <svg viewBox="0 0 24 24" class="size-5 transition-transform -rotate-90 group-open/list:rotate-0" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6" /></svg>,
  down: () => <svg viewBox="0 0 24 24" class="size-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6" /></svg>,
  // Lucide's user-round-plus (lucide.dev/icons/user-round-plus), Share's icon (the task row comp's rule 23i)
  userRoundPlus: () => <svg viewBox="0 0 24 24" class="size-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 21a8 8 0 0 1 13.292-6" /><circle cx="10" cy="8" r="5" /><path d="M19 16v6" /><path d="M22 19h-6" /></svg>,
  // Lucide's undo-2, the left icon of the toast that holds Undo (the design round's pass 4), and circle-check, Sonner's
  // success icon, of a toast with nothing to undo; size-4, as shadcn/ui's Sonner draws its icons
  undo2: () => <svg viewBox="0 0 24 24" class="size-5 shrink-0" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" data-icon="undo-2"><path d="M9 14 4 9l5-5" /><path d="M4 9h10.5a5.5 5.5 0 0 1 5.5 5.5a5.5 5.5 0 0 1-5.5 5.5H11" /></svg>,
  circleCheck: () => <svg viewBox="0 0 24 24" class="size-5 shrink-0" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10" /><path d="m9 12 2 2 4-4" /></svg>,
  eye: () => <svg viewBox="0 0 24 24" class="size-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12Z" /><circle cx="12" cy="12" r="3" /></svg>,
};

/** The words a page shows where its script does not run, and nothing else (Contact Layer Term script notice, Operation
 * 90). */
export const SCRIPT_NOTICE = "Javascript Required";

/** The meta description of every page: the app's own sentence of what it is (screen.sdd, the layout). */
const DESCRIPTION = "Your own to-do lists: add tasks, put them in your order and check them off.";

/** The layout every page and the not-found screen sit in. Where script does not run, the browser reads the `noscript`
 * parts: one style that hides every part of
 *  the body but the notice, and the notice, one `p`. Where script runs it reads neither. */
function Page({ title, children, read }: { title: string; children: Child; read?: "lists" | "account" }) {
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
        <script src="/dates.js" defer></script>
        <script src="/guard.js" defer></script>
      </head>
      <body class="min-h-dvh bg-background text-foreground antialiased">
        <noscript><p id="script-notice" class="grid min-h-dvh place-items-center p-4 text-lg font-semibold">{SCRIPT_NOTICE}</p></noscript>
        {children}
        <NoAnswer read={read} />
      </body>
    </html>
  );
}

/** The rest of the no answer row's words and its control's (Contact Layer Term no answer row). */
const CHECK_AGAIN_LINE = "Tap Check again when you are back.";
const CHECK_AGAIN = "Check again";

/** The no answer message a call of the page meets (Dropped Connection No answer 3, 6 and 7), held in a template the guard
 *  clones beside the control that made the call. Its words are the no answer row of Contact Layer's message table: what
 *  happened, then what to do; a page that has a read (the lists, your account) ends it with "Tap Check again when you
 *  are back." and carries the button Check again, a page that has none (the signed-out cards) neither. The lists
 *  page's Check again calls the page's own read, `GET /lists/piece`, and morphs the answer in as any reply; your
 *  account has no route that draws it in place, so its Check again is a link to the page's address. */
const NoAnswer = ({ read }: { read?: "lists" | "account" }) => (
  <template id="no-answer">
    <span class="flex flex-wrap items-center gap-2">
      <span>{SAID.noAnswer}{read ? ` ${CHECK_AGAIN_LINE}` : ""}</span>
      {read === "lists"
        ? <button type="button" data-check-again="" fx-action="/lists/piece" fx-method="get" fx-target="#lists" fx-swap="morph"
                  class={`${ui.button} ${ui.secondary}`}>{CHECK_AGAIN}</button>
        : read === "account"
          ? <a data-check-again="" href="/account" class={`${ui.button} ${ui.secondary}`}>{CHECK_AGAIN}</a>
          : ""}
    </span>
  </template>
);

// ---------------------------------------------------------------------------------------------------------------------
// Signed out: the gateway, the two request-link pages, the two pages an emailed link opens (sketch-todo-1.0.md, the
// sign-in pages; the gateway on the kit's auth form 2 without its social buttons)

/** A signed-out page: the layout and one centred main holding one card. A reply to the card's form is the card alone,
 * drawn in its place, never this main again (screen.sdd). */
function AuthPage({ title, children }: { title: string; children: Child }) {
  return (
    <Page title={title}>
      <main class="grid min-h-dvh place-items-center p-4">{children}</main>
    </Page>
  );
}

/** One centred card, the kit's auth form 2: a title, one line under it, the fields, the button; every heading and line
 *  of text left-aligned in it. Its title is the page's h1; Your account draws
 *  Section instead. */
function AuthCard({ id, title, line, children, below }: { id: string; title: string; line: string; children: Child; below?: Child }) {
  return (
    <section id={id} class={`${ui.card} w-full max-w-sm`} aria-labelledby={`${id}-title`}>
      <header class={ui.cardHeader}>
        <h1 id={`${id}-title`}>{title}</h1>
        <p class={ui.cardDescription}>{line}</p>
      </header>
      <section class={`${ui.cardContent} grid gap-4`}>{children}</section>
      {below ? <footer class={`${ui.cardContent} flex flex-wrap items-center justify-between gap-2 text-base text-muted-foreground`}>{below}</footer> : ""}
    </section>
  );
}

/** One section of Your account, shadcn's settings layout (account-comp.md): its title and one line at the left, its
 *  fields at the right, one column below 640px; no card. A Separator above it is the page's, outside, so a section
 *  drawn alone in its form's answer keeps its place. */
function Section({ id, title, line, children }: { id: string; title: string; line: string; children: Child }) {
  return (
    <section id={id} aria-labelledby={`${id}-title`} class="grid gap-y-4 md:grid-cols-[1fr_2fr] md:gap-x-12">
      <header class="space-y-2">
        <h2 id={`${id}-title`}>{title}</h2>
        <p class={ui.cardDescription}>{line}</p>
      </header>
      <div class="space-y-8">{children}</div>
    </section>
  );
}
const Separator = () => <hr class="border-border" />;

/** A password field with its show/hide eye, which the page script works. A refusal of the password itself
 * (password-too-short, App answer 22, 23) is said
 *  beside the field, under it, and the field names it as its description. */
function PasswordField({ id, name, autocomplete, autofocus, label = "Password", message }:
  { id: string; name: string; autocomplete: string; autofocus?: boolean; label?: string; message?: string }) {
  return (
    <p class="space-y-3">
      <label class={ui.label} for={id}>{label}</label>
      <span class="relative block">
        <input id={id} name={name} type="password" class={`${ui.input} pr-11`} autocomplete={autocomplete} autofocus={autofocus} value=""
               aria-invalid={message ? "true" : undefined} aria-describedby={message ? `${id}-said` : undefined} />
        <button type="button" id={`${id}-eye`} data-eye={id} aria-pressed="false" aria-label="Show password"
                class={`${ui.button} ${ui.ghost} absolute inset-y-0 right-0 min-w-0 px-3 text-muted-foreground`}>{Icon.eye()}</button>
      </span>
      {message ? <span id={`${id}-said`} role="status" class={`block ${ui.errorBar}`}>{message}</span> : ""}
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
  <p id={id} role="status" class={`text-base ${text ? (good ? "text-muted-foreground" : "text-destructive") : "sr-only"}`}>{text ?? ""}</p>
);

/** The form of a signed-out page: fixi posts it and swaps the card's answer in, and a success the page leaves says where
 *  to go (FX-Location, which the guard follows). */
const authForm = (action: string, card: string, cls = "grid gap-4") =>
  ({ method: "post", action, "fx-action": action, "fx-method": "post", "fx-target": `#${card}`, "fx-swap": "outerHTML", novalidate: true, class: cls });

const PROVIDER_NAME: Record<Provider, string> = { google: "Google", github: "GitHub" };

/** One button for each provider the deployment has settings for, above the email form; none where none is set (App
 *  permission 35). A plain link: the provider's own page opens, and its answer comes back to /auth/<provider>/callback. */
const ProviderButtons = ({ offered }: { offered: Provider[] }) => offered.length ? (
  <>
    {offered.map((p) => <a id={`provider-${p}`} class={`${ui.button} ${ui.outline} w-full`} href={`/auth/${p}`}>Continue with {PROVIDER_NAME[p]}</a>)}
    <p class="text-center text-base text-muted-foreground">Or continue with your email</p>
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

/** The page an emailed link opens: it stands alone, no menu (design.md). The link's token and email ride in the form as
 *  the link gave them; an address that still carries the actor id of an earlier build opens as well, the field read by no one. */
function SetPassword({ kind, link, message, expired, short }: { kind: "signup" | "reset"; link: Link; message?: string; expired?: boolean; short?: boolean }) {
  const id = `${kind}-finish`;
  return (
    <AuthCard id={id} title={kind === "signup" ? "Set your password" : "Choose a new password"}
              line={kind === "signup" ? `For ${link.email}.` : `For ${link.email}. Every other session of yours ends.`}>
      <form {...authForm(`/${kind}/finish`, id)}>
        <input type="hidden" name="t" value={link.token} />
        <input type="hidden" name="e" value={link.email} />
        <PasswordField id="password" name="password" autocomplete="new-password" autofocus label={kind === "signup" ? "Password" : "New password"}
                       message={short ? SAID.passwordTooShort : undefined} />
        <button id={`${id}-go`} class={`${ui.button} ${ui.primary} w-full`}>Save and sign in</button>
        {expired
          ? <p id={`${id}-said`} role="status" class="text-base text-destructive">This link has expired. <a class={ui.link} href={`/${kind}`}>Get a new one.</a></p>
          : <Said id={`${id}-said`} text={message} />}
      </form>
    </AuthCard>
  );
}
type Link = { token: string; email: string };

/** The page the link of an invitation to an email no person holds opens (the invite minted its invitee): it stands
 *  alone, as the sign-up link's page does; one password field and Join, which is accept and sign up. */
function Join({ link, message, expired, short }: { link: Link; message?: string; expired?: boolean; short?: boolean }) {
  return (
    <AuthCard id="join" title="Join a shared list" line={`Set a password to join, for ${link.email}.`}>
      <form {...authForm("/join", "join")}>
        <input type="hidden" name="t" value={link.token} />
        <input type="hidden" name="e" value={link.email} />
        <PasswordField id="password" name="password" autocomplete="new-password" autofocus message={short ? SAID.passwordTooShort : undefined} />
        <button id="join-go" class={`${ui.button} ${ui.primary} w-full`}>Join</button>
        {expired
          ? <p id="join-said" role="status" class="text-base text-destructive">This invitation has expired or was already used. Ask for a new one.</p>
          : <Said id="join-said" text={message} />}
      </form>
    </AuthCard>
  );
}

/** The connector's sign-in, the page an assistant sends a signed-in person to (App permission 79): which of their own lists
 *  the AI may use, none being a choice (it makes its own lists), then Add or Cancel; the request's parameters ride along
 *  as hidden fields, posted with the answer to app/oauth.ts ANSWER_PATH (Term authorization exchange). */
function Consent({ name, hidden, lists }: { name: string; hidden: Record<string, string>; lists: { listId: string; name: string }[] }) {
  return (
    <AuthCard id="consent" title={`Add ${name} to TOTO?`} line={`${name} joins as your AI: it can read and check off tasks on the lists you pick, and make lists of its own, which you author too.`}>
      <form id="consent-form" method="post" action={ANSWER_PATH} class="grid gap-4">
        {Object.entries(hidden).map(([k, v]) => <input type="hidden" name={k} value={v} />)}
        {lists.length ? (
          <fieldset class="grid gap-2">
            <legend class="pb-1 text-base">Lists it may use</legend>
            {lists.map((l) => (
              <label class="flex items-center gap-3 text-base"><input type="checkbox" name="list" value={l.listId} class="size-4" />{l.name}</label>
            ))}
          </fieldset>
        ) : ""}
        <button id="consent-add" class={`${ui.button} ${ui.primary} w-full`}>Add {name}</button>
        <button id="consent-cancel" name="deny" value="1" class={`${ui.button} ${ui.secondary} w-full`}>Cancel</button>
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

/** What a reply shows besides the reads (screen.sdd): which list's delete asks first, the task a delete just removed
 *  (its "Task removed." and Undo), the list a move just moved a task to (its "Moved to <list>."), the control that
 *  takes focus, a refusal's words on the list that met it, and the list that stands open. The request says it (the
 *  page's own request for a piece, or the page's address, which draws the page the same, Contact Layer Operation 87);
 *  the server keeps nothing between requests, and no clock. */
type Shown = { confirm?: string; leave?: string; removed?: string; moved?: string; focus?: string; said?: string; on?: string; at?: string;
               sharing?: string; email?: string; open?: string;
               /** an AI's bearer key, shown once, after Add AI (comp: ai-member-comp), with its name and the connector's address */
               key?: string; keyName?: string; connector?: string };
const shown = (c: Context): Shown => {
  const q = (k: string) => c.req.query(k) || undefined;
  return { confirm: q("confirm"), leave: q("leave"), removed: q("removed"), moved: q("moved"), focus: q("focus"), said: q("said"), on: q("on"), at: q("at"),
           sharing: q("sharing"), email: q("email"), open: openOf(c) };
};
/** The cookie that keeps the list a person opened last (the page's lists bullet: the render keeps it, no atom of the
 *  app holds it; Execution Contract, a page's view state). The page script writes it when a list opens; the server
 *  reads it to open that list on load, and writes it when a new list opens itself. */
export const OPEN_COOKIE = "todo_open";
const openOf = (c: Context) => getCookie(c, OPEN_COOKIE) || undefined;
/** The fragment a page loaded whole at a piece's address opens at: none where the page marks a control autofocus, since
 *  a browser skips autofocus on a page whose address names a fragment (HTML, the autofocus candidates' flush). */
const at = (s: Shown, hash: string) => (s.focus || s.removed || s.confirm ? "" : hash);
const query = (s: Shown) => {
  const p = new URLSearchParams(Object.entries(s).filter(([k, v]) => v && k !== "open") as [string, string][]).toString();
  return p ? `?${p}` : "";
};

type ListMeta = { listId: string; name: string; pendingTaskCount: number; author?: string; authorShownName?: string; authorAgentName?: string;
  authorKeeperShownName?: string; authorMark?: boolean };

/** The reader: Term caller, the actor id who am I answers for the session (the page's read of the caller), none where
 *  it answers none or refuses. The card tells the reader among the persons on a list by it, and the list's author by
 *  read my lists' author (screen.sdd). */
const readerOf = async (s: Screen, session: string): Promise<string | undefined> =>
  (answerOf(await act(s.store, s.deps(), "who am I", session, {})) as any)?.actorId;

/** The list that stands open (the lists bullet): the one the person opened last where read my lists still answers it,
 *  else the top list read my lists answers, none where it answers none. */
const openList = (lists: ListMeta[], show: Shown) =>
  (lists.find((l) => l.listId === show.open) ?? lists[0])?.listId;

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
type Person = { actorId: string; shownName: string; agentName?: string; keeperShownName?: string };
/** An AI on a list: its own name and its keeper's shown name, which read list answers beside the shown name as items of
 *  their own (Term shown name: no name is taken apart here); mine where the reader is its keeper. */
const aiOf = (p: Person, mineIds: Set<string>) =>
  p.keeperShownName === undefined ? undefined : { name: p.agentName ?? p.shownName, keeper: p.keeperShownName, mine: mineIds.has(p.actorId) };
/** Who can be asked of a list's author's controls: the author's shown name, and where the author is an agent its keeper's shown name, a person's. */
const askedOf = (l: { authorShownName?: string; authorKeeperShownName?: string }) => l.authorKeeperShownName ?? l.authorShownName;
type Pending = { invitationId: string; invitedEmail: string };
/** An assistant the reader keeps whose agent key is active (read my lists, App check 44, App check 45), with the lists of
 *  the reader's it is on, the list ids read my lists answers with it (App check 46), in the reader's order of lists. */
type Kept = { actorId: string; displayName: string; lists: ListMeta[] };
function keptOf(lists: ListMeta[]): Kept[] {
  return ((lists as any)?.agents ?? []).filter((a: any) => a.keyActive)
    .map((a: any) => ({ ...a, lists: lists.filter((l) => (a.listIds ?? []).includes(l.listId)) }));
}
type ListRead = { tasks: any[]; persons: Person[]; author?: string; authorShownName?: string; authorAgentName?: string; authorKeeperShownName?: string };

/** A person's circle, the letter alone (`.avatar`, screen.css): a person on the list in the person's colour from the
 *  render's palette, or a pending invitation, `invited`, with the same dashed border as New list's card (the task row
 *  comp's rule 23d). Hidden from a screen reader: the words beside it, or its tip, say who. */
const Avatar = ({ letter, colour, dashed, bot }: { letter: string; colour?: string; dashed?: boolean; bot?: boolean }) =>
  <span class={`avatar ${dashed ? "invited" : colour}`} aria-hidden="true">{bot ? Icon.bot() : letter}</span>;

/** A person's circle with its words: `.who` holds the
 *  circle and its words, `.tip`, shadcn/ui's Tooltip on hover alone, and read by a screen reader from the text itself;
 *  no tab stop, no role, no label. Every circle that stands for a person and has no name printed beside it: the person
 *  on a task or its completer, the people and invitations on a list's top row. */
const Who = ({ id, letter, colour, dashed, words, col = "who" }: { id?: string; letter: string; colour?: string; dashed?: boolean; words: string; col?: string | false }) =>
  <span id={id} data-col={col || undefined} class="who group/tip"><Avatar letter={letter} colour={colour} dashed={dashed} /><span class="tip">{words}</span></span>;

/** The lists piece: every list read my lists answers, in its order, each list's card from its own handler, one open at
 *  a time (the lists bullet), then a rule across the page and New list, a card shaped like a closed list, where a new
 *  list lands above the rule (the top menu bullet; the comp's rule 20). */
async function listsPiece(s: Screen, session: string, show: Shown) {
  const out = await act(s.store, s.deps(), "read my lists", session, {});
  if (refusalOf(out) === "invalid") return null;
  const lists: ListMeta[] = answerOf(out) ?? [];
  const message = out.tag === "right" ? (show.on === "lists" ? said(show.said) : undefined) : said(refusalOf(out));
  const confirming = lists.find((l) => l.listId === show.confirm);
  const leaving = lists.find((l) => l.listId === show.leave);        // Leave asks once, by the confirm Delete list uses (the Sharing bullet)
  const reader = await readerOf(s, session);
  const kept = keptOf(lists);
  const open = openList(lists, show);
  const cards = [];
  for (const l of lists) cards.push(await listCard(s, session, l, { ...show, open }, !!(confirming || leaving), reader, lists, kept));
  return (
    <section id="lists" aria-label="Your lists" class="grid gap-3" data-open={open ?? ""} data-records={out.tag === "right" ? "" : undefined}>
      <Said id="lists-said" text={message} />
      {cards}
      <hr class="my-1 border-border" />
      <form id="new-list-form" method="post" action="/lists" fx-action="/lists" fx-method="post" fx-target="#lists" fx-swap="morph">
        <RequestKey />
        <button id="new-list" class="flex w-full cursor-pointer items-center gap-3 rounded-xl border border-dashed bg-card py-3 pl-3 text-left text-card-foreground outline-none transition-colors hover:bg-muted/30 focus-visible:ring-[3px] focus-visible:ring-muted-foreground dark:focus-visible:ring-ring touch-manipulation">
          <span aria-hidden="true" class="grid size-8 place-items-center text-muted-foreground">{Icon.plus()}</span>
          <span class="font-semibold">New list</span>
        </button>
      </form>
      {confirming ? <ConfirmDelete l={confirming} /> : ""}
      {leaving ? <ConfirmLeave l={leaving} /> : ""}
    </section>
  );
}

/** One list's card, an island of its own (`list-<list id>`), as the list card's comp and the task row's draw it: one
 *  `<details name="lists">`, so the browser closes the others as one opens (the lists bullet), its top line the progress
 *  circle holding the open count, the name (to the author, edited in place, calling rename list), the arrow that opens
 *  and closes it, the people's circles and ⋯ (Sharing, Delete; no Rename); then Sharing where it stands
 *  open, the tasks, New task…. */
async function listCard(s: Screen, session: string, l: ListMeta, show: Shown, inert = false, reader?: string, lists?: ListMeta[], kept?: Kept[]) {
  reader ??= await readerOf(s, session);
  const own = l.authorMark === true;   // the mark `author` read my lists carries (Term author of the list): the screen compares no actor id
  const out = await act(s.store, s.deps(), "read list", session, { "list id": l.listId });
  const read: ListRead = answerOf(out) ?? { tasks: [], persons: [] };
  const tasks: any[] = read.tasks ?? [];
  const mine = show.on === l.listId;
  // a refusal of the add field says so under it (the comp's rule 21); every other refusal under the card's top line
  const addSaid = out.tag === "right" && mine && show.at === "add" ? said(show.said) : undefined;
  const message = out.tag === "right" ? (mine && show.at !== "add" && show.said !== "invalidEmail" ? said(show.said) : undefined) : said(refusalOf(out));
  const id = `list-${l.listId}`;
  // the task a delete just removed: the one the reply names that read list no longer shows (read list answers no
  // removed task); Restore answers what it is (App check 17), so a stale name's Undo says so
  const removed = show.removed && out.tag === "right" && !tasks.some((t) => t.taskId === show.removed) ? { taskId: show.removed } : undefined;
  const done = tasks.filter((t) => t.state.tag === "done").length;
  const sharing = show.sharing === l.listId;
  // everyone on the list but the reader, then, to the author, each pending invitation: Sharing's people (the circles are gone
  // from the header)
  const others = (read.persons ?? []).filter((p) => p.actorId !== reader);
  const pending: Pending[] = own ? answerOf(await act(s.store, s.deps(), "read invitations", session, { "list id": l.listId })) ?? [] : [];
  const mineIds = new Set<string>(((lists as any)?.agents ?? []).map((a: any) => a.actorId));   // the AIs the reader is the keeper of (App check 44)
  // the assistants the author keeps with an active key that are not on this list, offered beside Add AI (the Sharing bullet)
  const connected = own ? (kept ?? keptOf(lists ?? [])).filter((k) => !(read.persons ?? []).some((p) => p.actorId === k.actorId)) : [];
  // the Assignee control shows only on a list someone else is on (the Assignee bullet; App check 55)
  const shared = others.length > 0;
  const rows = (
    <ol id={`tasks-${l.listId}`} data-rows="" class="px-2">
      {tasks.map((t) => <TaskRow t={t} listId={l.listId} focus={show.focus === `check-${t.taskId}`} own={own} reader={reader} shared={shared} persons={read.persons ?? []} refocus={show.focus === `assignee-${t.taskId}`} />)}
    </ol>
  );
  const isOpen = show.open === l.listId;
  return (
    <section id={id} data-list={l.listId} aria-label={l.name} inert={inert}
             class="relative [anchor-scope:--menu] rounded-xl border bg-card text-card-foreground">
      <details id={`open-${l.listId}`} name="lists" open={isOpen} class="group/list">
        <summary class="flex cursor-pointer list-none items-center gap-3 rounded-xl py-3 pl-3 outline-none transition-colors hover:bg-muted/30 focus-visible:ring-[3px] focus-visible:ring-muted-foreground dark:focus-visible:ring-ring [&::-webkit-details-marker]:hidden pr-14">
          <Ring done={done} total={tasks.length} open={l.pendingTaskCount} listId={l.listId} />
          {own ? (
            <form id={`rename-${l.listId}`} method="post" action={`/lists/${l.listId}/rename`} class="contents"
                  fx-action={`/lists/${l.listId}/rename`} fx-method="post" fx-target={`#${id}`} fx-swap="morph">
              <h2 id={`name-${l.listId}`} contenteditable="plaintext-only" role="textbox" aria-label="List name"
                  data-words={`name-value-${l.listId}`} data-was={l.name} spellcheck="false"
                  class="-mx-3 -my-2 min-w-0 cursor-text line-clamp-3 break-words px-3 py-2 outline-none md:line-clamp-none focus:line-clamp-none">{l.name}</h2>
              <input type="hidden" id={`name-value-${l.listId}`} name="name" value={l.name} />
            </form>
          ) : <h2 id={`name-${l.listId}`} class="min-w-0 line-clamp-3 break-words md:line-clamp-none">{l.name}</h2>}
          <span id={`arrow-${l.listId}`} data-arrow="" aria-hidden="true" class="grid size-6 shrink-0 place-items-center">{Icon.chevron()}</span>
        </summary>
        <button id={`menu-button-${l.listId}`} popovertarget={`menu-${l.listId}`} aria-label="More list actions"
                class={`list-more ${ui.button} ${ui.ghostIcon} [anchor-name:--menu]`}>{Icon.dots()}</button>
        <menu id={`menu-${l.listId}`} popover="auto" class={`${ui.menu} [position-anchor:--menu]`}>
          <li><button type="button" id={`sharing-${l.listId}-go`} class={ui.menuItem} popovertarget={`sharing-${l.listId}`}>Share</button></li>
          {own ? <li><a id={`delete-${l.listId}`} class={`${ui.menuItem} text-destructive`} href={`/lists?confirm=${l.listId}`}
                        fx-action={`/lists/piece?confirm=${l.listId}`} fx-method="get" fx-target="#lists" fx-swap="morph">Delete list</a></li>
               : <li><p id={`only-author-${l.listId}`} class="px-4 py-2 text-base text-muted-foreground">Only {askedOf(l)} can rename or delete this list.</p></li>}
        </menu>
        <Sharing l={l} others={others} pending={pending} own={own} show={show} open={sharing && !inert} mineIds={mineIds} connected={connected} connector={show.connector ?? `${s.origin ?? ''}/mcp`} />
        {own ? "" : <p id={`by-${l.listId}`} class="-mt-2 pb-2 pl-14 text-base text-muted-foreground">Shared by {l.authorShownName}</p>}
        <Said id={`said-${l.listId}`} text={message} />
        {rows}
        {/* add task is a member's (Term need permission): every card has its add field */}
        <form id={`add-form-${l.listId}`} class="grid px-4 pt-2 pb-4" method="post" action={`/lists/${l.listId}/tasks`}
              fx-action={`/lists/${l.listId}/tasks`} fx-method="post" fx-target={`#${id}`} fx-swap="outerHTML">
          <input id={`add-${l.listId}`} name="description" class={ui.input} placeholder="New task…" autocomplete="off"
                 aria-label={`New task in ${l.name}`} autofocus={show.focus === `add-${l.listId}`}
                 aria-invalid={addSaid ? "true" : undefined} aria-describedby={addSaid ? `add-said-${l.listId}` : undefined} />
          {addSaid ? <p id={`add-said-${l.listId}`} role="status" class={ui.errorBar}>{addSaid}</p> : ""}
        </form>
      </details>
      {removed ? <Toast id={`removed-${removed.taskId}`} words="Task removed." undo={{ taskId: removed.taskId, listId: l.listId }} /> : ""}
      {show.moved && mine ? <Toast id={`moved-${show.moved}`} words={`Moved to ${lists?.find((x) => x.listId === show.moved)?.name ?? "the other list"}.`} /> : ""}
    </section>
  );
}

/** Sharing, a popover (shadcn/ui's Popover look, the browser's own `popover`, as the date picker and the emoji are),
 *  under the circles or Share, which open it on an open list or a closed one, as ⋯'s Sharing does; never a panel inside
 *  the card (the task row comp's rule 23e and f). It holds each person the circles stand for by their full shown name;
 *  to the author, each pending invitation by its invited email, the word invited and Cancel (cancel invitation), then
 *  the email field and Send invite, which calls invite with no line of warning, since cancel invitation undoes it (the
 *  page's Sharing bullet; App answer 21 narrowed, Execution Contract Undo 1). To the author, Add AI, and beside it each
 *  assistant the author keeps with an active key that is not on the list, with its lists and Add; each asks nothing, as
 *  Send invite does (the page's Sharing bullet). A member's is the names alone. `open`
 *  (the request's `sharing`) marks it `data-show`, which the page script opens after a reply that leaves Sharing open
 *  (an invite, a cancel, a refused email). */
function Sharing({ l, others, pending, own, show, open, mineIds, connected, connector }: { l: ListMeta; others: Person[]; pending: Pending[]; own: boolean; show: Shown; open: boolean; mineIds: Set<string>; connected: Kept[]; connector: string }) {
  const card = `#list-${l.listId}`;
  const bad = show.on === l.listId && show.said === "invalidEmail";
  return (
    <section id={`sharing-${l.listId}`} popover="auto" aria-labelledby={`sharing-title-${l.listId}`} data-sharing="" data-show={open ? "" : undefined}
             class={`${ui.popover} pop-center flex-col gap-4 p-4 w-max max-w-[min(24rem,calc(100vw-1rem))] [position-anchor:--menu] [&:popover-open]:flex`}>
      <h3 id={`sharing-title-${l.listId}`}>Sharing</h3>
      {others.length || pending.length ? (
        <ul class="grid gap-2">
          {others.map((p) => {
            const ai = aiOf(p, mineIds);
            return ai ? (
              <li id={`person-${l.listId}-${p.actorId}`} data-ai="" class="flex items-center gap-2 text-base">
                <span class="group/tip who p-0"><Avatar letter="" colour={colourOf(p.actorId)} bot /><span class="tip">{`${ai.name} · ${ai.keeper}'s AI`}</span></span>
                <span class="min-w-0 wrap-anywhere">{ai.name}</span>
                <span data-badge="" class="shrink-0 rounded-full bg-secondary px-2 py-0.5 text-secondary-foreground">AI · {ai.mine ? "yours" : `${ai.keeper}'s`}</span>
                {own && ai.mine ? (
                  <form class="ml-auto" method="post" action={`/lists/${l.listId}/ai/${p.actorId}/remove`}
                        fx-action={`/lists/${l.listId}/ai/${p.actorId}/remove`} fx-method="post" fx-target={card} fx-swap="morph">
                    <button id={`remove-ai-${p.actorId}`} class={`${ui.button} ${ui.secondary}`}>Remove</button>
                  </form>
                ) : ""}
              </li>
            ) : (
              <li id={`person-${l.listId}-${p.actorId}`} class="flex items-center gap-2 text-base">
                <Avatar letter={letterOf(p.shownName)} colour={colourOf(p.actorId)} />
                <span class="min-w-0 wrap-anywhere">{p.shownName}</span>
                {/* Remove, the author's, on each person's line but one who holds `author` (none among these, the reader being the author): remove person, asked nothing, since an invite undoes it */}
                {own ? (
                  <form class="ml-auto" method="post" action={`/lists/${l.listId}/person/${p.actorId}/remove`}
                        fx-action={`/lists/${l.listId}/person/${p.actorId}/remove`} fx-method="post" fx-target={card} fx-swap="morph">
                    <button id={`remove-person-${p.actorId}`} class={`${ui.button} ${ui.secondary}`}>Remove</button>
                  </form>
                ) : ""}
              </li>
            );
          })}
          {pending.map((x) => (
            <li id={`invitation-${x.invitationId}`} class="flex items-center gap-2 text-base">
              <Avatar letter={letterOf(x.invitedEmail)} dashed />
              <span class="min-w-0 wrap-anywhere">{x.invitedEmail}</span>
              {/* invited: the picks' badge, a soft background, fully rounded */}
              <span data-badge="" class="shrink-0 rounded-full bg-secondary px-2 py-0.5 text-secondary-foreground">invited</span>
              <form class="ml-auto" method="post" action={`/invitations/${x.invitationId}/cancel?list=${l.listId}`}
                    fx-action={`/invitations/${x.invitationId}/cancel?list=${l.listId}`} fx-method="post" fx-target={card} fx-swap="morph">
                <button id={`cancel-${x.invitationId}`} class={`${ui.button} ${ui.secondary}`}>Cancel</button>
              </form>
            </li>
          ))}
        </ul>
      ) : ""}
      {own ? (
        <form id={`invite-${l.listId}`} method="post" action={`/lists/${l.listId}/invite`} class="grid grid-cols-[1fr_auto] items-start gap-x-2"
              fx-action={`/lists/${l.listId}/invite`} fx-method="post" fx-target="#lists" fx-swap="morph" novalidate>
          <RequestKey />
          <label class="sr-only" for={`invite-email-${l.listId}`}>Invite by email</label>
          <input id={`invite-email-${l.listId}`} name="email" type="email" class={ui.input} autocomplete="off" placeholder="name@example.com"
                 value={show.sharing === l.listId ? show.email ?? "" : ""}
                 aria-invalid={bad ? "true" : undefined} aria-describedby={bad ? `invite-said-${l.listId}` : undefined}
                 autofocus={show.focus === `invite-email-${l.listId}`} />
          <button id={`invite-send-${l.listId}`} class={`${ui.button} ${ui.primary} md:min-w-40`}
                  autofocus={show.focus === `invite-send-${l.listId}`}>Send invite</button>
          {/* the refusal's bar under the field alone, joined to it (the picks' error validation) */}
          {bad ? <p id={`invite-said-${l.listId}`} role="status" class={`col-start-1 ${ui.errorBar}`}>{SAID.invalidEmail}</p> : ""}
        </form>
      ) : ""}
      {own ? (
        <div id={`ai-${l.listId}`} class="grid gap-2 border-t pt-4 text-base">
          <p id={`ai-lead-${l.listId}`}>Add your AI: paste this address into its connector box and sign in.</p>
          <div class="grid grid-cols-[1fr_auto] items-center gap-2">
            <input id={`ai-address-${l.listId}`} readonly value={connector} class={`${ui.input} font-mono`} aria-label="Connector address" />
            <button type="button" id={`ai-address-copy-${l.listId}`} data-copy={`ai-address-${l.listId}`} class={`${ui.button} ${ui.secondary}`}>Copy</button>
          </div>
          {connected.length ? (
            <ul id={`kept-ai-${l.listId}`} aria-label="Your AIs not on this list" class="grid gap-2">
              {connected.map((k) => (
                <li id={`kept-ai-${l.listId}-${k.actorId}`} data-ai="" class="flex items-center gap-2">
                  <Avatar letter="" colour={colourOf(k.actorId)} bot />
                  <span class="min-w-0 wrap-anywhere">{k.displayName}</span>
                  <span data-badge="" class="shrink-0 rounded-full bg-secondary px-2 py-0.5 text-secondary-foreground">key active</span>
                  {k.lists.length ? <span class="min-w-16 flex-1 wrap-anywhere text-muted-foreground">on {k.lists.map((x) => x.name).join(", ")}</span> : ""}
                  {/* Add asks nothing: add agent of the list and that assistant, which remove agent undoes (the Sharing bullet) */}
                  <form class="ml-auto" method="post" action={`/lists/${l.listId}/ai/${k.actorId}/add`} fx-action={`/lists/${l.listId}/ai/${k.actorId}/add`}
                        fx-method="post" fx-target="#lists" fx-swap="morph">
                    <button id={`add-kept-ai-${l.listId}-${k.actorId}`} class={`${ui.button} ${ui.secondary}`}>Add</button>
                  </form>
                </li>
              ))}
            </ul>
          ) : ""}
          <details id={`ai-key-details-${l.listId}`} open={(show.key && show.on === l.listId) || show.focus === `ai-name-${l.listId}` ? true : undefined} class="grid gap-2">
            <summary class="cursor-pointer text-muted-foreground">Use a key instead</summary>
            {/* Add AI asks nothing: one press makes the assistant, issues its key and adds it, as Send invite does (the Sharing
                bullet: remove agent and revoke agent key take it back). An empty name sends nothing (guard.js) */}
            <form id={`add-ai-${l.listId}`} method="post" action={`/lists/${l.listId}/ai`} class="grid grid-cols-[1fr_auto] items-start gap-x-2 pt-2"
                  fx-action={`/lists/${l.listId}/ai`} fx-method="post" fx-target="#lists" fx-swap="morph" novalidate>
              <RequestKey />
              <label class="sr-only" for={`ai-name-${l.listId}`}>AI name</label>
              <input id={`ai-name-${l.listId}`} name="name" class={ui.input} autocomplete="off" placeholder="AI name, e.g. Claude"
                     autofocus={show.focus === `ai-name-${l.listId}`} />
              <button id={`add-ai-send-${l.listId}`} class={`${ui.button} ${ui.secondary} md:min-w-40`}>Add AI</button>
            </form>
            {show.key && show.on === l.listId ? (
              <div id={`ai-key-${l.listId}`} role="status" class="grid gap-2 rounded-md border bg-muted/30 p-3 text-sm">
                <p>{show.keyName}'s key, shown once:</p>
                <div class="grid grid-cols-[1fr_auto] items-center gap-2">
                  <input id={`ai-key-value-${l.listId}`} readonly value={show.key} class={`${ui.input} font-mono`} aria-label={`${show.keyName}'s key`} />
                  <button type="button" id={`ai-key-copy-${l.listId}`} data-copy={`ai-key-value-${l.listId}`} autofocus class={`${ui.button} ${ui.secondary}`}>Copy</button>
                </div>
                <p>For Claude Code, run:</p>
                <div class="grid grid-cols-[1fr_auto] items-center gap-2">
                  <input id={`ai-command-${l.listId}`} readonly class={`${ui.input} font-mono`} aria-label="Claude Code command"
                         value={`claude mcp add --transport http todo ${connector} --header "Authorization: Bearer ${show.key}"`} />
                  <button type="button" id={`ai-command-copy-${l.listId}`} data-copy={`ai-command-${l.listId}`} class={`${ui.button} ${ui.secondary}`}>Copy</button>
                </div>
              </div>
            ) : ""}
          </details>
        </div>
      ) : ""}
      {/* Leave, a member's, at the reader's own end of the popover: it asks once first (the confirm Delete list uses), since the one who leaves cannot undo it */}
      {!own ? (
        <div class="flex justify-end">
          <a id={`leave-${l.listId}`} class={`${ui.button} ${ui.secondary}`} href={`/lists?leave=${l.listId}`}
             fx-action={`/lists/piece?leave=${l.listId}`} fx-method="get" fx-target="#lists" fx-swap="morph">Leave</a>
        </div>
      ) : ""}
    </section>
  );
}

/** A confirm, shadcn/ui's AlertDialog as Vega ships it (the design round's pass 4, global rule 20a), on the native
 *  dialog: its content (the popover's surface, a ring, rounded-xl, p-6, gap-6, max-w-xs, from `sm` max-w-lg, in the
 *  window's middle), its header (the title and its words, centred on a phone and at the left from `sm`), its footer (Cancel
 *  then the action, at the right from `sm`, stacked with the action on top on a phone; no band). Its overlay and motion
 *  are screen.css's. Cancel still takes focus. */
const alertDialog = {
  content: "fixed inset-0 z-50 m-auto h-fit w-full max-w-xs rounded-xl bg-popover text-popover-foreground ring-1 ring-foreground/10 outline-none sm:max-w-lg",
  box: "grid gap-6 p-6",
  header: "grid place-items-center gap-1.5 text-center sm:place-items-start sm:text-left",
  title: "break-words",
  description: "text-sm text-balance text-muted-foreground md:text-pretty",
  footer: "flex flex-col-reverse gap-2 sm:flex-row sm:justify-end",
};

/** The list's progress circle (comp rule 13): its ring fills as its tasks are done, of the tasks read list shows, and it
 *  holds the count of the list's pending tasks read my lists answers; a screen reader hears "<n> open" once. */
function Ring({ done, total, open, listId }: { done: number; total: number; open: number; listId: string }) {
  const c = 2 * Math.PI * 12, part = total ? (done / total) * c : 0;
  return (
    <span id={`count-${listId}`} class="who group/tip grid size-8 shrink-0 place-items-center text-xs font-semibold tabular-nums">
      <svg viewBox="0 0 28 28" class="absolute inset-0 size-8 -rotate-90" aria-hidden="true">
        <circle cx="14" cy="14" r="12" fill="none" stroke="currentColor" stroke-width="2.5" class="text-border" />
        {done ? <circle cx="14" cy="14" r="12" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"
                        class="text-primary" stroke-dasharray={`${part.toFixed(2)} ${c.toFixed(2)}`} /> : ""}
      </svg>
      {/* the count drawn, and its words, "<n> open", the Tooltip on hover (global rule 13) and what a screen reader reads,
          from the text itself, as a person's circle (the design round's pass 4): no role, no label */}
      <span aria-hidden="true">{open}</span>
      <span class="tip">{open} open</span>
    </span>
  );
}

/** The six emoji, the render's drawings of the reaction set the deployment declares (App permission 58; the emoji
 *  bullet): ♥ 🔥 🧊 👍 👎 👀, as heart, fire, ice, thumbs-up, thumbs-down and eyes. */
export const EMOJI: [string, string][] = [["heart", "\u2665\uFE0F"], ["fire", "🔥"], ["ice", "🧊"], ["thumbs-up", "👍"], ["thumbs-down", "👎"], ["eyes", "👀"]];
const glyphOf = (name: string) => EMOJI.find(([n]) => n === name)?.[1] ?? name;
/** A task's row (the task row bullet; the task row comp's rule 1): its checkbox, its words, its date, the Assignee
 *  control, its emoji and X, in that order, one row, opening no panel. To the author, on a pending
 *  task, the words edit in place and the date is a button; a member's words and date are plain text (App permission
 *  1). The row lights on hover with shadcn/ui's table-row hover (comp rule 15), which Tailwind draws only where the
 *  device hovers. */
function TaskRow({ t, listId, focus, own = true, reader, shared, persons = [], refocus = false }: { t: any; listId: string; focus: boolean; own?: boolean; reader?: string; shared?: boolean; persons?: Person[]; refocus?: boolean }) {
  const done = t.state.tag === "done";
  const verb = done ? "reopen" : "complete";
  const card = `#list-${listId}`;
  const editable = own && !done;
  const note = t.note?.tag === "given" ? t.note.value : "";
  return (
    <li id={`task-${t.taskId}`} class="group/row rounded-md text-base transition-colors hover:bg-muted/30" data-task={t.taskId}>
      <form data-col="check" method="post" action={`/tasks/${t.taskId}/${verb}?list=${listId}`}
            fx-action={`/tasks/${t.taskId}/${verb}?list=${listId}`} fx-method="post" fx-target={card} fx-swap="morph">
        <button id={`check-${t.taskId}`} role="checkbox" aria-checked={done ? "true" : "false"} aria-label={`${done ? "Reopen" : "Complete"}: ${t.description}`}
                class={ui.checkTarget} autofocus={focus}>
          <span data-state={done ? "checked" : "unchecked"} class={ui.checkbox} aria-hidden="true">{done ? Icon.check() : ""}</span>
        </button>
      </form>
      {editable ? (
        <form id={`edit-${t.taskId}`} method="post" action={`/tasks/${t.taskId}/edit?list=${listId}`} data-col="name" class="min-w-0"
              fx-action={`/tasks/${t.taskId}/edit?list=${listId}`} fx-method="post" fx-target={card} fx-swap="morph">
          <span id={`words-${t.taskId}`} contenteditable="plaintext-only" role="textbox" aria-label="Task"
                data-words={`words-value-${t.taskId}`} data-was={t.description} spellcheck="false"
                class="block cursor-text line-clamp-3 break-words px-3 py-2 outline-none md:line-clamp-none focus:line-clamp-none">{t.description}</span>
          <input type="hidden" id={`words-value-${t.taskId}`} name="description" value={t.description} />
          <input type="hidden" name="note" value={note} />
        </form>
      ) : <span id={`words-${t.taskId}`} data-col="name" class={`min-w-0 line-clamp-3 break-words md:line-clamp-none px-3 py-2 ${done ? "line-through text-muted-foreground" : ""}`}>{t.description}</span>}
      <DateCell t={t} listId={listId} own={own} />
      <Assignee t={t} listId={listId} own={own} reader={reader} shared={shared} persons={persons} focus={refocus} />
      <Emoji t={t} listId={listId} own={own} reader={reader} />
      <form data-col="x" method="post" action={`/tasks/${t.taskId}/delete?list=${listId}`}
            fx-action={`/tasks/${t.taskId}/delete?list=${listId}`} fx-method="post" fx-target={card} fx-swap="morph">
        <button id={`delete-${t.taskId}`} class={`${ui.button} ${ui.ghostTarget} ${ui.faint}`} aria-label={`Delete: ${t.description}`}>{Icon.x()}</button>
      </form>
    </li>
  );
}

/** A task's Assignee control (the Assignee bullet; assets/design/assignee-comp.md): after the date, the circle of the
 *  person on a pending task, or the word `Assignee` where no one is, opening the browser's own popover in the look of
 *  shadcn/ui's Dropdown Menu with radio items, as the date picker and the emoji open theirs: the heading `Assignee`,
 *  `Nobody`, then everyone on the list in the order read list answers them, each by shown name, the reader's own with
 *  `(you)`, the one on the task marked. Each name that can be picked is a form posting to its route: take (yourself on
 *  an open task), drop (`Nobody` on your own), unassign (`Nobody` on another's, the author), reassign (anyone else, the
 *  author, on an open task or one someone is on); the one already marked closes the popover and posts nothing, and a
 *  name that cannot be picked is `aria-disabled` and in no form (comp rules 2 to 4). A done task draws its completer's
 *  circle in the same slot, plain, opening nothing (comp rule 8); a list no one else is on draws none on a pending
 *  task. The slot is one width on every row, the grid column's own. */
function Assignee({ t, listId, own, reader, shared, persons, focus }: { t: any; listId: string; own: boolean; reader?: string; shared?: boolean; persons: Person[]; focus?: boolean }) {
  const done = t.state.tag === "done";
  if (done) {
    const name = t.completedByShownName;
    const id = t.completedBy?.tag === "given" ? t.completedBy.value : typeof t.completedBy === "string" ? t.completedBy : undefined;
    return name ? <Who id={`who-${t.taskId}`} col="assignee" letter={letterOf(name)} colour={id ? colourOf(id) : "bg-muted-foreground"} words={`Done by ${name}`} /> : <></>;
  }
  if (!shared) return <></>;
  const card = `#list-${listId}`;
  const cur: string | undefined = t.assignment?.assigneeRef;
  const curName: string | undefined = t.assignment?.assigneeShownName;
  const pop = `assignee-pop-${t.taskId}`;
  // what a pick of each name calls (comp rule 4): none where it is the one marked or cannot be picked
  type Pick = { key: string; label: string; checked: boolean; verb?: string; person?: string };
  const nobody: Pick = { key: "nobody", label: "Nobody", checked: !cur, verb: !cur ? undefined : cur === reader ? "drop" : own ? "unassign" : undefined };
  const picks: Pick[] = [nobody, ...persons.map((p): Pick => ({
    key: p.actorId, label: p.actorId === reader ? `${p.shownName} (you)` : p.shownName, checked: cur === p.actorId,
    verb: cur === p.actorId ? undefined : p.actorId === reader && !cur ? "take" : own ? "reassign" : undefined,
    person: p.actorId }))];
  const item = (k: Pick) => {
    const mark = <span aria-hidden="true" class="mr-2 inline-grid size-4 shrink-0 place-items-center">{k.checked ? <span class="size-2 rounded-full bg-foreground" /> : ""}</span>;
    // the id is the line's, not the button's: the page's morph (paxi) moves an element of one id from where it stood, so
    // a button that is a direct child in one state and inside a form in the next would be pulled out of the line it is
    // being replaced in (and after a pick focus goes to the control, by autofocus, as the button is no id to hold it)
    const id = `assignee-${k.key}-${t.taskId}`;
    if (k.checked) return <li id={id} role="none"><button type="button" role="menuitemradio" aria-checked="true" popovertarget={pop} popovertargetaction="hide" class={ui.menuItem}>{mark}{k.label}</button></li>;
    if (!k.verb) return <li id={id} role="none"><button type="button" role="menuitemradio" aria-checked="false" aria-disabled="true" class={`${ui.menuItem} cursor-default opacity-50 hover:bg-transparent`}>{mark}{k.label}</button></li>;
    const action = `/tasks/${t.taskId}/${k.verb}?list=${listId}`;
    return (
      <li id={id} role="none">
        <form method="post" action={action} fx-action={action} fx-method="post" fx-target={card} fx-swap="morph">
          <button role="menuitemradio" aria-checked="false" name={k.verb === "reassign" ? "new assignee" : undefined} value={k.verb === "reassign" ? k.person : undefined} class={ui.menuItem}>{mark}{k.label}</button>
        </form>
      </li>
    );
  };
  return (
    <span data-col="assignee" class="[anchor-scope:--assignee]">
      <button type="button" id={`assignee-${t.taskId}`} popovertarget={pop} aria-haspopup="menu" autofocus={focus} aria-label={`Assignee: ${curName ?? "nobody"}: ${t.description}`}
              class="flex w-full [anchor-name:--assignee] cursor-pointer items-center justify-center rounded-md text-base text-muted-foreground outline-none hover:bg-accent focus-visible:ring-[3px] focus-visible:ring-muted-foreground dark:focus-visible:ring-ring touch-manipulation">
        {curName ? <Who id={`who-${t.taskId}`} col={false} letter={letterOf(curName)} colour={cur ? colourOf(cur) : "bg-muted-foreground"} words={`${curName} is on it`} />
          : <span class="px-2 py-2 sm:px-3">Assignee</span>}
      </button>
      <menu id={pop} popover="auto" role="menu" aria-label="Assignee" class={`${ui.menu} [position-anchor:--assignee]`}>
        <li role="presentation" class="mb-0.5 border-b px-4 pt-2 pb-2 text-base text-muted-foreground">Assignee</li>
        {picks.map(item)}
      </menu>
    </span>
  );
}

/** A task's date (the date bullet): `Due?` where the task has no due day, else the day's words, which the page script
 *  draws in the reader's own day with Temporal (screen/dates.js); the server writes the short date until it does. An
 *  overdue task's date alone is red (App check 31). A done task's date is plain, and a done task with no due day shows
 *  none; a member sees the date as plain text and no `Due?`. To the author, on a pending task, a button that opens the
 *  date picker popover (the page script fills it: today picked, the shortcuts, the month, No date where it has one). */
function DateCell({ t, listId, own }: { t: any; listId: string; own: boolean }) {
  const done = t.state.tag === "done";
  const late = !done && t.overdue;
  const red = late ? "text-destructive" : "text-muted-foreground";
  // an overdue date carries Lucide's small ! before it, as well as the red (the comp's rule 25; global rule R35)
  const day = t.dueDay ? <><time datetime={t.dueDay} data-day={t.dueDay}>{shortDate(t.dueDay)}</time>{late ? <span data-overdue="">!</span> : ""}</> : "";
  if (!(own && !done)) return t.dueDay ? <span id={`date-${t.taskId}`} data-col="date" class={`block w-full px-3 py-2 text-right text-base ${red}`}>{day}</span> : <></>;
  const card = `#list-${listId}`;
  return (
    <form id={`date-form-${t.taskId}`} data-col="date" method="post" action={`/tasks/${t.taskId}/due?list=${listId}`} class="[anchor-scope:--date]"
          fx-action={`/tasks/${t.taskId}/due?list=${listId}`} fx-method="post" fx-target={card} fx-swap="morph">
      <button type="button" id={`date-${t.taskId}`} popovertarget={`date-pop-${t.taskId}`}
              class={`block w-full [anchor-name:--date] cursor-pointer rounded-md px-3 text-right py-2 text-base outline-none hover:bg-accent focus-visible:ring-[3px] focus-visible:ring-muted-foreground dark:focus-visible:ring-ring touch-manipulation ${red}`}>
        {t.dueDay ? day : "Due?"}</button>
      <div id={`date-pop-${t.taskId}`} popover="auto" data-date-picker={t.dueDay ?? ""} aria-label="Pick a due date"
           class={`${ui.popover} pop-start w-auto grid-cols-[auto_auto] p-2 [position-anchor:--date] [&:popover-open]:grid`}>
        <div why="the shortcuts and the month calendar, which the page script draws in the reader's own day, cells of the popover's grid" data-date-body="" class="contents" />
        {t.dueDay ? (
          <button type="button" id={`date-clear-${t.taskId}`} class={`${ui.button} ${ui.ghost} w-full justify-start px-3 min-w-0!`}
                  fx-action={`/tasks/${t.taskId}/due/clear?list=${listId}`} fx-method="post" fx-target={card} fx-swap="morph">No date</button>
        ) : ""}
      </div>
    </form>
  );
}

const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
/** A calendar date's short form, `Dec 28`, never a year: what the server writes until the page script draws the date's
 *  words in the reader's own day. */
const shortDate = (d: string) => {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(d);
  return m ? `${MONTHS[+m[2] - 1]} ${+m[3]}` : d;
};

/** A task's emoji (the emoji bullet; Term task's reaction): one at most, the same for everyone on the list, no count.
 *  Where none is set, `☺`, shown on hover or focus where the device hovers and always where it does not, which opens
 *  the six, one tap calling set reaction. A set emoji's words, for a screen reader and on hover and focus, are `Set by
 *  <shown name>`: tapped by its setter it calls clear reaction; tapped by the author it opens the six, each calling
 *  replace reaction, and Clear, calling clear any reaction (the replace reaction and clear any reaction rows); to anyone
 *  else it is no button. */
function Emoji({ t, listId, own, reader }: { t: any; listId: string; own: boolean; reader?: string }) {
  const card = `#list-${listId}`;
  const r = t.reaction as { reactionName: string; setter: string; setterShownName: string } | null | undefined;
  const pop = `emoji-pop-${t.taskId}`;
  // the six: set reaction where none is set; the author's, on another's emoji, replace reaction
  const six = (clear: boolean) => (
    <form id={pop} popover="auto" method="post" action={`/tasks/${t.taskId}/${clear ? "replace" : "react"}?list=${listId}`} aria-label="Pick an emoji"
          fx-action={`/tasks/${t.taskId}/${clear ? "replace" : "react"}?list=${listId}`} fx-method="post" fx-target={card} fx-swap="morph"
          class={`${ui.popover} gap-0.5 p-1 [position-anchor:--emoji] [&:popover-open]:flex`}>
      {EMOJI.map(([name, glyph]) => (
        <button id={`emoji-${name}-${t.taskId}`} name="reaction name" value={name}
                class={`${ui.button} p-2.5 text-xl leading-5 hover:bg-accent ${r?.reactionName === name ? "bg-accent" : ""}`}>{glyph}</button>
      ))}
      {clear ? <button type="button" id={`emoji-clear-${t.taskId}`} class={`${ui.button} ${ui.ghost}`}
                       fx-action={`/tasks/${t.taskId}/unreact-any?list=${listId}`} fx-method="post" fx-target={card} fx-swap="morph">Clear</button> : ""}
    </form>
  );
  const slot = "flex shrink-0 justify-center";
  // the six's anchor, its button, held to its own row (anchor-scope; the design round's pass 3)
  const scope = "[anchor-scope:--emoji]";
  if (!r) return (
    <span data-col="react" class={`${slot} ${scope}`}>
      <button id={`emoji-${t.taskId}`} popovertarget={pop} aria-label={`Set an emoji: ${t.description}`}
              class={`${ui.button} ${ui.ghostIcon} text-muted-foreground ${ui.hoverShown} [anchor-name:--emoji]`}>{Icon.faceSmilingPlus()}</button>
      {six(false)}
    </span>
  );
  const words = `Set by ${r.setterShownName}`;
  // the emoji is the button's words (its own name, "fire"); who set it is the Tooltip beside it, on hover alone, read by a
  // screen reader from the text itself (the design round's pass 4: no label over the words, nothing with a tip and no
  // action takes focus), as a person's circle's words are
  const glyph = glyphOf(r.reactionName);
  const tip = <span class="tip">{words}</span>;
  const tipSlot = `${slot} who group/tip p-0`;
  if (r.setter === reader) return (
    <form data-col="react" class={tipSlot} method="post" action={`/tasks/${t.taskId}/unreact?list=${listId}`}
          fx-action={`/tasks/${t.taskId}/unreact?list=${listId}`} fx-method="post" fx-target={card} fx-swap="morph">
      <button id={`emoji-${t.taskId}`} class={`${ui.button} ${ui.ghostIcon} text-xl leading-5`}>{glyph}</button>
      {tip}
    </form>
  );
  if (own) return (
    <span data-col="react" class={tipSlot}>{/* `.who` scopes every anchor name in it, the six's anchor too */}
      <button id={`emoji-${t.taskId}`} popovertarget={pop} class={`${ui.button} ${ui.ghostIcon} text-xl leading-5 [anchor-name:--emoji]`}>{glyph}</button>
      {tip}
      {six(true)}
    </span>
  );
  return (
    <span data-col="react" class={tipSlot}>
      <span id={`emoji-${t.taskId}`} class="grid place-items-center p-2.5 text-xl leading-5">{glyph}</span>
      {tip}
    </span>
  );
}

/** A toast (the X bullet): `Task removed.` with Undo, which posts restore task, or `Moved to <list>.`; with its X. The
 *  page script fades it in, holds it 6 seconds, longer while the pointer or the focus is on it, fades it out, closes it
 *  at once with the same fade at its X, and takes an older toast away when a newer shows. Undo takes focus, since the
 *  X that had it went with its row. */
function Toast({ id, words, undo }: { id: string; words: string; undo?: { taskId: string; listId: string } }) {
  // shadcn/ui's Sonner as it ships (the design round's pass 4, global rule 20a): the popover's surface with a border,
  // radius the theme's, 16px of padding, sonner's own shadow, 356px wide at the window's foot right, 24px in; a phone's
  // (600px or less) across the window, 16px in. Its icon size-4 at the left: Lucide's undo-2 where Undo stands, else
  // Sonner's success icon, circle-check. Its words the title (500). Undo the action, solid; X the close. The buttons
  // keep the picks' 40px (component-picks.md)
  const cls = "fixed right-6 bottom-6 z-50 flex w-[356px] items-center gap-1.5 rounded-lg border bg-popover p-4 text-[13px] text-popover-foreground shadow-[0_4px_12px_rgb(0_0_0/0.1)] max-[600px]:inset-x-4 max-[600px]:bottom-4 max-[600px]:w-auto";
  const close = <button type="button" id={`${id}-close`} data-toast-close="" aria-label="Close" class={`${ui.button} ${ui.ghostIcon} shrink-0`}>{Icon.x()}</button>;
  const lead = <>{undo ? Icon.undo2() : Icon.circleCheck()}<span role="status" class="mr-auto leading-normal">{words}</span></>;
  return undo ? (
    <form id={id} data-toast="" method="post" action={`/tasks/${undo.taskId}/restore?list=${undo.listId}`}
          fx-action={`/tasks/${undo.taskId}/restore?list=${undo.listId}`} fx-method="post" fx-target={`#list-${undo.listId}`} fx-swap="morph" class={cls}>
      {lead}
      <button id={`undo-${undo.taskId}`} class={`${ui.button} ${ui.primary} shrink-0`} autofocus>Undo</button>
      {close}
    </form>
  ) : (
    <p id={id} data-toast="" class={cls}>{lead}{close}</p>
  );
}

/** Delete list asks first: no action of the app brings a deleted list back, so it is the one confirm (design.md: a
 *  confirm only where undo cannot exist). The server renders it open (eda06640's polarity), the lists behind it inert;
 *  the page script makes it modal once it lands (`data-confirm`), so Esc is its Cancel and focus stays in it; Cancel
 *  taking focus. */
function ConfirmDelete({ l }: { l: ListMeta }) {
  return (
    <dialog id={`confirm-${l.listId}`} open data-confirm="" aria-labelledby={`confirm-title-${l.listId}`}
            aria-describedby={`confirm-words-${l.listId}`} class={alertDialog.content}>
      <div class={alertDialog.box}>
      <header class={alertDialog.header}>
        <h2 id={`confirm-title-${l.listId}`} class={alertDialog.title}>Delete {l.name}?</h2>
        <p id={`confirm-words-${l.listId}`} class={alertDialog.description}>The list and its tasks go for good. This cannot be undone.</p>
      </header>
      <footer class={alertDialog.footer}>
        <a id={`confirm-cancel-${l.listId}`} class={`${ui.button} ${ui.outline} md:min-w-40`} href={`/lists#list-${l.listId}`} autofocus
           fx-action="/lists/piece" fx-method="get" fx-target="#lists" fx-swap="morph">Cancel</a>
        <form method="post" action={`/lists/${l.listId}/delete`} class="grid"
              fx-action={`/lists/${l.listId}/delete`} fx-method="post" fx-target="#lists" fx-swap="morph">
          <button id={`confirm-go-${l.listId}`} class={`${ui.button} ${ui.destructive} md:min-w-40`}>Delete list</button>
        </form>
      </footer>
      </div>
    </dialog>
  );
}

/** Leave asks once first, by the confirm Delete list uses (the same dialog, the lists behind it inert): the one who leaves cannot
 *  undo it, since only the author's invite and their own accept bring them back (the page's undo paragraph; the Sharing bullet). */
function ConfirmLeave({ l }: { l: ListMeta }) {
  return (
    <dialog id={`confirm-leave-${l.listId}`} open data-confirm="" aria-labelledby={`confirm-leave-title-${l.listId}`}
            aria-describedby={`confirm-leave-words-${l.listId}`} class={alertDialog.content}>
      <div class={alertDialog.box}>
      <header class={alertDialog.header}>
        <h2 id={`confirm-leave-title-${l.listId}`} class={alertDialog.title}>Leave {l.name}?</h2>
        <p id={`confirm-leave-words-${l.listId}`} class={alertDialog.description}>You are on it again only if its author adds you.</p>
      </header>
      <footer class={alertDialog.footer}>
        <a id={`confirm-leave-cancel-${l.listId}`} class={`${ui.button} ${ui.outline} md:min-w-40`} href={`/lists#list-${l.listId}`} autofocus
           fx-action="/lists/piece" fx-method="get" fx-target="#lists" fx-swap="morph">Cancel</a>
        <form method="post" action={`/lists/${l.listId}/leave`} class="grid"
              fx-action={`/lists/${l.listId}/leave`} fx-method="post" fx-target="#lists" fx-swap="morph">
          <button id={`confirm-leave-go-${l.listId}`} class={`${ui.button} ${ui.destructive} md:min-w-40`}>Leave list</button>
        </form>
      </footer>
      </div>
    </dialog>
  );
}

/** The you menu (sketch: "your email, Change password, Sign out"). The email is read my email's answer (App check 20),
 *  a line of text above the two controls, none where the read answers none; the menu takes the email's width, up to
 *  the line's 16rem, past which the email is cut short with an ellipsis (no title repeating it: the design round's pass 4). Change password reuses the reset flow (G's
 *  review): its page asks for the email. */
/** Your account: set user name, change password and delete account, each its own section (the you menu's page), the
 *  settings layout of assets/design/account-comp.md. Delete account… opens the one confirm, the same dialog as Delete
 *  list's, drawn open by the request (`?delete=1`) and made modal by the page script. */
function AccountPage({ email, name, top, confirm, said: message }: { email?: string; name?: string; top: Top; confirm?: boolean; said?: string }) {
  return (
    <ReadPage title="Your account · Todo" h1="Your account" top={top} back="account-back"
              sub={email ? <p id="account-email" class="text-base text-muted-foreground">{email}</p> : undefined}>
      <Separator />
      <AccountCard card="name" name={name} />
      <Separator />
      <AccountCard card="password" />
      <Separator />
      <Section id="delete" title="Delete account" line="Your lists, your sign-ins and your profile are erased. This cannot be undone.">
        {/* not a solid red: the primaries of this page are its Saves, and a destructive action is big and red only where it
            is the primary (global rule R14); the confirm's Delete my account is */}
        <a id="delete-account" class={`${ui.button} ${ui.outline} text-destructive hover:text-destructive md:min-w-40`} href="/account?delete=1">Delete account…</a>
      </Section>
      {confirm ? <ConfirmDeleteAccount message={message} /> : ""}
    </ReadPage>
  );
}

/** The confirm of Delete account, the same dialog as Delete list's (App answer 21; Contact Layer Copy 9, Operation 28):
 *  what is lost, Cancel as the default, the destructive button named for what it does. */
function ConfirmDeleteAccount({ message }: { message?: string }) {
  return (
    <dialog id="confirm-account" open data-confirm="" aria-labelledby="confirm-title-account" aria-describedby="confirm-words-account"
            class={alertDialog.content}>
      <div class={alertDialog.box}>
      <header class={alertDialog.header}>
        <h2 id="confirm-title-account" class={alertDialog.title}>Delete your account?</h2>
        <p id="confirm-words-account" class={alertDialog.description}>Your lists, your claims on others' tasks, your sign-ins and your profile are erased for good. A task you finished stays, shown as done by a former member. The same email can sign up again as a new person.</p>
        <Said id="delete-said" text={message} />
      </header>
      <footer class={alertDialog.footer}>
        <a id="confirm-cancel-account" class={`${ui.button} ${ui.outline} md:min-w-40`} href="/account" autofocus>Cancel</a>
        <form method="post" action="/account/delete" class="grid">
          <button id="delete-go" class={`${ui.button} ${ui.destructive} md:min-w-40`}>Delete my account</button>
        </form>
      </footer>
      </div>
    </dialog>
  );
}

const YouMenu = ({ email }: { email?: string }) => (
  <>
    <button id="you-button" popovertarget="you" class={`${ui.button} ${ui.ghost} [anchor-name:--you]`}>you {Icon.down()}</button>
    <menu id="you" popover="auto" class={`${ui.menu} w-max [position-anchor:--you]`}>
      {email ? <li id="you-email" class="mb-0.5 max-w-64 truncate border-b px-4 pt-2 pb-2 text-base text-muted-foreground">{email}</li> : ""}
      <li><a id="you-account" class={ui.menuItem} href="/account">Your account</a></li>
      <li><form method="post" action="/signout"><button id="you-signout" class={ui.menuItem}>Sign out</button></form></li>
    </menu>
  </>
);

/** The top menu (the top menu bullet; the task row comp's rule 22 a to c, in place of rule 20's `.raised` bar): a bar
 *  across the whole width of the window with a line under it, drawn as gracecommons.dev's header is (_layouts/front.html:
 *  the bar spans the window, its items keep to the page's width, `max-w-5xl px-6`), not a card, and without the site's
 *  moving background. On the left the title, TOTO 🐕, with its tagline beside it on a wide screen; on the right the
 * person's menu alone; on a phone its items wrap (no Today and no Completed).
 *  Below it the lists, at the page's width and the bar's items' edges (rule 22b), not a phone's column. The bar's
 *  items and the lists each keep a padding of 12 (`p-12`) on a wide screen, so their edges still meet (rule 23 a, b);
 *  a phone keeps the second pass's tighter padding. Your account wears the same top menu over the same main (the comp's
 *  rule 23j): one shell for every signed-in page. */
function TopBar({ email, home }: { email?: string; home?: boolean }) {
  // the title is the main page's one h1; on a read page its own heading is the h1, and the title a line of text
  // the title is a link to the root
  const title = <a id="home" href="/" class="rounded-sm outline-none focus-visible:ring-[3px] focus-visible:ring-muted-foreground dark:focus-visible:ring-ring">TOTO 🐕</a>, titleClass = "text-2xl font-semibold";
  return (
    <header id="top" class="border-b bg-background">
      <div class="mx-auto flex max-w-5xl flex-wrap items-center gap-x-6 gap-y-2 px-6 py-4 sm:p-12">
        <div class="flex shrink-0 items-baseline gap-x-3">
          {home ? <h1>{title}</h1> : <p class={titleClass}>{title}</p>}
          <p id="tagline" class="hidden text-base text-muted-foreground sm:block">your AI native everything list</p>
        </div>
        <nav aria-label="The app" class="flex grow flex-wrap items-center gap-1">
          <div class="ml-auto"><YouMenu email={email} /></div>
        </nav>
      </div>
    </header>
  );
}
/** The main of every signed-in page under the top menu: the page's width, its edges the top menu's items', a padding
 *  of 12 on a wide screen (rule 22b, 23 a, b). */
const shellMain = "mx-auto w-full max-w-5xl px-6 pt-6 pb-24 sm:p-12 sm:pb-24";

function MainPage({ lists, email }: { lists: Child; email?: string }) {
  return (
    <Page title="Todo" read="lists">
      <TopBar email={email} home />
      <main class={shellMain}>{lists}</main>
    </Page>
  );
}

/** One card of the account page, whole on the page and alone in its form's answer, drawn in place of itself. */
function AccountCard({ card, name, done, message }: { card: "name" | "password"; name?: string; done?: boolean; message?: string }) {
  return card === "name"
    ? <Section id="name" title="Your name" line="The name people see beside what you do.">
        <form {...authForm("/account/name", "name", "space-y-8")}>
          <p class="space-y-3"><label class={ui.label} for="user-name">User name</label>
            <input id="user-name" name="user name" class={ui.input} autocomplete="nickname" value={name ?? ""} /></p>
          <button id="name-go" class={`${ui.button} ${ui.primary} justify-self-start md:min-w-40`}>Save name</button>
          <Said id="name-said" text={done ? "Saved." : message} good={done} />
        </form>
      </Section>
    : <Section id="password" title="Change password" line="Your other sessions end; you stay signed in here.">
        <form {...authForm("/account/password", "password", "space-y-8")}>
          <PasswordField id="current-password" name="current password" autocomplete="current-password" label="Current password" />
          <PasswordField id="new-password" name="new password" autocomplete="new-password" label="New password" message={message === "At least 15 characters." ? message : undefined} />
          <button id="password-go" class={`${ui.button} ${ui.primary} justify-self-start md:min-w-40`}>Change password</button>
          <Said id="password-said" text={done ? "Password changed." : message === "At least 15 characters." ? undefined : message} good={done} />
        </form>
      </Section>;
}

/** A read page of the signed-in app (Your account): the top menu, then, in the lists' main, its own heading with the
 *  way back, then its sections (the comp's rule 23j). */
type Top = { email?: string };
function ReadPage({ title, h1, sub, top, back = "back-to-lists", children }:
  { title: string; h1: string; sub?: Child; top: Top; back?: string; children: Child }) {
  return (
    <Page title={title} read="account">
      <TopBar email={top.email} />
      <main class={shellMain}>
        <div class="space-y-16">
          <div class="flex flex-wrap items-start gap-2">
            <div class="mr-auto space-y-2"><h1>{h1}</h1>{sub}</div>
            <a id={back} class={`${ui.button} ${ui.ghost}`} href="/lists">← Your lists</a>
          </div>
          {children}
        </div>
      </main>
    </Page>
  );
}

/** Set my place, on the load of the lists page, the one page that draws a date (the set my place row): the page script
 *  fills the time zone the browser reads with Temporal and the week start its locale gives, and sends it once; the
 *  reply is the lists piece, read again in that place. */
function PlaceForm() {
  return (
    <form id="place" method="post" action="/place" hidden fx-action="/place" fx-method="post" fx-target="#lists"
          fx-swap="morph">
      <input type="hidden" name="time zone" value="" />
      <input type="hidden" name="week start" value="" />
    </form>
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
  // every page carries the reply window, for the guard (REPLY_WINDOW)
  const replyWindow = `<meta name="reply-window" content="${s.replyWindow ?? REPLY_WINDOW}">`;
  const html = async (c: Context, node: any, status = 200) =>
    c.html(stripWhy("<!doctype html>" + (await node).toString()).replace("</head>", `${replyWindow}</head>`), status as any);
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
  /** The request key the form carried, as the call's input; a form that carried none sends none. */
  const requestKey = (f: FormData) => (str(f, "request key") ? { "request key": str(f, "request key") } : {});
  /** The top menu of a read page (the comp's rule 23j), as the main page reads it: the you menu's email, read my
   *  email's answer, handed in by the handler that read it. */
  const topOf = (email: unknown): Top => ({ email: typeof email === "string" ? email : undefined });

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
    // after a refusal the email stays and the password blanks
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
      const link = { token: c.req.query("t") ?? "", email: c.req.query("e") ?? "" };
      return html(c, <AuthPage title={finishTitle}><SetPassword kind={kind} link={link} /></AuthPage>);
    });
    app.post(`/${kind}/finish`, async (c) => {
      const f = await formOf(c);
      const link = { token: str(f, "t"), email: str(f, "e") };
      const password = str(f, "password");
      let card;
      if (!password) card = <SetPassword kind={kind} link={link} message="Enter a password." />;
      else {
        const base = { "link token": link.token, email: link.email };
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
          : refusalOf(out) === "invalid" || refusalOf(out) === "notKnown"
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
    const top = topOf(answerOf(mine));
    return html(c, <AccountPage email={top.email} top={top} confirm={c.req.query("delete") === "1"} said={c.req.query("said") || undefined} />);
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
  app.post("/account/delete", async (c) => {
    const session = sessionOf(c); if (!session) return signedOut(c, "/account");
    const out = await act(s.store, s.deps(), "delete account", session, {});
    if (out.tag !== "right") return refusalOf(out) === "invalid" ? signedOut(c, "/account") : c.redirect(`/account?delete=1&said=${encodeURIComponent(said(refusalOf(out)) ?? "")}`, 303);
    deleteCookie(c, COOKIE, { path: "/" });
    return c.redirect("/signin", 303);
  });

  // ---- signed in: the main page, its lists piece, a list's card
  app.get("/lists", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c);
    const show = shown(c);
    const lists = await listsPiece(s, session, show);
    if (!lists) return signedOut(c);
    // the you menu's email: read my email's answer, a string where Profile's Read Profile found the caller's profile
    const email = answerOf(await act(s.store, s.deps(), "read my email", session, {}));
    return html(c, <MainPage lists={<>{lists}<PlaceForm /></>} email={typeof email === "string" ? email : undefined} />);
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
    const open = openList(answerOf(out) ?? [], { open: show.open ?? openOf(c) });
    return fx(c) ? piece(c, listCard(s, session, l, { ...show, open }, false, undefined, answerOf(out))) : c.redirect(`/lists${query(show)}${at(show, `#list-${listId}`)}`, 303);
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
    // the card stands open where it is the list that stands open (the lists bullet)
    const open = openList(answerOf(out) ?? [], { open: show.open ?? openOf(c) });
    return piece(c, l ? listCard(s, session, l, { ...show, open }, false, undefined, answerOf(out)) : listsPiece(s, session, { said: "invalidListId", on: "lists", open: openOf(c) }));
  };

  // make list: a blank name takes the next free letter; the new list's add field takes focus
  app.post("/lists", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c);
    const form = await formOf(c);
    let name = str(form, "name").trim();
    if (!name) name = nextFreeName((answerOf(await act(s.store, s.deps(), "read my lists", session, {})) ?? []).map((l: ListMeta) => l.name));
    const out = await act(s.store, s.deps(), "make list", session, { name, ...requestKey(form) });
    if (refusalOf(out) === "invalid") return signedOut(c);
    // a new list opens itself (the lists bullet): it is the list opened last, kept as the page script keeps one
    if (out.tag === "right") keepOpen(c, answerOf(out));
    const show: Shown = out.tag === "right" ? { focus: `add-${answerOf(out)}`, open: answerOf(out) } : { said: refusalOf(out), on: "lists", open: openOf(c) };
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
    return cardPiece(c, session, listId, out.tag === "right" ? { open: openOf(c) } : { said: refusalOf(out), on: listId, open: openOf(c) });
  });

  // delete list, from its confirm: the lists piece read again
  app.post("/lists/:listId/delete", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c);
    const out = await act(s.store, s.deps(), "delete list", session, { "list id": c.req.param("listId") });
    if (refusalOf(out) === "invalid") return signedOut(c);
    return piece(c, listsPiece(s, session, out.tag === "right" ? { open: openOf(c) } : { said: refusalOf(out), on: "lists", open: openOf(c) }));
  });

  // a task's change, then the list's card read again: the reply shows only what the commit made (pessimistic). A
  // delete's reply names the task it removed, for its Undo; Undo's and an edit's name the task's checkbox, for focus.
  const change = (path: string, action: string, input: (c: Context, f: FormData) => Record<string, unknown>,
                  listOf: (c: Context) => string, after?: (c: Context) => Shown, words?: Record<string, string>) =>
    app.post(path, async (c) => {
      const session = sessionOf(c);
      if (!session) return signedOut(c);
      const f = await formOf(c);
      const listId = listOf(c);
      const out = await act(s.store, s.deps(), action, session, { "list id": listId, ...input(c, f) });
      const tag = refusalOf(out);
      if (tag === "invalid") return signedOut(c);
      // a refusal of the add field says so under it (the comp's rule 21); every other refusal on the list that met it
      const show: Shown = tag ? { said: words?.[tag] ?? tag, on: listId, ...(action === "add task" ? { at: "add" } : {}) }
        : after?.(c) ?? (action === "add task" ? { focus: `add-${listId}` } : {});
      return cardPiece(c, session, listId, { ...show, open: openOf(c) });
    });
  const task = (c: Context) => ({ "task id": c.req.param("taskId") });
  change("/lists/:listId/tasks", "add task", (_c, f) => ({ description: str(f, "description") }), (c) => c.req.param("listId"));
  change("/tasks/:taskId/complete", "complete", task, (c) => c.req.query("list") ?? "");
  change("/tasks/:taskId/reopen", "reopen task", task, (c) => c.req.query("list") ?? "");
  change("/tasks/:taskId/delete", "delete task", task, (c) => c.req.query("list") ?? "", (c) => ({ removed: c.req.param("taskId") }));
  change("/tasks/:taskId/restore", "restore task", task, (c) => c.req.query("list") ?? "", (c) => ({ focus: `check-${c.req.param("taskId")}` }));
  // the words, edited in place: edit task with the new words and the note as read list answers it, so the note stays
  // (the words bullet; edit task's row: a blank note would leave the task with none)
  change("/tasks/:taskId/edit", "edit task", (c, f) => ({ ...task(c), "new description": str(f, "description"), "new note": str(f, "note") }),
         (c) => c.req.query("list") ?? "", () => ({}));
  // take and drop (named claim and unclaim until the task row)
  // (each of the Assignee control's picks returns focus to the control: its popover is gone with the reply)
  const assigneeFocus = (c: Context): Shown => ({ focus: `assignee-${c.req.param("taskId")}` });
  change("/tasks/:taskId/take", "take", task, (c) => c.req.query("list") ?? "", assigneeFocus);
  change("/tasks/:taskId/drop", "drop", task, (c) => c.req.query("list") ?? "", assigneeFocus);
  change("/tasks/:taskId/unassign", "unassign", task, (c) => c.req.query("list") ?? "", assigneeFocus);
  // reassign, the author's pick of a name in the Assignee control (the control's form posts the person's actor id): App
  // check 22's `denied`, a person who left the list a moment before, has words of its own
  change("/tasks/:taskId/reassign", "reassign", (c, f) => ({ ...task(c), "new assignee": str(f, "new assignee") }), (c) => c.req.query("list") ?? "",
         assigneeFocus, { denied: "reassignDenied" });
  // the emoji: set reaction and clear reaction, anyone on the list's (App permission 2); replace reaction and clear any
  // reaction, the author's (their gate, `author` of the list)
  change("/tasks/:taskId/react", "set reaction", (c, f) => ({ ...task(c), "reaction name": str(f, "reaction name") }), (c) => c.req.query("list") ?? "",
         (c) => ({ focus: `emoji-${c.req.param("taskId")}` }));
  change("/tasks/:taskId/replace", "replace reaction", (c, f) => ({ ...task(c), "reaction name": str(f, "reaction name") }), (c) => c.req.query("list") ?? "",
         (c) => ({ focus: `emoji-${c.req.param("taskId")}` }));
  change("/tasks/:taskId/unreact", "clear reaction", task, (c) => c.req.query("list") ?? "", (c) => ({ focus: `emoji-${c.req.param("taskId")}` }));
  change("/tasks/:taskId/unreact-any", "clear any reaction", task, (c) => c.req.query("list") ?? "", (c) => ({ focus: `emoji-${c.req.param("taskId")}` }));
  // the date, from its popover: set due date and clear due date, the author's
  change("/tasks/:taskId/due", "set due date", (c, f) => ({ ...task(c), "due day": str(f, "due day") }), (c) => c.req.query("list") ?? "",
         (c) => ({ focus: `date-${c.req.param("taskId")}` }));
  change("/tasks/:taskId/due/clear", "clear due date", task, (c) => c.req.query("list") ?? "", (c) => ({ focus: `date-${c.req.param("taskId")}` }));

  // move to list: the lists piece read again, since two cards change, with the toast `Moved to <list>.`; a refusal says
  // why in move's words on the task's own list. No control of the row calls it now (the words bullet: Move to waits for
  // a later drawing); the address stays for the action
  app.post("/tasks/:taskId/move", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c);
    const listId = c.req.query("list") ?? "", taskId = c.req.param("taskId");
    const to = str(await formOf(c), "to");
    const out = await act(s.store, s.deps(), "move to list", session, { "list id": listId, "task id": taskId, "new list id": to });
    const tag = refusalOf(out);
    if (tag === "invalid") return signedOut(c);
    const word = tag && `move${tag[0].toUpperCase()}${tag.slice(1)}`;
    const show: Shown = tag ? { said: SAID[word!] ? word : tag, on: listId, open: openOf(c) } : { moved: to, on: listId, open: openOf(c) };
    const lists = await listsPiece(s, session, show);
    return lists ? piece(c, lists) : signedOut(c);
  });

  // set my place (the set my place row): the page script calls it on every load of the lists page, with the time zone
  // the browser reads with Temporal and the week start its locale gives; then the lists piece is read again, its reads
  // made in the place just set (Term caller's place)
  app.post("/place", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c);
    const f = await formOf(c);
    const out = await act(s.store, s.deps(), "set my place", session, { "time zone": str(f, "time zone"), "week start": str(f, "week start") });
    if (refusalOf(out) === "invalid") return signedOut(c);
    const lists = await listsPiece(s, session, { ...(out.tag === "right" ? {} : { said: refusalOf(out), on: "lists" }), open: openOf(c) });
    return lists ? piece(c, lists) : signedOut(c);
  });
  // invite, from Sharing's Send invite with no warning (cancel invitation undoes it; App answer 21 narrowed): the lists
  // piece read again, the list's Sharing open, where the dashed circle and the invitation's line now show (comp rule 6),
  // and no line says the invitation was sent; a refusal keeps the email in the field and says so. A blank email does
  // nothing, as an empty New task… does: the page script sends nothing, and a blank one sent anyway calls nothing and
  // shows Sharing open on its field, no words. The link goes to the mail transport once the invite commits (App answer
  // 19), never into the page
  app.post("/lists/:listId/invite", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c);
    const listId = c.req.param("listId");
    const form = await formOf(c);
    const email = str(form, "email").trim();
    if (!email) {
      const lists = await listsPiece(s, session, { sharing: listId, focus: `invite-email-${listId}`, open: openOf(c) });
      return lists ? piece(c, lists) : signedOut(c);
    }
    let mail: Mail | undefined;
    const out = await act(s.store, s.deps(), "invite", session, { "list id": listId, email, ...requestKey(form) }, (m) => { mail = m; });
    const tag = refusalOf(out);
    if (tag === "invalid") return signedOut(c);
    if (out.tag === "right" && mail) s.mail?.(mail, linkOf(c, mail));
    // `mismatch` (App answer 39): the first call went through, so the field is cleared and the page says so, as it stands
    const show: Shown = tag === "mismatch" ? { sharing: listId, said: tag, on: listId, open: openOf(c) }
      : tag ? { sharing: listId, email, said: tag, on: listId, focus: `invite-email-${listId}`, open: openOf(c) } : { sharing: listId, open: openOf(c) };
    const lists = await listsPiece(s, session, show);
    return lists ? piece(c, lists) : signedOut(c);
  });

  /** A reply from Sharing's AI controls: the lists piece read again, the list's Sharing open. */
  const aiReply = async (c: Context, session: string, show: Shown) => {
    const lists = await listsPiece(s, session, { ...show, open: openOf(c) });
    return lists ? piece(c, lists) : signedOut(c);
  };
  // Add AI, one press (the Sharing bullet; ai-member-comp): make agent with the name as the user name, issue agent
  // key of the agent make agent answers, add agent of the list, three actions each committing alone; the key shown once
  // in the same Sharing, with the connector's address (App answer 28). Where add agent refuses, the agent and its key
  // stand: Sharing shows the refusal's words and the key the same once. An empty name calls nothing
  app.post("/lists/:listId/ai", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c);
    const listId = c.req.param("listId");
    const form = await formOf(c);
    const name = str(form, "name").trim();
    if (!name) return aiReply(c, session, { sharing: listId, focus: `ai-name-${listId}` });
    const made = await act(s.store, s.deps(), "make agent", session, { "user name": name, ...requestKey(form) });
    if (refusalOf(made) === "invalid") return signedOut(c);
    if (made.tag !== "right") return aiReply(c, session, { sharing: listId, said: refusalOf(made), on: listId });
    const agent = answerOf(made) as string;
    const keyed = await act(s.store, s.deps(), "issue agent key", session, { agent });
    if (keyed.tag !== "right") return aiReply(c, session, { sharing: listId, said: refusalOf(keyed), on: listId });
    const added = await act(s.store, s.deps(), "add agent", session, { "list id": listId, agent });
    return aiReply(c, session, { sharing: listId, on: listId, key: answerOf(keyed), keyName: name, connector: `${originOf(c)}/mcp`,
                                 said: refusalOf(added) });
  });
  // a kept assistant's Add, one press (the Sharing bullet): add agent of the list and that assistant, so one that
  // signed in through the connector joins a further list with no second sign-in
  app.post("/lists/:listId/ai/:agent/add", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c);
    const listId = c.req.param("listId");
    const out = await act(s.store, s.deps(), "add agent", session, { "list id": listId, agent: c.req.param("agent") });
    if (refusalOf(out) === "invalid") return signedOut(c);
    return aiReply(c, session, out.tag === "right" ? { sharing: listId } : { sharing: listId, said: refusalOf(out), on: listId });
  });
  // Remove, an AI's, from Sharing: remove agent, then revoke agent key (the key goes, the circle goes)
  app.post("/lists/:listId/ai/:agent/remove", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c);
    const listId = c.req.param("listId"), agent = c.req.param("agent");
    const out = await act(s.store, s.deps(), "remove agent", session, { "list id": listId, agent });
    if (refusalOf(out) === "invalid") return signedOut(c);
    if (out.tag === "right") await act(s.store, s.deps(), "revoke agent key", session, { agent });
    return cardPiece(c, session, listId, out.tag === "right" ? { sharing: listId } : { sharing: listId, said: refusalOf(out), on: listId });
  });

  // Remove, a person's, from Sharing (the author's): remove person, asked nothing, since an invite undoes it; the list's card read
  // again with Sharing left open, the person's line gone from it
  app.post("/lists/:listId/person/:person/remove", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c);
    const listId = c.req.param("listId"), person = c.req.param("person");
    const out = await act(s.store, s.deps(), "remove person", session, { "list id": listId, person });
    if (refusalOf(out) === "invalid") return signedOut(c);
    return cardPiece(c, session, listId, out.tag === "right" ? { sharing: listId } : { sharing: listId, said: refusalOf(out), on: listId });
  });

  // leave list (the Sharing bullet: Leave in a member's Sharing, which asks once first; Contact Layer's Example maps it to the List
  // page): the route a list's actions take. The lists piece read again, the list gone from it; a
  // refusal in Contact Layer's words, `denied` of App check 81 where the caller is the list's author, else App
  // permission 2's, and `not-known` App check 8's
  app.post("/lists/:listId/leave", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c);
    const listId = c.req.param("listId");
    const out = await act(s.store, s.deps(), "leave list", session, { "list id": listId });
    const tag = refusalOf(out);
    if (tag === "invalid") return signedOut(c);
    let word = tag && SAID[`leave${tag[0].toUpperCase()}${tag.slice(1)}`] ? `leave${tag[0].toUpperCase()}${tag.slice(1)}` : tag;
    if (tag === "denied") {
      const mine: ListMeta[] = answerOf(await act(s.store, s.deps(), "read my lists", session, {})) ?? [];
      if (mine.some((l) => l.listId === listId && l.authorMark)) word = "leaveAuthor";
    }
    const lists = await listsPiece(s, session, { ...(word ? { said: word, on: "lists" } : {}), open: openOf(c) });
    return lists ? piece(c, lists) : signedOut(c);
  });

  // who I act for (Contact Layer's page map: Who I act for, `/who-i-act-for`): an agent's read, which the agent calls
  // through the connector (App check 77); a person who opens the page is answered its `denied`, in the words of the
  // `denied` row of who I act for. A call it answers shows the keeper's shown name and email (App check 78)
  app.get("/who-i-act-for", async (c) => {
    const session = sessionOf(c);
    if (!session) return signedOut(c, "/who-i-act-for");
    const out = await act(s.store, s.deps(), "who I act for", session, {});
    const tag = refusalOf(out);
    if (tag === "invalid") return signedOut(c, "/who-i-act-for");
    const email = answerOf(await act(s.store, s.deps(), "read my email", session, {}));
    const keeper = answerOf(out);
    return html(c, (
      <ReadPage title="Who I act for · Todo" h1="Who I act for" top={topOf(email)}>
        {tag ? <p id="who-said" role="status" class="text-base">{tag === "denied"
          ? "Only an assistant signed in through the connector can read who it acts for. Open your lists." : said(tag)}</p>
          : <p id="who-keeper" class="text-base">{keeper?.shownName ?? ""}{keeper?.email ? ` (${keeper.email})` : ""}</p>}
      </ReadPage>
    ));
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
    const link = { token: c.req.query("t") ?? "", email: c.req.query("e") ?? "" };
    return html(c, <AuthPage title="Join a shared list · Todo"><Join link={link} /></AuthPage>);
  });
  app.post("/join", async (c) => {
    const f = await formOf(c);
    const link = { token: str(f, "t"), email: str(f, "e") };
    const password = str(f, "password");
    if (!password) return piece(c, <Join link={link} message="Enter a password." />);
    const out = await act(s.store, s.deps(), "accept and sign up", null,
      { "invitation token": link.token, password });
    if (out.tag === "right") { signIn(c, answerOf(out)); return go(c, "/lists"); }
    const tag = refusalOf(out);
    return piece(c, tag === "passwordTooShort" ? <Join link={link} short />
      : tag === "invalid" || tag === "failedVerification" || tag === "notKnown" || tag === "expired" || tag === "alreadyResolved"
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

  /** The list a person opened last, kept for them by the render (the lists bullet; Execution Contract, a page's view
   *  state): a year, the whole site, readable by the page script that writes it as a list opens. */
  const keepOpen = (c: Context, listId: string) =>
    setCookie(c, OPEN_COOKIE, listId, { path: "/", sameSite: "Lax", maxAge: 31536000, secure: !!s.secure });

  // ---- the connector's sign-in (App permission 106; app/oauth.ts): the authorization module's router at the root,
  // mounted last so its CORS reaches its own addresses alone; the page that asks to pick (App permission 79) and the
  // person's answer, relayed as JSON to the module's POST /authorize, which checks the request again; and the connector
  // at /mcp behind the module's bearer check (app/connector.ts)
  const origin = s.origin ?? "http://localhost";
  app.post(ANSWER_PATH, (c) => relayAnswer(c, app));
  mountConnector(app, s.store, s.deps, s.origin);
  app.route("/", signInRouter({ store: s.store, deps: s.deps, origin, sessionOf,
    askToPick: async (c, { name, session, person, request }) => {
      const out = await act(s.store, s.deps(), "read my lists", session, {});
      const mine = (answerOf(out) ?? []).filter((l: ListMeta) => l.authorMark);   // the lists of which the person holds author
      return html(c, <AuthPage title="Add an AI · Todo"><Consent name={name} hidden={request} lists={mine} /></AuthPage>) as Promise<Response>;
    } }));

  // an address the app does not know answers a page in the app's look, with a way back to the lists
  app.notFound((c) => html(c, <NotFound />, 404));
  return app;
}

/** The address an emailed link opens: the link's token and email (Term link material), on the page's own origin. */
export const linkOf = (c: Context, m: Mail) => {
  const origin = new URL(c.req.url).origin;
  // an invitation's link: accept and sign up where the invite minted the invitee, accept or decline where not
  if (m.kind === "list invitation")
    return m.minted ? `${origin}/join?${new URLSearchParams({ t: m.token, e: m.email })}`
      : `${origin}/invite?${new URLSearchParams({ t: m.token })}`;
  const kind = m.kind === "sign-up link" ? "signup" : "reset";
  return `${origin}/${kind}/finish?${new URLSearchParams({ t: m.token, e: m.email })}`;
};
