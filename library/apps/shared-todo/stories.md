---
title: Shared Todo as an app — stories
audience: common
nav_exclude: true
---

# Shared Todo as an app: stories

Each story is one Job of [the page](./index.md#jobs), read as people and what each then sees, and its result. A story that holds says so and nothing else; a story that fails says where. The runner is `demos/todo/stories/stories.test.ts`, which plays `demos/todo/stories/stories.json` through the app's own rows on both builds (memory and XTDB); a Job whose check an earlier Job test of `demos/todo/app/app.test.ts` already plays names that test.

*Proven before code* (the atoms and bonds played with the injected clock, generated) has no generator yet for an app's stories, so no story reads it; each row says so.

| Job | Story, in the Job's own words | Before code | On the built app (memory, XTDB) |
|---|---|---|---|
| 1 | Hand out work in priority order | no generator yet | proven: app.test.ts, "Job 1, keep work in priority order" |
| 2 | Know who is on what | no generator yet | proven: app.test.ts, "Job 2, know who is on what" and "Job 2 and 7: read list answers the persons on the list" |
| 3 | Know what is done and by whom | no generator yet | proven: stories runner (Job 3) and app.test.ts, "Job 3" (two tests) |
| 4 | Keep it the author's list | no generator yet | proven: app.test.ts, "Job 4, keep it the author's list" and the runner's last step of Job 7 |
| 5 | See my lists | no generator yet | proven: app.test.ts, "Job 5, see my lists" and "Job 5, the open count" |
| 6 | Join, come back and leave | no generator yet | proven for sign up, sign in and reset: app.test.ts, "Job 6" (three tests); sign in with a provider and leaving: not built yet (`build: the live app takes social sign-in and your account`) |
| 7 | Share a list | no generator yet | proven: stories runner (Job 7: invite, accept by the mailed link, read the list, claim, check off, a member's author action refused) and app.test.ts, "Job 7" (three tests); live on staging and todo.gracecommons.dev 2026-12-14 |
| 8 | Know what is due | no generator yet | not built yet (`build: the live app takes due dates and the completed view`) |
| 9 | Mark what matters to me | no generator yet | not built yet (the same build) |
| 10 | Move a task to another list | no generator yet | not built yet (the same build) |
| 11 | See what was done | no generator yet | not built yet (the same build) |
| 12 | Let an agent help | no generator yet | not built yet (`build: the live app takes AI members`) |

Six Jobs hold in full on the built app, on both builds (1 to 5 and 7), Job 6 holds in part, and five are not built (8 to 12). None failed. The page's Jobs do not yet link here: that link is a change to the page, which takes a round, so it waits for the page's next one.
