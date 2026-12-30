// Six stories of the to-do app's screens, walked in a browser against the build that is deployed (unit `tests: the to-do app's
// screens are walked in a browser, from an old account and a new one`): the app started as the Dockerfile starts it, on the
// XTDB the run holds, or at E2E_URL (staging) where that is set. What is clicked is found by role and by name.
import { test, expect, email, password } from "./test";
import { external } from "./app";
import { makeList, signIn, signOut, signUp, youMenu } from "./ui";

const needsMail = "this story reads the link the app prints in place of mail, and the app is not ours to read";
const needsStandIn = "this story answers as a provider, and the deployed app talks to the real one";

/** The person a story is for: made by the sign-up link on a build of our own, the account that stands on staging. */
async function aPerson(page: any, app: any) {
  if (external) {
    const mine = process.env.E2E_EMAIL!, pass = process.env.E2E_PASSWORD!;
    if (!mine || !pass) throw new Error("E2E_EMAIL and E2E_PASSWORD name the account that stands on staging");
    await signIn(page, app, mine, pass);
    return mine;
  }
  return signUp(page, app, "ann");
}

test("a person signs up by the link in the mail", async ({ page, app }) => {
  test.skip(!!external, needsMail);
  const mine = email("bea");
  await page.goto(`${app.url}/signup`);
  await page.getByRole("textbox", { name: "Email" }).fill(mine);
  await page.getByRole("button", { name: "Email me a link" }).click();
  await expect(page.getByText("Check your email for a link.")).toBeVisible();
  await expect.poll(() => app.log()).toContain(mine);
  const link = app.log().split("\n").find((l) => l.includes(`[mail to ${mine}]`))!.split(": ").pop()!;
  await page.goto(link);
  await expect(page.getByText(`For ${mine}.`)).toBeVisible();
  await page.getByRole("textbox", { name: "Password" }).fill(password);
  await page.getByRole("button", { name: "Save and sign in" }).click();
  await expect(page).toHaveURL(/\/lists$/);
  await expect(page.getByRole("button", { name: "New list" })).toBeVisible();
  await youMenu(page).click();
  await expect(page.getByText(mine, { exact: true })).toBeVisible();
});

test("a person signs in by email and password", async ({ page, app }) => {
  const mine = await aPerson(page, app);
  await signOut(page);
  const pass = external ? process.env.E2E_PASSWORD! : password;
  await signIn(page, app, mine, pass);
  await expect(page).toHaveURL(/\/lists$/);
  // a wrong password is said beside the form and signs no one in
  await signOut(page);
  await page.getByRole("textbox", { name: "Email" }).fill(mine);
  await page.getByRole("textbox", { name: "Password" }).fill("not the password at all");
  await page.getByRole("button", { name: "Sign in" }).click();
  await expect(page.getByText("Wrong email or password.")).toBeVisible();
  await expect(page.getByRole("button", { name: "New list" })).toHaveCount(0);
});

for (const [provider, shown, who] of [["github", "GitHub", "pat.github@example.com"], ["google", "Google", "gina.google@example.com"]] as const) {
  test(`a person signs in on ${shown}'s way back`, async ({ page, app }) => {
    test.skip(!!external, needsStandIn);
    // the provider's own page is not opened: the app's answer to the click names it, and the way back the provider gives after a
    // person agrees takes its place, the app's cookie and `state` as they stand; no other address off this machine is reached
    await page.route((url) => url.hostname !== "localhost", (route) => route.abort());
    await page.route(`**/auth/${provider}`, async (route) => {
      const sent = await route.fetch({ maxRedirects: 0 });
      const asked = new URL(sent.headers().location);
      const back = new URL(asked.searchParams.get("redirect_uri")!);
      back.searchParams.set("code", "e2e-code"); back.searchParams.set("state", asked.searchParams.get("state")!);
      await route.fulfill({ response: sent, headers: { ...sent.headers(), location: back.toString() } });
    });
    await page.goto(`${app.url}/signin`);
    await page.getByRole("link", { name: `Continue with ${shown}` }).click();
    await expect(page).toHaveURL(/\/lists$/);
    await expect(page.getByRole("button", { name: "New list" })).toBeVisible();
    await youMenu(page).click();
    await expect(page.getByText(who, { exact: true })).toBeVisible();
  });
}

test("a person makes a list", async ({ page, app }) => {
  await aPerson(page, app);
  const list = await makeList(page);
  await expect(list).toBeVisible();
  await page.reload();
  await expect(page.getByRole("region", { name: /^List [A-Z]/ }).last()).toBeVisible();
});

test("a person adds a task and completes it", async ({ page, app }) => {
  await aPerson(page, app);
  const list = await makeList(page);
  const task = `Milk ${Date.now().toString(36)}`;
  const add = list.getByRole("textbox", { name: /^New task in/ });
  await add.fill(task);
  await add.press("Enter");
  const check = page.getByRole("checkbox", { name: `Complete: ${task}` });
  await expect(check).toBeVisible();
  await check.click();
  await expect(page.getByRole("checkbox", { name: `Reopen: ${task}` })).toBeChecked();
  await page.reload();
  await expect(page.getByRole("checkbox", { name: `Reopen: ${task}` })).toBeChecked();
});

test("a person signs out, and the lists page asks for a sign in again", async ({ page, app }) => {
  await aPerson(page, app);
  await signOut(page);
  await expect(page).toHaveURL(/\/signin$/);
  await page.goto(`${app.url}/lists`);
  await expect(page.getByRole("button", { name: "Sign in" })).toBeVisible();
  await expect(page.getByRole("button", { name: "New list" })).toHaveCount(0);
});
