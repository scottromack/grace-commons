#!/usr/bin/env python3
"""The time-model printer: from an atom's resolved rules, an Alloy 6 model of its records over time, with the rules
that compare states across time stated as temporal assertions (unit `proof: generated Alloy 6 time models catch Task's
three missed twins`, Scott 2026-12-06 11:55 to 11:56 PM Central: "yes"). Nothing in the model is written by hand: every
signature, step and assertion is printed from the page's own lines, and a rule or phrase the printer has no form for is
reported, never filled in.

    python3 tools/grace/alloy_time.py library/atoms/task.idd [--out <file.als>] [--plant <fault>] [--steps N]
                                      [--scope N] [--json] [--plants]

What it reads: group.py's grouping (each action's signature and its effect rules), resolve.py's shapes for those rules,
and the page's Term lines for a set an effect's condition names (Term active set). What it prints:

- one signature for the record (`Identity 1: The atom MUST identify a <record> by the <key>`), with a `var` relation
  for its key and for each field a stated rule or a printed condition reads; a field of an instant is printed as the
  set of records that carry one, since a condition reads only whether it is there (Term removed: carrying a removal
  instant); a field no stated rule and no printed condition reads is left out, and named in the report;
- the store as a `var` set of records, and the seam's allocation as a `var` set of keys (`Identity 2: The host MUST
  allocate a <key> for [<Action>] at the atom's seam`): an allocation takes a key the seam has never allocated
  (Execution Contract Logic confinement 16: an id the host allocates is supplied to one call);
- one step per action that writes, printed from its effect shapes: `record EXACTLY ONE <record>` under its condition
  (where the condition does not hold the call writes nothing), `give <field> <input>`, `stand the <record> in
  <member>`, `stamp <field> from the injected now`, `replace <field> with blank | <normalized input>`, and `take out
  EVERY <record> carrying <input>`; the journal's `append` and the event's `carry` write no record and are not
  printed; a call whose key addresses no record in the store writes nothing (the refusal not-known writes nothing);
  every other guard is left out, which lets more calls write than the page does, so an assertion that holds holds of
  the page's steps too, and a counterexample is read against the page before it is reported;
- the rules over time (three forms from Task; the rest added by `proof: generated checks for List`):
    `The atom|host MUST NOT reuse a <key>`: a key that enters the store was never carried by a record in it;
    `[<Action>] MUST NOT take a <key> from the business caller`, and `[<Action>] MUST give the <record> the <key> the
      host allocated for the call`: the key of a record <Action> records is the one the seam allocates in that step;
    `The atom MUST NOT identify a <record> by the <field>`: a record that enters the store does not take the key of a
      record that carried a matching <field> in the store before;
    `A <key> MUST NOT name two <record> records`: no two records the store holds carry one key, and a key that enters
      the store was never carried before;
    `A <key> a deleted <record> carried MUST NOT name a <record> again`, and `The atom MUST NOT take a deleted
      <record> back`: a key whose record leaves the store is carried by no record in it ever after (a record is its
      key, Identity 1, so a record back is its key back);
    `A <record>'s <field> MUST NOT change between two versions of the <record>`: two records carrying one key in two
      states one after the other carry one <field>;
    `An action MUST NOT change a <record>'s <key>`, and `A <key> MUST NOT change`: a record the store holds in two
      states one after the other carries one key in both.
  A rule the one-call printer (rocq_statements.py) leaves, by resolve.py's verdict, that no form matches is reported
  under `no form` (the identity and seam rules the model is built from aside, and the Checks, which restate rules).
- an action the seam allocates a key for whose effect gives the record that key records one record (List's [Make
  List]); `give` or `replace` of a carried field takes the input the call carries (List's [Rename List], Task's
  [Move]); `take out the <record>` takes out the record the call's key addresses (List's [Delete List]); an action
  whose writes touch only fields the model leaves out is still a step, its record keeping every carried field; a
  field a recording step gives no value is reported under `fields left free`.

`--plant <fault>` prints the model with one planted fault, written against the page's rule of the form it breaks
(`--plants` lists the plants a page takes, each with that rule):
    identify-by-description  (identify) [Add] records the new task under the key of a task in the store that carries
                             the description, a removed one included (the twin task-buggy-add-reuses-deleted-id);
    take-caller-key          (caller) the allocating action takes a key input from the caller and records under it,
                             allocating nothing (the twin task-buggy-add-takes-caller-id);
    reuse-freed-key          (reuse) the seam allocates a key no record in the store carries, rather than one it never
                             allocated (the twin task-buggy-add-reuses-freed-id);
    rewrite-key              (key fixed) the first step that writes an addressed record writes it under another key,
                             one no record in the store carries (Task: [Edit], as task-buggy-edit-renumbers);
    change-fixed-field       (field fixed) the first step that writes an addressed record changes the field the rule
                             fixes (List: [Rename List] changes the author).
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

# a plant: the form of the rule it breaks (the page's rule of that form is named in the model's head)
PLANTS = {
    "identify-by-description": "identify",
    "take-caller-key": "caller",
    "reuse-freed-key": "reuse",
    "rewrite-key": "key fixed",
    "change-fixed-field": "field fixed",
}


def ident(words: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", words.lower()).strip("_")


def sig(words: str) -> str:
    return "".join(w.capitalize() for w in re.split(r"[^A-Za-z0-9]+", words) if w)


def strip_the(t: str) -> str:
    t = re.sub(r"^(the|a|an)\s+", "", t.strip())
    t = re.sub(r"^\w+ 's ", "", t)            # "the task 's description" -> "description"
    return t


class Printer:
    def __init__(self, page: Path):
        self.page = page
        self.text = page.read_text()
        self.rules = {}
        for line in self.text.splitlines():
            m = re.match(r"^\s*([A-Z][\w -]*? \d+(?:\.\d+)?[a-z]?): (.*)$", line)
            if m:
                self.rules[m.group(1)] = m.group(2)
        self.terms = {}
        for line in self.text.splitlines():
            m = re.match(r"^Term ([^:]+): (.*)$", line)
            if m:
                self.terms[m.group(1).strip()] = m.group(2)
        self.group = json.loads(self._run("group.py", "--json"))
        resolved = json.loads(self._run("resolve.py", "--json"))
        self.shapes = {r["label"]: r for r in resolved}
        self.report = {"page": str(page), "stated": [], "unstated": [], "fields left out": [], "effects left out": [],
                       "steps": [], "guards left out": [], "no form": [],
                       "fields left free": []}

    _cache: dict = {}

    def _run(self, tool: str, *args: str) -> str:
        # group.py and resolve.py read the page alone, so one page is read once per process (the plants reprint it)
        k = (tool, str(self.page), self.text, args)
        if k in Printer._cache:
            return Printer._cache[k]
        p = subprocess.run([sys.executable, str(HERE / tool), str(self.page), *args], capture_output=True, text=True,
                           check=True, cwd=ROOT)
        Printer._cache[k] = p.stdout
        return p.stdout

    # ---- the record, its key, the seam ---------------------------------------------------------------
    def record_and_key(self):
        for lab, t in self.rules.items():
            m = re.match(r"The atom MUST identify an? (.+?) by the (.+?)\.$", t)
            if m and lab.startswith("Identity"):
                # "by the list's list id": the key is the record's own field
                return m.group(1), re.sub(rf"^{re.escape(m.group(1))}'s ", "", m.group(2)), lab
        raise SystemExit("no `The atom MUST identify a <record> by the <key>` rule: nothing to print")

    def seam_actions(self, key: str):
        out = []
        for lab, t in self.rules.items():
            m = re.match(rf"The host MUST allocate (?:an?|the) {re.escape(key)} for \[([^\]]+)\] at the atom's seam\.$", t)
            if m:
                out.append((m.group(1), lab))
        return out

    # ---- the term a condition names --------------------------------------------------------------------
    def set_clauses(self, name: str, record: str):
        """Term <name>: of one <x>, the <record>s that carry the <x>'s <field>, whose <field> EQUALS <member> and that
        carry no <field>. Returns [(kind, field, value)], or None with why."""
        t = self.terms.get(name)
        if t is None:
            return None, f"no Term {name}"
        m = re.match(rf"of one (\w[\w ]*?), the {record}s (.*)\.$", t)
        if not m:
            return None, f"Term {name} is not of the form `of one <x>, the {record}s ...`"
        rest = m.group(2)
        out = []
        for part in re.split(r",\s*(?:and\s+)?|\s+and\s+", rest):
            part = part.strip()
            if not part:
                continue
            if mm := re.match(r"that carry the \w[\w ]*?'s (.+)$", part):
                out.append(("param", mm.group(1), None))
            elif mm := re.match(r"whose (.+?) EQUALS (\S+)$", part):
                out.append(("equals", mm.group(1), mm.group(2)))
            elif mm := re.match(r"that carry no (.+)$", part):
                out.append(("absent", mm.group(1), None))
            else:
                return None, f"Term {name}: no form for `{part}`"
        return out, None

    @staticmethod
    def gives_allocated_key(shapes, key: str) -> bool:
        """`give the <record> the <key> the host allocated for the call`: the key, from the seam's allocation."""
        return any(s["shape"] == "constant" and s["detail"].get("constant") == "allocated"
                   and s["detail"].get("field") == key for s in shapes)

    # ---- the rules over time -------------------------------------------------------------------------------
    def over_time(self, record: str, key: str):
        """Every rule of the page a form below matches, as (form, label, argument, text). A rule the one-call printer
        (rocq_statements.py) leaves, by resolve.py's verdict (a test or a contract not lowered, or a phrase that stops),
        that no form matches is reported under `no form`: the model does not state it."""
        R, K = re.escape(record), re.escape(key)
        forms = [
            ("reuse", rf"The (?:atom|host) MUST NOT reuse an? {K}\.$"),
            ("caller", rf"\[([^\]]+)\] MUST NOT take an? {K} from the business caller\.$"),
            ("allocated", rf"\[([^\]]+)\] MUST give the {R} the {K} the host allocated for the call\.$"),
            ("identify", rf"The atom MUST NOT identify an? {R} by the (.+?)\.$"),
            ("names one", rf"An? {K} MUST NOT name two {R} records\.$"),
            ("never again", rf"An? {K} an? deleted {R} carried MUST NOT name an? {R} again\.$"),
            ("never again", rf"The atom MUST NOT take an? deleted {R} back\.$"),
            ("field fixed", rf"An? {R}'s (.+?) MUST NOT change between two versions of the {R}\.$"),
            ("key fixed", rf"An action MUST NOT change an? {R}'s {K}\.$"),
            ("key fixed", rf"An? {K} MUST NOT change\.$"),
        ]
        out = []
        for lab, t in self.rules.items():
            for kind, pat in forms:
                if m := re.match(pat, t):
                    out.append((kind, lab, m.group(1) if m.groups() else None, t))
                    break
        matched = {lab for _, lab, _, _ in out}
        structure = {lab for lab, t in self.rules.items()
                     if re.match(rf"The atom MUST identify an? {R} by ", t)
                     or re.match(rf"The host MUST allocate (?:an?|the) {K} for ", t)}
        for lab, t in self.rules.items():
            sh = self.shapes.get(lab, {})
            left = sh.get("verdict") == "stop" or (sh.get("kind") in ("test", "contract") and sh.get("verdict") == "not lowered here")
            if left and lab not in matched and lab not in structure and not lab.startswith("Check"):
                self.report["no form"].append(f"{lab}: {t}")
        return out

    # ---- the steps ---------------------------------------------------------------------------------------
    def build(self, plant: str | None, steps: int, scope: int) -> str:
        record, key, id_rule = self.record_and_key()
        R, K = sig(record), sig(key)
        kf = ident(key)
        self.report["record"] = f"{record}, keyed by {key} ({id_rule})"
        allocs = self.seam_actions(key)
        alloc_actions = {a for a, _ in allocs}

        # the rules over time, matched first: they decide which fields the model carries
        over_time = self.over_time(record, key)
        against = None
        if plant:
            against = next((x for x in over_time if x[0] == PLANTS[plant]), None)
            if against is None:
                raise SystemExit(f"--plant {plant}: the page has no rule of the form it breaks ({PLANTS[plant]})")
        planted = False
        fields = {}                      # field words -> kind: value | instant | member
        for kind, lab, arg, t in over_time:
            if kind in ("identify", "field fixed"):
                fields[arg] = "value"

        # each writing action's effects, from the shapes
        actions = []
        for name, a in self.group.items():
            sigline = a.get("signature", "")
            m = re.match(r"(\w+)\((.*)\)$", sigline)
            if not m:
                continue
            fn, params = m.group(1), [p.strip() for p in m.group(2).split(",") if p.strip()]
            effects = []
            for e in a.get("effect", []):
                r = self.shapes.get(e["label"], {})
                sh = r.get("shapes", [])
                verbs = [s["detail"]["verb"] for s in sh if s["shape"] == "effect"]
                if not verbs:
                    continue
                effects.append((e["label"], verbs[0], sh, r.get("cond")))
            if not any(v not in ("append", "carry", "order") for _, v, _, _ in effects):
                continue
            actions.append((name, fn, params, effects))

        # what the conditions read: the set a `record` condition names
        conds = {}
        for name, fn, params, effects in actions:
            for lab, verb, sh, cond in effects:
                if verb == "record" and cond:
                    d = cond["pred"]["detail"]
                    rt = d.get("right", {}).get("detail", {})
                    setname = (rt.get("filter") or {}).get("in")
                    if d.get("predicate") == "matches" and d.get("negated") and setname:
                        clauses, why = self.set_clauses(setname, record)
                        if clauses is None:
                            self.report["unstated"].append(f"{lab}: {why}")
                            continue
                        left = d["left"]["detail"]
                        of = (left.get("of") or {}).get("detail", {}).get("input") or left.get("input")
                        param = rt["filter"]["of"]["detail"].get("input")
                        conds[(name, lab)] = (setname, clauses, of, param)
                        for k, f, v in clauses:
                            fields.setdefault(f, "instant" if k == "absent" else ("member" if k == "equals" else "value"))
                        matched = self.terms.get("matches", "")
                        if "normalized form" in matched:
                            # the description a record carries is the normalized one (Operation 1's derived value), so
                            # two match where they are equal; the model's values stand for normalized forms
                            fields.setdefault(strip_the(d["left"]["text"]).replace("normalized ", ""), "value")

        # the members a `stand` effect names, for a member field
        members = {}
        for name, fn, params, effects in actions:
            for lab, verb, sh, cond in effects:
                if verb == "stand":
                    for s in sh:
                        if s["shape"] == "member" and (s["detail"].get("sets") or s["detail"].get("of")):
                            members.setdefault(s["detail"].get("sets") or s["detail"].get("of"), set()).add(s["detail"]["member"])
        # a member field's value set: the members `stand` gives, and any a condition names
        for (_, _), (setname, clauses, _, _) in conds.items():
            for k, f, v in clauses:
                if k == "equals":
                    members.setdefault(f, set()).add(v)

        # ---- print ----
        L = []
        L.append(f"-- {self.page.stem}_time.als: generated by tools/grace/alloy_time.py from {self.page}; do not edit.")
        L.append(f"-- The {record} records over time, the seam's allocation of the {key}, one step per action that writes,")
        L.append("-- and the page's rules over time as temporal assertions. Read the printer's docstring for each form.")
        if plant:
            L.append(f"-- PLANTED FAULT: {plant} (against {against[1]}); not the page.")
        L.append(f"module {ident(self.page.stem)}_time")
        L.append("")
        L.append(f"sig {K} {{}}")
        vsigs = {}
        for f, kind in fields.items():
            if kind == "value":
                vsigs[f] = sig(f)
                L.append(f"sig {sig(f)} {{}}")
            elif kind == "member":
                ms = sorted(members.get(f, []))
                if not ms:
                    self.report["unstated"].append(f"field {f}: no member is named for it")
                    continue
                L.append(f"enum {sig(f)} {{ {', '.join(ms)} }}")
        L.append("")
        L.append(f"-- the {record}s the store may hold (slots); which are held is {R}s below")
        body = [f"  var {kf}: lone {K}"]
        for f, kind in fields.items():
            if kind in ("value", "member"):
                body.append(f"  var {ident(f)}: lone {sig(f)}")
        L.append(f"sig {R} {{\n" + ",\n".join(body) + "\n}")
        L.append(f"var sig {R}s in {R} {{}}                 -- the {record}s the store holds")
        for f, kind in fields.items():
            if kind == "instant":
                L.append(f"var sig {sig(f)} in {R} {{}}        -- the {record}s carrying a {f} (Term removed reads only that)")
        L.append(f"var sig Allocated in {K} {{}}          -- the {key}s the seam has allocated ({', '.join(l for _, l in allocs)}; Logic confinement 16)")
        L.append("")
        inst = [f for f, k in fields.items() if k == "instant"]
        L.append(f"fact init {{ no {R}s and no Allocated" + "".join(f" and no {sig(f)}" for f in inst) + " }")
        L.append("")
        # frame helper: every record but those named keeps every field
        flds = [kf] + [ident(f) for f, k in fields.items() if k in ("value", "member")]
        L.append(f"pred keep[t: {R}] {{ " + " and ".join(f"t.{x}' = t.{x}" for x in flds) + " }")
        L.append("pred keep_sets[ex: set " + R + "] {")
        for f in inst:
            L.append(f"  {sig(f)}' - ex = {sig(f)} - ex")
        L.append("}")
        L.append("pred stutter { " + f"{R}s' = {R}s and Allocated' = Allocated" + "".join(f" and {sig(f)}' = {sig(f)}" for f in inst)
                 + f" and all t: {R} | keep[t] }}")
        L.append("")

        trans = ["stutter"]
        for name, fn, params, effects in actions:
            pdecl, pnames = [], {}
            for p in params:
                if p == key:
                    pdecl.append(f"k: {K}")
                    pnames[p] = "k"
                elif p in fields and fields[p] in ("value",):
                    pdecl.append(f"in_{ident(p)}: {sig(p)}")
                    pnames[p] = f"in_{ident(p)}"
                elif p.startswith("new ") and p[4:] in fields and fields[p[4:]] == "value":
                    pdecl.append(f"in_{ident(p)}: {sig(p[4:])}")
                    pnames[p] = f"in_{ident(p)}"
                else:
                    pnames[p] = None
            planted_caller = plant == "take-caller-key" and name in alloc_actions
            if planted_caller:
                pdecl.append(f"in_caller_{kf}: {K}")
            lines, used = [], []
            record_eff = [e for e in effects if e[1] == "record"]
            takeout_eff = [e for e in effects if e[1] == "take out"]
            # `[Make List] MUST give the list the list id the host allocated for the call`: an action the seam
            # allocates a key for, giving the record that key, records one record (Identity 2's action)
            alloc_give = [e for e in effects if e[1] == "give" and self.gives_allocated_key(e[2], key)]
            if not record_eff and name in alloc_actions and alloc_give:
                record_eff = alloc_give[:1]
            if record_eff:
                lab, verb, sh, cond = record_eff[0]
                c = conds.get((name, lab))
                new_assign = []
                for lab2, verb2, sh2, cond2 in effects:
                    if verb2 == "give" and self.gives_allocated_key(sh2, key):
                        used.append(lab2)          # the key line below gives it
                    elif verb2 == "give":
                        f = next((s["detail"]["field"] for s in sh2 if s["shape"] == "field"), None)
                        inp = next((s["detail"]["input"] for s in sh2 if s["shape"] == "input"), None)
                        if f in fields and pnames.get(inp):
                            new_assign.append(f"r.{ident(f)}' = {pnames[inp]}")
                            used.append(lab2)
                        else:
                            self.report["effects left out"].append(f"{name} {lab2}: give {f} (a field no stated rule or condition reads)")
                    elif verb2 == "stand":
                        mem = [s["detail"]["member"] for s in sh2 if s["shape"] == "member" and (s["detail"].get("sets") or s["detail"].get("of")) in fields]
                        fset = next((s["detail"].get("sets") or s["detail"].get("of") for s in sh2 if s["shape"] == "member" and (s["detail"].get("sets") or s["detail"].get("of")) in fields), None)
                        if fset in fields:
                            new_assign.append(f"r.{ident(fset)}' = {mem[0]}")
                            used.append(lab2)
                    elif verb2 == "record":
                        for s in sh2:
                            if s["shape"] == "derived" and "normalized" in s["text"]:
                                inp = s["detail"]["of"]["detail"]["input"]
                                f = inp
                                if f in fields and pnames.get(inp):
                                    new_assign.append(f"r.{ident(f)}' = {pnames[inp]}")
                        used.append(lab2)
                    elif verb2 == "stamp":
                        f = next((s["detail"]["field"] for s in sh2 if s["shape"] == "field"), None)
                        if f in fields:
                            new_assign.append(f"r in {sig(f)}'")
                            used.append(lab2)
                        else:
                            self.report["effects left out"].append(f"{name} {lab2}: stamp {f} (a field no stated rule or condition reads)")
                    elif verb2 in ("append", "carry"):
                        pass
                    else:
                        self.report["effects left out"].append(f"{name} {lab2}: {verb2} (no form beside record)")
                for f in inst:
                    if not any(a.startswith(f"r in {sig(f)}'") for a in new_assign):
                        new_assign.append(f"r not in {sig(f)}'")
                # the condition
                guard = "none"
                if c:
                    setname, clauses, of, param = c
                    parts = []
                    for k, f, v in clauses:
                        if k == "param":
                            parts.append(f"t.{ident(f)} = {pnames.get(param)}")
                        elif k == "equals":
                            parts.append(f"t.{ident(f)} = {v}")
                        elif k == "absent":
                            parts.append(f"t not in {sig(f)}")
                    match_field = of
                    parts.append(f"t.{ident(match_field)} = {pnames.get(of)}")
                    guard = f"(no t: {R}s | " + " and ".join(parts) + ")"
                elif cond:
                    self.report["unstated"].append(f"{name} {lab}: condition `{cond['pred']['text']}` has no form here")
                # the key
                if planted_caller:
                    key_line = f"r.{kf}' = in_caller_{kf} and Allocated' = Allocated"
                elif name in alloc_actions:
                    pool = f"{K} - {R}s.{kf}" if plant == "reuse-freed-key" else f"{K} - Allocated"
                    key_line = f"(some i: {pool} | r.{kf}' = i and Allocated' = Allocated + i)"
                    if plant == "identify-by-description":
                        mf = [f for f, k in fields.items() if k == "value"][0]
                        key_line = (f"((some q: {R}s | q.{ident(mf)} = {pnames.get(mf)}) implies "
                                    f"(some q: {R}s | q.{ident(mf)} = {pnames.get(mf)} and r.{kf}' = q.{kf} and Allocated' = Allocated) "
                                    f"else {key_line})")
                else:
                    self.report["unstated"].append(f"{name}: records a {record} and no rule says where its {key} comes from")
                    continue
                given = {a.split("'")[0].split(".", 1)[1] for a in new_assign if a.startswith("r.")}
                free = [f for f, k in fields.items() if k in ("value", "member") and ident(f) not in given]
                if free:
                    self.report["fields left free"].append(
                        f"{name}: {', '.join(free)} (no rule of the page gives it; any value the model can draw)")
                lines.append(f"  {guard} implies (some r: {R} - {R}s |" if guard != "none" else f"  (some r: {R} - {R}s |")
                lines.append(f"      {R}s' = {R}s + r and {key_line} and")
                if new_assign:
                    lines.append("      " + " and ".join(new_assign) + " and")
                lines.append(f"      (all t: {R} - r | keep[t]) and keep_sets[r])")
                if guard != "none":
                    lines.append("  else stutter")
                self.report["steps"].append(f"{name}: record, under {c[0] if c else 'no condition'} ({', '.join(sorted(set(used)))})")
            elif takeout_eff:
                lab, verb, sh, cond = takeout_eff[0]
                look = next((s for s in sh if s["shape"] == "lookup"), None)
                carr = (look or {}).get("detail", {}).get("filter", {}).get("carrying", {}).get("detail", {}).get("input")
                addressed = not look and "k" in pnames.values() and any(
                    s["shape"] == "derived" and s["detail"].get("term") == record or strip_the(s["text"]) == record
                    for s in sh if s["shape"] in ("derived", "field"))
                if look and look["detail"].get("quant") == "every" and carr in fields and pnames.get(carr):
                    lines.append(f"  {R}s' = {R}s - {{ t: {R}s | t.{ident(carr)} = {pnames[carr]} }} and Allocated' = Allocated and")
                    lines.append(f"  (all t: {R} | keep[t]) and keep_sets[none]")
                    self.report["steps"].append(f"{name}: take out every {record} carrying the {carr} ({lab})")
                elif addressed:
                    # `[Delete List] MUST take out the list`: the record the call's key addresses
                    lines.append(f"  (some r: {R}s | r.{kf} = k and {R}s' = {R}s - r and Allocated' = Allocated and")
                    lines.append(f"      (all t: {R} | keep[t]) and keep_sets[none]")
                    lines.append(f"  ) or ((no r: {R}s | r.{kf} = k) and stutter)")
                    self.report["steps"].append(f"{name}: take out the addressed {record} ({lab}); no {record} carries the {key}: writes nothing")
                else:
                    self.report["unstated"].append(f"{name} {lab}: take out of no form here")
                    continue
            else:
                if "k" not in pnames.values():
                    self.report["unstated"].append(f"{name}: writes, and its call carries no {key} to address a record")
                    continue
                sets, assigns, labs = {}, [], []
                for lab2, verb2, sh2, cond2 in effects:
                    if verb2 in ("append", "carry"):
                        continue
                    vi = next(i for i, s in enumerate(sh2) if s["shape"] == "effect")
                    fl = [s for s in sh2[vi:] if s["shape"] in ("field", "fields")] or [s for s in sh2 if s["shape"] in ("field", "fields")]
                    f = strip_the(fl[0]["text"]) if fl else None
                    if verb2 == "stamp" and f in fields and fields[f] == "instant":
                        sets[f] = f"{sig(f)}' = {sig(f)} + r"
                        labs.append(lab2)
                    elif verb2 == "replace" and f in fields and fields[f] == "instant":
                        if any(s["shape"] == "constant" and s["detail"].get("constant") == "blank" for s in sh2):
                            sets[f] = f"{sig(f)}' = {sig(f)} - r"
                            labs.append(lab2)
                    elif verb2 in ("replace", "give") and f in fields and fields[f] == "value":
                        # the normalized input (Task's [Edit]) or the input as the call carries it (List's [Rename
                        # List], Task's [Move]), named after the effect verb
                        inp = next((s["detail"]["of"]["detail"]["input"] for s in sh2 if s["shape"] == "derived" and s["detail"].get("of")), None)
                        inp = inp or next((s["detail"]["input"] for s in sh2[vi:] if s["shape"] == "input"), None)
                        if pnames.get(inp):
                            assigns.append(f"r.{ident(f)}' = {pnames[inp]}")
                            labs.append(lab2)
                        else:
                            self.report["effects left out"].append(f"{name} {lab2}: {verb2} {f} (from no input the model carries)")
                    elif verb2 == "stand":
                        mem = [s["detail"]["member"] for s in sh2 if s["shape"] == "member" and (s["detail"].get("sets") or s["detail"].get("of")) in fields]
                        fset = next((s["detail"].get("sets") or s["detail"].get("of") for s in sh2 if s["shape"] == "member" and (s["detail"].get("sets") or s["detail"].get("of")) in fields), None)
                        if fset in fields and mem:
                            assigns.append(f"r.{ident(fset)}' = {mem[0]}")
                            labs.append(lab2)
                    else:
                        self.report["effects left out"].append(f"{name} {lab2}: {verb2} {f or ''} (a field no stated rule or condition reads)".replace("  ", " "))
                if not labs:
                    self.report["steps"].append(f"{name}: the addressed {record} keeps every field the model carries "
                                                f"(its writes touch only fields left out); no {record} carries the {key}: writes nothing")
                changed = {a.split("'")[0].split(".")[1] for a in assigns}
                keep_l = [f"r.{x}' = r.{x}" for x in flds if x not in changed]
                # rewrite-key: the first step that writes an addressed record writes it under another key, one no
                # record in the store carries; change-fixed-field: it changes the field the rule fixes
                hit = {"rewrite-key": kf, "change-fixed-field": ident(against[2]) if against and against[2] else None}.get(plant or "")
                if hit and not planted and f"r.{hit}' = r.{hit}" in keep_l:
                    extra = f" and r.{hit}' not in {R}s.{hit}" if plant == "rewrite-key" else ""
                    keep_l[keep_l.index(f"r.{hit}' = r.{hit}")] = f"r.{hit}' != r.{hit} and some r.{hit}'{extra}"
                    planted = True
                keeps = " and ".join(keep_l)
                lines.append(f"  (some r: {R}s | r.{kf} = k and")
                lines.append("      " + " and ".join(assigns + [keeps] if keeps else assigns) + " and")
                lines.append(f"      {R}s' = {R}s and Allocated' = Allocated and (all t: {R} - r | keep[t]) and")
                for f in inst:
                    lines.append("      " + sets.get(f, f"{sig(f)}' = {sig(f)}") + " and")
                lines[-1] = lines[-1].rstrip(" and")
                lines.append(f"  ) or ((no r: {R}s | r.{kf} = k) and stutter)")
                if labs:
                    self.report["steps"].append(f"{name}: the addressed {record} ({', '.join(labs)}); no {record} carries the {key}: writes nothing")
            L.append(f"pred {fn}[{', '.join(pdecl)}] {{")
            L.extend(lines)
            L.append("}")
            L.append("")
            args = ", ".join(d.split(":")[0] for d in pdecl)
            decl = ", ".join(pdecl)
            trans.append(f"(some {decl} | {fn}[{args}])" if pdecl else f"{fn}")
        L.append("fact transitions { always (" + "\n  or ".join(trans) + ") }")
        L.append("")

        # the guards left out
        for name, fn, params, effects in actions:
            g = self.group[name].get("guard", [])
            if g:
                self.report["guards left out"].append(f"{name}: {', '.join(x['label'] if isinstance(x, dict) else str(x) for x in g)}")

        # ---- the assertions ----
        checks = []
        for kind, lab, arg, t in over_time:
            L.append(f"-- {lab}: {t}")
            if kind == "reuse":
                L.append(f"-- A {key} that enters the store was never carried by a {record} in it.")
                L.append(f"assert {sig(lab)} {{ always all i: {K} | (some r: {R}s' - {R}s | r.{kf}' = i) implies not (once i in {R}s.{kf}) }}")
            elif kind in ("caller", "allocated"):
                L.append(f"-- The {key} of a {record} [{arg}] records is the one the seam allocates in that step.")
                L.append(f"assert {sig(lab)} {{ always all r: {R}s' - {R}s | r.{kf}' in Allocated' - Allocated }}")
            elif kind == "identify":
                f = arg
                if fields.get(f) != "value":
                    L.pop()
                    self.report["unstated"].append(f"{lab}: {f} is no value field the model carries")
                    continue
                L.append(f"-- A {record} that enters the store does not take the {key} of a {record} that carried a matching {f} in it before.")
                L.append(f"assert {sig(lab)} {{ always all i: {K}, d: {sig(f)} | (some r: {R}s' - {R}s | r.{kf}' = i and r.{ident(f)}' = d) implies not (once some q: {R}s | q.{kf} = i and q.{ident(f)} = d) }}")
            elif kind == "names one":
                L.append(f"-- No two {record}s the store holds carry one {key}, and a {key} that enters the store with a {record} was never carried by one before.")
                L.append(f"assert {sig(lab)} {{ always ((all i: {K} | lone r: {R}s | r.{kf} = i) and "
                         f"(all i: {K} | (some r: {R}s' - {R}s | r.{kf}' = i) implies not (once i in {R}s.{kf}))) }}")
            elif kind == "never again":
                L.append(f"-- A {key} whose {record} leaves the store (taken out) is carried by no {record} in it ever after.")
                L.append(f"assert {sig(lab)} {{ always all i: {K} | (some r: {R}s - {R}s' | r.{kf} = i) implies after always i not in {R}s.{kf} }}")
            elif kind == "field fixed":
                L.append(f"-- Two versions of a {record}, in two states one after the other, carry one {arg} (a {record} is its {key}: Identity 1).")
                L.append(f"assert {sig(lab)} {{ always all r: {R}s, q: {R}s' | q.{kf}' = r.{kf} implies q.{ident(arg)}' = r.{ident(arg)} }}")
            elif kind == "key fixed":
                L.append(f"-- A {record} the store holds in two states one after the other carries one {key} in both.")
                L.append(f"assert {sig(lab)} {{ always all r: {R}s & {R}s' | r.{kf}' = r.{kf} }}")
            checks.append(sig(lab))
            self.report["stated"].append(f"{lab}: {t}")
            L.append("")
        for c in checks:
            L.append(f"check {c} for {scope} but {steps} steps")
        # a run, so a check that holds is not vacuous: some record is recorded, taken out and recorded again
        if takeout := [a for a in actions if any(e[1] == 'take out' for e in a[3])]:
            L.append(f"run SomeKeyEntersTwice {{ eventually (some {R}s and eventually (no {R}s and eventually some {R}s)) }} for {scope} but {steps} steps")
        else:
            L.append(f"run SomeRecord {{ eventually some {R}s }} for {scope} but {steps} steps")
        self.report["checks"] = checks
        if plant and not planted and PLANTS[plant] in ("key fixed", "field fixed"):
            raise SystemExit(f"--plant {plant}: no step writes an addressed record that keeps the field")
        return "\n".join(L) + "\n"

    def plants(self) -> list[tuple[str, str]]:
        """The plants this page takes, each with the label of the rule it breaks."""
        record, key, _ = self.record_and_key()
        forms, kept = {}, list(self.report["no form"])
        for kind, lab, _, _ in self.over_time(record, key):
            forms.setdefault(kind, lab)
        self.report["no form"] = kept
        return [(p, forms[f]) for p, f in PLANTS.items() if f in forms]


def main(argv: list[str]) -> int:
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    page = Path(argv[1])
    out = None
    plant = None
    steps, scope = 8, 4
    as_json = "--json" in argv
    if "--out" in argv:
        out = Path(argv[argv.index("--out") + 1])
    if "--plant" in argv:
        plant = argv[argv.index("--plant") + 1]
        if plant not in PLANTS:
            raise SystemExit(f"--plant: one of {', '.join(PLANTS)}")
    if "--steps" in argv:
        steps = int(argv[argv.index("--steps") + 1])
    if "--scope" in argv:
        scope = int(argv[argv.index("--scope") + 1])
    p = Printer(page if page.is_absolute() else ROOT / page)
    if "--plants" in argv:
        for name, lab in p.plants():
            print(f"{name}\t{lab}")
        return 0
    model = p.build(plant, steps, scope)
    if out:
        out.write_text(model)
    else:
        sys.stdout.write(model)
    if as_json:
        print(json.dumps(p.report, indent=2), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
