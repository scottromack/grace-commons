#!/usr/bin/env python3
"""Tests for tools/grace/gen_tests.py and gen_cases.py, read on Task's own rules: two tests for each guard, every
guard in a form the generator reads, the boundary witness for a bound, the stop for a condition in no form; one
test for each world of each case-table row, the database's rows listed as the runtime's, and the stops for a Case
clause in no form and for a row the guards answer otherwise; one property test for each Check, and the stop for
a Check in no form. Then List's (build: List lowers by form): an OR guard's two firing worlds and its boundary,
an answer member that is no refusal, a union member with its fields, a value that is no string, the key minted
twice, and the read the service takes named from the record. Then Reaction's (unit `atom: Reaction, near zero prose by
the template, and its tests printed from its table of runs`): the tests printed from the page's tables of runs, each
form of a cell, and the stop for a cell in no form.

    python3 tools/grace/test_gen_tests.py
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import gen_tests as GT  # noqa: E402
import gen_cases as GC  # noqa: E402
import gen_checks as GK  # noqa: E402
import group as G  # noqa: E402
import resolve as R  # noqa: E402

import built_page  # noqa: E402
PAGE = built_page.page("task")  # Task as its demo was built from it, the pin task.sdd names
LIST = ROOT / "library" / "atoms" / "list.idd"


def pretest(page: Path = PAGE) -> dict:
    p = subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(page)],
                       capture_output=True, text=True, check=True)
    return json.loads(p.stdout)


def list_checks() -> list[str]:
    """List's forms: six checks, each one a form Task's page does not use."""
    src, stops = GT.gen(LIST, pretest(LIST))
    fails = []
    # List's tests are named in plain words (unit `tests: two of the to-do app's actions, given, when and then from its page`):
    # a guard's test carries its rule's label in a comment, a Check's test says what an auditor finds
    k = src.count('then an auditor finds')
    n = len(re.findall(r"\n  // Operation \d+, (?:fires|does not fire)", src))
    c = src.count('\ntest("given ') - n - k - src.count("\n  // Execution Contract Input 3, ")
    if stops or (n, c, k) != (15, 12, 6):
        fails.append(f"List: stops {stops}, {n} guard, {c} case-row, {k} property tests, not 15, 12, 6")
    for want, why in (
            ('"given the name exceeds the string cap, when Make List is called, then it answers invalid-name"',
             "an OR guard's second firing world"),
            (f'makeList(rt, inj, "{"x" * 1024}", "a author")', "an OR guard's boundary, both disjuncts false"),
            ('assert.equal(r.value.answer, "ok");', "[Ok], an answer member that is no refusal"),
            ('assert.deepEqual(r.value.answer, { tag: "found", value: { name: me.name, author: me.author } });',
             "[Found], its name and author"),
            ('assert.deepEqual(r.value.answer, { tag: "none" });', "[None], a union member"),
            ("readList(rt, inj, (7 as any))", "a list id that is no string"),
            ("h.creates", "Check 1.2, the key minted twice"),
            ('allocatedListId: "l4", lists: [', "the read named from the record"),
            ('"given the list id exceeds the string cap, when Rename List is called, then it answers invalid-request"',
             "the seam's guard (Input 1 to 3): a malformed list id, a malformed name, a list id over the cap")):
        if want not in src:
            fails.append(f"List: missing {why}: {want}")
    if src.count("\n  // Execution Contract Input 3, ") != 10:
        fails.append("List: the seam's guard has not 10 tests (Make 2+1, Rename 3+1, Delete 2+1)")
    if any(g.get("seam") for a in G.group(PAGE, pretest()).values() for g in a["guard"]):
        fails.append("Task took a seam guard, though no refuses line of it names invalid-request")
    return fails


def app_tests() -> list[str]:
    """The to-do app's tests, one for each row of the tables of runs under its Example section (units `tests: two of the
    to-do app's actions, given, when and then from its page`, `tests: the rest of a list's and a task's actions, given,
    when and then from the page` and `tests: sharing, claims, due days and reactions, given, when and then from the page`): each row a test named in plain words, a row in a form the generator does not read
    stopping it at that row."""
    import tempfile
    fails = []
    page = ROOT / "library" / "apps" / "shared-todo" / "index.md"
    src, stops = GT.gen_app(page)
    rows = len([r for r in re.findall(r"^\| .* \| .* \| .* \| .* \|$", page.read_text(encoding="utf-8").split("## Example", 1)[1].split("\n## ", 1)[0], re.M)
                if not r.startswith("| Before |")])
    if stops or src.count("\ntest(") != rows:
        fails.append(f"the app: stops {stops}, {src.count(chr(10) + 'test(')} tests, not one for each of the {rows} rows of runs")
    for want, why in (
            ('then it answers the new task\'s id and home reads 1 milk"', "add task's first run"),
            ('when no one calls complete on home with milk, then it answers invalid and nothing changes', "a call with no session"),
            ('await w.holds("home", ["milk", "eggs"]);', "what stands before, each task by its words"),
            ('assert.equal(w.refused(out), "notPending");', "an answer that is a refusal, in the page's own tag"),
            ('assert.deepEqual(await w.everything(), before);', "`unchanged`, the whole store as it was"),
            ('"x".repeat(1025)', "a description one over the cap, the cap read from Task's page"),
            ('"x".repeat(1025)', "a name one over the cap, the cap read from List's page"),
            ('assert.equal(w.ok(out), 3);', "the place a move answers"),
            ('assert.deepEqual(w.shapeLists(w.ok(out)), ["home (by ana, 2 pending)"]);', "the lists a read answers, each by its name, author and count"),
            ('await w.takesOut("eggs");', "a task removed before the call"),
            ('await w.gone("home");', "a list that is gone"),
            ('await w.authors("ana", "home");', "the two scopes a list's maker holds"),
            ('place: 2, words: "eggs", note: null, doneBy: null', "a task as read, its place first"),
            ('await w.invites("bo", "home");', "a person invited before the call"),
            ('await w.takes("milk", "bo");', "a task held by a person"),
            ('await w.dueOn("milk", "2026-12-01");', "a task with a due day"),
            ('await w.reacts("milk", "bo", "heart");', "a task carrying an emoji"),
            ('w.at("2026-12-09T23:30:00Z");', "the clock set before the call"),
            ('await w.invitationsOf("ana", "home")', "the invitations a person then reads"),
            ('await w.claimsOf("home", "milk")', "the claims a task then has"),
            ('w.inv("bo", "home").token', "an invitation's link, as the mail carried it"),
            ('due: "2026-12-12", mark: null', "a task with a due day, its mark read"),
            ('await w.asks("dee", "sign-up link");', "a person who asked to sign up"),
            ('await w.invites("dee", "home", false);', "a person invited by email who holds no account"),
            ('await w.resetsTo("ana", "a new pass phrase long");', "a password reset by the mailed link"),
            ('await w.deletes("ana");', "an account deleted before the call"),
            ('await w.providerPerson("dee", "google", "g-1");', "a person a provider signed up"),
            ('await w.makesAgent("ana", "bot");', "an agent made before the call"),
            ('await w.keys("bot");', "an agent that holds a key"),
            ('await w.called("ana", "make agent", { "user name": "bot", "request key": "k1" });', "a call the person made before the Run, with its request key"),
            ('await w.called("ana", "invite", { "list id": w.list("home"), email: "bo@example.org", "request key": "k1" });', "a call of invite made before, the list by its name"),
            ('assert.deepEqual(w.ok(out), w.first);', "an Answer that is the first call's"),
            ('w.link("dee", "sign-up link").token', "a link token, as the mail carried it"),
            ('"\\u{1F600}".repeat(14)', "a password of emoji, counted in code points"),
            ('"a".repeat(254) + "@example.org"', "an email one over the cap, the cap read from Profile's page"),
            ('"x".repeat(65)', "a user name one over the cap, the cap read from Profile's page"),
            ('await w.took(String(input.email).trim().toLowerCase().split("@")[0], String(input.email).trim().toLowerCase(), input.password, issued);', "a session an answer carries, kept for the person"),
            ('assert.deepEqual(sent.map((m) => [m.kind, m.email]), [["sign-up link", "dee@example.org"]]);', "the one mail a call handed the transport"),
            ('assert.equal(sent.length, 0);', "no mail"),
            ('await w.canSignIn("dee", "dee pass phrase long");', "a person who can sign in"),
            ('await w.cannotSignIn("ana", "ana pass phrase long");', "a person who cannot sign in"),
            ('await w.ended("ana");', "the sessions a call ended"),
            ('await w.stands("bo");', "the sessions a call left standing"),
            ('await w.holdsSession("dee");', "the session an answer carries"),
            ('await w.emailReads("dee", "dee@example.org");', "the email a person then reads"),
            ('await w.accountGone("ana");', "an account that is gone"),
            ('assert.equal(await w.marked("ana", "home"), true);', "the mark author read my lists carries on a list, where the reader is its author"),
            ('assert.equal(await w.marked("bo", "home"), false);', "the same mark, absent where the reader is not"),
            ('await w.deletionRecordStands("ana");', "a deletion record that stands, read by Deletion Record's own read"),
            ('assert.equal(await w.credentials("dee", "google"), 1);', "the credentials of a provider a person holds"),
            ('assert.deepEqual(await w.agentsOf("ana"), ["bot (no key, no lists)"]);', "the agents a person reads, each by its name, key and lists"),
            ('assert.equal(await w.opens("bot", w.agents.get("bot")!.keys.at(-1)!), true);', "a key that opens a session"),
            ('const opened = await openAgentSession(w.s, w.deps(), w.agents.get("bot")!.keys.at(-1)!);', "the connector's sign in by a key"),
            ('assert.equal(out.value.value?.tag, "exhausted");', "a refusal that carries its failure"),
            ('w.deleted.add("ana");', "a person who has left"),
            ('{ // row 2: no session: accept and sign up(bo\'s link to home, bo\'s password, "bo")', "a job's story: one block for each row, one store; a person signs up on the way"),
            ('(m) => { sent.push(m); w.mails.push(m); }', "a story's call of invite handing its mail to the stand"),
            ('await w.keeps("bo", "home");', "the link an invite of a story leaves for a later row"),
            (' (the story of Job 7, Share a list)", async', "a story's test, named given, when and then, and the job"),
            ("{ // row 3: the connector: agent sign in(claude's key)", "the connector's row in a story, the agent opened by its latest key"),
            ("assert.equal(t.completedByShownName, this.shown(t.completedBy.value));", "a task read by an agent held to the agent's shown name, for its keeper's")):
        if want not in src:
            fails.append(f"the app: missing {why}: {want}")
    for t in re.findall(r'^test\((".*?"), async', src, re.M):
        if not t.startswith('"given ') or re.search(r"(?:Operation|Check|Key|App) \d|case row|\bfires\b", t):
            fails.append(f"the app: a name that is no given, when, then, or carries a label: {t[:80]}")
    text = page.read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as d:
        for old, new, why in (
                ("| ana has the list home | ana: add task(home, \" \") |", "| ana has the list home; home hums a tune | ana: add task(home, \" \") |", "a fact in no form"),
                ("| ana has the list home | no session: add task(home, \"milk\") | invalid |", "| ana has the list home | ana: add task(home, \"milk\") | a fine thing |", "an answer in no form"),
                ("| ana: complete(home, milk) | ok | home reads: 1 milk (done by ana), 2 eggs |", "| ana: complete(home, milk) | ok | home shows: 1 milk |", "an After in no form"),
                ("| ana: complete(home, milk) | ok | home reads: 1 milk (done by ana), 2 eggs |", "| ana: complete(home, milk) | ok | home reads: milk (done by ana) |", "a task read with no place"),
                ("| ana: read my lists() | the lists: home (by ana, 2 pending) |", "| ana: read my lists() | the lists: home (by ana) |", "a list read with no count"),
                ("ana's lists read: none; home is gone", "ana's lists read: none; home is nowhere", "an After fact in no form"),
                ("| bo: accept(bo's link to home) |", "| bo: accept(bo's mail to home) |", "an invitation's link in no form"),
                ("milk is held by bo;", "milk is held;", "a claim in no form"),
                ("milk is due 2026-12-01;", "milk is due soon;", "a due day in no form"),
                ("home's milk claims read: ana active", "home's milk claims: ana active", "a claims fact in no form"),
                ("(held by ana), 2 eggs; home's milk", "(held ana), 2 eggs; home's milk", "a mark of a task in no form"),
                ("| dee asked to sign up | no session: finish sign up(dee's sign-up link,", "| dee begged to sign up | no session: finish sign up(dee's sign-up link,", "a person's ask in no form"),
                ("dee's password, \"Dee\") | a session |", "dee's password, \"Dee\") | a cookie |", "a session answer in no form"),
                ("dee can sign in with dee's password; dee's email reads", "dee can sign in with her password; dee's email reads", "a password in no form"),
                ("finish sign up(dee's sign-up link, \"eve@example.org\"", "finish sign up(dee's welcome link, \"eve@example.org\"", "a link token in no form"),
                ("| ana: delete account() | ok | ana's account is gone; home is gone; ana's deletion record stands |", "| ana: delete account() | ok | ana's account is over; home is gone; ana's deletion record stands |", "an account fact in no form"),
                ("home is gone; ana's deletion record stands |", "home is gone; ana's deletion record is kept |", "a deletion record fact in no form"),
                ("| ana's lists mark home as authored |", "| ana's lists mark home as hers |", "a mark of authorship in no form"),
                ("| ana made the agent bot | ana: issue agent key(bot) | the bearer key | bot's key opens a session;", "| ana made bot an agent | ana: issue agent key(bot) | the bearer key | bot's key opens a session;", "an agent's making in no form"),
                ("bot's key opens a session; ana's agents read: bot (key, no lists)", "bot's key works; ana's agents read: bot (key, no lists)", "an agent's key fact in no form"),
                ("a sign-up link was mailed to dee@example.org |", "a sign-up link was sent to dee@example.org |", "a mail in no form"),
                ("| the connector: agent sign in(bot's key) |", "| the connector: agent sign in(bot's lock) |", "a key in no form"),
                ("The runs of complete,", "The runs of finish,", "a table of an action the Actions table has not"),
                ("| | bo: read my lists() |", "| ana has the list work | bo: read my lists() |", "a story row after the first with a Before of its own"),
                ("| | bo: take(home, milk) |", "| | bo: snatch(home, milk) |", "a story row of an action the Actions table has not"),
                ("| ana has the list home; home holds milk | ana: invite(home, \"bo@example.org\") |",
                 "| ana has the list home; home holds milk | ana: invite(home, \"bo@elsewhere.net\") |", "an invite of a story to an email no person's"),
                ("| | bo: read list(home) |", "| | cy: read list(home) |", "a story row by a person no row has made"),
                ("| | the connector: agent sign in(claude's key) |", "| | the connector: agent sign in(claude's lock) |", "a story's connector row with a key in no form"),
                ("| | the connector: agent sign in(claude's key) |", "| | claude: agent sign in(claude's key) |", "a story's agent sign in by one who is no connector"),
                ("The story of Job 7,", "The tale of Job 7,", "a story with no lead-in of its own")):
            p = Path(d) / "shared-todo" / "index.md"
            p.parent.mkdir(exist_ok=True)
            if old not in text:
                fails.append(f"the app: the page no longer holds the row the stop test plants a fault in ({why})")
                continue
            p.write_text(text.replace(old, new, 1), encoding="utf-8")
            _, st = GT.gen_app(p)
            if not st:
                fails.append(f"the app: {why} did not stop the generation")
    # unit `app: a repeat after a lost answer makes no second list, agent or invitation`: a call made before the Run (`<person>
    # called <action>(<inputs>)`) and the Answer that is the first call's stop at their rows where the page does not give them
    acts = {"make agent": ["user name", "request key"], "invite": ["list id", "email", "request key"]}
    for why, f in (("a call of an action the Actions table does not name", lambda: GT.app_before('ana called snatch("x")', acts)),
                   ("a call whose input is in no form", lambda: GT.app_before('ana called make agent(bot, k1)', acts)),
                   ("more inputs than the action's row names", lambda: GT.app_before('ana called make agent("a", "b", "c")', acts)),
                   ("the first call's, where Before names no call", lambda: GT.app_step("make agent", ["ana is signed in"], 'ana: make agent("bot", "k1")', "the first call's", "unchanged", acts["make agent"], {}))):
        try:
            f()
            fails.append(f"the app: {why} did not stop the generation")
        except GT.Stop:
            pass
    return fails


def atom_runs_tests() -> list[str]:
    """An atom's tests, one for each row of the tables of runs under its Example section (unit `atom: Reaction, near zero
    prose by the template, and its tests printed from its table of runs`): Reaction's page prints the file the demo holds,
    each row a test named in plain words, and a cell in no form stops the generation at its row."""
    import tempfile
    fails = []
    page = ROOT / "library" / "atoms" / "reaction.idd"
    src, stops = GT.gen_atom_runs(page)
    held = (ROOT / "demos" / "todo" / "reaction" / "reaction.test.ts").read_text(encoding="utf-8")
    if stops:
        fails.append(f"reaction: stops {stops}")
    if src != held:
        fails.append("reaction: the page prints another file than demos/todo/reaction/reaction.test.ts holds")
    for want, why in (
            ('const out = await w.call("lookUp", ["ana", "post-41"]);', "an action of two words by its camel-case name"),
            ('await World.make({ reactionSet: ["like", "love", "angry"], itemCap: 1 });', "two settings of a lead-in, a list and a number"),
            ('personCap: 1000000', "a number written with commas"),
            ('"x".repeat(1025)', "a string one over the cap, the cap read from the page"),
            ('{ reactionName: "angry", tally: 1 }', "an answer's element, the fields from the signature"),
            ('firstReactedInstant: "2026-12-01T00:00:00Z"', "a date, that day's midnight, UTC"),
            ('firstReactedInstant: NOW', "now, the clock reading of the call"),
            ('assert.deepEqual(await w.state(), before);', "`unchanged`, the records and the commits as they were")):
        if want not in src:
            fails.append(f"reaction: missing {why}: {want}")
    for t in re.findall(r'^test\((".*?"), async', src, re.M):
        if not t.startswith('"given ') or re.search(r"(?:Operation|Check|Key) \d|case row|\bfires\b", t):
            fails.append(f"reaction: a name that is no given, when, then, or carries a label: {t[:80]}")
    text = page.read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as d:
        for old, new, why in (
                ("| none | `react(\"ana\", \"post-41\", \"like\")` | ok | (ana, post-41, like, now, held) |",
                 "| none | `react(\"ana\", \"post-41\", \"like\")` | ok | (ana, post-41, like, now) |", "a record with a field short"),
                ("| (ana, post-41, like, 2026-12-01, held) | `react(\"ana\", \"post-41\", \"like\")` | ok | unchanged |",
                 "| (ana, post-41, like, 2026-12-01, kept) | `react(\"ana\", \"post-41\", \"like\")` | ok | unchanged |", "a status no value set holds"),
                ("| (ana, post-41, like, 2026-12-01, held) | `react(\"ana\", \"post-41\", \"like\")` | ok | unchanged |",
                 "| (ana, post-41, like, last week, held) | `react(\"ana\", \"post-41\", \"like\")` | ok | unchanged |", "an instant in no form"),
                ("| none | `react(\"ana\", \"post-41\", \"wow\")` | invalid-reaction-name | unchanged |",
                 "| none | `react(\"ana\", \"post-41\", \"wow\")` | a fine thing | unchanged |", "an Answer in no form"),
                ("| (ana, post-41, like, 2026-12-01, held) | `count(\"\")` |", "| (ana, post-41, like, 2026-12-01, held) | `tally(\"\")` |", "a Run in no form"),
                ("| none | `react(\"ana\", \"   \", \"like\")` |", "| none | `react(\"ana\", \"   \")` |", "an input short"),
                ("| `count(\"post-41\")` | (angry, 1); (like, 2) |", "| `count(\"post-41\")` | angry 1, like 2 |", "an element of two fields in the old form, its values joined by a space"),
                ("| `count(\"post-41\")` | (angry, 1); (like, 2) |", "| `count(\"post-41\")` | (angry, 1, 2); (like, 2) |", "an element with a value too many"),
                ("| `count(\"post-41\")` | (angry, 1); (like, 2) |", "| `count(\"post-41\")` | (angry, 1), (like, 2) |", "elements of two fields joined by a comma"),
                ("| `look_up(\"ana\", \"post-41\")` | angry, love |", "| `look_up(\"ana\", \"post-41\")` | angry love |", "an element of one field with a space in it"),
                ("The runs of react, with reaction set like, love, angry; item cap 3:", "The runs of react, with colour set blue; item cap 3:", "a setting in no form")):
            p = Path(d) / "reaction.idd"
            if old not in text:
                fails.append(f"reaction: the page no longer holds the row the stop test plants a fault in ({why})")
                continue
            p.write_text(text.replace(old, new, 1), encoding="utf-8")
            _, st = GT.gen_atom_runs(p)
            if not st:
                fails.append(f"reaction: {why} did not stop the generation")
    return fails


def atom_hosted_runs_tests() -> list[str]:
    """An atom whose records are named once above its tables (unit `atom: Capability, near zero prose by the template, and
    its tests printed from its table of runs`): Capability's page prints the file the demo holds, the forms a cell takes
    print as they should, a table of an action the service does not hold is named at the file's head and not printed, and
    a cell in no form stops the generation at its row."""
    import tempfile
    fails = []
    page = ROOT / "library" / "atoms" / "capability.idd"
    out = ROOT / "demos" / "todo" / "capability"
    src, stops = GT.gen_atom_runs(page, out)
    held = (out / "capability.test.ts").read_text(encoding="utf-8")
    if stops:
        fails.append(f"capability: stops {stops}")
    if src != held:
        fails.append("capability: the page prints another file than demos/todo/capability/capability.test.ts holds")
    for want, why in (
            ("// Not built, so not printed: revoke (", "the tables of an action the service does not hold, named at the head"),
            ('w.call("allocate", ["recovery_svc_r01", "reset-password::acct_a9931", 1, 3600])', "an input that is a bare number"),
            ('w.call("allocate", ["a1", "challenge-1", undefined, undefined])', "`omitted`"),
            ("expiresAt: at(+3600)", "an instant a span from now"),
            ("redeemedAt: null", "a field that carries nothing"),
            ('tokenDigest: "the digest of the new capability token"', "the digest of the token the host supplies"),
            ('tokenDigest: digestOf("x".repeat(1025))', "the digest of an input that is a string over the cap"),
            ('{ tag: "allocated", value: { capabilityToken: "the new capability token", capabilityId: "the new capability id" } }',
             "an answer written as the signature writes it"),
            ('value: { tag: "exhausted" } }', "a redemption failure, a member of the value set the signature names"),
            ('{ capabilityToken: "cap_tok_c9d2", capabilityId: "cap_01" }', "a filter naming two fields"),
            ('{ capabilityId: ["cap_01", "cap_02"] }', "a filter naming two values for one field"),
            ("effectiveStatus: \"expired\"", "an element that reads an effective status"),
            ("/does not start/", "`the instance does not start`"),
            ("defaultCapabilityLifespan: 31536001", "a setting with commas in its number"),
            ('defaultCapabilityLifespan: "no-expiry"', "a setting that is a quoted string"),
            ("capOnTheWindowLength: 100", "a setting a Capability requirement says a deployment MAY declare, worded `declare a`"),
            ('"x\\udc00"', "an ill-formed string")):
        if want not in src:
            fails.append(f"capability: missing {why}: {want}")
    text = page.read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as d:
        for old, new, why in (
                ("| none | `allocate(\"a1\", \"challenge-1\", omitted, 3600)` | allocated(the new capability token, the new capability id) | cap_new with allocator reference a1, scope challenge-1 |",
                 "| none | `allocate(\"a1\", \"challenge-1\", omitted, 3600)` | allocated(the new capability token, the new capability id) | cap_made with allocator reference a1 |", "a record no table names"),
                ("| cap_01 | `redeem(\"cap_tok_forged\")` |", "| cap_01 with colour red | `redeem(\"cap_tok_forged\")` |", "a field no table names"),
                ("| cap_01 | `read(a filter naming capability id \"\")` |", "| cap_01 | `read(a filter naming nothing at all)` |", "a filter in no form"),
                ("| none | `allocate(\"a1\", \"s\", 1, \"never\")` | invalid-request |", "| none | `allocate(\"a1\", \"s\", 1, \"never\")` | refused(the lifespan) |", "an Answer the signature does not give"),
                ("| cap_01 | `redeem(\"cap_tok_7f3a\")` | redeemed(reset-password::acct_a9931, recovery_svc_r01) |", "| cap_01 | `redeem(\"cap_tok_7f3a\")` | redeemed(reset-password::acct_a9931) |", "an Answer with a value short"),
                ("| cap_01 | `redeem(\"cap_tok_7f3a\")` | redeemed(reset-password::acct_a9931, recovery_svc_r01) |", "| cap_01 | `redeem(\"cap_tok_7f3a\")` | invalid(spent) |", "a redemption failure no value set holds"),
                ("| cap_01 | `redeem(\"cap_tok_7f3a\")` | redeemed(reset-password::acct_a9931, recovery_svc_r01) |", "| cap_01 | `redeem(\"cap_tok_7f3a\", \"extra\")` | redeemed(reset-password::acct_a9931, recovery_svc_r01) |", "an input too many"),
                ("| `read(a filter naming no field)` | cap_02 reads redeemed; cap_03 reads allocated; cap_01 reads expired |",
                 "| `read(a filter naming no field)` | cap_99 reads redeemed |", "a capability of an Answer that Before does not hold"),
                ("The runs of allocate, with default capability lifespan 600:", "The runs of allocate, with colour set blue:", "a setting in no form")):
            p = Path(d) / "capability.idd"
            if old not in text:
                fails.append(f"capability: the page no longer holds the row the stop test plants a fault in ({why})")
                continue
            p.write_text(text.replace(old, new, 1), encoding="utf-8")
            _, st = GT.gen_atom_runs(p, out)
            if not st:
                fails.append(f"capability: {why} did not stop the generation")
    return fails


def atom_kinded_runs_tests() -> list[str]:
    """An atom that keeps two kinds of record (unit `atom: Delegation, near zero prose by the template, and its tests
    printed from its table of runs`): Delegation's page prints the file the demo holds, the forms a cell takes print as
    they should, the tables of the actions the service does not hold are named at the file's head and not printed, and a
    cell in no form stops the generation at its row."""
    import tempfile
    fails = []
    page = ROOT / "library" / "atoms" / "delegation.idd"
    out = ROOT / "demos" / "todo" / "delegation"
    src, stops = GT.gen_atom_runs(page, out)
    held = (out / "delegation.test.ts").read_text(encoding="utf-8")
    if stops:
        fails.append(f"delegation: stops {stops}")
    if src != held:
        fails.append("delegation: the page prints another file than demos/todo/delegation/delegation.test.ts holds")
    for want, why in (
            ("// Not built, so not printed: revoke (", "the tables of an action the service does not hold, named at the head"),
            ('w.rec("delegation", ["dlg_01", "a1", "cred_c31", "read-write", at(-7200), "granted", null])', "a record as its kind and its values"),
            ('w.rec("token", ["cap_07", "dlg_01"])', "a record of the other kind"),
            ('"the new delegation id"', "the id the host supplies"),
            ('assert.equal(out.value.answer, "added");', "an answer that is a word with no fields"),
            ('{ tag: "valid", value: { delegationId: "dlg_01"', "an answer written as the signature writes it"),
            ('{ tag: "invalid", value: { tag: "notKnown" } }', "a token failure, a member of the value set the signature names"),
            ('w.call("addToken", ["dlg_01", undefined])', "`omitted`"),
            ("scopeSet: [\"read\", \"read-write\"]", "a setting that is a list of words"),
            ('"x\\udc00"', "an ill-formed string")):
        if want not in src:
            fails.append(f"delegation: missing {why}: {want}")
    text = page.read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as d:
        for old, new, why in (
                ("| delegation (dlg_01, a1, cred_c31, read-write, now - 7200 seconds, granted, none) | `add_token(\"dlg_01\", \"cap_07\")` | added |",
                 "| deleg (dlg_01, a1, cred_c31, read-write, now - 7200 seconds, granted, none) | `add_token(\"dlg_01\", \"cap_07\")` | added |", "a record of no kind the store holds"),
                ("| delegation (dlg_01, a1, cred_c31, read-write, now - 7200 seconds, granted, none) | `add_token(\"dlg_01\", \"cap_07\")` | added |",
                 "| dlg_01 | `add_token(\"dlg_01\", \"cap_07\")` | added |", "a record in no form"),
                ("| `add_token(\"dlg_01\", \"cap_07\")` | added |", "| `add_token(\"dlg_01\", \"cap_07\")` | refused |", "a word the signature does not give"),
                ("| `validate_token(\"cap_08\")` | invalid(revoked) |", "| `validate_token(\"cap_08\")` | invalid(spent) |", "a token failure no value set holds"),
                ("| `validate_token(\"cap_07\")` | valid(dlg_01, a1, cred_c31, read-write) |", "| `validate_token(\"cap_07\")` | valid(dlg_01, a1) |", "an Answer with a value short"),
                ("The runs of grant, with no setting:", "The runs of grant, with colour set blue:", "a setting in no form")):
            p = Path(d) / "delegation.idd"
            if old not in text:
                fails.append(f"delegation: the page no longer holds the row the stop test plants a fault in ({why})")
                continue
            p.write_text(text.replace(old, new, 1), encoding="utf-8")
            _, st = GT.gen_atom_runs(p, out)
            if not st:
                fails.append(f"delegation: {why} did not stop the generation")
    return fails


def atom_one_table_runs_tests() -> list[str]:
    """An atom whose one table has the host allocate the id of its record (unit `atom: Calendar Time, near zero prose by
    the template, and its tests printed from its table of runs`): Calendar Time's page prints the file the demo holds, the
    forms its cells take print as they should (an instant whole in UTC, an answer of two fields, a setting that is a
    record, the table of two columns of a call that reads and writes no place), and a cell in no form stops the
    generation at its row."""
    import tempfile
    fails = []
    page = ROOT / "library" / "atoms" / "calendar-time.idd"
    out = ROOT / "demos" / "todo" / "calendar-time"
    src, stops = GT.gen_atom_runs(page, out)
    held = (out / "calendar-time.test.ts").read_text(encoding="utf-8")
    if stops:
        fails.append(f"calendar time: stops {stops}")
    if src != held:
        fails.append("calendar time: the page prints another file than demos/todo/calendar-time/calendar-time.test.ts holds")
    for want, why in (
            ("// Not built, so not printed: resolve (", "the tables of an action the service does not hold, named at the head"),
            ("const tables: Record<string, any> = {};", "no second table beside the one"),
            ('w.rec("place", ["America/Chicago", "sunday", "p1"])', "a record of the one kind, with no kind written"),
            ('{ dayStart: "2026-03-08T06:00:00Z", dayEnd: "2026-03-09T05:00:00Z" }', "an answer of two fields, an instant whole in UTC"),
            ('defaultPlace: { timeZone: "Europe/Berlin", weekStart: "monday" }', "a setting that is a record"),
            ('assert.equal(out.value.answer, "the new place id");', "the id the host supplies")):
        if want not in src:
            fails.append(f"calendar time: missing {why}: {want}")
    text = page.read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as d:
        for old, new, why in (
                ("| (p1, America/Chicago, sunday) | `read(\"p1\")` | (p1, America/Chicago, sunday) | unchanged |",
                 "| (p1, America/Chicago, sunday) | `read(\"p1\")` | (p1, America/Chicago) | unchanged |", "an answer with a value short"),
                ("| (p1, America/Chicago, sunday) | `day(\"p1\", \"2026-12-09\")`",
                 "| (p1, America/Chicago, someday, x) | `day(\"p1\", \"2026-12-09\")`", "a record with a value too many")):
            p = Path(d) / "calendar-time.idd"
            if old not in text:
                fails.append(f"calendar time: the page no longer holds the row the stop test plants a fault in ({why})")
                continue
            p.write_text(text.replace(old, new, 1), encoding="utf-8")
            try:
                _, st = GT.gen_atom_runs(p, out)
            except Exception as e:   # a cell the generator stops on, raised
                st = [str(e)]
            if not st:
                fails.append(f"calendar time: {why} did not stop the generation")
    return fails


def atom_lowered_runs_tests() -> list[str]:
    """An atom the lowering printed (unit `build: Idempotency Result Memo is printed for the to-do app, with its tests`,
    step 3): its service and store are the ones under gen/, its keys quoted as JSON has them; an Answer that is the id of
    a memo of Before prints as that id; a member that carries nothing is its tag alone in the answer; and an id no record
    of Before holds is an Answer in no form."""
    import tempfile
    fails = []
    page = ROOT / "library" / "atoms" / "idempotency-result-memo.idd"
    out = ROOT / "demos" / "todo" / "idempotency-result-memo"
    src, stops = GT.gen_atom_runs(page, out)
    held = (out / "idempotency-result-memo.test.ts").read_text(encoding="utf-8")
    if stops:
        fails.append(f"memo: stops {stops}")
    if src != held:
        fails.append("memo: the page prints another file than demos/todo/idempotency-result-memo/idempotency-result-memo.test.ts holds")
    for want, why in (
            ('import * as service from "./idempotency-result-memo.service.js";', "the service beside the test"),
            ('assert.equal(out.value.answer, "m_77");', "an Answer that is the id of a memo of Before"),
            ('assert.equal(out.value.answer.tag, "none");', "a member that carries nothing, its tag"),
            ('assert.equal(out.value.answer, "the new memo id");', "the id the host supplies")):
        if want not in src:
            fails.append(f"memo: missing {why}: {want}")
    if src.count("\ntest(") != 45:
        fails.append(f"memo: {src.count(chr(10) + 'test(')} tests, not 45 (one for each row of the page)")
    text = page.read_text(encoding="utf-8")
    old = '| (m_77, k1, d1, c7, now - 86400 seconds, now) | `keep_result("k1", "d2", "c8")` | m_77 |'
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "idempotency-result-memo.idd"
        if old not in text:
            fails.append("memo: the page no longer holds the row the stop test plants a fault in")
        else:
            p.write_text(text.replace(old, old.replace("| m_77 |", "| m_99 |"), 1), encoding="utf-8")
            _, st = GT.gen_atom_runs(p, out)
            if not st:
                fails.append("memo: an id no memo of Before holds did not stop the generation")
    return fails


def credential_seam_functions() -> list[str]:
    """Credential's three functions at the seam (unit `atom: Credential, found by the id it presents`): the check function
    taking the record's verifier given or absent, whether the deployment names one for the type, the renewal test (a
    function of the recorded verifier, answering current unless a rule makes it outdated) and the derivation of the
    presented material the Read carries for Verify (given, or none where the function takes none)."""
    page = built_page.page("credential")
    src, stops = GT.gen(page, pretest(page))
    out = []
    for want in ("checkFunctionNamed: true", "renewalTest: (_v: unknown) => false",
                 "derivedVerifierFromPresentedMaterial: (_m: unknown) => ({ tag: \"given\", value: \"a derived verifier\" })",
                 'test("Operation 4 fires: [Register] answers invalidRequest"', 'test("Operation 94 fires: [Rotate] answers invalidRequest"'):
        if want not in src:
            out.append(f"credential: missing {want!r}")
    if "checkFunctionNamed: false" not in src:
        out.append("credential: no test sets the check function undeclared (Operation 4)")
    if any("renewal" in s or "check function" in s and "no form" in s and "Operation" in s for s in stops
           if not s.startswith("case row")):
        out.append(f"credential: a rule on a seam function stops: {[s for s in stops if not s.startswith('case row')][:3]}")
    return out


def event_log_append() -> list[str]:
    """Event Log's Append (build: Event Log): the supplied stream's malformed guard, a bound counted in bytes, and
    `omitted` and malformed bytes, each fired and held; the world carries the stream and the rows; and the property
    harness supplies a stream at the seam and bytes, so the Checks generate."""
    page = built_page.page("event-log")   # Event Log as its demo was built from it, the pin event-log.sdd names
    src, stops = GT.gen(page, pretest(page), ["Append"])
    out = []
    for want in ('"Operation 25 fires: [Append] answers invalidStream"', '"Operation 5 fires: [Append] answers invalidPayload"',
                 '"Operation 22 fires (1 of 2): [Append] answers invalidPayload"',
                 '"Operation 22 fires (2 of 2): [Append] answers invalidPayload"', '"Operation 22 does not fire: [Append] answers right"'):
        if want not in src:
            out.append(f"event log: missing {want}")
    if "Array(65537).fill(97)" not in src or "Array(65536).fill(97)" not in src:
        out.append("event log: the max payload size's witnesses are not 65,536 and 65,537 bytes")
    if "append(rt, inj, null)" not in src or "append(rt, inj, 42)" not in src or "suppliedStream: []" not in src:
        out.append("event log: no omitted, not-bytes or empty-stream witness")
    if any("nextSequenceNumber" in ln for ln in src.splitlines() if ln.lstrip().startswith("{ stream:")) \
            or "eventLogStreams: []" not in src:
        out.append("event log: a row's field in an event, or no rows in the read")
    return out


def event_log_cases() -> list[str]:
    """Event Log's case rows (build: Event Log, sitting 11): Append's admitted row asserts the landed event, the
    stream's row rising and no other stream's; its refusals are lefts; the database row is the runtime's arm; Read
    Event's found row answers the whole event of the supplied stream, its none row five worlds (another stream,
    no such id, a blank and a malformed id, an empty supplied stream)."""
    page = built_page.page("event-log")   # Event Log as its demo was built from it, the pin event-log.sdd names
    src, stops = GT.gen(page, pretest(page), ["Append", "Read Event"])
    out = []
    if any(re.search(r"case row (17[0-4]|279|280)\b", s) for s in stops):
        out.append(f"event log: a case row of Append or Read Event stops: {[s for s in stops if 'case row' in s]}")
    for want in ('test("case row 170: [Append]', 'test("case row 171: [Append]', 'test("case row 172: [Append]',
                 'test("case row 173.1: [Append]', 'test("case row 173.2: [Append]', 'test("case row 279: [Read Event]',
                 'test("case row 280.5: [Read Event]'):
        if want not in src:
            out.append(f"event log: missing {want}")
    if 'tag: "appended", value: { eventId: recs[0].eventId, sequenceNumber: recs[0].sequenceNumber }' not in src \
            or '.nextSequenceNumber > (inj.eventLogStreams.find' not in src:
        out.append("event log: row 170 does not assert the carried answer or the stream's row rising")
    if 'tag: "event", value: { stream: [108, 101, 100, 103, 101, 114]' not in src or 'readEvent(rt, inj, "e9")' not in src:
        out.append("event log: row 279 answers no whole event of the supplied stream, or row 280 has no unknown id")
    rsrc, rstops = GT.gen(page, pretest(page), ["Read"])
    if any(re.search(r"case row (23[7-9]|240)\b", s) for s in rstops):
        out.append(f"event log: a case row of Read stops: {[s for s in rstops if 'case row' in s]}")
    if 'read(rt, inj, {"sequenceRange": [-1, 5]})), "left:invalidQuery"' not in rsrc \
            or 'read(rt, inj, {"sequenceRange": [1, 1]})), "right"' not in rsrc:
        out.append("event log: Read's query witnesses are not the page's examples")
    if 'test("case row 238: [Read]' not in rsrc or 'test("case row 239: [Read]' not in rsrc \
            or "assert.deepEqual(r.value.answer, []);" not in rsrc:
        out.append("event log: Read's matching and empty rows are missing")
    asrc, astops = GT.gen(page, pretest(page))
    n = asrc.count("CHECKS.push")
    if n != 14 or astops:
        out.append(f"event log: {n} Checks generated, not 14, or stops: {astops}")
    # the harness supplies the stream at the seam and bytes (sitting 14): Append's Checks generate, the auditor's
    # reading rule (Check 5.2) is listed
    if "const SEAM: any = " not in src or "bytesOf(pick(pool))" not in src or "CHECKS.push" not in src:
        out.append("event log: the harness supplies no stream at the seam or no bytes, or no Check generated")
    if "// no test of its own: Check 5.2, a rule on how an auditor reads" not in src:
        out.append("event log: Check 5.2 (how an auditor reads) is not listed")
    return out


def permissions_cases() -> list[str]:
    """Permissions' case rows (build: Permissions, sitting 6): the world's grants each carry their own pair (Term
    matches; Invariant 11.1), so a match finds one; Grant's matched row answers that grant's id and writes nothing,
    its refused row six worlds (each ref empty or whitespace-only, each over the cap); Revoke's not-known row three
    (no such id, over the cap, not a string); Permitted answers its outcome's bare member, [Permitted Answer] by its
    projection; Read answers the grants its filter matches in Operation 40's order, the instant first, and none for a
    filter no grant matches, a malformed one included (cb2c034a); Read Grant answers that grant whole."""
    page = built_page.page("permissions")  # as its demo was built from it (FC27 moved the page ahead, b8ef3b6a)
    src, stops = GT.gen(page, pretest(page))
    out = []
    if any("case row" in s for s in stops):
        out.append(f"permissions: a case row stops: {[s for s in stops if 'case row' in s]}")
    # (the rows' lines as the page stands at cb2c034a, Read's filter rows 283 and 284 and Read Grant's 313 and 314;
    # with them the non-string [Grant] row, the concurrent [Grant] row and [Permitted]'s three rows on the pair as the
    # seam leaves it)
    for want in ('test("case row 158: [Grant]', 'test("case row 156.6: [Grant]', 'test("case row 196.3: [Revoke]',
                 'test("case row 240: [Permitted]', 'test("case row 241.3: [Permitted]', 'test("case row 283: [Read]',
                 'test("case row 313.2: [Read Grant]', 'test("case row 314.3: [Read Grant]',
                 'test("case row 157.2: [Grant]', 'test("case row 159: [Grant]', 'test("case row 242.6: [Permitted]',
                 'test("case row 243.2: [Permitted]'):
        if want not in src:
            out.append(f"permissions: missing {want}")
    if 'grant(rt, inj, "a subject reference g1", "a action scope g1")' not in src \
            or 'assert.equal(r.value.answer, "g1");' not in src:
        out.append("permissions: the matched [Grant] row does not call with g1's pair or answer g1")
    if 'assert.equal(r.value.answer, "permitted");' not in src or 'assert.equal(r.value.answer, "denied");' not in src:
        out.append("permissions: [Permitted]'s rows do not answer the outcome's bare members")
    if 'revoke(rt, inj, (7 as any))' not in src:
        out.append("permissions: [Revoke]'s not-known row has no world of an id that is not a string")
    # row 283's world (Operation 40): two grants carry the filter's subject reference, g1 stamped later, so the answer
    # is g2 then g1 by grant instant, not the world's order; g3 carries another and is left out
    if 'read(rt, inj, {"subjectRef": "a subject reference g1"})' not in src \
            or 'grantId: "g2" }, { subjectRef: "a subject reference g1", actionScope: "a action scope g1", grantedAt: ' \
               '"2026-11-25T09:00:00Z", revokedAt: { tag: "none" }, status: { tag: "active" }, grantId: "g1" }]);' \
            not in src or src.count('read(rt, inj, {"subjectRef": ') != 3:
        out.append("permissions: [Read]'s rows do not filter on a subject reference three times, or the matched one does "
                   "not answer g2 then the later-stamped g1")
    # its Checks (sitting 6; Check 1.7 since Final Critique 30): every one generated, the outcome Checks over the calls'
    # answers and the store each call read, the reconstruction and the set's growth over the store after each step
    if any(s.startswith("Check ") for s in stops) or src.count("CHECKS.push") != 14:
        out.append(f"permissions: {src.count('CHECKS.push')} Checks generated, not 14, or stops: {stops}")
    if 'h.calls.filter((c: any) => c.name === "Permitted"' not in src or "h.snaps.push({ now: inj.now" not in src:
        out.append("permissions: the outcome Checks read no calls, or the harness keeps no store after each step")
    return out


def main() -> int:
    pt = pretest()
    src, stops = GT.gen(PAGE, pt)
    fails = []
    n = src.count("\ntest(\"Operation ") + src.count("\ntest(\"Description ") + src.count("\ntest(\"Identity ")
    c = src.count("\ntest(\"case row ")
    if stops:
        fails.append(f"stops: {stops}")
    if n != 81:
        fails.append(f"{n} guard tests, not 81 (two for each of Task's 35 guards, the note's four since 40aeb90d; Move's "
                     "Operation 86 to 90 since a2dec5d5, Operation 87's lookup twice)")
    if c != 84:
        fails.append(f"{c} case-row tests, not 84 (37 rows of the service, one test per world; Edit's row of an omitted "
                     "new note since Final Critique 30; Move's five rows, and Move in the shared rows, since a2dec5d5; "
                     "Read Active's five since bb99f9c8)")
    if src.count("// not the service's: ") != 2:
        fails.append("the two database rows (lines 158, 159) are not listed as the runtime's")
    for want in ('"case row 237.3: [Add] description blank, over the cap or malformed answers [Invalid Description]"',
                 '"case row 317.4: [Edit] task is done, whatever the new description answers [Not Editable]"',
                 'read(rt, inj, "l1", undefined)',
                 # Task's Add row since Final Critique 36 (94a90aec): the note's cap and form, and a match in the active set
                 '"case row 240: [Add] list id and description valid, the note within the note cap and not malformed, '
                 'description matches a task of the list\'s active set answers that task\'s task id"'):
        if want not in src:
            fails.append(f"missing {want}")
    lx = R.build_lexicon(PAGE)
    text = R.above_status(PAGE.read_text(encoding="utf-8"))
    res = {r["label"]: r for r in R.run(PAGE, pt)}
    grp = G.group(PAGE, pt)
    act = lx.actions["Edit"]
    guards = sorted(((g, res[g["label"]]) for g in grp["Edit"]["guard"]), key=lambda x: x[0]["order"])
    try:
        GC.read_case(GC.Case(lx, text, act, guards), "task is pending, new description rhymes")
        fails.append("a Case clause in no form did not stop")
    except GT.Stop:
        pass
    add_guards = sorted(((g, res[g["label"]]) for g in grp["Add"]["guard"]), key=lambda x: x[0]["order"])
    try:
        got = GC.read_case(GC.Case(lx, text, lx.actions["Add"], add_guards),
                           "the note within the note cap and not malformed, description matches a task of the list's active set")
        if [len(g) for g in got] != [1, 1]:
            fails.append(f"the Add row's two clauses read as {[len(g) for g in got]} alternatives, not [1, 1]")
    except GT.Stop as e:
        fails.append(f"the Add row's clauses stopped: {e}")
    bad = text.replace("| [Edit] | task is done, whatever the new description | [Not Editable] |",
                       "| [Edit] | task is done, whatever the new description | [Duplicate Active] |")
    _, bstops, _, _ = GC.gen_cases(PAGE, lx, bad, res, grp)
    if not any("the row answers left:duplicateActive, the guards left:notEditable" in s for s in bstops):
        fails.append(f"a row the guards answer otherwise did not stop: {bstops}")
    k = src.count("\ntest(\"Check ")
    if k != 19:
        fails.append(f"{k} property tests, not 19 (one for each of Task's Checks)")
    if "seeded sequences" not in src or "mulberry32" not in src:
        fails.append("the property harness is missing")
    try:
        GK.predicate(lx, "An auditor MUST find EVERY task humming a tune (State 1).", "Edit")
        fails.append("a Check in no form did not stop")
    except GT.Stop:
        pass
    for want in ('"Operation 8 fires: [Edit] answers notEditable"',
                 '"Operation 9 fires: [Edit] answers duplicateActive"',
                 '"Operation 16 does not fire: [Complete] answers right"'):
        if want not in src:
            fails.append(f"missing {want}")
    if f'"{"x" * 1024}"' not in src or f'"{"x" * 1025}"' not in src:
        fails.append("the cap's witnesses are not 1024 (at the bound) and 1025 (over it)")
    try:
        GT.form({"pred": {"detail": {"predicate": "omits", "of": {"shape": "input"}}}})
        fails.append("a condition in no form did not stop")
    except GT.Stop:
        pass
    fails += list_checks()
    fails += app_tests()
    fails += atom_runs_tests()
    fails += atom_hosted_runs_tests()
    fails += atom_kinded_runs_tests()
    fails += atom_one_table_runs_tests()
    fails += atom_lowered_runs_tests()
    fails += credential_seam_functions()
    fails += event_log_append()
    fails += event_log_cases()
    fails += permissions_cases()
    for f in fails:
        print("FAIL", f)
    print(f"test_gen_tests: {32 - min(32, len(fails))} of 32")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
