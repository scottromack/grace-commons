#!/usr/bin/env python3
"""The time-model printer for an app page, the app as joined (unit `proof: generated checks for Shared Todo's own rules`):
an Alloy 6 model of the records the app's actions write in its atoms, keyed as the bonds join them, one step per action
of the Actions table, and the app's own rules over time as temporal assertions. alloy_time.py hands an app page
(a page under library/apps/) here; an atom page never comes here, so no atom's model changes.

    python3 tools/grace/alloy_time.py library/apps/shared-todo/index.md [--out <file.als>] [--plant <fault>]
                                      [--steps N] [--scope N] [--json] [--plants]

What it reads, from the page and its atoms alone:
- the Actions table, as resolve.py's run_app hands it (each row's atom calls, in the row's order, and its inputs);
- the gate: the need line's entries (Term need permission, each action's scopes: `<list id>:<standing>`, or
  `<new list id>:<standing>` for the new list the call carries; bonds.md Term per-action field), as resolve.py reads
  them; on a page that names its gates in rules, the resolved `App permission` gate rules (the standing and the list
  the call carries) and the forms `The app MUST gate <actions> on the scope `<standing>` of the [new] list the call
  carries`, which resolve.py stops on; a scope of an agent or of the caller (`keeper`) is reported, not
  modeled;
- the referential integrity checks, in the refusal order (Term refusal order): the resolved confirm and refuse-where forms (App check 1
  and 7, 3 and 8, 5, 17 and 18), App check 1's `the read of Task the action's row names` where the row names Task's Read
  Active (a done task not-known at App check 1, App check 5's job until 2026-12-25), the atom guards GUARDS names
  (Assignment Operation 6 for take; Operation 57 no longer: reassign's two calls stand under the arms of Active For's answer, read by
  the `when` resolve.py gives, and neither refuses), App check 82 for
  remove agent's recall (App check 47's until 2026-12-25), and the forms resolve.py stops on: `<action> MUST answer `denied` where Permissions'
  Permitted of the new assignee on the scope `member` of the list ... does not answer permitted` (App check 22),
  `... MUST answer `not-known` where Assignment's Active For of the task id the call carries answers none` (App
  check 23), `... MUST answer `not-known` where List's Read List of the new list id ... answers none` (App check 28),
  `drop MUST answer `denied` where the task App check 1's read answers has an active assignee other than the caller
  AND Permissions' Permitted of the caller on the scope `author` of the list ... does not answer permitted` (App check
  54),
  `IF the new list id the call carries EQUALS the list id the call carries THEN move to list MUST answer
  invalid-request` (App answer 27), and the two calls a check makes (App check 42, App check 47);
- the joined records: the atoms the gate and the referential integrity checks read (Permissions, List, Task, Assignment), each record
  keyed as its atom's key need is served (derive_bonds.py's exact bonds: Task's list id need by List's offer,
  Assignment's task id need by Task's), and the on end calls of those needs (`Term need key: ...; on end <Action>`,
  Bonds Key 3), so delete list's cascade is the atoms' own;
- each call's writes, from its atom's effect sentences, each form checked against the atom page before it is printed:
  `record EXACTLY ONE <record>` with `stand the <record> in <member>` and `give the <record> the <field> the call
  carries`; `stamp <x> instant` and `replace the <x> instant with blank` (Task's removal); `stand the <record> in
  <member>` (done, pending, recalled, transferred, revoked); `take EVERY <record> carrying the <key> out of the
  <records>` (Delete List Tasks); `take out the <record>` (Delete List). A sentence not found leaves that call's
  writes out, and the report names it.

What it leaves out, each reported: the records no stated rule reads (Ordering's two instances, Due Date, Reaction,
Invitation, Profile, Credential, Session, Notification, Event Log, Deletion Record, Calendar Time); the actions whose
rows write only those (each still a step where it is gated, writing nothing the model holds); time (Term one week: a
done task is shown at every step); a description and a note (Task's description policy: an add always records).

The rules over time it states (each named for its page line): the gate (each scope of Term need permission: a call that
is not refused `denied` was made by a caller holding the scope before the step); App answer 33 (a caller without the
scope is answered `denied`, ahead of every check, the refusal order); the referential integrity checks' refusals (App check 7, 8, 5,
22, 23, 18, 28, 54; App answer 27); the joined key (Bonds Key 24 by App check 1: an assignment enters naming a task the
list shows; Bonds Key 3: no active assignment names a task id Task no longer carries, and no task a list id List no
longer carries); the frames of the Actions table (Execution Contract Atom interface 1: a step changes an atom's
records only where its row calls one of the atom's writing actions, its on end calls included), and the page's `A
grant is taken back only by <actions>`; App check 2 and the glue line claim (whom an assignment a reassign or a claim
records names); App check 42 and App check 47 (the claims a move to list and a remove agent recall); the read list row
(read list answers as a task's active assignment the one Assignment's Active For answers; App check 24 until 2026-12-23).

`--plant <fault>` prints the model with one planted fault, named for the hand-written twin of the superseded
composition (library/compositions/models/shared-todo-buggy-<name>.als, shared-todo-buggy.tla, retired with the
compositions and held by git at 0d661dd6) whose fault it is, on
the app's action that now carries the composition's wiring; `--plants` lists them with the checks each runs.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import derive_bonds as DB  # noqa: E402
import spec_pages  # noqa: E402
import resolve as R  # noqa: E402

# Each plant: (its twin, the page line the fault breaks, the checks it runs)
APP_PLANTS = {
    "answer-from-history": ("shared-todo-buggy-answer-from-history.als", "the read list row",
                            ["A_App_check_24"]),
    "assign-unchecked": ("shared-todo-buggy-assign-unchecked.als", "App check 1",
                         ["A_App_check_1_key", "A_Key_3_assignment", "A_App_check_7"]),
    "delete-no-recall": ("shared-todo-buggy-delete-no-recall.als", "Bonds Key 3",
                         ["A_Key_3_assignment"]),
    "delete-revokes": ("shared-todo-buggy-delete-revokes.als", "Actions table, delete task",
                       ["A_Frame_grants", "A_Grant_taken_back"]),
    "finer-unchecked": ("shared-todo-buggy-finer-unchecked.als", "Term need permission, move to list",
                        ["A_Term_need_permission_new_list_id_author", "A_App_answer_33"]),
    "read-before-gate": ("shared-todo-buggy-read-before-gate.als", "App answer 33",
                         ["A_App_answer_33"]),
    "unassigned-for-unknown": ("shared-todo-buggy-unassigned-for-unknown.als", "App check 7",
                               ["A_App_check_7"]),
    "wrong-scope": ("shared-todo-buggy-wrong-scope.als", "Term need permission, reassign",
                    ["A_Term_need_permission_list_id_author", "A_App_answer_33"]),
    "tla-delete-no-recall": ("shared-todo-buggy.tla", "Bonds Key 3",
                             ["A_Key_3_assignment"]),
}

# The atom calls whose writes the model holds: (atom, action) -> the effect sentence forms it needs on the atom page.
# Each is a regex over the atom's rule lines; every one must be found, or the call's writes are left out.
WRITES = {
    ("List", "Make List"): [r"\[Make List\] MUST give the list the list id the host allocated for the call\."],
    ("List", "Delete List"): [r"\[Delete List\] MUST take out the list\."],
    ("Task", "Add"): [r"\[Add\] MUST record EXACTLY ONE task per successful call", r"\[Add\] MUST stand the task in pending\.",
                      r"\[Add\] MUST give the task the list id the call carries\."],
    ("Task", "Delete"): [r"\[Delete\] MUST stamp removal instant from the injected now\."],
    ("Task", "Restore"): [r"\[Restore\] MUST replace the removal instant with blank\."],
    ("Task", "Complete"): [r"\[Complete\] MUST stand the task in done\."],
    ("Task", "Reopen"): [r"\[Reopen\] MUST stand the task in pending\."],
    ("Task", "Move"): [r"\[Move\] MUST give the task the list id the call carries\."],
    ("Task", "Delete List Tasks"): [r"\[Delete List Tasks\] MUST take EVERY task carrying the list id out of the tasks"],
    ("Assignment", "Assign"): [r"\[Assign\] MUST record EXACTLY ONE assignment per successful call\.",
                               r"\[Assign\] MUST stand the assignment in active\."],
    ("Assignment", "Recall For Task"): [r"IF an active assignment EXISTS for the task reference THEN \[Recall For Task\] "
                                        r"MUST stand the assignment in recalled\."],
    ("Assignment", "Reassign"): [r"\[Reassign\] MUST stand the old assignment in transferred\.",
                                 r"\[Reassign\] MUST record EXACTLY ONE active assignment for the old assignment's task "
                                 r"reference\."],
    ("Assignment", "Recall"): [r"\[Recall\] MUST stand the assignment in recalled"],
    ("Assignment", "Reassign For Task"): [r"\[Reassign For Task\] MUST stand the task reference's active assignment in "
                                          r"transferred\.",
                                          r"\[Reassign For Task\] MUST record EXACTLY ONE active assignment for the task "
                                          r"reference\."],
    ("Permissions", "Grant"): [r"IF no active grant matches the pair THEN \[Grant\] MUST record EXACTLY ONE grant per "
                               r"successful call, the grant carrying the pair\.",
                               r"IF no active grant matches the pair THEN \[Grant\] MUST stand the grant in active\."],
    ("Permissions", "Revoke"): [r"\[Revoke\] MUST stand the grant in revoked"],
}
# An atom's own refusal the model holds, a guard of the form `IF [no] active <record> EXISTS for the <input> THEN [A]
# MUST answer <refusal>` (Assignment Operation 6; Operation 57, Reassign For Task's not-known, which the app's reassign
# never meets since the unit `to-do app: one Assignee control`: its call stands under the arm where Active For answers an
# assignment, and Assign under the arm where it answers none, so a call that stands under an arm meets no guard): (its
# form, the model's condition, the model's answer).
GUARDS = {("Assignment", "Assign"): (r"IF an active assignment EXISTS for the task reference THEN \[Assign\] MUST answer "
                                     r"already-assigned\.", "some a: S.activeA | a.atask = t", "Refused"),
          ("Assignment", "Reassign For Task"): (r"IF no active assignment EXISTS for the task reference THEN \[Reassign For "
                                                r"Task\] MUST answer not-known\.", "no a: S.activeA | a.atask = t",
                                                "NotKnown")}
READS = {("Permissions", "Permitted"), ("Permissions", "Read"), ("Assignment", "Active For"), ("Assignment", "History For"),
         ("Task", "Read"), ("Task", "Read Task"), ("List", "Read List")}
JOINED = ("Permissions", "List", "Task", "Assignment")
RELS = ["lists", "minted", "tasks", "tminted", "tlist", "done", "removed", "grants", "activeG", "asg", "activeA"]
OF_ATOM = {"List": ["lists", "minted"], "Task": ["tasks", "tminted", "tlist", "done", "removed"],
           "Permissions": ["grants", "activeG"], "Assignment": ["asg", "activeA"]}


def ident(name: str) -> str:
    return "A_" + re.sub(r"\W+", "_", name).strip("_")


def lab(label: str) -> str:
    return "A_" + re.sub(r"\W+", "_", label).strip("_")


class AppPrinter:
    def __init__(self, page: Path):
        self.page = page
        self.page_path = page
        self.text = page.read_text(encoding="utf-8")
        p = subprocess.run([sys.executable, str(HERE / "resolve.py"), str(page), "--json"], capture_output=True,
                           text=True, check=True, cwd=ROOT)
        self.app = json.loads(p.stdout)
        self.rules = {}
        for line in self.text.splitlines():
            m = re.match(r"^((?:App permission|App check|App answer|Bond instance) \d+): (.*)$", line)
            if m:
                self.rules[m.group(1)] = m.group(2)
        self.resolved = {r["label"]: r for r in self.app["rules"]}
        self.atoms = {n: path for n, path in (DB.atom_list(page) or [])}
        self.atom_rules = {}
        for a in JOINED:
            t = self.atoms[a].read_text(encoding="utf-8") if a in self.atoms else ""
            self.atom_rules[a] = t
        self.report = {"page": str(page.relative_to(ROOT) if page.is_absolute() else page), "joined": [],
                       "keys": [], "on end": [], "steps": {}, "calls left out": {}, "writes from": {},
                       "stated": [], "unstated": [], "gates left out": [], "checks": [], "plants": {}}
        self._read()

    # ---- what the page and its atoms say ----------------------------------------------------------------------
    def _atom_has(self, atom: str, pattern: str) -> str | None:
        for line in self.atom_rules.get(atom, "").splitlines():
            m = re.match(r"^\s*([A-Z][\w -]*? \d+[a-z]?): (.*)$", line)
            if m and re.search(pattern, m.group(2)):
                return m.group(1)
        return None

    def _read(self):
        rep = self.report
        missing = [a for a in JOINED if a not in self.atoms]
        if missing:
            raise SystemExit(f"alloy_app: the page lists no {', '.join(missing)}: no joined model to print")
        rep["joined"] = list(JOINED)
        # the keys, as the derived bonds serve each joined atom's key need
        bonds = DB.as_json(DB.derive(self.page))
        need_lines = {}
        for a in JOINED:
            for line in self.atom_rules[a].splitlines():
                m = re.match(r"^Term need key: key (.+?); pairs (\w+)(?:; on end ([\w ]+?))?\.?$", line.strip())
                if m:
                    need_lines[(a, m.group(1))] = (m.group(2), m.group(3))
        self.on_end = {}
        for n in bonds["needs"]:
            m = re.match(r"^(.+?)'s? key need of (.+?) that pairs (\w+)$", n["need"])
            if not m or n["sort"] != "exact" or m.group(1) not in JOINED:
                continue
            offer = re.match(r"^(.+?)'s? key offer of (.+)$", n["offers"][0])
            if offer.group(1) not in JOINED:
                continue
            rep["keys"].append(f"{n['need']} <- {n['offers'][0]}")
            _, end = need_lines.get((m.group(1), m.group(2)), (None, None))
            if end:
                self.on_end[offer.group(1)] = (m.group(1), end)
                rep["on end"].append(f"{offer.group(1)} ends a {m.group(2)}: {m.group(1)}'s {end} (Bonds Key 3)")
        # the writes each call's atom page states
        self.writes_ok = {}
        for (atom, action), pats in WRITES.items():
            found = [self._atom_has(atom, p) for p in pats]
            self.writes_ok[(atom, action)] = all(found)
            rep["writes from"][f"{atom}'s {action}"] = [f"{atom} {f}" if f else "not found" for f in found]
        self.guards_ok = {k: self._atom_has(k[0], g[0]) for k, g in GUARDS.items()}
        # the gate
        self.gate = {}
        for a in self.app["actions"]:
            self.gate[a] = []
        need = self.app["gates"].get("need")
        for a, scopes in (need or {}).items():     # the need line names each action's scopes (Term per-action field)
            for s in scopes:
                labl = f"Term need permission, `{s}`"
                m = re.fullmatch(r"<(list id|new list id)>:([\w-]+)", s)
                if not m:
                    rep["gates left out"].append(f"{labl} of {a}: a scope over an actor id; the model's grants are on "
                                                 f"lists")
                elif a in self.gate:
                    self.gate[a].append((labl, m.group(2), "newL" if m.group(1) == "new list id" else "onL"))
        for labl, r in self.resolved.items():
            if r.get("verdict") == "resolved" and r.get("form") == "gate":
                for a in r["actions"]:
                    self.gate[a].append((labl, r["standing"], "onL"))
        for labl, t in self.rules.items():
            m = re.match(r"^The app MUST gate (.+?) on the scope `(\w[\w-]*)` of the (new list|list|agent) the call "
                         r"carries", t)
            if not m or self.resolved.get(labl, {}).get("verdict") == "resolved":
                continue
            acts = [x.strip() for x in re.split(r", | and ", m.group(1))]
            if m.group(3) == "agent":
                rep["gates left out"].append(f"{labl}: the scope `{m.group(2)}` of an agent (a scope over an actor id; "
                                             f"the model's grants are on lists)")
                continue
            for a in acts:
                if a in self.gate:
                    self.gate[a].append((labl, m.group(2), "newL" if m.group(3) == "new list" else "onL"))
        # the checks
        self.checks = {a: [] for a in self.app["actions"]}

        def acts_of(labl):
            r = self.resolved.get(labl, {})
            if r.get("verdict") == "resolved":
                return r["actions"]
            m = re.match(r"^(.+?) MUST ", self.rules.get(labl, ""))
            return [x.strip() for x in re.split(r", | and ", m.group(1))] if m else []
        forms = [
            ("App check 7", "shown", "NotKnown", r"MUST answer `not-known` where Task's Read of the list id the call "
                                                 r"carries with a window of one week does not answer the task id"),
            ("App check 8", "list", "NotKnown", r"MUST answer `not-known` where List's Read List of the list id the "
                                                r"call carries answers none"),
            ("App check 18", "restorable", "NotKnown", r"MUST answer `not-known` where Task's Read Task of the task id "
                                                       r"the call carries does not answer the list id the call carries"),
            ("App check 5", "pending", "NotKnown", r"MUST answer `not-known` where the task App check 1's read answers "
                                                   r"is a done task"),
            ("App check 22", "assignee member", "Denied", r"MUST answer `denied` where Permissions' Permitted of the new "
                                                          r"assignee on the scope `member` of the list the call carries"
                                                          r"(?:, asked in the action's one transaction,)? "
                                                          r"does not answer permitted"),
            ("App check 23", "active", "NotKnown", r"MUST answer `not-known` where Assignment's Active For of the task id "
                                                   r"the call carries answers none"),
            ("App check 28", "new list", "NotKnown", r"MUST answer `not-known` where List's Read List of the new list id "
                                                     r"the call carries answers none"),
            ("App check 54", "own or author", "Denied", r"MUST answer `denied` where the task App check 1's read answers has "
                                                        r"an active assignee other than the caller AND Permissions' "
                                                        r"Permitted of the caller on the scope `author` of the list the "
                                                        r"call carries(?:, asked in the action's one transaction,)? does "
                                                        r"not answer permitted"),
        ]
        found = {}
        # a referential integrity check the page no longer states is Bonds Key 21, Key 24 and Key 33 (the key taken, not only written)
        bonds = page_bonds = (Path(self.page_path).parent.parent.parent / "bonds.md") if hasattr(self, "page_path") else None
        widened = bool(bonds and bonds.exists() and "Term foreign key value:" in spec_pages.text(bonds))
        owed = {"App check 7": ["edit task", "delete task", "move task", "take", "complete", "reopen task", "drop", "reassign",
                                 "move to list", "set due date", "clear due date", "set reaction", "clear reaction"],
                "App check 8": ["cancel invitation", "read list", "leave list", "add agent", "remove agent", "remove person"],
                "App check 18": ["restore task"], "App check 28": ["move to list"]}
        for labl, kind, ans, pat in forms:
            t = self.rules.get(labl, "")
            if not t and labl not in owed:
                continue        # a check the page no longer carries (App check 5, App check 23) owes nothing here
            if not t and widened and labl in owed:
                for a in owed[labl]:
                    if a in self.checks:
                        found.setdefault(a, []).append((labl, kind, ans))
                rep["checks"].append(labl)
            elif re.search(pat, t):
                for a in acts_of(labl):
                    if a in self.checks:
                        found.setdefault(a, []).append((labl, kind, ans))
                rep["checks"].append(labl)
            else:
                rep["unstated"].append(f"{labl}: no form for its words")
        # App check 1 confirms the read of Task the action's row names (the unit `app: the designs' moves that need no
        # ruling`, cross.md, C5's home): where that read is Task's Read Active, which answers the active set alone (Task
        # Term active set: pending tasks, none removed), a done task is not-known at App check 1 (App check 5 until then)
        if re.search(r"MUST confirm, in the action's one transaction, that the read of Task the action's row names "
                     r"answers the task id", self.rules.get("App check 1", "")):
            for a in acts_of("App check 1"):
                if a in self.checks and "Task's Read Active" in self._row(a):
                    found.setdefault(a, []).append(("App check 1", "pending", "NotKnown"))
            rep["checks"].append("App check 1")
        # App answer 27: decided on the call's inputs alone, after the gate and ahead of every check
        if re.search(r"^IF the new list id the call carries EQUALS the list id the call carries THEN move to list MUST "
                     r"answer invalid-request", self.rules.get("App answer 27", "")):
            found.setdefault("move to list", []).insert(0, ("App answer 27", "distinct", "Refused"))
            rep["checks"].append("App answer 27")
        # each action's checks in the order its row names them (the refusal order): the inputs' refusal first
        for a, cs in found.items():
            row = self._row(a)
            def at(c):
                if c[0] == "App answer 27":
                    return -1
                base = {"App check 7": "App check 1", "App check 8": "App check 3", "App check 18": "App check 17",
                        "App check 22": "App check 2", "App check 28": "App check 27",
                        "App check 54": "App check 53"}.get(c[0], c[0])
                # the first place the row names the check, by its whole label; a check folded into another (App
                # check 2 into App check 22, App check 53 into App check 54) by its own label where the row names
                # no other
                for b in (base, c[0]):
                    if (m := re.search(rf"\b{re.escape(b)}(?!\d)", row)):
                        return m.start()
                return 10 ** 6
            self.checks[a] = sorted(cs, key=at)
        self.recall_checks = {}
        if re.search(r"^move to list MUST call Assignment's Recall For Task of the task id the call carries where the task "
                     r"has an active assignee AND Permissions' Permitted of the task's active assignee on the scope "
                     r"`member` of the new list does not answer permitted", self.rules.get("App check 42", "")):
            self.recall_checks["move to list"] = "App check 42"
        if re.search(r"^remove agent MUST call Assignment's Recall of EVERY active assignment whose assignee is the agent "
                     r"the call carries AND whose task Task's Read Task answers with the list id the call carries AND "
                     r"with no completion instant", self.rules.get("App check 47", "")):
            self.recall_checks["remove agent"] = "App check 47"
        # App check 82 since App check 47 folded into it (the unit `app: the designs' moves that need no ruling`): every
        # action that revokes a grant of `member` recalls its subject's claims; the model's revoke of a member's grant is
        # remove agent's (leave list's and delete account's revokes are the row's words, read as before)
        for who in ("remove agent", "remove person"):       # the model's revoke of a member's grant: remove agent's and remove person's
            if who in self.app["actions"] and re.search(
                    r"^EVERY action that calls Permissions' Revoke of a grant on the scope `member` of a list MUST call "
                    r"Assignment's Recall of EVERY active assignment whose assignee is the subject of that grant AND whose "
                    r"task Task's Read Task answers with that list's list id AND with no completion instant",
                    self.rules.get("App check 82", "")) and "Permissions' Revoke" in self._row(who):
                self.recall_checks[who] = "App check 82"
        m = re.search(r"A grant is taken back only by (.+?);", self.text)
        self.taken_back = []
        if m:
            for a in self.app["actions"]:
                if re.search(rf"\b{re.escape(a)}\b", m.group(1)):
                    self.taken_back.append(a)
        self.offered = re.search(r"the scope `(\w+)` of the list \(`<list id>:\w+`\) as its offered scope",
                                 self._row("invite"))

    def _row(self, action: str) -> str:
        for line in self.text.splitlines():
            if line.startswith(f"| {action} |"):
                return line
        return ""

    # ---- the steps -----------------------------------------------------------------------------------------
    def step_of(self, a: str, plant: str | None):
        """(params, body lines) of the step of action a, or None with why."""
        calls = self.app["actions"][a]["calls"]
        row = self._row(a)
        pairs = []
        for c in calls:
            m = re.match(r"^(.+?)'s? (.+)$", c)
            pairs.append((m.group(1), m.group(2)))
        written = [(x, y) for x, y in pairs if (x, y) in WRITES]
        # a call that stands under an arm of an earlier read's answer (resolve.py's `when`: the row's `where it answers an
        # assignment` or `where it answers none`) is made only where that arm holds, so the atom's own refusal of the
        # other case is never met: reassign's Reassign For Task stands under Active For's answer of an assignment, its
        # Assign under its none (Assignment Operation 26), and neither refuses
        whens = self.app["actions"][a].get("when") or [None] * len(pairs)
        arms = {p for p, wh in zip(pairs, whens) if wh}
        left = [f"{x}'s {y}" for x, y in pairs if x not in JOINED and (x, y) not in READS]
        if left:
            self.report["calls left out"][a] = sorted(set(left))
        gate = self.gate.get(a, [])
        checks = self.checks.get(a, [])
        if not written and not gate and not checks and a not in ("read list",):
            return None, "writes no joined record and is gated on no list"
        for w in written:
            if not self.writes_ok.get(w):
                self.report["unstated"].append(f"{a}: {w[0]}'s {w[1]} writes left out (its atom's sentence not found)")
        ins = [i["name"] for i in self.app["actions"][a]["inputs"]]
        P = {"c": "Actor"}
        if "list id" in ins:
            P["l"] = "ListId"
        if "task id" in ins:
            P["t"] = "TaskId"
        if "new list id" in ins:
            P["nl"] = "ListId"
        if "new assignee" in ins or "agent" in ins or "person" in ins:
            P["x"] = "Actor"
        upd: dict[str, str] = {}
        pre: list[str] = []
        extra: dict[str, str] = {}
        ok = "Ok"
        on_l = "l" if "l" in P else "none"

        def w(atom, action):
            return (atom, action) in written and self.writes_ok.get((atom, action))
        # the writes, call by call, in the row's order
        if w("List", "Make List"):
            P["nl0"] = "ListId"
            pre.append("nl0 not in S.minted")
            upd["lists"] = "S.lists + nl0"
            upd["minted"] = "S.minted + nl0"
            on_l = "nl0"
            grants = re.findall(r"Permissions' Grant of `(\w+)` on the new list to the caller", row)
            gs = []
            for i, st in enumerate(grants):
                P[f"g{i}"] = "Grant"
                gs.append(f"g{i}")
                pre.append(f"g{i} not in S.grants and g{i}.subject = c and g{i}.glist = nl0 and g{i}.standing = "
                           f"{st.capitalize()}")
            if len(gs) == 2:
                pre.append("g0 != g1")
            if gs:
                upd["grants"] = "S.grants + " + " + ".join(gs)
                upd["activeG"] = "S.activeG + " + " + ".join(gs)
        if w("List", "Delete List"):
            upd["lists"] = "S.lists - l"
            self._cascade("l", upd, plant)
        if w("Task", "Add"):
            P["nt"] = "TaskId"
            pre.append("nt not in S.tminted")
            upd["tasks"] = "S.tasks + nt"
            upd["tminted"] = "S.tminted + nt"
            upd["tlist"] = "S.tlist + nt -> l"
        if w("Task", "Delete"):
            upd["removed"] = "S.removed + t"
            if plant == "delete-revokes":
                # the twin's fault: delete task also calls Permissions' Revoke of a grant (the caller's on the list)
                upd["activeG"] = "S.activeG - { g: S.activeG | g.subject = c and g.glist = l }"
        if w("Task", "Restore"):
            upd["removed"] = "S.removed - t"
        if w("Task", "Complete"):
            upd["done"] = "S.done + t"
        if w("Task", "Reopen"):
            upd["done"] = "S.done - t"
        if w("Task", "Move"):
            upd["tlist"] = "S.tlist ++ t -> nl"
            if a in self.recall_checks:
                upd["activeA"] = ("S.activeA - { a: S.activeA | a.atask = t and not holds[a.assignee, nl, Member] }")
        if w("Assignment", "Assign") and ("Assignment", "Assign") not in arms:
            P["na"] = "Assignment"
            pre.append("na not in S.asg and na.atask = t and na.assignee = c")
            upd["asg"] = "S.asg + na"
            upd["activeA"] = "S.activeA + na"
            if self.guards_ok.get(("Assignment", "Assign")):
                g = GUARDS[("Assignment", "Assign")]
                extra.setdefault("guards", []).append((g[1], g[2], f"Assignment {self.guards_ok[('Assignment', 'Assign')]}"))
        if w("Assignment", "Recall For Task"):
            upd["activeA"] = "S.activeA - { a: S.activeA | a.atask = t }"
        if w("Assignment", "Reassign") or w("Assignment", "Reassign For Task") or (w("Assignment", "Assign") and ("Assignment", "Assign") in arms):
            # one write for both arms: the new assignment stands active and whatever was active on the task is ended (none,
            # under the Assign arm)
            P["na"] = "Assignment"
            pre.append("na not in S.asg and na.atask = t and na.assignee = x")
            upd["asg"] = "S.asg + na"
            upd["activeA"] = "(S.activeA - { a: S.activeA | a.atask = t }) + na"
            k = ("Assignment", "Reassign For Task")
            if w(*k) and k not in arms and self.guards_ok.get(k):
                extra.setdefault("guards", []).append((GUARDS[k][1], GUARDS[k][2], f"Assignment {self.guards_ok[k]}"))
        st = None
        if w("Permissions", "Grant") and a not in ("make list",):
            if a in ("accept", "accept and sign up"):
                # the follow-up on accept grants the offered scope Accept answers; Invitation's records are left out,
                # so the scope is that of any list the store holds, the standing the one invite offers
                st = self.offered.group(1) if self.offered else None
                if not st:
                    return None, "the offered scope's standing is not named in invite's row"
                P["l"] = "ListId"
                pre.append("l in S.lists")
                subj = "c"
                on_l = "l"
            else:
                gm = re.search(r"Permissions' Grant of the scope `(\w[\w-]*)` of the (list|new agent)", row)
                if not gm or gm.group(2) != "list":
                    self.report["unstated"].append(f"{a}: Permissions' Grant of a scope of an agent (`keeper`), "
                                                   f"no list scope: its grants are left out")
                    gm = None
                st = gm.group(1) if gm else None
                subj = "x"
        if w("Permissions", "Grant") and a not in ("make list",) and st:
            P["g0"] = "Grant"
            stc = st.capitalize()
            pre.append(f"(holds[{subj}, l, {stc}] or (g0 not in S.grants and g0.subject = {subj} and g0.glist = l and "
                       f"g0.standing = {stc}))")
            upd["grants"] = f"(holds[{subj}, l, {stc}] => S.grants else S.grants + g0)"
            upd["activeG"] = f"(holds[{subj}, l, {stc}] => S.activeG else S.activeG + g0)"
        if a in ("remove agent", "remove person") and w("Permissions", "Revoke"):
            upd["activeG"] = "S.activeG - { g: S.activeG | g.subject = x and g.glist = l and g.standing = Member }"
            if w("Assignment", "Recall"):
                upd["activeA"] = ("S.activeA - { a: S.activeA | a.assignee = x and a.atask in S.tlist.l and "
                                  "a.atask not in S.done }")
        if a == "delete account":
            # List's Delete List of each list an active grant of the caller on a scope `author` names, with its on end
            # calls; the recall of the caller's claims on the tasks not done of the lists it is a member of; the revoke
            # of each active grant of the caller (the row's words, read as the model's three writes)
            own = "{ k: ListId | holds[c, k, Author] }"
            upd.clear()
            upd["lists"] = f"S.lists - {own}"
            self._cascade(own, upd, plant)
            if w("Assignment", "Recall"):
                mem = "{ k: ListId | holds[c, k, Member] }"
                base = upd.get("activeA", "S.activeA")
                upd["activeA"] = (f"{base} - {{ a: S.activeA | a.assignee = c and a.atask in S.tlist.({mem}) and "
                                  f"a.atask not in S.done }}")
            if w("Permissions", "Revoke"):
                upd["activeG"] = "S.activeG - { g: S.activeG | g.subject = c }"
        shown = ""
        if a == "read list":
            src = "S.asg" if plant == "answer-from-history" else "S.activeA"
            shown = (f"S.shown' = {{ k: TaskId, a: {src} | k in S.tasks and k.(S.tlist) = l and k not in S.removed and "
                     f"a.atask = k }}")
        # the refusal chain: the gate, then the checks in the row's order
        chain = []
        gate = list(gate)
        if plant == "wrong-scope" and a == "reassign":
            gate = [(g[0], "member", g[2]) for g in gate]
        if plant == "finer-unchecked" and a == "move to list":
            gate = [g for g in gate if g[2] != "newL"]
        for labl, st, on in gate:
            who = "l" if on == "onL" else "nl"
            if who not in P:
                return None, f"{labl}: the call carries no {'new ' if on == 'newL' else ''}list id"
            chain.append((f"not holds[c, {who}, {st.capitalize()}]", "Denied", labl))
        cks = []
        for labl, kind, ans in checks:
            cond = {"shown": "not onList[t, l]", "list": "l not in S.lists",
                    "restorable": "not (t in S.tasks and t.(S.tlist) = l)", "pending": "t in S.done",
                    "assignee member": "not holds[x, l, Member]", "active": "no a: S.activeA | a.atask = t",
                    "new list": "nl not in S.lists", "distinct": "nl = l",
                    "own or author": "(some a: S.activeA | a.atask = t and a.assignee != c) and not holds[c, l, Author]"}[kind]
            if plant == "assign-unchecked" and a == "take" and labl in ("App check 7", "App check 5", "App check 1"):
                continue
            if plant == "unassigned-for-unknown" and a == "drop" and labl in ("App check 7", "App check 5", "App check 1"):
                continue
            cks.append((cond, ans, labl))
        if plant == "read-before-gate" and any(c[2] == "App check 7" for c in cks):
            # the twin's fault: the existence check runs before the gate
            first = [c for c in cks if c[2] == "App check 7"]
            chain = first + chain + [c for c in cks if c[2] != "App check 7"]
        else:
            chain = chain + cks
        chain += extra.get("guards", [])
        params = ", ".join(f"{k}: {v}" for k, v in P.items())
        body = [f"S.act' = {ident(a)}", "S.caller' = c",
                f"S.onL' = {on_l}" if on_l != "none" else "no S.onL'",
                "S.onT' = t" if "t" in P else "no S.onT'",
                "S.newL' = nl" if "nl" in P else "no S.newL'",
                "S.newA' = x" if "x" in P else "no S.newA'"]
        frames = [f"S.{r}' = {upd.get(r, 'S.' + r)}" for r in RELS]
        if shown:
            text = "(" + " and ".join(frames + pre + [f"S.ans' = {ok}", shown]) + ")"
            for cond, ans, labl in reversed(chain):
                text = f"({cond}) => (refuse[{ans}] and no S.shown') else {text}"
        else:
            body.append("no S.shown'")
            text = "(" + " and ".join(frames + pre + [f"S.ans' = {ok}"]) + ")"
            for cond, ans, labl in reversed(chain):
                text = f"({cond}) => refuse[{ans}] else {text}"
        body.append(text)
        self.report["steps"][a] = {"gate": [g[0] for g in gate], "checks": [c[2] for c in chain if c[2] not in
                                                                           [g[0] for g in gate]],
                                   "writes": sorted(upd), "params": params}
        return (params, body), None

    def _cascade(self, lst: str, upd: dict, plant: str | None):
        """The on end calls a list id's end makes, as the atoms' need lines name them (Bonds Key 3)."""
        if self.on_end.get("List") == ("Task", "Delete List Tasks") and self.writes_ok.get(("Task", "Delete List Tasks")):
            tl = f"S.tlist.({lst})"
            upd["tasks"] = f"S.tasks - {tl}"
            upd["tlist"] = f"S.tlist - ({tl} -> ListId)"
            upd["done"] = f"S.done - {tl}"
            upd["removed"] = f"S.removed - {tl}"
            if self.on_end.get("Task") == ("Assignment", "Recall For Task") and \
                    self.writes_ok.get(("Assignment", "Recall For Task")) and \
                    plant not in ("delete-no-recall", "tla-delete-no-recall"):
                upd["activeA"] = f"S.activeA - {{ a: S.activeA | a.atask in {tl} }}"

    # ---- the model -----------------------------------------------------------------------------------------
    def build(self, plant: str | None, steps: int, scope: int) -> str:
        acts = list(self.app["actions"])
        steps_of = {}
        for a in acts:
            st, why = self.step_of(a, plant)
            if st:
                steps_of[a] = st
            else:
                self.report["steps"][a] = {"left out": why}
        L = []
        L.append(f"-- Generated from {self.report['page']} by tools/grace/alloy_time.py (alloy_app.py: the app as joined);"
                 f" never edited.")
        if plant:
            twin, line, _ = APP_PLANTS[plant]
            L.append(f"-- PLANTED FAULT `{plant}`, the fault of {twin}, against {line}. No model of the page.")
        L.append("-- The joined records: " + ", ".join(f"{a} ({', '.join(OF_ATOM[a])})" for a in JOINED) + ".")
        L.append("-- Keys: " + "; ".join(self.report["keys"]) + ".")
        L.append("-- On end calls: " + "; ".join(self.report["on end"]) + ".")
        L.append("module shared_todo_time" if "shared-todo" in str(self.page) else "module app_time")
        L += ["", "sig Actor {}", "sig ListId {}", "sig TaskId {}", "abstract sig Standing {}",
              "one sig Author, Member extends Standing {}",
              "-- a grant carries the pair, its subject and its scope, the list id and the standing (the app's need line)",
              "sig Grant { subject: one Actor, glist: one ListId, standing: one Standing }",
              "-- an assignment carries its task reference, a task id (Assignment's key need, served by Task's offer)",
              "sig Assignment { atask: one TaskId, assignee: one Actor }",
              "abstract sig Answer {}", "one sig Ok, Denied, NotKnown, Refused extends Answer {}",
              "abstract sig Act {}", f"one sig {', '.join(ident(a) for a in steps_of)} extends Act {{}}", "",
              "one sig S {",
              "  var lists, minted: set ListId,",
              "  var tasks, tminted: set TaskId, var tlist: TaskId -> lone ListId, var done, removed: set TaskId,",
              "  var grants, activeG: set Grant,",
              "  var asg, activeA: set Assignment,",
              "  var act: lone Act, var caller: lone Actor, var onL, newL: lone ListId, var onT: lone TaskId,",
              "  var newA: lone Actor, var ans: lone Answer, var shown: TaskId -> Assignment",
              "}", "",
              "pred holds[s: Actor, k: ListId, st: Standing] { some g: S.activeG | g.subject = s and g.glist = k and "
              "g.standing = st }",
              "pred onList[k: TaskId, l: ListId] { k in S.tasks and k.(S.tlist) = l and k not in S.removed }",
              "pred refuse[x: Answer] { " + " and ".join(f"S.{r}' = S.{r}" for r in RELS) + " and S.ans' = x }",
              "pred stutter { " + " and ".join(f"S.{r}' = S.{r}" for r in RELS) +
              " and no S.act' and no S.caller' and no S.onL' and no S.newL' and no S.onT' and no S.newA' and no S.ans' "
              "and no S.shown' }",
              "pred init { " + " and ".join(f"no S.{r}" for r in RELS + ["act", "caller", "onL", "newL", "onT", "newA",
                                                                          "ans", "shown"]) + " }", ""]
        for a, (params, body) in steps_of.items():
            L.append(f"-- {a}: {self._row(a).split('|')[3].strip()[:150]}")
            L.append(f"pred step_{ident(a)[2:]}[{params}] {{")
            for b in body:
                L.append(f"  {b}")
            L.append("}")
        L.append("")
        disj = []
        for a, (params, body) in steps_of.items():
            names = [p.split(":")[0].strip() for p in params.split(", ")]
            disj.append(f"(some {params} | step_{ident(a)[2:]}[{', '.join(names)}])")
        L.append("fact { init and always (stutter or " + " or ".join(disj) + ") }")
        L.append("")
        asserts = self.assertions(steps_of)
        for name, labl, body in asserts:
            L.append(f"-- {labl}: {self.rules.get(labl, '')[:200]}" if labl in self.rules else f"-- {labl}")
            L.append(f"assert {name} {{ always ({body}) }}")
        bound = f"for {scope} but {2 * scope} Grant, {scope + 1} Assignment, 1..{steps} steps"
        L.append("")
        for name, _, _ in asserts:
            L.append(f"check {name} {bound}")
        L.append(f"run Joined {{ eventually (S.act = {ident('delete list')} and S.ans = Ok and some S.asg) }} {bound}")
        self.report["checks"] = [n for n, _, _ in asserts]
        self.report["bounds"] = bound
        return "\n".join(L) + "\n"

    def assertions(self, steps_of) -> list[tuple[str, str, str]]:
        out = []
        stated = self.report["stated"]
        by_gate: dict[tuple, list] = {}
        for a in steps_of:
            for labl, st, on in self.gate.get(a, []):
                by_gate.setdefault((labl, st, on), []).append(a)
        for (labl, st, on), acts in sorted(by_gate.items()):
            who = "S.onL'" if on == "onL" else "S.newL'"
            out.append((lab(labl), labl, f"(some (S.act' & ({' + '.join(ident(a) for a in acts)})) and S.ans' != Denied) "
                                         f"implies holds[S.caller', {who}, {st.capitalize()}]"))
            stated.append(f"{labl}: a call of {', '.join(acts)} not answered `denied` was made by a caller holding the "
                          f"scope `{st}` of the {'new ' if on == 'newL' else ''}list before the step")
        # App answer 33, in the refusal order: denied ahead of every check
        if "App answer 33" in self.rules:
            parts = []
            for (labl, st, on), acts in sorted(by_gate.items()):
                who = "S.onL'" if on == "onL" else "S.newL'"
                parts.append(f"(some (S.act' & ({' + '.join(ident(a) for a in acts)})) and not holds[S.caller', {who}, "
                             f"{st.capitalize()}])")
            out.append(("A_App_answer_33", "App answer 33", f"({' or '.join(parts)}) implies S.ans' = Denied"))
            stated.append("App answer 33 (with Term refusal order, App answer 32): a caller lacking a scope the action "
                          "is gated on is answered `denied`, ahead of every check")
        # the referential integrity checks
        def permitted(a):
            gs = self.gate.get(a, [])
            return " and ".join(f"holds[S.caller', {'S.onL' if on == 'onL' else 'S.newL'}', {st.capitalize()}]"
                                for _, st, on in gs) or "true"
        conds = {"shown": "not onList[S.onT', S.onL']", "list": "S.onL' not in S.lists",
                 "restorable": "not (S.onT' in S.tasks and S.onT'.(S.tlist) = S.onL')", "pending": "S.onT' in S.done",
                 "assignee member": "not holds[S.newA', S.onL', Member]",
                 "active": "no a: S.activeA | a.atask = S.onT'", "new list": "S.newL' not in S.lists",
                 "distinct": "S.newL' = S.onL'",
                 "own or author": "(some a: S.activeA | a.atask = S.onT' and a.assignee != S.caller') and "
                                  "not holds[S.caller', S.onL', Author]"}
        per: dict[str, list] = {}
        for a in steps_of:
            for i, (labl, kind, ans) in enumerate(self.checks.get(a, [])):
                earlier = [conds[k] for _, k, _ in self.checks[a][:i]]
                if "guard" in kind:
                    continue
                pre = " and ".join([f"S.act' = {ident(a)}", permitted(a)] + [f"not ({e})" for e in earlier]
                                   + [conds[kind]])
                per.setdefault(labl, []).append((pre, ans))
        for labl, cs in per.items():
            body = " and ".join(f"(({p}) implies S.ans' = {ans})" for p, ans in cs)
            name = lab(labl)
            out.append((name, labl, body))
            stated.append(f"{labl}: answered `{cs[0][1]}` where the gate admits the call and its check fails, in the "
                          f"refusal order")
        # the joined key: App check 1's read is Assignment's referential integrity check (Bonds Key 24), and the on end calls (Key 3)
        if "App check 1" in self.rules and "Assignment" in [x for x, _ in self.on_end.values()]:
            out.append(("A_App_check_1_key", "App check 1",
                        "all a: S.asg' - S.asg | a.atask in S.tasks and a.atask not in S.removed"))
            stated.append("App check 1 (Bonds Key 24, the referential integrity check of Assignment's task id need): an assignment enters "
                          "the store naming a task Task carries and has not removed")
        if self.on_end.get("Task") == ("Assignment", "Recall For Task"):
            out.append(("A_Key_3_assignment", "Bonds Key 3", "all a: S.activeA | a.atask in S.tasks"))
            stated.append("Bonds Key 3 (Assignment's key need of task id, on end Recall For Task): no active assignment "
                          "names a task id Task no longer carries, a rule only the whole holds")
        if self.on_end.get("List") == ("Task", "Delete List Tasks"):
            out.append(("A_Key_3_task", "Bonds Key 3", "all k: S.tasks | k.(S.tlist) in S.lists"))
            stated.append("Bonds Key 3 (Task's key need of list id, on end Delete List Tasks): no task carries a list "
                          "id List no longer carries")
        # the frames of the Actions table (Execution Contract Atom interface 1)
        for atom, rels in OF_ATOM.items():
            writers = []
            for a in steps_of:
                pairs = [tuple(re.match(r"^(.+?)'s? (.+)$", c).groups()) for c in self.app["actions"][a]["calls"]]
                if any(x == atom and (x, y) in WRITES for x, y in pairs):
                    writers.append(a)
                elif any((x, y) == ("List", "Delete List") for x, y in pairs) and atom in ("Task", "Assignment"):
                    writers.append(a)       # the on end calls of delete list (Bonds Key 3)
            frame = " and ".join(f"S.{r}' = S.{r}" for r in rels)
            nm = {"Permissions": "grants", "List": "lists", "Task": "tasks", "Assignment": "assignments"}[atom]
            others = f"no (S.act' & ({' + '.join(ident(a) for a in writers)}))" if writers else "true"
            out.append((f"A_Frame_{nm}", "Execution Contract Atom interface 1", f"({others}) implies ({frame})"))
            stated.append(f"Actions table (Execution Contract Atom interface 1): only {', '.join(writers) or 'no action'} "
                          f"change{'s' if len(writers) == 1 else ''} {atom}'s records, by the calls their rows name")
        if self.taken_back:
            out.append(("A_Grant_taken_back", "Atoms: A grant is taken back only by ...",
                        f"(some S.activeG - S.activeG') implies some (S.act' & ("
                        f"{' + '.join(ident(a) for a in self.taken_back if a in steps_of)}))"))
            stated.append(f"A grant is taken back only by {' and '.join(self.taken_back)} (the section titled Atoms)")
        # App check 2 and the glue line claim
        if "reassign" in steps_of and re.search(r"^reassign MUST confirm", self.rules.get("App check 2", "")):
            out.append(("A_App_check_2", "App check 2", f"(S.act' = {ident('reassign')} and S.ans' = Ok) implies "
                                                        f"(all a: S.asg' - S.asg | holds[a.assignee, S.onL', Member])"))
            stated.append("App check 2: an assignment a reassign records names someone holding `member` of the list")
        elif "reassign" in steps_of and "assignee member" in [k for _, k, _ in self.checks.get("reassign", [])]:
            # App check 2 folded into App check 22 (the unit `app: the designs' moves that need no ruling`, cross.md)
            out.append(("A_App_check_22_assignee", "App check 22", f"(S.act' = {ident('reassign')} and S.ans' = Ok) "
                        f"implies (all a: S.asg' - S.asg | holds[a.assignee, S.onL', Member])"))
            stated.append("App check 22: an assignment a reassign records names someone holding `member` of the list")
        if "claim" in steps_of and re.search(r"claim: claim MUST be Assignment's Assign whose assignee is the caller",
                                             self.text):
            out.append(("A_Glue_claim", "Glue, claim", f"(S.act' = {ident('claim')}) implies (all a: S.asg' - S.asg | "
                                                       f"a.assignee = S.caller')"))
            stated.append("Glue, claim: an assignment a claim records names the caller")
        if "move to list" in self.recall_checks and "move to list" in steps_of:
            out.append(("A_App_check_42", "App check 42", f"(S.act' = {ident('move to list')} and S.ans' = Ok) implies "
                        f"(no a: S.activeA' | a.atask = S.onT' and not holds[a.assignee, S.newL', Member])"))
            stated.append("App check 42: after a move to list, no active assignment of the task names someone without "
                          "`member` of the new list")
        for who, whom in (("remove agent", "the agent"), ("remove person", "the person")):
            if who in self.recall_checks and who in steps_of:
                rc = self.recall_checks[who]
                out.append((lab(rc) if who == "remove agent" else f"A_{rc.replace(' ', '_')}_{who.replace(' ', '_')}", rc,
                            f"(S.act' = {ident(who)} and S.ans' = Ok) implies "
                            f"(no a: S.activeA' | a.assignee = S.newA' and a.atask in S.tlist.(S.onL') and "
                            f"a.atask not in S.done)"))
                stated.append(f"{rc}: after a {who}, no active assignment of a task of the list not done "
                              f"names {whom}")
        # read list's row (App check 24 until the unit `app: Shared Todo's reads come from the bonds`, 2026-12-23):
        # it calls Assignment's Active For of each task and answers each task with its active assignment
        row = next((c for a, c, _ in R.app_rows(self.text) if a == "read list"), "")
        if "read list" in steps_of and "Assignment's Active For" in row and re.search(r"\beach with its active assignment\b", row):
            out.append(("A_App_check_24", "the read list row", f"(S.act' = {ident('read list')} and S.ans' = Ok) implies "
                        f"(all k: TaskId, a: Assignment | k -> a in S.shown' implies a in S.activeA)"))
            stated.append("the read list row (Term active assignee): the assignment read list answers as a task's active one "
                          "is the one Assignment's Active For answers, an active assignment of the task")
        return out

    def plants(self) -> list[tuple[str, str, list[str]]]:
        return [(p, v[1], v[2]) for p, v in APP_PLANTS.items()]


def is_app(page: Path) -> bool:
    return "apps" in page.parts and page.suffix == ".md"
