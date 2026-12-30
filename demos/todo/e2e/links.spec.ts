// The mailed links, opened in a browser as a person opens them (planning, 2026-12-30: written and passed on the memory store
// at grace-commons 991578af, four of four, beside the seven stories of stories.spec.ts; not yet run on XTDB).
import { test, expect, email, password } from "./test";
import { external, mails, type Running } from "./app";
import { makeList, signIn, signOut, signUp } from "./ui";
import type { Page } from "@playwright/test";

const needsMail = "this story reads the link the app prints in place of mail, and the app is not ours to read";
const fresh = "another long enough pass phrase";

/** The last link of a kind the app printed for an email. */
const linkFor = async (app: Running, who: string, kind: string) => {
  const of = () => mails(app.log()).filter((m) => m.email === who && m.kind.includes(kind));
  await expect.poll(() => of().length).toBeGreaterThan(0);
  return of().pop()!.link;
};

/** Invite someone from the list's own Sharing, and answer the link that was mailed. */
async function invite(page: Page, app: Running, guest: string) {
  const list = await makeList(page);
  await list.getByRole("button", { name: "More list actions" }).click();
  await page.getByRole("button", { name: "Share", exact: true }).click();
  await page.getByRole("textbox", { name: "Invite by email" }).fill(guest);
  await page.getByRole("button", { name: "Send invite" }).click();
  await expect(page.getByText("invited", { exact: true })).toBeVisible();
  return linkFor(app, guest, "invit");
}

test("a person sets a new password by the mailed link, and the link works once", async ({ page, app }) => {
  test.skip(!!external, needsMail);
  const mine = await signUp(page, app, "rae");
  await signOut(page);
  await page.getByRole("link", { name: "Forgot password?" }).click();
  await page.getByRole("textbox", { name: "Email" }).fill(mine);
  await page.getByRole("button", { name: "Email me a link" }).click();
  await expect(page.getByText("Check your email for a link.")).toBeVisible();
  const link = await linkFor(app, mine, "reset");
  await page.goto(link);
  await expect(page.getByText(`For ${mine}.`)).toBeVisible();
  await page.getByRole("textbox", { name: "Password" }).fill(fresh);
  await page.getByRole("button", { name: /^Save/ }).click();
  await expect(page.getByRole("button", { name: "New list" })).toBeVisible();
  await signOut(page);
  // the old password is gone and the new one stands
  await page.getByRole("textbox", { name: "Email" }).fill(mine);
  await page.getByRole("textbox", { name: "Password" }).fill(password);
  await page.getByRole("button", { name: "Sign in" }).click();
  await expect(page.getByText("Wrong email or password.")).toBeVisible();
  await signIn(page, app, mine, fresh);
  await signOut(page);
  // the link a second time changes nothing
  await page.goto(link);
  await page.getByRole("textbox", { name: "Password" }).fill("a third long enough phrase");
  await page.getByRole("button", { name: /^Save/ }).click();
  await expect(page.getByText("This link has expired.")).toBeVisible();
  await signIn(page, app, mine, fresh);
});

test("a sign-up link used twice says it has expired", async ({ page, app }) => {
  test.skip(!!external, needsMail);
  const mine = await signUp(page, app, "sam");
  await signOut(page);
  await page.goto(await linkFor(app, mine, "sign-up"));
  await page.getByRole("textbox", { name: "Password" }).fill("not mine but long enough");
  await page.getByRole("button", { name: "Save and sign in" }).click();
  await expect(page.getByText("This link has expired.")).toBeVisible();
  await signIn(page, app, mine);
});

test("a person with no account joins a list by the invitation's link", async ({ page, app }) => {
  test.skip(!!external, needsMail);
  await signUp(page, app, "ana");
  const guest = email("bo");
  const link = await invite(page, app, guest);
  await page.context().clearCookies();
  await page.goto(link);
  await expect(page.getByText(`Set a password to join, for ${guest}.`)).toBeVisible();
  await page.getByRole("textbox", { name: "Password" }).fill(password);
  await page.getByRole("button", { name: "Join" }).click();
  await expect(page.getByRole("region", { name: /^List [A-Z]/ })).toHaveCount(1);
  await signOut(page);
  await signIn(page, app, guest);
  await expect(page.getByRole("region", { name: /^List [A-Z]/ })).toHaveCount(1);
});

test("an invitation mailed before the links changed, its address still carrying the old field, opens and joins", async ({ page, app }) => {
  test.skip(!!external, needsMail);
  await signUp(page, app, "ann");
  const link = await invite(page, app, email("cy"));
  await page.context().clearCookies();
  await page.goto(`${link}&a=id77`);
  await page.getByRole("textbox", { name: "Password" }).fill(password);
  await page.getByRole("button", { name: "Join" }).click();
  await expect(page.getByRole("region", { name: /^List [A-Z]/ })).toHaveCount(1);
});
