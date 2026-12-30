// What a person does on the screens, found by role and by name as a person finds it; no selector, no sleep.
import { expect, type Page } from "@playwright/test";
import { mails, type Running } from "./app";
import { email, password } from "./test";

export const youMenu = (page: Page) => page.getByRole("button", { name: /^you/ });

/** Sign up from the link the app prints in place of mail; the person ends signed in on their lists. */
export async function signUp(page: Page, app: Running, who: string): Promise<string> {
  const mine = email(who);
  await page.goto(`${app.url}/signup`);
  await page.getByRole("textbox", { name: "Email" }).fill(mine);
  await page.getByRole("button", { name: "Email me a link" }).click();
  await expect(page.getByText("Check your email for a link.")).toBeVisible();
  await expect.poll(() => mails(app.log()).find((m) => m.email === mine)?.link).toBeTruthy();
  await page.goto(mails(app.log()).find((m) => m.email === mine)!.link);
  await page.getByRole("textbox", { name: "Password" }).fill(password);
  await page.getByRole("button", { name: "Save and sign in" }).click();
  await expect(page.getByRole("button", { name: "New list" })).toBeVisible();
  return mine;
}

export async function signIn(page: Page, app: Running, mine: string, pass = password) {
  await page.goto(`${app.url}/signin`);
  await page.getByRole("textbox", { name: "Email" }).fill(mine);
  await page.getByRole("textbox", { name: "Password" }).fill(pass);
  await page.getByRole("button", { name: "Sign in" }).click();
  await expect(page.getByRole("button", { name: "New list" })).toBeVisible();
}

export async function signOut(page: Page) {
  await youMenu(page).click();
  await page.getByRole("button", { name: "Sign out" }).click();
  await expect(page.getByRole("button", { name: "Sign in" })).toBeVisible();
}

/** Make a list: the app names it itself, and the new list's card is the last one. */
export async function makeList(page: Page) {
  const cards = page.getByRole("region", { name: /^List [A-Z]/ });
  const before = await cards.count();
  await page.getByRole("button", { name: "New list" }).click();
  await expect(cards).toHaveCount(before + 1);
  return cards.last();
}
