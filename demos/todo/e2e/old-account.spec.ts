// An account an earlier build wrote (unit `tests: the to-do app's screens are walked in a browser, from an old account and a new
// one`): the build live now is Fly's release v40 of 2026-12-22 17:33, the last commit of main before it, 8c146f4e6f (E2E_OLD_COMMIT
// names another, since the live build changes at each deploy). It starts from its own commit by e2e/old-build.sh, on the store
// the run holds; a person signs up on it, makes a list of two tasks, and it stops; today's build starts on the same store, and
// the person signs in and sees the list and both tasks.
import { test, expect, password } from "./test";
import { external, nextPort, startApp } from "./app";
import { makeList, signUp } from "./ui";

const commit = process.env.E2E_OLD_COMMIT ?? "8c146f4e6f";

test("an account an earlier build wrote signs in on today's build and shows its list and both tasks", async ({ page }) => {
  test.skip(!!external, "this story starts two builds of its own on the store of the run");
  test.setTimeout(240_000);
  const old = await startApp({ cmd: ["bash", "e2e/old-build.sh", commit], name: "old" });
  let mine: string;
  const tasks = ["Milk", "Eggs"];
  try {
    mine = await signUp(page, old, "olga");
    const list = await makeList(page);
    for (const t of tasks) {
      const add = list.getByRole("textbox", { name: /^New task in/ });
      await add.fill(t); await add.press("Enter");
      await expect(page.getByRole("checkbox", { name: `Complete: ${t}` })).toBeVisible();
    }
  } finally { await old.stop(); }
  const today = await startApp({ standIn: "./e2e/stand-in.ts", name: "today-after-old", port: nextPort() });
  try {
    await page.context().clearCookies();
    await page.goto(`${today.url}/signin`);
    await page.getByRole("textbox", { name: "Email" }).fill(mine);
    await page.getByRole("textbox", { name: "Password" }).fill(password);
    await page.getByRole("button", { name: "Sign in" }).click();
    await expect(page.getByRole("region", { name: /^List [A-Z]/ })).toHaveCount(1);
    for (const t of tasks) await expect(page.getByRole("checkbox", { name: `Complete: ${t}` })).toBeVisible();
  } finally { await today.stop(); }
});
