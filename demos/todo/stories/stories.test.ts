// ai-built: the stories runner (unit `proof: Shared Todo's stories proven end to end`).
// Each story in stories.json is one Job's acceptance check as people, the acts they take in order and what each then sees,
// played through the app's own rows (act) against a fresh store, on whichever build GRACE_STORE names (memory, XTDB):
// no person or password is made up inside the app, a link is the mail the test's transport keeps, and a step's words are
// data, so the runner holds no story of its own.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { act, TABLES, openAppPlace } from "../app/app.js";
import { type Deps } from "../store/runner.js";
import { type Store } from "../store/store.js";
import { end, fresh } from "../store/fixtures.js";

after(end);
let ids = 0;
const clock = Date.parse("2026-11-30T12:00:00Z");
const deps = (): Deps => ({ clock: () => new Date(clock).toISOString(), id: () => `id${++ids}` });
const file = JSON.parse(readFileSync(new URL("./stories.json", import.meta.url), "utf8"));

const ok = (o: any) => { assert.equal(o.tag, "right", JSON.stringify(o)); return o.value.answer; };
const refused = (o: any) => { assert.equal(o.tag, "left", JSON.stringify(o)); return o.value.tag; };
const dig = (row: any, path: string) => path.split(".").reduce((x: any, k) => x?.[k], row);

type Person = { session: string; actor: string; name: string };

for (const story of file.stories) {
  test(`Job ${story.job}, ${story.title}: ${story.people.join(", ")} (a story of the page's Jobs)`, async () => {
    const s: Store = fresh(); for (const t of TABLES) await s.declare(t); await openAppPlace(s, deps());
    const people = new Map<string, Person>(); const vars = new Map<string, any>(); const mails = new Map<string, any>();
    const sub = (v: any): any => typeof v === "string" && v.startsWith("$") ? vars.get(v.slice(1)) : v;
    const input = (i: any = {}) => Object.fromEntries(Object.entries(i).map(([k, v]) => [k, sub(v)]));
    for (const [n, step] of story.steps.entries()) {
      const at = `step ${n + 1} (${step.who} ${step.do})`;
      const me = people.get(step.who);
      if (step.do === "sign up") {                       // through the app's own rows, the mailed link kept by the transport
        const sent: any[] = [];
        ok(await act(s, deps(), "request sign up", null, { email: step.email }, (m: any) => sent.push(m)));
        const link = sent.pop();
        const issued = ok(await act(s, deps(), "finish sign up", null,
          { "actor id": link.actorId, "link token": link.token, email: step.email, password: `${step.name} pass phrase long`, "user name": step.name }));
        people.set(step.who, { session: issued.value.sessionTokenDigest, actor: link.actorId, name: step.name });
        continue;
      }
      if (step.do === "accept and sign up") {            // the invitation's mailed link, the invitee holding no account
        const mail = mails.get(step.link);
        const out = ok(await act(s, deps(), "accept and sign up", null,
          { "actor id": mail.actorId, "invitation token": mail.token, ...input(step.in) }));
        assert.equal(out.tag, step.answers.tag, at);
        people.set(step.who, { session: out.value.sessionTokenDigest, actor: mail.actorId, name: step.in["user name"] });
        continue;
      }
      const sent: any[] = [];
      const given = step.token ? { "invitation token": mails.get(step.token).token, ...input(step.in) } : input(step.in);
      const out = await act(s, deps(), step.do, me?.session ?? null, given, (m: any) => sent.push(m));
      if (step.refused) { assert.equal(refused(out), step.refused, at); continue; }
      const answer = ok(out);
      if (step.answers) assert.equal(answer.tag, step.answers.tag, at);
      if (step.as) vars.set(step.as, answer);
      if (step.do === "invite" && step.as) mails.set(step.as, sent[0]);
      if (step.sees) {
        const rows = step.sees.of ? answer[step.sees.of] : answer;
        const seen = rows.map((r: any) => step.sees.rows.map((p: string) => dig(r, p)));
        assert.deepEqual(seen, step.sees.equals.map((r: any[]) => r.map(sub)), at);
      }
    }
  });
}
