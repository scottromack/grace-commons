#!/usr/bin/env python3
"""Generate an atom's tests from its page, with no AI (unit `build: Task lowers by form`, step 4;
assets/design/lowering-task.md, *Tests, generated with no AI*).

    python3 tools/grace/gen_tests.py library/atoms/task.idd <out dir> [Action ...]
    python3 tools/grace/gen_tests.py library/apps/shared-todo/index.md demos/todo/app/gen

An app page (the second form) is tested by its tables of runs, one test for each row, through the app's `act`: what
stands before, the call and who makes it, the answer, what stands after (gen_app below). Its names are plain words,
given, when, then; so are those of the atoms in PLAIN (List's, so far).

Named actions are tested alone, as lower_actions.py lowers those alone (an atom built over sittings).

Writes <out dir>/<atom>.test.ts (node:test, run with `npx tsx --test`) beside the generated service, and copies
the test runtime (tools/grace/testdata/test-runtime.ts.txt, AI-built, the shared runtime pieces) beside it.

Two tests for each guard (group.py's guards), one where it fires and one where it does not. A guard's condition
is resolve.py's `cond`; each atom of it is one form the generator reads, with a way to make it true, a way to make
it false, and its truth over the test's world (the oracle). The expected answer is the first guard, in the refuses
line's order, whose condition holds in the world: the page's answer, not the code's. An atom in no form here stops
the generation at its rule and names it; it never guesses.

The world is the addressed record and two others: one more of its list (the one a match finds) and one of
another list. A record in a value-set member carries what the page's State rules say that member carries
(`A <member> <record> MUST carry ...`).
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import unicodedata
from copy import deepcopy
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import group as G  # noqa: E402
import lower_types as T  # noqa: E402
import resolve as R  # noqa: E402

MALFORMED = "x\udc00"   # the test runtime's isMalformed answers yes for a lone surrogate (Execution Contract Input 1)
BLANK = "  "            # GRACE-lang Term blank: White_Space only
T0, T1, NOW = "2026-11-20T09:00:00Z", "2026-11-25T09:00:00Z", "2026-11-30T12:00:00Z"
LATER = "2026-12-31T09:00:00Z"   # an instant after now (Credential's supplied expiry instant, well-formed and live)
RESERVED = {"delete", "new", "class", "function", "default", "in", "var", "set"}
# a calendar date as a call carries it (Due Date's due day, Term calendar date): one of the date range, one the calendar
# holds no day for (Term calendar date: `2028-02-29 but not 2026-02-29`), and one below the range's first date
DATE_OK, DATE_NOT, DATE_BELOW = "2026-12-09", "2026-02-29", "0000-12-31"


def date_range_of(lx) -> tuple[str, str] | None:
    """Term date range: `the calendar dates from 0001-01-01 through 9999-12-31` (Due Date, Calendar Time): its ends."""
    m = re.match(r"the calendar dates from (\d{4}-\d\d-\d\d) through (\d{4}-\d\d-\d\d)", (lx.terms.get("date range") or "")
                 if lx else "")
    return (m.group(1), m.group(2)) if m else None


def date_input(lx, i: str | None) -> bool:
    """An input or field the page's Term says is a calendar date (Due Date's `Term due day: the calendar date ...`)."""
    return bool(i and lx and date_range_of(lx) and (lx.terms.get(i) or "").startswith("the calendar date"))


def in_date_range(lx, v) -> bool:
    """Whether a value names a calendar date of the date range, as written `YYYY-MM-DD` (rt.readDate) and by Term
    calendar date's month lengths (the generated inDateRange)."""
    m = re.match(r"^(\d{4})-(\d\d)-(\d\d)$", v) if isinstance(v, str) else None
    if not m:
        return False
    y, mo, d = (int(x) for x in m.groups())
    leap = y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)
    days = 29 if mo == 2 and leap else 28 if mo == 2 else 30 if mo in (4, 6, 9, 11) else 31
    lo, hi = date_range_of(lx)
    return 1 <= mo <= 12 and 1 <= d <= days and lo <= v <= hi

# the same membership in the harness's TypeScript, for a Check over records (Due Date Check 4.1)
DATE_IN_TS = ("((s: any) => { const m = typeof s === \"string\" ? /^(\\d{4})-(\\d{2})-(\\d{2})$/.exec(s) : null; if (!m) "
              "return false; const y = +m[1], mo = +m[2], d = +m[3]; const leap = y % 4 === 0 && (y % 100 !== 0 || "
              "y % 400 === 0); const n = mo === 2 ? (leap ? 29 : 28) : [4, 6, 9, 11].includes(mo) ? 30 : 31; "
              "return mo >= 1 && mo <= 12 && d >= 1 && d <= n && s >= LO && s <= HI; })")


# the one value the test runtime declares no setting per value for (rt.<bound>For, Credential's defaultValidityFor):
# a credential type naming no default validity
NO_SETTING = "a type with no default"


class Stop(Exception):
    pass


_LX = None   # the page's lexicon, set by World, for the forms that read a Term (the class form)


def LX_CLASS(t) -> bool:
    return bool(_LX is not None and class_term(_LX, t))


class Bytes:
    """A sequence of n bytes in the world (Term data: a sequence of bytes), printed as an array the test builds."""
    def __init__(self, n: int, fill: int = 97):
        self.n, self.fill = n, fill

    def __len__(self) -> int:
        return self.n

    def __eq__(self, o) -> bool:
        return isinstance(o, Bytes) and (o.n, o.fill) == (self.n, self.fill)

    def ts(self) -> str:
        return f"Array({self.n}).fill({self.fill})"


NOT_BYTES = 42                       # the page's own `append(42)`: a value that is no sequence of bytes
LEDGER = [108, 101, 100, 103, 101, 114]   # the stream `ledger` of the page's examples, as bytes


def ts_value(v) -> str:
    return v.ts() if isinstance(v, Bytes) else json.dumps(v)


def is_bytes(v) -> bool:
    return isinstance(v, Bytes) or (isinstance(v, list) and all(isinstance(x, int) and 0 <= x < 256 for x in v))


def normalize(s: str) -> str:
    if not isinstance(s, str):
        return s   # a value that is no string (gen_cases' NON_STRING) is no blank text: itself
    try:
        return unicodedata.normalize("NFC", s.strip())
    except Exception:  # a malformed value normalizes to itself; the malformed guard answers first
        return s.strip()


def member_required(text: str, record: str, member: str) -> set[str]:
    out: set[str] = set()
    for m in re.finditer(rf"^State \d+: (?:A|EVERY) {re.escape(member)} {re.escape(record)} MUST carry (.+)\.$",
                         text, re.M):
        out |= {f.strip() for f in re.split(r",\s*|\s+and\s+", m.group(1)) if f.strip()}
    return out


def structured_examples(lx: R.Lexicon, text: str, act: R.Action) -> dict:
    """A structured input (its Term names its own entry, then the ranges it is made of; lower_actions.structured):
    its well-formed and malformed witnesses, read from the page's examples of the action
    (`read({sequence_range: [1, 1]})` -> returns; `read({sequence_range: [-1, 5]})` -> rejected invalid-query),
    keys in the target's camel case. An input with no such pair of examples has none."""
    out = {}
    for i in act.inputs:
        if i in lx.fields or not re.search(r"— an? \[[A-Z][A-Za-z ]*\]: an? [a-z -]+ range\b", lx.terms.get(i, "")):
            continue
        good = bad = None
        for m in re.finditer(rf"`{re.escape(act.sig.split('(')[0])}\((\{{[^`]*\}})\)` → (returns|rejected ([a-z-]+))", text):
            v = json.loads(re.sub(r"([a-z_]+):", r'"\1":', m.group(1)))
            v = {T.lower_camel(k.replace("_", " ")): x for k, x in v.items()}
            if m.group(2) == "returns" and good is None:
                good = v
            elif m.group(3) and m.group(3) != "invalid-stream" and bad is None:
                bad = v
        if good is not None and bad is not None:
            out[i] = (good, bad)
    return out


def read_run(text: str, lx: R.Lexicon) -> dict | None:
    """The run (lower_actions.Lowering.read_run): `For each <x>, the atom MUST hold ONE <group>, the <field>s running
    from the first <field> to the last with none missing`, the group record's key, and Term first <field>."""
    m = re.search(r"^\w[\w ]*? \d+: For each \w[\w ]*?, the atom MUST hold ONE (\w+), the (\w+)s running from the first \2 to "
                  r"the last with none missing\.$", text, re.M)
    if not m:
        return None
    mf = re.match(rf"the {re.escape(m.group(2))} (\d+)\b", lx.terms.get(f"first {m.group(2)}", ""))
    return {"group": lx.identities.get(m.group(1)), "field": m.group(2), "first": int(mf.group(1)) if mf else 1}


def matched_fields(lx: R.Lexicon) -> list[str]:
    """The record's fields Term matches compares (`the grant's subject reference EQUALS the pair's ...`)."""
    return [f for f in re.findall(rf"the {re.escape(lx.record)}'s ([a-z ]+?) EQUALS", lx.terms.get("matches", ""))
            if f in lx.fields]


def matched_input(lx: R.Lexicon, act: R.Action, f: str) -> str | None:
    """The action's input a matched field is compared with: the field's own phrase, or the input its projection
    spells (`subject ref` for the Subject Reference field projected subject_ref)."""
    return next((i for i in act.inputs if i == f or i.replace(" ", "_") == lx.fields[f]), None)


# Example members of a set a Term defines by an outside standard, which no rule of the page can generate: (a member
# for a key, a value that is no member). Term valid emails: the HTML Living Standard's valid email address.
EXAMPLES = {
    "valid emails": (lambda k: f"{k}@example.com", "not an email"),
}
# whether a value is a member, as the runtime decides it (demos/todo/runtime/runtime.ts, the same pattern)
EXAMPLE_TEST = {
    "valid emails": re.compile(r"^[a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?"
                               r"(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$").match,
}
WS = "".join(chr(c) for c in range(0x110000) if chr(c).isspace()) + "\u0085"


def trim(v):
    """GRACE-lang Term blank's White_Space taken off both ends (runtime.ts trim); an absent value trims to ''."""
    return "" if v is None else str(v).strip(WS)


def trimmed_terms(lx) -> dict[str, str]:
    """Term <x>: `a <input> as the call carries it, with its leading and trailing whitespace taken off` (lower_actions)."""
    return {t: m.group(1) for t, d in lx.terms.items()
            if (m := re.match(r"an? ([a-z ]+?) as the call carries it, with its leading and trailing whitespace taken "
                              r"off \(GRACE-lang Term blank\)\.?$", d))}


def page_normalize(lx, inp: str, v: str) -> str:
    """The page's own normalization of an input (Term normalized <input>: Profile's email, trimmed and A to Z lowered),
    or the description policy."""
    d = lx.terms.get(f"normalized {inp}", "")
    if "every letter A to Z made the matching letter a to z" in d:
        return re.sub(r"[A-Z]", lambda m: m.group(0).lower(), trim(v))
    return normalize(v)


class World:
    def __init__(self, lx: R.Lexicon, text: str, act: R.Action):
        global _LX
        _LX = lx
        self.lx, self.text, self.act = lx, text, act
        self.key = next((p for p, f in lx.fields.items() if f == f"{lx.record}_id".replace(" ", "_")), None)
        if len(lx.keys) == 1 and lx.keys[0] in lx.fields and lx.keys[0] != self.key and self.key:
            # the page's own Identity key where it differs from `<record> id` (Session's session token digest), as the
            # lowering keys it (lower_actions.py); the record id is then a second value the host allocates
            self.more_alloc = [self.key]
            self.key = lx.keys[0]
        # a key of several parts (Ordering's entry: list id and item id), each an input of the action
        self.keys = [self.key] if self.key else list(lx.keys)
        self.run = read_run(text, lx)
        # the input filling each key part: its own name, or the input the page gives as the key (Profile's `the actor id
        # as the profile's owner`), as lower_actions.key_inputs reads it
        self.key_inputs = {k: next((i for a in lx.actions.values() for i in a.inputs if re.search(
            rf"\bthe {re.escape(i)} as the {re.escape(lx.record)}'s {re.escape(k)}\b", text)), k) for k in self.keys}
        # a field held as a value a set Term defined by an outside standard must hold (Profile's email, `IS NOT IN the
        # valid emails`): each record a member of its own, from EXAMPLES
        self.example_fields = {f: t for t in EXAMPLES if t in lx.terms for f in lx.fields
                               if re.search(rf"\bthe normalized {re.escape(f)} IS NOT IN the {re.escape(t)}\b", text)}
        self.group_field = next((p for p in lx.fields if p.endswith(" id") and p not in self.keys
                                 and p not in lx.field_of and p in T.required_fields(text, lx.record)), None)
        # (a field of another record groups nothing; nor does an optional one, Credential's successor credential id)
        self.desc = next((p for p in lx.fields if p == "description"), None)
        self.state = next((p for p, f in lx.fields.items() if f == lx.state_proj), None)  # List keeps no state
        self.p = lx.record[0]   # the key values' prefix: t1 for a task, l1 for a list
        if self.key:
            self.tasks = [self.record(f"{self.p}1", "l1", "d one"), self.record(f"{self.p}2", "l1", "d two"),
                          self.record(f"{self.p}3", "l2", "d three")]
        elif not self.run and len(self.keys) == 1:
            # one key part no host allocates, filled by an input (Profile's owner, from the actor id): three records
            self.tasks = [self.record(f"{self.p}{n}", "l1", f"d {n}") for n in (1, 2, 3)]
        elif not self.run and len(self.keys) == 2 and all(any(k in a.inputs for a in lx.actions.values()) for k in self.keys):
            # a key of two parts, each an input (Deletion Record's destroyed pattern and destroyed id): three records,
            # two sharing the first part and two the second, so a lookup by either part alone finds the wrong one
            a_, b_ = self.keys
            self.tasks = []
            for n, (x, y) in enumerate((("p1", "e1"), ("p1", "e2"), ("p2", "e1")), 1):
                r = self.record(f"{self.p}{n}", "l1", f"d {n}")
                r[a_], r[b_] = x, y
                self.tasks.append(r)
        else:
            # a run's records: two of one group at the first two places, one of another group at the first
            g, f, item = self.run["group"], self.run["field"], next(k for k in self.keys if k != self.run["group"])
            first = self.run["first"]
            # three in one group, so a move to the middle tells every insertion point apart
            self.tasks = [self.parts({g: "l1", item: "a", f: first}), self.parts({g: "l1", item: "b", f: first + 1}),
                          self.parts({g: "l1", item: "c", f: first + 2}), self.parts({g: "l2", item: "d", f: first})]
        # a key part no action carries, the digest of an input computed at the seam (Invitation's token digest,
        # lower_actions.seam_keys): the Read carries it for the call, a digest of the token the call carries; the world
        # holds it as the first record's key, and the token as `tok <key>`
        self.unstored = T.unstored(text, lx)
        self.seam_key = None
        # (a key the page's Identity names in place of `<record> id`, Invitation's since it mints an invitation id too)
        if (not self.key or getattr(self, "more_alloc", None)) and len(self.keys) == 1 \
                and not any(self.keys[0] in a.inputs for a in lx.actions.values()) \
                and re.search(r"\bcomputed at the seam\b", lx.terms.get(self.keys[0], "")):
            self.seam_key = self.keys[0]
            self.digest = self.tasks[0][self.seam_key]
        # an instant field a window Term compares with now (Invitation's Term live and lapsed, by the expiry instant):
        # each record's window open, so a world reads live unless a guard's test closes it
        self.window_fields = {}
        for t, d in lx.terms.items():
            m = re.match(rf"the window reading of an? ([a-z-]+) {re.escape(lx.record)} where now (DOES NOT PRECEDE|PRECEDES) "
                         rf"the {re.escape(lx.record)}'s ([a-z ]+?)(?:;|$|\.)", d)
            if m and m.group(3) in lx.fields:
                self.window_fields[t] = (m.group(1), m.group(2) == "PRECEDES", m.group(3))
                for r in self.tasks:
                    r[m.group(3)] = LATER
        self.inputs: dict = {}
        self.structured = structured_examples(lx, text, act)
        key_in = {v: k for k, v in self.key_inputs.items() if v != k}
        for i in act.inputs:
            if i in lx.fields and (i.endswith(" id") or i in self.keys):
                self.inputs[i] = self.tasks[0][i]
            elif i in key_in and re.search(rf"^\w+ [\d.]+: IF an? {re.escape(lx.record)} carries the {re.escape(i)} as the "
                                           rf"{re.escape(lx.record)}'s {re.escape(key_in[i])} THEN \[{re.escape(act.name)}\] "
                                           r"MUST answer", text, re.M):
                self.inputs[i] = f"{self.p}4"  # an action refusing a key a record carries (Create): a fresh one
            elif i in key_in:
                self.inputs[i] = self.tasks[0][key_in[i]]  # the input that fills the key: the first record's
            elif (fld := next((f for f, pj in lx.fields.items() if pj == i.replace(" ", "_")), None)) \
                    and (m_ := re.search(rf"^\w+ [\d.]+: IF no ([a-z-]+) {re.escape(lx.record)} EXISTS for the "
                                         rf"{re.escape(fld)} THEN \[{re.escape(act.name)}\] MUST answer", text, re.M)) \
                    and self.tasks[0].get(self.state) == m_.group(1):
                # the input an absence guard looks its record up by, a field no two records in the state share
                # (Assignment's Reassign For Task, Operation 57): the first record's, so the call is admitted unless a
                # test makes it otherwise
                self.inputs[i] = self.tasks[0][fld]
            elif i in self.example_fields:
                self.inputs[i] = EXAMPLES[self.example_fields[i]][0](f"{self.p}4")  # a member no record holds
            elif date_input(lx, i):
                self.inputs[i] = DATE_OK   # a calendar date of the date range (Due Date's due day)
            elif instant_term(lx, i):
                # an instant the call carries (Deletion Record's window start and end, Term window: from the start to
                # the end): the start at T0, the end after now, so the window holds every record of the world
                w_ = re.match(r"the half-open span from ([a-z ]+?) to ([a-z ]+?),", lx.terms.get("window", ""))
                self.inputs[i] = LATER if w_ and i == w_.group(2) else T0
            elif paired_term(lx, i):
                self.inputs[i] = None   # a structured pair the call may leave out (Term continuation key): none
            elif (pl := pairs_of(lx)) and i == pl["input"]:
                self.inputs[i] = pair_good(pl)   # a list of pairs (Term key values): one well-formed pair
            elif (ks := kinds_of(lx, text, i)):
                self.inputs[i] = ks[0]  # a value the page's Term lists (Term recognized kinds): its first
            elif getattr(self, "seam_key", None) and i == self.digest_of():
                self.inputs[i] = f"tok {self.digest}"   # the token whose digest the seam supplies (the first record's key)
            elif self.is_int(i) and (rg := next((range_default(t) for t, d in lx.terms.items()
                                                 if re.match(rf"the deployment's admitted range for an? {re.escape(i)}\b", d)),
                                                None)):
                self.inputs[i] = rg[0]   # a whole number inside the range the deployment admits (Term lifespan bounds)
            elif self.is_int(i):
                self.inputs[i] = self.run["first"] if self.run else 1  # a whole number in range (Term destination)
            elif self.is_bin(i):
                self.inputs[i] = Bytes(3)
            elif i in self.structured:
                self.inputs[i] = self.structured[i][0]
            elif i in act.optional and any(f.endswith(" instant") and pj == i.replace(" ", "_")
                                           for f, pj in lx.fields.items()):
                self.inputs[i] = LATER   # an optional instant the call supplies (Credential's expiry), after now
            else:
                self.inputs[i] = f"a {i}"
        # an action refusing a pair a record already carries (Deletion Record's Record Destruction, `IF a deletion
        # record EXISTS for the destroyed pattern and the destroyed id THEN ... MUST answer duplicate`): a pair no
        # record carries, so the call is admitted unless a test makes it otherwise
        if len(self.keys) > 1 and not self.run and re.search(
                rf"^\w+ [\d.]+: IF an? {re.escape(lx.record)} EXISTS for the [a-z ]+ and the [a-z ]+ THEN "
                rf"\[{re.escape(act.name)}\] MUST answer", text, re.M) and self.keys[-1] in act.inputs:
            self.inputs[self.keys[-1]] = f"{self.tasks[0][self.keys[-1]]}9"
        # a value the app supplies at the seam (Term `the <field> the app supplies at the seam`), well-formed
        self.supplied = {t: m.group(1) for t, d in lx.terms.items()
                         if (m := re.match(r"the ([a-z ]+?) the app supplies at the seam\b", d)) and m.group(1) in lx.fields}
        self.seam = {t: list(LEDGER) for t in self.supplied}
        self.rows = {lst: [] for lst in self.row_lists()}
        # values the host reads at the seam (lower_actions.seam_sets): a Term defined as a value set and compared
        # with its own members, each at its first member, the admitted one in the page's order (registry answer
        # material, credential check held); a Term naming a thing so as of an instant (revocation status), none
        self.seam_sets = {t: vs[0] for t, vs in seam_value_sets(lx, text).items()}
        # the deployment's functions at the seam (Credential's derivation and check functions): the derivation run
        # answers derived, with its verifier beside it; the check run answers match
        self.fns = seam_fns(lx)
        for t, (k, f) in self.fns.items():
            if k == "derive":
                self.seam_sets[t] = "derived"
        self.check_answer = "match"
        self.page_text = text
        self.check_named = True      # the deployment declares a check function for the call's credential type
        self.renewal = False         # the renewal test answers current: nothing is outdated
        self.takes = True            # the derivation function takes the presented material
        self.seam_names = {f: None for f in seam_names(lx, text).values()}
        # a field's value the deployment supplies at the seam, said in a rule (`the proof the deployment supplies at
        # the seam`): well-formed text
        self.seam_text = {f: f"a {f}" for f in lx.fields if f not in self.supplied.values() and re.search(
            rf"\bthe {re.escape(f)} the (?:app|deployment) supplies at the seam\b", text)}
        # a record of its own beside the main one (lower_types.other_records: the actor), one of each standing
        self.others = {o.lower(): [{k: f"{o.lower()[0]}1"}] for o, (k, fs) in T.other_records(lx).items()}
        for i in act.inputs:
            for o, (k, fs) in T.other_records(lx).items():
                if i == k:
                    self.inputs[i] = self.others[o.lower()][0][k]

    def digest_of(self) -> str | None:
        """The input the seam key is the digest of (`Term token digest: the digest of an invitation token`)."""
        m = re.match(r"the digest of an? ([a-z ]+?),", self.lx.terms.get(self.seam_key or "", ""))
        return m.group(1) if m else None

    def is_int(self, phrase: str) -> bool:
        """A whole-number input: a field so typed, or an input whose Term names a field's entry (`— a [Place]`)."""
        f = phrase
        if phrase not in self.lx.fields:
            m = re.search(r"— an? \[([A-Z][A-Za-z ]*)\]\.?$", self.lx.terms.get(phrase, ""))
            f = m.group(1).lower() if m else None
        if f in self.lx.fields and T.field_type(self.lx, f) == {"literal": {"integer": "int32"}}:
            return True
        # an input whose Term names the Term that says what it carries (Session's `Term session duration: ..., a
        # window length — ...` and `Term window length: a whole number of seconds`), as the lowering types it
        m = re.search(r", an? ([a-z][a-z ]*)$", self.lx.terms.get(phrase, "").split(" — ")[0])
        if m and re.search(r"\bwhole number\b", self.lx.terms.get(m.group(1), "")):
            return True
        # an input whose own Term says it is a whole number (Ordering's `Term destination: ..., a whole number of
        # either sign`), as lower_actions.input_type reads it
        if phrase not in self.lx.fields \
                and re.search(r"(?:^|, )an? whole number\b", self.lx.terms.get(phrase, "").split(" — ")[0]):
            return True
        # a Term that says it types the input (Invitation's `Term window length: a whole number of seconds — what a
        # lifespan ... carry`), as lower_actions.input_type reads it
        return phrase not in self.lx.fields and any(
            re.match(r"an? whole number\b", d) and re.search(rf"— what an? {re.escape(phrase)}\b[^.]*\bcarry\b", d)
            for d in self.lx.terms.values())

    def parts(self, values: dict) -> dict:
        r = {p: None for p in self.lx.fields}
        r.update(values)
        return r

    def run_last(self) -> int:
        """Term last place: the number of records the group the call names holds (and the first place less one where
        it holds none)."""
        g = self.inputs.get(self.run["group"])
        return self.run["first"] - 1 + sum(1 for t in self.tasks if t[self.run["group"]] == g)

    def is_bin(self, phrase: str) -> bool:
        return phrase in self.lx.fields and T.field_type(self.lx, phrase) == {"literal": "binary"}

    def row_lists(self) -> list[str]:
        return [T.lower_camel(f"{o} {n}") + "s" for (o, n) in T.per_rows(self.lx)]

    def record(self, key: str, group: str, desc: str) -> dict:
        r = {p: None for p in self.lx.fields}
        r[self.key or self.keys[0]] = key
        if self.state:
            r[self.state] = self.first_member()
        if self.group_field:
            r[self.group_field] = group
        if self.desc:
            r[self.desc] = desc
        for p, t in getattr(self, "example_fields", {}).items():
            r[p] = EXAMPLES[t][0](key)
        for p in T.required_fields(self.text, self.lx.record):
            if r.get(p) is None:
                ft = T.field_type(self.lx, p)
                r[p] = [97] if ft == {"literal": "binary"} else 1 if ft == {"literal": {"integer": "int32"}} else \
                    DATE_OK if date_input(self.lx, p) else T0 if "instant" in p else f"a {p} {key}" if p in getattr(self, "more_alloc", []) else f"a {p}"
        # a field Term matches compares a record by (Permissions' pair): each record its own value, so no match
        # finds two records of the world (Permissions Invariant 11.1: no two active grants share a pair)
        # the fields Term pair joins (Credential's `principal reference and credential type together`): each record
        # its own, so the world starts with one effective-active credential per pair (Invariant 1.1)
        pm = re.match(r"([a-z ]+?) and ([a-z ]+?) together\b", self.lx.terms.get("pair", ""))
        for p in (pm.groups() if pm else ()):
            if isinstance(r.get(p), str):
                r[p] = f"{r[p]} {key}"
        for p in matched_fields(self.lx):
            if p not in (self.key, self.group_field, self.desc) and isinstance(r.get(p), str):
                r[p] = f"{r[p]} {key}"
        # a field an invariant keeps two records in a state from sharing (Assignment Invariant 1.1, `Two active
        # assignments MUST NOT share a task reference`): each record its own, so the world starts inside it
        for p in unique_in_state(self.lx, self.text):
            if p not in (self.key, self.group_field, self.desc) and isinstance(r.get(p), str):
                r[p] = f"{r[p]} {key}"
        return r

    def first_member(self) -> str:
        return next(m for m, of in self.lx.members.items() if of == self.lx.state)

    def addressed(self) -> dict | None:
        # by the key the call carries, or, where it carries none, by the one field of the record it does carry
        # (Session's Read Session, by the session id, which Invariant 7.3 keeps unique)
        if not self.key and len(self.keys) == 1 and self.key_inputs[self.keys[0]] in self.act.inputs \
                and self.key_inputs[self.keys[0]] != self.keys[0]:
            # Profile: the key part the actor id fills
            k = self.keys[0]
            return next((t for t in self.tasks if t[k] == self.inputs.get(self.key_inputs[k])), None)
        ex = [i for i in self.act.inputs if i in self.example_fields]
        if not self.key and len(self.keys) == 1 and self.key_inputs[self.keys[0]] not in self.act.inputs and len(ex) == 1:
            # Profile's Find By Email: the record whose field holds the input as the page normalizes it
            v = self.inputs.get(ex[0])
            v = page_normalize(self.lx, ex[0], v) if isinstance(v, str) else v
            return next((t for t in self.tasks if t[ex[0]] == v), None)
        if not any(k in self.act.inputs for k in self.keys):
            # no key the call carries, but an input filling a field an invariant keeps two records in a state from
            # sharing (Assignment's Recall For Task and Active For, by the task reference; Invariant 1.1): the record
            # in that state carrying it
            for m in re.finditer(rf"^\s*Invariant [\d.]+: Two ([a-z-]+) {re.escape(self.lx.records)} MUST NOT share "
                                 rf"an? ([a-z ]+)\.$", self.text, re.M):
                st, f = m.groups()
                i = next((i for i in self.act.inputs if f in self.lx.fields and i.replace(" ", "_") == self.lx.fields[f]),
                         None)
                if i and self.lx.members.get(st) == self.lx.state:
                    return next((t for t in self.tasks if t[f] == self.inputs.get(i) and t[self.state] == st), None)
        unique = [i for i in self.act.inputs if i in self.lx.fields and re.search(
            rf"^\s*(?:Invariant|Identity) [\d.]+: Two {re.escape(self.lx.records)} MUST NOT share an? {re.escape(i)}\.$",
            self.text, re.M)][:1]
        if getattr(self, "seam_key", None):
            # the record the seam's digest of the call's token names (Invitation's resolving writes); or, where the call
            # carries no token, the record a field no two share names (Invitation's Revoke, by the invitation id;
            # Identity 16)
            if self.digest_of() not in self.act.inputs:
                if unique:
                    return next((t for t in self.tasks if t[unique[0]] == self.inputs.get(unique[0])), None)
                return None
            return next((t for t in self.tasks if t[self.seam_key] == self.digest), None)
        ks = self.keys if all(k in self.act.inputs for k in self.keys) else unique
        if not ks:
            ks = self.keys
        return next((t for t in self.tasks if ks and all(t[k] == self.inputs.get(k) for k in ks)), None)

    def set_state(self, member: str):
        a = self.addressed()
        if a is None:
            raise Stop("a field of the addressed record, where no record is addressed")
        a[self.state] = member
        for p in member_required(self.text, self.lx.record, member):
            a[p] = T1 if "instant" in p else f"a {p}"

    # -- the ts form of the world --
    def ts_inj(self, recs: str) -> str:
        # the read the service takes: the instant, the key the host allocates (Identity 2's form), the records
        extra = "".join(f", {T.lower_camel(t)}: {ts_value(v)}" for t, v in sorted(self.seam.items())) + \
            "".join(f", {lst}: {json.dumps(v)}" for lst, v in sorted(self.rows.items())) + \
            "".join(f', {T.lower_camel(t)}: {{ tag: {json.dumps(T.lower_camel(v))} }}' for t, v in sorted(self.seam_sets.items())) + \
            "".join(f", {n}: " + ('{ tag: "none" }' if v is None else f'{{ tag: "given", value: {json.dumps(v)} }}')
                    for n, v in sorted(self.seam_names.items())) + \
            "".join(f", {T.lower_camel(self.lx.fields[f])}: {json.dumps(v)}" for f, v in sorted(self.seam_text.items())) + \
            "".join(f', {T.lower_camel("derived " + f)}: "a derived {f}"' if k == "derive" else
                    f', {T.lower_camel(t)}: (_v: unknown) => {"true" if self.renewal else "false"}' if k == "renew" else
                    f', {T.lower_camel(t)}: (_v: unknown) => ({{ tag: {json.dumps(T.lower_camel(self.check_answer))} }})'
                    f', {T.lower_camel(t + " named")}: {"true" if self.check_named else "false"}'
                    for t, (k, f) in sorted(getattr(self, "fns", {}).items())) + \
            "".join(f', {T.lower_camel(f"derived {f} from {inp}")}: (_m: unknown) => ' + (
                        f'({{ tag: "given", value: "a derived {f}" }})' if self.takes else '({ tag: "none" })')
                    for f, inp in sorted(derived_from(self.page_text, self.lx)))
        for o, (k, fs) in sorted(T.other_records(self.lx).items()):
            kc = T.lower_camel(self.lx.fields[k])
            extra += f", {T.lower_camel(o)}s: [" + ", ".join(
                "{ " + ", ".join(f"{T.lower_camel(self.lx.fields[f])}: {json.dumps(r.get(f))}" for f in fs) + " }"
                for r in self.others[o.lower()]) + "]"
            extra += f', allocated{kc[0].upper() + kc[1:]}: "{o.lower()[0]}5"'
        if getattr(self, "seam_key", None):
            # the seam's digest of the call's token, and on a call that records one, the token and its digest the seam
            # allocates (lower_actions: reads.<key>, allocated<Key>, allocated<Token>)
            k, tok = T.lower_camel(self.seam_key), T.lower_camel(self.digest_of())
            extra += (f', {k}: {json.dumps(self.digest)}, allocated{k[0].upper() + k[1:]}: "{self.p}4"'
                      f', allocated{tok[0].upper() + tok[1:]}: "tok {self.p}4"')
        if not self.key:  # a key of several parts, each an input: no allocated key in the Read
            return f'{{ now: {json.dumps(NOW)}, {T.lower_camel(self.lx.records)}: [\n      {recs}]{extra} }}'
        key = T.lower_camel(self.lx.fields[self.key])
        for n, f in enumerate(getattr(self, "more_alloc", [])):
            k2 = T.lower_camel(self.lx.fields[f])
            extra += f', allocated{k2[0].upper() + k2[1:]}: "{self.p}{5 + n}"'
        return (f'{{ now: {json.dumps(NOW)}, allocated{key[0].upper() + key[1:]}: "{self.p}4", '
                f'{T.lower_camel(self.lx.record)}s: [\n      {recs}]{extra} }}')

    def ts_record(self, r: dict) -> str:
        parts = []
        req = T.required_fields(self.text, self.lx.record)
        for p, f in self.lx.fields.items():
            if p in self.lx.field_of or p in getattr(self, "unstored", ()):
                continue  # a field of another owner's row (lower_types.per_rows), or one never stored
            name = T.lower_camel(f)
            v = r.get(p)
            if f == self.lx.state_proj:
                parts.append(f"{name}: {{ tag: {json.dumps(v)} }}")
            elif p in req:
                parts.append(f"{name}: {json.dumps(v)}")
            else:
                parts.append(f"{name}: " + ('{ tag: "none" }' if v is None else f'{{ tag: "given", value: {json.dumps(v)} }}'))
        return "{ " + ", ".join(parts) + " }"


def unique_in_state(lx: R.Lexicon, text: str) -> list[str]:
    """The fields an invariant of the page keeps two records in a state from sharing (`Two active assignments MUST NOT
    share a task reference`)."""
    return [m.group(2) for m in re.finditer(rf"^\s*Invariant [\d.]+: Two ([a-z-]+) {re.escape(lx.records)} MUST NOT share "
                                            rf"an? ([a-z ]+)\.$", text, re.M)
            if lx.members.get(m.group(1)) == lx.state and m.group(2) in lx.fields]


def field_exists(a: dict) -> tuple[str, str | None, dict, bool] | None:
    """`(no) active assignment EXISTS for the task reference` (Assignment Operation 6, 49, 52), as
    lower_actions.field_exists reads it: (field, state, value, negated)."""
    ex = a.get("exists") or []
    if len(ex) != 2 or ex[0].get("shape") != "lookup" or ex[1].get("shape") != "input":
        return None
    rd, vd = ex[0].get("detail") or {}, ex[1].get("detail") or {}
    filt = rd.get("filter") or {}
    f = vd.get("field") or (vd.get("input") if vd.get("input") in _LX.fields else None)
    if rd.get("record") != _LX.record or set(filt) - {"state"} or f not in _LX.fields:
        return None
    return f, filt.get("state"), ex[1], ex[0]["text"].startswith("no ") or rd.get("quant") == "none"


def seam_value_sets(lx: R.Lexicon, text: str) -> dict[str, list[str]]:
    """The Terms a rule compares with their own members, each defined as a value set and no field (as
    lower_actions.seam_sets reads them): read at the seam, by Term."""
    out = {}
    inputs = {i for a in lx.actions.values() for i in a.inputs}
    for t in dict.fromkeys([*lx.terms, *lx.vsets]):
        # the Term line as it stands where it lists its members; else (a declaration said once) the set the `Term value sets` line gives it,
        # unless the call supplies it (Moderation's `move`: an input, whose Term line never listed its members)
        m = re.match(r"^([a-z][a-z-]*(?: \| [a-z][a-z-]*)+)(?: —|\.|$)", lx.terms.get(t, "")) \
            or (None if t in inputs else re.match(r"^([a-z][a-z-]*(?: \| [a-z][a-z-]*)+)(?: —|\.|$)", lx.listed(t)))
        if m and t not in lx.fields and re.search(rf"\b{re.escape(t)} EQUALS ", text):
            out[t] = [x.strip() for x in m.group(1).split("|")]
    return out


def seam_fns(lx: R.Lexicon) -> dict[str, tuple[str, str]]:
    """The deployment's functions the host runs at the seam (lower_actions.seam_fns): Term -> (derive | check, field)."""
    out = {}
    for t, d in lx.terms.items():
        if not d.startswith("the deployment's function"):
            continue
        if (m := re.search(r"\bfrom [a-z ]+ to an? ([a-z ]+?)(?:,|;| —|$)", d)) and m.group(1) in lx.fields:
            out[t] = ("derive", m.group(1))
        elif (m := re.search(r"answering whether [a-z ]+ matches an? (?:recorded )?([a-z ]+?)(?:\.|,|;|$)", d)) \
                and m.group(1) in lx.fields:
            out[t] = ("check", m.group(1))
        elif (m := re.search(r"answering from an? recorded ([a-z ]+?) alone whether [a-z ]+ is ([a-z]+)", d)) \
                and m.group(1) in lx.fields:
            out[t] = ("renew", m.group(1))   # the renewal test: a function of the recorded field alone (lower_actions)
    return out


def class_term(lx: R.Lexicon, t: str | None) -> re.Match | None:
    """`Term effective-active credential: a credential whose status EQUALS active that reads live` (lower_actions)."""
    return re.match(rf"an? {re.escape(lx.record)} whose ([a-z ]+?) EQUALS ([a-z-]+) that reads ([a-z-]+)\.?$",
                    lx.terms.get(t or "", ""))


def in_class(w: "World", t: dict, term: str) -> bool:
    """The class's condition on a record of the world: the state, and the window's optional instant none or after now."""
    m = class_term(w.lx, term)
    win = re.search(r"whose ([a-z ]+?) EQUALS blank, OR now PRECEDES \1\.?$", w.lx.terms.get(m.group(3), ""))
    if not (m and win):
        raise Stop(f"Term {term} in no class form the generator reads")
    v = t.get(win.group(1))
    return t.get(m.group(1)) == m.group(2) and (v is None or NOW < v)


def pair_values(w: "World", term: str, rec: dict | None) -> list[tuple[str, object]] | None:
    """`for the pair` (Term pair: `principal reference and credential type together`): each field with the call's
    value (an input whose name or projection is the field's) or the record's own."""
    m = re.match(r"([a-z ]+?) and ([a-z ]+?) together\b", w.lx.terms.get(term or "", ""))
    if not m:
        return None
    out = []
    for f in m.groups():
        i = next((x for x in w.act.inputs if x == f or x.replace(" ", "_") == w.lx.fields.get(f)), None)
        out.append((f, w.inputs[i] if i else (rec or {}).get(f)))
    return out


def seam_names(lx: R.Lexicon, text: str) -> dict[tuple[str, str], str]:
    """(Term, word) -> the Read field of the instant from which a Term read at the seam names a thing so (`a
    revocation status names the credential revoked`, its Term saying `as of an instant`)."""
    out = {}
    for t, d in lx.terms.items():
        if t in lx.fields or not re.search(r"\bas of an instant\b", d):
            continue
        for m in re.finditer(rf"\b{re.escape(t)} names the [a-z ]+? ([a-z]+)\b(?: as of| THEN|\.|,)", text):
            out[(t, m.group(1))] = T.lower_camel(f"{t} {m.group(1)} from")
    return out


# -- the atom forms: (make true, make false, truth) --

def instant_term(lx, i: str) -> bool:
    """An input whose Term says it is an instant (`malformed where it is not an instant.`)."""
    return bool(re.search(r"\bmalformed where it is not an instant\.?$", lx.terms.get(i, "")))


def paired_term(lx, i: str) -> bool:
    """A structured input whose Term pairs an instant with an id (Term continuation key)."""
    return bool(re.search(r"\bmalformed where it is not an instant paired with\b", lx.terms.get(i, "")))


def is_instant(v) -> bool:
    return isinstance(v, str) and bool(re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", v))


PAIR_GOOD = {"destructionInstant": "2026-11-20T09:00:00Z", "destroyedId": "e1"}
PAIR_BAD = {"destructionInstant": "not an instant", "destroyedId": "e1"}


# -- a list of pairs the call supplies (Deletion Record's key values, resolve.pair_list): each pair a word and a value

def pairs_of(lx):
    """The page's list-of-pairs input (resolve.pair_list), with each part's field name in the generated record."""
    pl = R.pair_list(lx) if lx is not None else None
    return {**pl, "fields": [T.lower_camel(x) for x in pl["parts"]]} if pl else None


def pair_good(pl, n: int = 1) -> list:
    """n well-formed pairs, no two sharing the first part (a key word): `attestation id` and its value, then more."""
    return [{pl["fields"][0]: "attestation id" if k == 0 else f"key word {k}", pl["fields"][1]: f"att_{5501 + k}"}
            for k in range(n)]


def pairs_atom(a: dict):
    """The form of a guard atom over the list of pairs, or None: a part of each pair blank, over a bound or malformed;
    two pairs sharing a part; the count of the pairs over a bound; the list itself malformed."""
    pl = pairs_of(_LX)
    if not pl:
        return None
    if "cmp" in a and (a["left"].get("detail") or {}).get("input") == pl["input"] and a["left"]["detail"].get("each"):
        if a["cmp"] == "Equals" and (a["right"].get("detail") or {}).get("constant") == "blank":
            return "pairs-blank"
        if a["cmp"] == "Exceeds" and "bound" in (a["right"].get("detail") or {}):
            return "pairs-exceeds"
    if "cmp" in a and a["cmp"] == "Exceeds" and (a["left"].get("detail") or {}).get("count of") == pl["input"]:
        return "pairs-count"
    if "pred" in a:
        d = a["pred"]["detail"]
        if d.get("predicate") == "share" and ((d.get("of") or {}).get("detail") or {}).get("input") == pl["input"]:
            return "pairs-share"
        if d.get("predicate") == "malformed" and (d.get("of") or {}).get("shape") == "input" \
                and d["of"]["detail"].get("input") == pl["input"] and not d["of"]["detail"].get("each"):
            return "pairs-malformed"
    return None


def pairs_shaped(v) -> bool:
    """Term key values: a list of word and value pairs (the runtime's isMalformedKeyValues, negated)."""
    pl = pairs_of(_LX)
    return isinstance(v, list) and all(isinstance(p, dict) and sorted(p) == sorted(pl["fields"]) for p in v)


def pair_part(a: dict) -> str:
    return T.lower_camel(a["left"]["detail"]["each"])


def kinds_of(lx, text: str, i: str) -> list[str] | None:
    """The values a Term lists that a rule tests the input against (`Term recognized kinds: retention-purge,
    erasure-request, and EVERY deployment kind the deployment declared`, `IF authority kind IS NOT IN the recognized
    kinds`): the listed members, the deployment declaring none in the tests."""
    for t, d in lx.terms.items():
        m = re.match(r"((?:[a-z]+-[a-z-]+, )+)and EVERY ", d)
        if m and re.search(rf"\bIF {re.escape(i)} IS NOT IN the {re.escape(t)}\b", text):
            return [x.strip() for x in m.group(1).split(",") if x.strip()]
    return None


def side_input(side: dict) -> str | None:
    if side["shape"] == "input":
        return side["detail"]["input"]
    if side["shape"] == "member" and side["detail"].get("of") and _LX is not None \
            and side["detail"]["member"] in _LX.fields and _LX.members.get(side["detail"]["member"]) != _LX.state:
        # `IF context EQUALS blank` (Invitation Operation 2): a member of a Term's value set of fields that is the
        # action's input of that name (lower_actions.value reads it so)
        return side["detail"]["member"]
    if side["shape"] == "derived" and side["detail"].get("by") == "normalize":
        return side_input(side["detail"]["of"])
    m = re.match(r"an? ([a-z ]+?) as the call carries it, with its leading and trailing whitespace taken off",
                 side["detail"].get("definition", "")) if side["shape"] == "derived" else None
    return m.group(1) if m else None  # Profile's trimmed user name: the input it is taken from


def bound_value(side: dict) -> int:
    m = re.search(r"(\d[\d,]*) (?:Unicode )?code ?points", side["detail"].get("term", "")) or \
        re.search(r"(\d[\d,]*) bytes where a deployment declares none", side["detail"].get("term", "")) or \
        re.search(r"code ?points\b.*?(\d[\d,]*) where a deployment declares none", side["detail"].get("term", ""))
    if not m and _LX is not None and (pl := R.pair_list(_LX)):
        # a count of the pairs a call supplies (Deletion Record's `Term key value cap: 16 key values`)
        m = re.match(rf"(\d[\d,]*) {re.escape(pl['input'])}\b", side["detail"].get("term", ""))
    if not m:
        raise Stop(f"bound {side['text']!r} names no count of codepoints or bytes")
    return int(m.group(1).replace(",", ""))


def value_of(w: World, side: dict):
    s = side["shape"]
    if s == "input":
        return w.inputs[side["detail"]["input"]]
    if s == "derived" and side["detail"].get("by") == "normalize":
        v = value_of(w, side["detail"]["of"])
        return None if v is None else page_normalize(w.lx, side_input(side), v)
    if s == "derived" and side["detail"].get("term") in trimmed_terms(w.lx):
        return trim(w.inputs[trimmed_terms(w.lx)[side["detail"]["term"]]])
    if s == "field" and side["detail"].get("which") == "addressed":
        a = w.addressed()
        return None if a is None else a[side["detail"]["field"]]
    if s == "member" and side_input(side) in w.inputs:
        return w.inputs[side_input(side)]
    if s == "member":
        return side["detail"]["member"]
    if s == "constant" and side["detail"].get("constant") == "supplied":
        return w.seam[side["detail"]["term"]]
    raise Stop(f"a value of shape {s} ({side['text']!r})")


def atoms(cond: dict) -> list[dict]:
    if cond is None:  # a guard rule with no IF (an ONLY IF): it refuses nothing itself
        return []
    if "and" in cond:
        return [a for c in cond["and"] for a in atoms(c)]
    if "or" in cond:
        raise Stop("an OR in a guard's condition")
    return [cond]


def disjuncts(cond: dict) -> list[list[dict]]:
    """A guard's condition as its disjuncts, each a conjunction of atoms; a guard with no OR is one."""
    if cond is None:
        return []
    if "or" in cond:
        return [atoms(c) for c in cond["or"]]
    return [atoms(cond)]


def holds(w: "World", cond: dict) -> bool:
    # an arm on an input the action is not given holds of no call of it (lower_actions.cond)
    return any(all(truth(w, a) for a in conj) for conj in disjuncts(cond)
               if all(side_input(x["left"]) in w.act.inputs for x in conj if "cmp" in x and side_input(x["left"])))


def form(a: dict) -> str:
    if (pf := pairs_atom(a)) is not None:
        return pf
    if "cmp" in a:
        l, r = a["left"], a["right"]
        if a["cmp"] == "Equals" and r["shape"] == "constant" and r["detail"].get("constant") == "blank" and side_input(l):
            return "blank"
        if a["cmp"] == "Exceeds" and r["shape"] == "constant" and "bound" in r["detail"] and side_input(l):
            return "exceeds"
        if a["cmp"] == "NotEquals" and r["shape"] == "constant" and r["detail"].get("constant") == "blank" \
                and side_input(l):
            return "given"   # `IF session duration DOES NOT EQUAL blank` (Session Operation 8)
        if a["cmp"] == "NotExceeds" and r["shape"] == "constant" and side_input(l) \
                and re.match(r"(?:zero|zero duration)$", r["detail"].get("constant", "")):
            return "not-positive"   # `the session duration DOES NOT EXCEED the zero duration` (Operation 8)
        if a["cmp"] == "Equals" and l["shape"] == "field" and r["shape"] == "member":
            return "state"
        if a["cmp"] == "NotEquals" and l["shape"] == "field" and r["shape"] == "member":
            return "state-not"   # `the notification's status DOES NOT EQUAL pending` (Notification Operation 9)
        if a["cmp"] == "NotEquals" and side_input(l) and r["shape"] == "field":
            return "differs"
        if a["cmp"] == "NotIn" and side_input(l) and r["shape"] == "constant" and r["detail"].get("bound") == "date range" \
                and date_input(_LX, side_input(l)):
            return "not-a-date"      # `the due day IS NOT IN the date range` (Due Date Operation 3)
        if a["cmp"] == "NotIn" and side_input(l) and r["shape"] == "constant" and range_default(r["detail"].get("bound")):
            return "out-of-bounds"   # `the lifespan IS NOT IN the lifespan bounds` (Invitation Operation 3)
        if a["cmp"] == "NotIn" and side_input(l) and r["shape"] == "derived" and r["detail"].get("range"):
            return "out-of-range"
        if a["cmp"] == "NotIn" and side_input(l) and r["shape"] == "derived" and r["detail"].get("term") in EXAMPLES:
            return "not-member"   # `the normalized email IS NOT IN the valid emails` (Profile Operation 2)
    if "pred" in a:
        p = a["pred"]["detail"]
        if p.get("predicate") == "malformed" and p["of"]["shape"] == "input":
            return "malformed"
        if p.get("predicate") == "omitted" and p["of"]["shape"] == "input":
            return "omitted"
        if p.get("predicate") == "malformed" and p["of"]["shape"] == "constant" \
                and p["of"]["detail"].get("constant") == "supplied":
            return "seam-malformed"
        if p.get("predicate") == "matches" and not p.get("negated") and side_input(p["left"]) \
                and p["right"]["shape"] == "lookup" and "another" in p["right"]["text"] \
                and "active set" in p["right"]["text"]:
            return "matches-another"
        if p.get("predicate") == "matches" and not p.get("negated") and p["left"]["shape"] == "field" \
                and p["left"]["detail"].get("which") == "addressed" and p["right"]["shape"] == "lookup" \
                and "active set" in p["right"]["text"]:
            # Task Operation 64: the addressed record's own field against its list's active set (Reopen)
            return "matches-own"
    if "pred" in a and a["pred"]["detail"].get("predicate") == "present" \
            and a["pred"]["detail"].get("which") == "addressed" and a["pred"]["detail"].get("field") in _LX.fields:
        return "present"   # `the task is removed` (Task Operation 7, 68, 72; Term removed): an optional field held
    if "cmp" in a and a["cmp"] == "Equals" and a["left"]["shape"] == "field" \
            and a["left"]["detail"].get("which") == "addressed" and a["left"]["detail"].get("field") in _LX.fields \
            and a["right"]["shape"] == "constant" and a["right"]["detail"].get("constant") == "blank":
        return "field-blank"   # `the task's removal instant EQUALS blank` (Task Operation 71): an optional field none
    if "cmp" in a and a["cmp"] == "Equals" and a["left"]["shape"] == "derived" and a["right"]["shape"] == "member":
        return "seam-set"   # `registry answer EQUALS unreachable` (Actor Identity Operation 33)
    if "pred" in a and a["pred"]["detail"].get("predicate") == "names" and a["pred"]["detail"].get("as"):
        return "seam-names"  # `a revocation status names the credential revoked` (Operation 36)
    if "pred" in a and a["pred"]["detail"].get("predicate") == "exists" and len(a["pred"]["detail"].get("where") or {}) == 1 \
            and side_input(next(iter(a["pred"]["detail"]["where"].values()))):
        return "carries-where"   # `a profile carries the normalized email`, `no profile carries the actor id as ...`
    if "exists" in a and a["exists"] and a["exists"][0]["shape"] == "derived" \
            and LX_CLASS(a["exists"][0]["detail"].get("term")):
        return "class-exists"   # `(no) effective-active credential EXISTS for the pair / the credential id` (Credential)
    if "pred" in a and a["pred"]["detail"].get("predicate") == "exists" and a["pred"]["detail"].get("except") == "addressed":
        return "class-other"    # `another effective-active credential EXISTS for the pair` (Operation 65)
    if "pred" in a and a["pred"]["detail"].get("setting") and a["pred"]["detail"].get("predicate") == "declares":
        return "setting"        # `the credential type names no default validity` (Credential Operation 87, 88)
    if "pred" in a and a["pred"]["detail"].get("function") and a["pred"]["detail"].get("predicate") in (
            "declares", "refuses", "answers", "takes"):
        return "seam-fn"        # the derivation or check function's answer at the seam (Credential Operation 4, 66)
    if "cmp" in a and a["cmp"] == "IsIn" and a["right"]["shape"] == "derived" and a["right"]["detail"].get("set") \
            and side_input(a["left"]):
        return "in-set"         # `credential material IS IN the empty materials` (Credential Operation 2)
    if "cmp" in a and a["cmp"] in ("Precedes", "NotPrecedes") and a["right"]["shape"] == "input" \
            and a["right"]["detail"].get("supplied") and a["left"]["detail"].get("constant") in ("now", "injected now"):
        return "supplied-instant"   # `now DOES NOT PRECEDE a supplied expiry instant` (Credential Operation 5)
    if "exists" in a and field_exists(a):
        return "field-exists"   # `(no) active assignment EXISTS for the task reference` (Assignment Operation 6)
    if "pred" in a and a["pred"]["detail"].get("predicate") == "carries other" \
            and all(side_input(v) for v in a["pred"]["detail"]["where"].values()) and side_input(a["pred"]["detail"]["than"]):
        return "carries-other"  # `the active assignment of the task reference carries an assignee reference other than
        # the assignee reference of the call` (Assignment Operation 66)
    if "exists" in a and len(a["exists"]) == 2 and a["exists"][1].get("shape") == "key":
        return "key-exists"     # `(no) deletion record EXISTS for the destroyed pattern and the destroyed id` (Op 4, 13)
    if "pred" in a and a["pred"]["detail"].get("predicate") == "malformed" \
            and (a["pred"]["detail"].get("of") or {}).get("shape") == "inputs":
        return "malformed-any"  # `a string input of the call is malformed` (Deletion Record Operation 28)
    if "cmp" in a and a["cmp"] == "Precedes" and a["left"]["shape"] == "input" and a["right"]["shape"] == "input" \
            and _LX is not None and instant_term(_LX, a["left"]["detail"]["input"]):
        return "instants-order"  # `window end PRECEDES window start` (Deletion Record Operation 18)
    if "cmp" in a and a["cmp"] == "NotIn" and side_input(a["left"]) and a["right"]["shape"] == "derived" and _LX is not None \
            and kinds_of(_LX, _LX.text, side_input(a["left"])):
        return "not-listed"     # `authority kind IS NOT IN the recognized kinds` (Deletion Record Operation 7)
    if "exists" in a and _LX is not None and len(a["exists"]) == 2 and a["exists"][0]["text"] == f"no {_LX.record}" \
            and (a["exists"][1].get("detail") or {}).get("constant") == "supplied":
        return "seam-absent"    # `no invitation EXISTS for the token digest of the call` (Invitation Operation 15)
    if "cmp" in a and _LX is not None and a["cmp"] == "IsIn" and a["left"]["shape"] == "field" \
            and a["left"]["detail"].get("which") == "addressed" and _LX.fields.get(a["left"]["detail"].get("field")) == _LX.state_proj \
            and a["right"]["shape"] == "derived" and state_set(a["right"]["detail"].get("term")):
        return "state-in"       # `the invitation's status IS IN the stored terminals` (Invitation Operation 16)
    if "pred" in a and a["pred"]["detail"].get("predicate") == "window" and a["pred"]["detail"].get("which") == "addressed":
        return "window"         # `the invitation reads lapsed` (Invitation Operation 20)
    if "exists" in a:
        m, k = a["exists"]
        if m["shape"] in ("member", "derived") and m["text"].startswith("no ") and k["shape"] == "input":
            return "absent"
    raise Stop(f"a condition in no form the generator reads: {json.dumps(a)[:200]}")


UNITS = {"second": 1, "minute": 60, "hour": 3600, "day": 86400, "week": 604800}


def seconds(n: str, unit: str) -> int:
    return int(n) * UNITS[unit.rstrip("s")]


def range_default(bound: str | None, lx=None) -> tuple[int, int] | None:
    """A range the deployment admits, at the page's default (Invitation's `Term lifespan bounds: the deployment's
    admitted range for a lifespan ... *Default:* 1 hour through 90 days.`, the same in seconds after a comma since
    Final Critique 30), in whole seconds; the runtime holds the same."""
    lx = lx or _LX
    d = lx.terms.get(bound or "", "") if lx else ""
    m = re.match(r"the deployment's admitted range for an? .*\*Default:\* (\d+) ([a-z]+) through (\d+) ([a-z]+)(?:,[^.]*)?\.?$", d)
    return (seconds(m.group(1), m.group(2)), seconds(m.group(3), m.group(4))) if m else None


def state_set(term: str | None, lx=None) -> list[str] | None:
    """A Term whose value set is members of the status (Invitation's Term stored terminal)."""
    lx = lx or _LX
    m = re.match(r"([a-z-]+(?: \| [a-z-]+)+)\.?$", (lx.listed(term or "") if lx else "").split(" — ")[0].strip())
    vs = [x.strip() for x in m.group(1).split("|")] if m else []
    return vs if vs and all(lx.members.get(v) == lx.state for v in vs) else None


def reads_window(w: World, t: dict, term: str) -> bool:
    """The window reading a Term defines holds of the record (its state, and now against its instant field)."""
    st, precedes, f = w.window_fields[term]
    return t[w.state] == st and t[f] is not None and (NOW < t[f]) == precedes


def matched_group(w: World, a: dict, me: dict):
    """The list whose active set a `matches` compares the addressed record's field against: the one the lookup names by
    an input the call carries (Task Operation 90, Move: `the active set of the list id the call carries`), or the
    addressed record's own (Operation 64, Reopen: `of the task's list`)."""
    of = ((a["pred"]["detail"].get("right") or {}).get("detail") or {}).get("filter", {}).get("of") or {}
    i = (of.get("detail") or {}).get("input") if of.get("shape") == "input" else None
    return w.inputs.get(i) if i else me[w.group_field]


def active(w: World, t: dict) -> bool:
    # Term active set: the records of one list whose state EQUALS the first member (pending), and, where the Term says
    # `that carry no <field>` (Task's removal instant, since Restore), that hold none of that field
    m = re.search(r"\bthat carry no ([a-z ]+?)(?= —|$)", w.lx.terms.get("active set", ""))
    return t[w.state] == w.first_member() and not (m and m.group(1) in w.lx.fields and t.get(m.group(1)) is not None)


def removed_decoy(w: World, me: dict | None, group, fld: str, value):
    """Where Term active set leaves out a record carrying an optional field (`that carry no removal instant`, Task
    since Restore), a no-match world also holds such a record of the list carrying the matched value: a near miss,
    so a build whose active set kept it fails."""
    m = re.search(r"\bthat carry no ([a-z ]+?)(?= —|$)", w.lx.terms.get("active set", ""))
    if not (m and m.group(1) in w.lx.fields and fld and group is not None):
        return
    t = next((t for t in w.tasks if t is not me and t[w.group_field] == group), None)
    if t is not None:
        t[fld] = value
        t[w.state] = w.first_member()
        t[m.group(1)] = T1 if "instant" in m.group(1) else f"a {m.group(1)}"


def truth(w: World, a: dict) -> bool:
    f = form(a)
    if f in ("blank", "given") and w.is_int(side_input(a["left"])):
        # GRACE-lang Term blank, of a whole number: the call carries none
        return (w.inputs[side_input(a["left"])] is None) == (f == "blank")
    if f == "given" and paired_term(w.lx, side_input(a["left"]) or ""):
        return w.inputs[side_input(a["left"])] is not None   # a structured pair: given where the call carries one
    if f == "given":
        v = value_of(w, a["left"])
        return v is not None and normalize(v) != ""
    if f == "not-positive":
        v = w.inputs[side_input(a["left"])]
        return isinstance(v, int) and v <= 0
    if f == "blank":
        v = value_of(w, a["left"])
        return v is not None and normalize(v) == ""
    if f == "exceeds":
        v = value_of(w, a["left"])
        return v is not None and (isinstance(v, str) or is_bytes(v)) and len(v) > bound_value(a["right"])
    if f == "state":
        return w.addressed() is not None and value_of(w, a["left"]) == value_of(w, a["right"])
    if f == "state-not":
        return w.addressed() is not None and value_of(w, a["left"]) != value_of(w, a["right"])
    if f == "differs":
        if w.addressed() is None:
            return False
        return normalize(w.inputs[side_input(a["left"])]) != value_of(w, a["right"])
    if f == "malformed" and paired_term(w.lx, a["pred"]["detail"]["of"]["detail"].get("input", "")):
        # Term continuation key: malformed where it is not an instant paired with a destroyed id (any pair whose instant
        # reads as one and whose id is text is well-formed, not only PAIR_GOOD)
        v = w.inputs[a["pred"]["detail"]["of"]["detail"]["input"]]
        return v is not None and not (isinstance(v, dict) and all(isinstance(x, str) for x in v.values())
                                      and any(is_instant(x) for x in v.values()))
    if f == "malformed":
        i = a["pred"]["detail"]["of"]["detail"]["input"]
        if instant_term(w.lx, i):
            # `malformed where it is not an instant`: any text that is not blank and reads as no instant
            v = w.inputs[i]
            return isinstance(v, str) and normalize(v) != "" and not is_instant(v)
        if w.is_bin(i):
            return w.inputs[i] is not None and not is_bytes(w.inputs[i])
        if i in w.structured:
            return w.inputs[i] == w.structured[i][1]
        if w.is_int(i) and w.inputs[i] is not None and w.inputs[i] != MALFORMED:
            # a whole-number input carrying a value of another type, as 2.5 or "abc" (Execution Contract Input 1; the
            # runtime's isMalformedInt); a blank one carries none
            v = w.inputs[i]
            return not (isinstance(v, int) and not isinstance(v, bool))
        if getattr(w.inputs[i], "non_string", False):
            return True   # gen_cases' value that is no string (Execution Contract Input 3)
        return w.inputs[i] == MALFORMED
    if f == "omitted":
        return w.inputs[a["pred"]["detail"]["of"]["detail"]["input"]] is None
    if f == "seam-malformed":
        # Term supplied stream: malformed where the seam supplies none, where it is empty, or where it is not bytes
        v = w.seam[a["pred"]["detail"]["of"]["detail"]["term"]]
        return v is None or not is_bytes(v) or len(v) == 0
    if f == "matches-another":
        me = w.addressed()
        if me is None:
            return False
        v = normalize(w.inputs[side_input(a["pred"]["detail"]["left"])])
        return any(t is not me and t[w.group_field] == me[w.group_field] and active(w, t)
                   and normalize(t[w.desc]) == v for t in w.tasks)
    if f == "matches-own":
        me = w.addressed()
        if me is None:
            return False
        fld = a["pred"]["detail"]["left"]["detail"]["field"]
        g = matched_group(w, a, me)
        return any(t is not me and t[w.group_field] == g and active(w, t)
                   and normalize(t[fld]) == normalize(me[fld]) for t in w.tasks)
    if f == "present":
        d = a["pred"]["detail"]
        me = w.addressed()
        return me is not None and (me[d["field"]] is not None) != bool(d.get("negated"))
    if f == "field-blank":
        me = w.addressed()
        return me is not None and me[a["left"]["detail"]["field"]] is None
    if f == "seam-set":
        t = a["left"]["detail"]["term"]
        if t not in w.seam_sets:
            raise Stop(f"Term {t}: no value the host reads at the seam")
        return w.seam_sets[t] == a["right"]["detail"]["member"]
    if f == "seam-names":
        d = a["pred"]["detail"]
        n = seam_names(w.lx, w.text).get((d["of"]["detail"]["term"], d["as"]))
        if n is None or d.get("as of"):
            raise Stop("a Term naming a thing so as of an instant the generator does not read")
        v = w.seam_names[n]
        return v is not None and v <= NOW   # as of now, the call's one reading (Operation 36)
    if f == "absent" and other_of(w, a):
        o, k = other_of(w, a)
        return not any(r[k] == w.inputs[k] for r in w.others[o])
    if f == "absent":
        return w.addressed() is None
    if f == "out-of-range":
        v = w.inputs[side_input(a["left"])]
        return not (isinstance(v, int) and w.run["first"] <= v <= w.run_last())
    if f == "not-member":
        v = value_of(w, a["left"])
        return not (isinstance(v, str) and EXAMPLE_TEST[a["right"]["detail"]["term"]](v))
    if f == "carries-where":
        d = a["pred"]["detail"]
        fld, v = next(iter(d["where"].items()))
        x = value_of(w, v)
        return any(t.get(fld) == x for t in w.tasks) != bool(d.get("negated"))
    if f == "class-exists":
        return class_exists(w, a) != a["exists"][0]["text"].startswith("no ")
    if f == "class-other":
        return bool(class_others(w, a)) != bool(a["pred"]["detail"].get("negated"))
    if f == "setting":
        # the test runtime's declaration (rt.<bound>For) names none for the one value NO_SETTING, a value for any other
        d = a["pred"]["detail"]
        return (value_of(w, d["for"]) == NO_SETTING) == bool(d.get("negated"))
    if f == "seam-fn":
        d = a["pred"]["detail"]
        k, _ = w.fns[d["function"]]
        if d["predicate"] == "takes":
            return w.takes != bool(d.get("negated"))
        if k == "renew":
            return (w.renewal == (d["answer"] == "outdated")) != bool(d.get("negated"))
        if k == "check" and d["predicate"] == "declares":
            return w.check_named != bool(d.get("negated"))
        if k == "derive":
            return w.seam_sets[d["function"]] == seam_fn_member(d)
        return w.check_answer == seam_fn_member(d)
    if f == "in-set":
        v = value_of(w, a["left"])
        if not re.match(r"[a-z ]+ that is absent OR of size zero\b", w.lx.terms.get(a["right"]["detail"]["term"], "")):
            raise Stop(f"Term {a['right']['detail']['term']}: a set in no form the generator reads")
        return v is None or len(v) == 0
    if f == "field-exists":
        fld, st, val, neg = field_exists(a)
        x = value_of(w, val)
        return any(t.get(fld) == x and (st is None or t[w.state] == st) for t in w.tasks) != neg
    if f == "carries-other":
        d = a["pred"]["detail"]
        return any(t[w.state] == d["state"] and all(t[x] == value_of(w, v) for x, v in d["where"].items())
                   and t[d["field"]] != value_of(w, d["than"]) for t in w.tasks)
    if f == "seam-absent":
        return w.addressed() is None
    if f == "key-exists":
        parts = a["exists"][1]["detail"]["parts"]
        found = any(all(t[k] == w.inputs[v["detail"]["input"]] for k, v in parts.items()) for t in w.tasks)
        return found != a["exists"][0]["text"].startswith("no ")
    if f.startswith("pairs-"):
        pl, v = pairs_of(w.lx), w.inputs.get(pairs_of(w.lx)["input"])
        if f == "pairs-malformed":
            return not pairs_shaped(v)
        if not pairs_shaped(v):
            return False   # the list's own malformed guard answers it (group.py: ahead of the others)
        if f == "pairs-blank":
            return any(isinstance(p[pair_part(a)], str) and normalize(p[pair_part(a)]) == "" for p in v)
        if f == "pairs-exceeds":
            return any(isinstance(p[pair_part(a)], str) and len(p[pair_part(a)]) > bound_value(a["right"]) for p in v)
        if f == "pairs-share":
            ws = [p[pl["fields"][0]] for p in v]
            return len(set(map(json.dumps, ws))) < len(ws)
        if f == "pairs-count":
            return len(v) > bound_value(a["right"])
    if f == "malformed-any":
        pl = pairs_of(w.lx)
        each = [e for e in (a["pred"]["detail"]["of"]["detail"].get("each") or []) if pl and e["input"] == pl["input"]]
        kv = w.inputs.get(pl["input"]) if each else None
        return any(w.inputs.get(i) == MALFORMED for i in a["pred"]["detail"]["of"]["detail"]["inputs"] if i in w.act.inputs) \
            or (pairs_shaped(kv) and any(p[T.lower_camel(e["each"])] == MALFORMED for e in each for p in kv))
    if f == "instants-order":
        l, r = w.inputs[a["left"]["detail"]["input"]], w.inputs[a["right"]["detail"]["input"]]
        return all(isinstance(x, str) and re.match(r"\d{4}-\d\d-\d\dT", x) for x in (l, r)) and l < r
    if f == "not-listed":
        v = value_of(w, a["left"])
        return v not in kinds_of(w.lx, w.text, side_input(a["left"]))
    if f == "not-a-date":
        return not in_date_range(w.lx, w.inputs[side_input(a["left"])])
    if f == "out-of-bounds":
        v = w.inputs[side_input(a["left"])]
        lo, hi = range_default(a["right"]["detail"]["bound"])
        return isinstance(v, int) and not (lo <= v <= hi)
    if f == "state-in":
        me = w.addressed()
        return me is not None and me[w.state] in state_set(a["right"]["detail"]["term"])
    if f == "window":
        me = w.addressed()
        t = a["pred"]["detail"]["term"]
        if t not in w.window_fields:
            raise Stop(f"Term {t}: no window reading the generator reads")
        return me is not None and reads_window(w, me, t) != bool(a["pred"]["detail"].get("negated"))
    if f == "supplied-instant":
        v = value_of(w, a["right"])
        if v is None or normalize(v) == "" or v == MALFORMED:
            return False
        return (NOW < v) == (a["cmp"] == "Precedes")
    raise AssertionError(f)


def derived_from(text: str, lx: R.Lexicon) -> set[tuple[str, str]]:
    """(field, input) of each `the <field> derived from the <input> as the <record>'s <field>` the page says (Credential
    Operation 89): the Read carries the derivation of the input as a function (lower_actions.derives_from)."""
    return {(m.group(1), m.group(2)) for m in re.finditer(
        rf"the ([a-z ]+?) derived from the ([a-z ]+?) as the {re.escape(lx.record)}'s \1", text) if m.group(1) in lx.fields}


def seam_fn_member(d: dict) -> str:
    if d["predicate"] == "declares":
        return "no function" if d.get("negated") else "derived"
    if d["predicate"] == "refuses":
        return "refused"
    return ("no " if d.get("negated") else "") + d["answer"]


def class_exists(w: World, a: dict) -> bool:
    """`effective-active credential EXISTS for the pair` (the call's pair) or `... for the credential id` (the addressed
    record), as lower_actions.cond reads it."""
    term, of = a["exists"][0]["detail"]["term"], a["exists"][1]
    if (of.get("detail") or {}).get("input") == w.key:
        me = w.addressed()
        return me is not None and in_class(w, me, term)
    pv = pair_values(w, (of.get("detail") or {}).get("term"), w.addressed())
    if pv is None:
        raise Stop(f"EXISTS ... for {of.get('text')!r}: no pair form")
    return any(in_class(w, t, term) and all(t.get(f) == v for f, v in pv) for t in w.tasks)


def class_others(w: World, a: dict) -> list[dict]:
    d = a["pred"]["detail"]
    me = w.addressed()
    if me is None:
        return []
    pv = pair_values(w, d["for"], me)
    return [t for t in w.tasks if t is not me and in_class(w, t, d["term"]) and all(t.get(f) == v for f, v in pv)]


def leave_class(w: World, t: dict, term: str):
    """Take a record out of the class: the state's other member a State rule lets it carry (revoked, with the fields
    that member's records carry)."""
    m = class_term(w.lx, term)
    other = next(x for x, of in w.lx.members.items() if of == w.lx.state and x != m.group(2)
                 and x != w.first_member()) if False else \
        [x for x, of in w.lx.members.items() if of == w.lx.state and x != m.group(2)][-1]
    t[m.group(1)] = other
    for p in member_required(w.text, w.lx.record, other):
        t[p] = T1 if "instant" in p else f"a {p}"


def enter_class(w: World, t: dict, term: str):
    m = class_term(w.lx, term)
    win = re.search(r"whose ([a-z ]+?) EQUALS blank, OR now PRECEDES \1\.?$", w.lx.terms.get(m.group(3), ""))
    t[m.group(1)] = m.group(2)
    t[win.group(1)] = None
    for p in w.lx.fields:   # a record in the class carries no terminal field (Credential State 5)
        if p not in T.required_fields(w.text, w.lx.record) and p != win.group(1) and p != w.key:
            t[p] = None


def make(w: World, a: dict, want: bool):
    f = form(a)
    if f in ("blank", "given") and w.is_int(side_input(a["left"])):
        w.inputs[side_input(a["left"])] = None if want == (f == "blank") else 1
        if truth(w, a) != want:
            raise Stop(f"the {f} atom could not be made {want}")
        return
    if f == "given" and paired_term(w.lx, side_input(a["left"]) or ""):
        w.inputs[side_input(a["left"])] = dict(PAIR_GOOD) if want else None
        return
    if f == "given":
        w.inputs[side_input(a["left"])] = f"a {side_input(a['left'])}" if want else BLANK
        return
    if f == "not-positive":
        w.inputs[side_input(a["left"])] = 0 if want else 1
        return
    if f in ("exceeds", "malformed", "omitted") and w.is_bin(
            side_input(a["left"]) if f == "exceeds" else a["pred"]["detail"]["of"]["detail"]["input"]):
        i = side_input(a["left"]) if f == "exceeds" else a["pred"]["detail"]["of"]["detail"]["input"]
        if want:
            w.inputs[i] = {"malformed": NOT_BYTES, "omitted": None}.get(f, Bytes(bound_value(a["right"]) + 1)
                                                                          if f == "exceeds" else None)
        elif f == "exceeds":
            w.inputs[i] = Bytes(bound_value(a["right"]))  # the boundary: at the bound, not over it
        elif truth(w, a):
            w.inputs[i] = Bytes(3)
    elif f == "seam-malformed":
        t = a["pred"]["detail"]["of"]["detail"]["term"]
        w.seam[t] = [] if want else list(LEDGER)  # empty, which Term supplied stream names malformed
    elif f == "malformed" and paired_term(w.lx, a["pred"]["detail"]["of"]["detail"].get("input", "")):
        w.inputs[a["pred"]["detail"]["of"]["detail"]["input"]] = dict(PAIR_BAD) if want else dict(PAIR_GOOD)
    elif f == "malformed" and a["pred"]["detail"]["of"]["detail"]["input"] in w.structured:
        i = a["pred"]["detail"]["of"]["detail"]["input"]
        w.inputs[i] = w.structured[i][1 if want else 0]
    elif f == "exceeds" and side_input(a["left"]) in w.example_fields:
        # a member of the set over the cap, so the cap alone answers (Profile Operation 2: a valid email of 255)
        i = side_input(a["left"])
        t, n = w.example_fields[i], bound_value(a["right"])
        tail = EXAMPLES[t][0]("")
        if want:
            w.inputs[i] = "x" * (n + 1 - len(tail)) + tail
        elif truth(w, a):
            w.inputs[i] = "x" * (n - len(tail)) + tail  # the boundary: at the bound, not over it
    elif f in ("blank", "exceeds", "malformed"):
        i = side_input(a["left"]) if f != "malformed" else a["pred"]["detail"]["of"]["detail"]["input"]
        if want:
            w.inputs[i] = {"blank": BLANK, "malformed": MALFORMED}.get(f) or "x" * (bound_value(a["right"]) + 1)
        elif f == "exceeds":
            w.inputs[i] = "x" * bound_value(a["right"])  # the boundary: at the bound, not over it
        elif truth(w, a):
            w.inputs[i] = f"a {i}"
    elif f == "state":
        if want:
            w.set_state(a["right"]["detail"]["member"])
        elif truth(w, a):
            other = next(m for m, of in w.lx.members.items()
                         if of == a["right"]["detail"]["of"] and m != a["right"]["detail"]["member"])
            w.set_state(other)
    elif f == "state-not":
        if not want:
            w.set_state(a["right"]["detail"]["member"])
        elif not truth(w, a):
            other = next(m for m, of in w.lx.members.items()
                         if of == a["right"]["detail"]["of"] and m != a["right"]["detail"]["member"])
            w.set_state(other)
    elif f == "differs":
        i = side_input(a["left"])
        if want and not truth(w, a):
            w.inputs[i] = f"a {i}"
        elif not want:
            w.inputs[i] = w.addressed()[a["right"]["detail"]["field"]]
    elif f == "matches-another":
        i = side_input(a["pred"]["detail"]["left"])
        me = w.addressed()
        if want:
            other = next((t for t in w.tasks if t is not me and t[w.group_field] == me[w.group_field] and active(w, t)), None)
            if other is None:
                raise Stop("no other active record of the addressed record's list in the world")
            w.inputs[i] = other[w.desc]
        elif truth(w, a):
            w.inputs[i] = f"a {i}"
        if not want and me is not None:
            removed_decoy(w, me, me[w.group_field], w.desc, w.inputs[i])
    elif f == "matches-own":
        me = w.addressed()
        fld = a["pred"]["detail"]["left"]["detail"]["field"]
        g = matched_group(w, a, me)
        others = [t for t in w.tasks if t is not me and t[w.group_field] == g and active(w, t)]
        if want:
            if not others:
                raise Stop("no other active record of the addressed record's list in the world")
            others[0][fld] = me[fld]
        else:
            for o in others:
                if normalize(o[fld]) == normalize(me[fld]):
                    o[fld] = f"another {fld}"
            removed_decoy(w, me, g, fld, me[fld])
    elif f in ("present", "field-blank"):
        me = w.addressed()
        if me is None:
            raise Stop("a field of the addressed record, where no record is addressed")
        fld = a["pred"]["detail"]["field"] if f == "present" else a["left"]["detail"]["field"]
        held = want != bool(a["pred"]["detail"].get("negated")) if f == "present" else not want
        me[fld] = (T1 if "instant" in fld else f"a {fld}") if held else None
    elif f == "seam-set":
        t, m = a["left"]["detail"]["term"], a["right"]["detail"]["member"]
        vs = seam_value_sets(w.lx, w.text)[t]
        w.seam_sets[t] = m if want else next(x for x in vs if x != m)
    elif f == "seam-names":
        d = a["pred"]["detail"]
        w.seam_names[seam_names(w.lx, w.text)[(d["of"]["detail"]["term"], d["as"])]] = NOW if want else None
    elif f == "absent" and other_of(w, a):
        o, k = other_of(w, a)
        w.inputs[k] = f"{o[0]}9" if want else w.others[o][0][k]
    elif f == "absent":
        i = a["exists"][1]["detail"]["input"]
        if want:
            w.inputs[i] = f"{w.p}9"
        elif truth(w, a):
            w.inputs[i] = w.tasks[0][i if i in w.tasks[0] else w.key]
    elif f == "out-of-range":
        i = side_input(a["left"])
        w.inputs[i] = w.run_last() + 1 if want else w.run["first"]
    elif f == "not-member":
        i, t = side_input(a["left"]), a["right"]["detail"]["term"]
        if want:
            w.inputs[i] = EXAMPLES[t][1]
        elif truth(w, a):
            w.inputs[i] = EXAMPLES[t][0](f"{w.p}4")
    elif f == "class-exists":
        neg = a["exists"][0]["text"].startswith("no ")
        pos = want != neg
        term, of = a["exists"][0]["detail"]["term"], a["exists"][1]
        if (of.get("detail") or {}).get("input") == w.key:
            me = w.addressed()
            if me is None:
                raise Stop("the class of the addressed record, where no record is addressed")
            (enter_class if pos else leave_class)(w, me, term)
        else:
            pv = pair_values(w, (of.get("detail") or {}).get("term"), w.addressed())
            if pos:
                t = w.tasks[1]
                enter_class(w, t, term)
                for fld, v in pv:
                    t[fld] = v
            else:
                for t in w.tasks:
                    if in_class(w, t, term) and all(t.get(fld) == v for fld, v in pv):
                        leave_class(w, t, term)
    elif f == "class-other":
        d = a["pred"]["detail"]
        pos = want != bool(d.get("negated"))
        me = w.addressed()
        if me is None:
            raise Stop("another record beside the addressed one, where no record is addressed")
        if pos:
            t = next(x for x in w.tasks if x is not me)
            enter_class(w, t, d["term"])
            for fld, v in pair_values(w, d["for"], me):
                t[fld] = v
        else:
            for t in class_others(w, a):
                leave_class(w, t, d["term"])
    elif f == "setting":
        d, x = a["pred"]["detail"], a["pred"]["detail"]["for"]
        v = NO_SETTING if want == bool(d.get("negated")) else None
        if x["shape"] == "input":
            w.inputs[x["detail"]["input"]] = v or f"a {x['detail']['input']}"
        elif x["shape"] == "field" and x["detail"].get("which") == "addressed" and w.addressed() is not None:
            w.addressed()[x["detail"]["field"]] = v or f"a {x['detail']['field']}"
        else:
            raise Stop(f"a setting declared for {x.get('text')!r}: no input and no addressed record")
    elif f == "seam-fn":
        d = a["pred"]["detail"]
        k, _ = w.fns[d["function"]]
        if d["predicate"] == "takes":
            w.takes = want != bool(d.get("negated"))
            return
        if k == "renew":
            w.renewal = (d["answer"] == "outdated") == (want != bool(d.get("negated")))
            return
        if k == "check" and d["predicate"] == "declares":
            w.check_named = want != bool(d.get("negated"))
            return
        mem = seam_fn_member(d)
        alts = ["no function", "refused", "derived"] if k == "derive" else ["match", "no match", "refused"]
        val = mem if want else next(x for x in alts[::-1] if x != mem)
        if k == "derive":
            w.seam_sets[d["function"]] = val
        else:
            w.check_answer = val
    elif f == "in-set":
        w.inputs[side_input(a["left"])] = "" if want else f"a {side_input(a['left'])}"
    elif f == "supplied-instant":
        i = a["right"]["detail"]["input"]
        holds_before = a["cmp"] == "Precedes"
        w.inputs[i] = (LATER if holds_before else T0) if want else (T0 if holds_before else LATER)
    elif f == "key-exists":
        pos = want != a["exists"][0]["text"].startswith("no ")
        parts = a["exists"][1]["detail"]["parts"]
        for k, v in parts.items():
            w.inputs[v["detail"]["input"]] = w.tasks[0][k]
        if not pos:
            k0, v0 = next(iter(parts.items()))
            w.inputs[v0["detail"]["input"]] = f"{w.tasks[0][k0]}9"   # a pair no record carries
    elif f.startswith("pairs-"):
        pl = pairs_of(w.lx)
        good = pair_good(pl, 2)
        if not want:
            w.inputs[pl["input"]] = good
        elif f == "pairs-malformed":
            w.inputs[pl["input"]] = "attestation id=att_5501"   # a delimited string, not a list of pairs
        elif f == "pairs-blank":
            good[1][pair_part(a)] = BLANK
            w.inputs[pl["input"]] = good
        elif f == "pairs-exceeds":
            good[1][pair_part(a)] = "x" * (bound_value(a["right"]) + 1)
            w.inputs[pl["input"]] = good
        elif f == "pairs-share":
            good[1][pl["fields"][0]] = good[0][pl["fields"][0]]
            w.inputs[pl["input"]] = good
        elif f == "pairs-count":
            w.inputs[pl["input"]] = pair_good(pl, bound_value(a["right"]) + 1)
    elif f == "malformed-any":
        ins = [i for i in a["pred"]["detail"]["of"]["detail"]["inputs"] if i in w.act.inputs]
        for i in ins:
            if w.inputs.get(i) == MALFORMED:
                w.inputs[i] = f"a {i}"
        if want:
            w.inputs[ins[0]] = MALFORMED
    elif f == "instants-order":
        l, r = a["left"]["detail"]["input"], a["right"]["detail"]["input"]
        w.inputs[l], w.inputs[r] = (T0, T1) if want else (T1, T1)
    elif f == "not-listed":
        i = side_input(a["left"])
        w.inputs[i] = "cleanup" if want else kinds_of(w.lx, w.text, i)[0]
    elif f == "not-a-date":
        w.inputs[side_input(a["left"])] = DATE_NOT if want else DATE_OK   # no day of the calendar, or one of the range
    elif f == "out-of-bounds":
        lo, hi = range_default(a["right"]["detail"]["bound"])
        w.inputs[side_input(a["left"])] = lo - 1 if want else lo   # just under the range, or its first value
    elif f == "seam-absent":
        w.digest = f"{w.p}9" if want else w.tasks[0][w.seam_key]   # a digest no record carries, or the first's
    elif f == "state-in":
        ms = state_set(a["right"]["detail"]["term"])
        if want:
            w.set_state(ms[0])
        elif truth(w, a):
            w.set_state(next(m for m, of in w.lx.members.items() if of == w.lx.state and m not in ms))
    elif f == "window":
        me = w.addressed()
        if me is None:
            raise Stop("a window reading of the addressed record, where no record is addressed")
        t = a["pred"]["detail"]["term"]
        st, precedes, fld = w.window_fields[t]
        pos = want != bool(a["pred"]["detail"].get("negated"))
        if pos:
            w.set_state(st)
        me[fld] = (LATER if precedes else T0) if pos else (T0 if precedes else LATER)
    elif f == "field-exists":
        fld, st, val, neg = field_exists(a)
        i = side_input(val)
        if want != neg:
            t = next((t for t in w.tasks if st is None or t[w.state] == st), None)
            if t is None:
                raise Stop(f"no {st} record in the world to carry the {i}")
            w.inputs[i] = t[fld]   # a record in the state carries it
        else:
            w.inputs[i] = f"a {fld} {w.p}9"   # one no record carries
    elif f == "carries-other":
        # a record in the state carrying the values named, and in the field another value than the call's, or the call's
        d = a["pred"]["detail"]
        t = next((t for t in w.tasks if t[w.state] == d["state"]), None)
        if t is None:
            raise Stop(f"no {d['state']} record in the world")
        for x, v in d["where"].items():
            w.inputs[side_input(v)] = t[x]
        w.inputs[side_input(d["than"])] = f"a {d['field']} {w.p}9" if want else t[d["field"]]
    elif f == "carries-where":
        d = a["pred"]["detail"]
        fld, v = next(iter(d["where"].items()))
        i = side_input(v)
        if want != bool(d.get("negated")):
            w.inputs[i] = w.tasks[0][fld]   # the first record's own value carries it
        else:
            t = w.example_fields.get(fld)
            w.inputs[i] = EXAMPLES[t][0](f"{w.p}9") if t else f"{w.p}9"
    if truth(w, a) != want:
        raise Stop(f"the {f} atom could not be made {want}")


def other_of(w: World, a: dict) -> tuple[str, str] | None:
    """`no actor EXISTS for the actor id`: the record of its own and its key, where the absence names one."""
    m, k = a["exists"]
    for o, (key, fs) in T.other_records(w.lx).items():
        if m["text"] == f"no {o.lower()}" and k["detail"].get("input") == key:
            return o.lower(), key
    return None


def expected(w: World, guards: list[tuple[dict, dict]]) -> str:
    for g, res in guards:
        if holds(w, res["cond"]):
            return "left:" + T.lower_camel(w.act.refuses[g["order"]].split("(")[0])
    return "right"


def fn_name(sig: str) -> str:
    n = T.lower_camel(sig)
    return n + "_" if n in RESERVED else n


def expand_inputs(r: dict, ints: set = frozenset()) -> dict:
    """`IF a string input EXCEEDS the string cap` (Permissions String 6): the comparison over each input it names, as
    an OR, as lower_actions.py lowers it; the per-action filter below keeps the action's own inputs."""
    def ex(c):
        if not isinstance(c, dict):
            return c
        if "and" in c or "or" in c:
            k = "and" if "and" in c else "or"
            return {**c, k: [ex(x) for x in c[k]]}
        if "cmp" in c and c["left"].get("shape") == "inputs" and (c["left"].get("detail") or {}).get("any"):
            # a whole-number input is no string input (Session's session duration beside String 7)
            return {"or": [{**c, "left": {"shape": "input", "text": i, "detail": {"input": i}}}
                           for i in c["left"]["detail"]["inputs"] if i not in ints]}
        return c
    return {**r, "cond": ex(r.get("cond"))} if r.get("cond") else r


def gen(page: Path, pretest: dict, names: list[str] | None = None) -> tuple[str, list[str]]:
    global PLAIN_ON
    PLAIN_ON = page.stem in PLAIN
    lx = R.build_lexicon(page)
    if names:
        lx.actions = {n: a for n, a in lx.actions.items() if n in names}
    text = R.above_status(page.read_text(encoding="utf-8"))
    ints = {i for a in lx.actions.values() for i in a.inputs if World(lx, text, a).is_int(i)}
    res = {r["label"]: expand_inputs(r, ints) for r in R.run(page, pretest)}
    grp = G.group(page, pretest)
    tests, stops, used = [], [], set()
    for name, act in lx.actions.items():
        gs = grp[name]["guard"]
        if not gs:
            continue
        guards = sorted(((g, g if g.get("seam") else res[g["label"]]) for g in gs), key=lambda x: x[0]["order"])
        # a guard rule with no IF, `[Revoke] MUST answer already-terminal ONLY IF ...` (Session Operation 24), refuses
        # nothing itself: the lowering checks it against the guards of its member
        guards = [x for x in guards if x[1].get("cond")]
        fn = fn_name(act.sig)
        used.add(fn)
        for g, r in guards:
            want = T.lower_camel(act.refuses[g["order"]].split("(")[0])
            try:
                ds = [c for c in disjuncts(r["cond"]) if all(
                    side_input(x["left"]) in act.inputs for x in c if "cmp" in x and side_input(x["left"]))]
                if not ds:
                    raise Stop("no arm of the guard names an input of the action")
                worlds = []
                for j, conj in enumerate(ds):   # one firing world for each disjunct
                    fire = World(lx, text, act)
                    for a in conj:
                        make(fire, a, True)
                    worlds.append((fire, "fires" if len(ds) == 1 else f"fires ({j + 1} of {len(ds)})"))
                    # a range has two ends: the world above it fires, and so does one below its first value
                    for a in conj:
                        if form(a) == "state-in":
                            # each member of the set fires, so a refusal naming the status names each (Operation 17)
                            for mem in state_set(a["right"]["detail"]["term"])[1:]:
                                other = deepcopy(fire)
                                other.set_state(mem)
                                worlds.append((other, worlds[-1][1].split(" (")[0] + f" ({mem})"))
                        if form(a) == "out-of-bounds":
                            above = deepcopy(fire)
                            above.inputs[side_input(a["left"])] = range_default(a["right"]["detail"]["bound"])[1] + 1
                            worlds.append((above, worlds[-1][1] + " (above the last)"))
                        if form(a) == "not-a-date":
                            below = deepcopy(fire)
                            below.inputs[side_input(a["left"])] = DATE_BELOW
                            worlds.append((below, worlds[-1][1] + " (below the first)"))
                        if form(a) == "out-of-range":
                            below = deepcopy(fire)
                            below.inputs[side_input(a["left"])] = below.run["first"] - 1
                            worlds.append((below, worlds[-1][1] + " (below the first)"))
                held = World(lx, text, act)
                if len(ds) == 1:
                    for a in ds[0][:-1]:
                        make(held, a, True)
                for conj in ds:                 # every disjunct made false by its last atom
                    make(held, conj[-1], False)
                if holds(held, r["cond"]):
                    raise Stop("the guard still holds with each disjunct's last condition made false")
                kept = []
                # the inputs an absence guard earlier in the refuses line looks its record up by: the key, or a field an
                # invariant keeps unique in a state (Assignment's Reassign For Task, by the task reference, Operation 57)
                looked = [held.key] if held.key else []
                for o, o2 in guards:
                    fe = field_exists(o2.get("cond") or {}) if o["order"] < g["order"] else None
                    if fe and fe[1] and fe[3] and side_input(fe[2]) and side_input(fe[2]) not in looked:
                        looked.append(side_input(fe[2]))
                for (w, how), conj in zip(worlds, ds + [None] * (len(worlds) - len(ds))):
                    exp = expected(w, guards)
                    on = {side_input(x.get("left") or (x.get("pred") or {}).get("detail", {}).get("of") or {}) for x in conj} \
                        if exp != f"left:{want}" and conj and len(ds) > 1 and looked else set()
                    if len(on) == 1 and next(iter(on)) in looked and w.addressed() is None:
                        # an arm on the key itself (`a string input`, the seam's malformed: an over-long or malformed
                        # credential id), or on the field the record is looked up by: it names no record, so the absence
                        # guard, earlier in the refuses line, answers (Execution Contract Refusal 1); the world stays,
                        # with that answer
                        kept.append((w, how + f" (on the {next(iter(on))}: {exp[5:]} answers first)"))
                        continue
                    kept.append((w, how))
                worlds = kept
                for w, how in worlds + [(held, "does not fire")]:
                    exp = expected(w, guards)
                    if how.startswith("fires") and exp != f"left:{want}" and "answers first)" not in how:
                        raise Stop(f"an earlier guard answers first in the firing world ({exp})")
                    if how == "does not fire" and exp == f"left:{want}" and \
                            not any(o is not g and holds(w, o2["cond"]) for o, o2 in guards):
                        raise Stop("the guard still holds with its last condition made false")
                    args = ", ".join(ts_value(w.inputs[i]) for i in act.inputs)
                    tasks = ",\n      ".join(w.ts_record(t) for t in w.tasks)
                    title = json.dumps(plain_title(name, ds, how, exp, act.refuses[g["order"]]) if PLAIN_ON else
                                       "%s %s: [%s] answers %s" % (g["label"], how, name, exp.replace("left:", "")))
                    carried = ""
                    ref = act.refuses[g["order"]]
                    if "(" in ref and exp == f"left:{want}" and w.addressed() is not None \
                            and state_set(re.search(r"\(([a-z ]+)\)", ref).group(1)):
                        # a refusal naming the record's status (Invitation's `already-resolved(stored terminal)`,
                        # Operation 17): the value it carries is the addressed record's own
                        carried = f'  assert.deepEqual(r.value.value, {{ tag: {json.dumps(w.addressed()[w.state])} }});\n'
                    tests.append(
                        f'test({title}, async () => {{\n'
                        + (f'  // {g["label"]}, {how}\n' if PLAIN_ON else "") +
                        f'  const inj = {w.ts_inj(tasks)};\n'
                        + (f'  const r: any = await {fn}(rt, inj, {args});\n'
                           f'  assert.equal(outcome(r), {json.dumps(exp)});\n{carried}' if carried else
                           f'  assert.equal(outcome(await {fn}(rt, inj, {args})), {json.dumps(exp)});\n') +
                        f'}});\n')
            except Stop as e:
                stops.append(f"{g['label']} ([{name}]): {e}")
    runtime: list[str] = []
    import gen_cases as GC  # its HELPERS head every test file
    GC.GT.PLAIN_ON = PLAIN_ON   # run as a script this file is `__main__`, and gen_cases imports it again under its own name
    ctests, cstops, runtime, cused = GC.gen_cases(page, lx, text, res, grp)
    tests += ctests
    stops += cstops
    used |= cused
    if True:  # every atom's Checks, a key of several fields included (gen_checks.run_harness)
        import gen_checks as GK  # a property test for each Check (after the case rows)
        ksrc, kstops, _ = GK.gen_checks(lx, text, res, grp)
        tests.append(ksrc)
        stops += kstops
    used |= {fn_name(a.sig) for a in lx.actions.values()}
    top = ((f'// Note: this is an automatically generated file. Do not edit.\n'
            f'// Generated from library/atoms/{page.name} by tools/grace/gen_tests.py: two tests for each guard,\n'
            f'// one where it fires and one where it does not, each named by the rule it tests, then one test for\n'
            f'// each world of each case-table row (tools/grace/gen_cases.py), named by the row\'s line, then a property test\n'
            f'// for each Check over seeded call sequences (tools/grace/gen_checks.py).\n') if not PLAIN_ON else (
            f'// Note: this is an automatically generated file. Do not edit.\n'
            f'// Generated from library/atoms/{page.name} by tools/grace/gen_tests.py: two tests for each guard,\n'
            f'// one where it fires and one where it does not, then one test for each world of each case-table row\n'
            f'// (tools/grace/gen_cases.py), then a property test for each Check over seeded call sequences\n'
            f'// (tools/grace/gen_checks.py). Each is named in plain words, given, when, then; the rule it tests is\n'
            f'// the comment under its name.\n'))
    head = (top
            + "".join(f"{x}\n" if x.startswith("// ") else f"// not the service's: {x}\n" for x in runtime) +
            f'import {{ test }} from "node:test";\n'
            f'import assert from "node:assert/strict";\n'
            f'import {{ {", ".join(sorted(used))} }} from "./{page.stem.replace("-", "_")}_service.js";\n'
            f'import {{ rt }} from "./{page.stem}-test-runtime.js";\n\n'
            f'const outcome = (r: any) => r.tag === "left" ? `left:${{r.value.tag}}` : "right";\n'
            + GC.HELPERS + (GC.RUN_HELPERS if World(lx, text, next(iter(lx.actions.values()))).run else "") + "\n")
    return head + "\n".join(tests), stops


# ---------------------------------------------------------------------------------------------------------------------
# An app page's tests (unit `tests: two of the to-do app's actions, given, when and then from its page`): one test for
# each row of a table of runs under the Example section, `The runs of <action>, ...`, through the app's `act` against
# the store GRACE_STORE names. A row is: what stands before (facts, `; ` between), the call and who makes it, the
# answer, what stands after (what the author reads from read list, or `unchanged`). A word of a row in no form read
# here stops the generation at the row and names it; nothing is guessed.

APP_HEAD = '''// Note: this is an automatically generated file. Do not edit.
// Generated from library/apps/{app}/index.md by tools/grace/gen_tests.py: one test for each row of the tables of runs
// under its Example section, named in plain words, given what stands before, when the call is made, then its answer
// and what stands after. The rules a row rests on are in the comment under its name.
import {{ after, test }} from "node:test";
import assert from "node:assert/strict";
import {{ act, ATOMS, TABLES, openAgentSession }} from "../app.js";
import {{ type Deps, runApp }} from "../../store/runner.js";
import {{ type Store }} from "../../store/store.js";
import {{ end, shared }} from "../../store/fixtures.js";

after(end);
const DAY = 86_400_000;
type Read = {{ place: number; words: string; note: string | null; doneBy: string | null; heldBy: string | null; due: string | null;
  mark: string | null; reaction: string | null }};

/** The store a run starts from, made by the app's own actions: a person signs up from the mailed link, makes a list, adds
 *  tasks, invites another and is accepted. Each person, list and task is named by its words. */
class Stand {{
  s!: Store;
  clock = Date.parse("2026-11-30T12:00:00Z");
  n = 0;
  people = new Map<string, {{ email: string; password: string; first: string; actor: string }}>();
  sessions = new Map<string, {{ token: string; at: number }}>();
  lists = new Map<string, {{ id: string; author: string }}>();
  tasks = new Map<string, {{ list: string; id: string }}>();
  invs = new Map<string, {{ token: string; id: string }}>();
  agents = new Map<string, {{ keeper: string; actor: string; keys: string[] }}>();
  named_ = new Map<string, string>();
  links = new Map<string, {{ token: string; actorId: string }}>();   // a person's mailed link, by `<name>|<kind>`
  held = new Map<string, string[]>();      // every session token the stand has had issued to a person, earliest first
  answered = new Map<string, string>();    // the session a call's own answer carried, by the person it signed in
  deleted = new Set<string>();
  mails: any[] = [];   // the mail a story's call of invite handed the transport: the link it carried is kept by `keeps`
  deps = (): Deps => ({{ clock: () => new Date(this.clock).toISOString(), id: () => `id${{++this.n}}` }});
  static async make(): Promise<Stand> {{
    const w = new Stand(); w.s = await shared(TABLES);   // one set of tables for the process, emptied before each run (store/fixtures.ts)
    return w;
  }}
  ok(o: any): any {{ assert.equal(o.tag, "right", JSON.stringify(o)); return o.value.answer; }}
  refused(o: any): string {{ assert.equal(o.tag, "left", JSON.stringify(o)); return o.value.tag; }}
  async person(name: string): Promise<void> {{
    if (this.agents.has(name)) {{ await this.session(name); return; }}
    if (this.people.has(name)) return;
    const email = `${{name}}@example.org`, password = `${{name}} pass phrase long`;
    const sent: any[] = [];
    this.ok(await act(this.s, this.deps(), "request sign up", null, {{ email }}, (m) => sent.push(m)));
    const link = sent.pop();
    const issued = this.ok(await act(this.s, this.deps(), "finish sign up", null,
      {{ "actor id": link.actorId, "link token": link.token, email, password, "user name": name }}));
    this.people.set(name, {{ email, password, first: password, actor: link.actorId }});
    this.links.set(`${{name}}|sign-up link`, link);
    this.sessions.set(name, {{ token: issued.value.sessionTokenDigest, at: this.clock }});
    this.held.set(name, [issued.value.sessionTokenDigest]);
  }}
  /** a session of the person: the one held, from sign up on, while the clock stands where it was issued; once the clock has
   *  moved it may have ended, and the person signs in again. A sign in is a password's slow hash, so none is made twice */
  async session(name: string): Promise<string> {{
    const held = this.sessions.get(name);
    if (held?.at === this.clock) return held.token;
    let token: string;
    if (this.agents.has(name)) {{
      // an agent's session is opened by its latest key, as the connector opens it (App permission 49)
      token = (await openAgentSession(this.s, this.deps(), this.agents.get(name)!.keys.at(-1)!)) as string;
      assert.equal(typeof token, "string", `${{name}}'s key opens no session`);
    }} else {{
      const p = this.people.get(name)!;
      token = this.ok(await act(this.s, this.deps(), "sign in", null, {{ email: p.email, password: p.password }})).value.sessionTokenDigest;
    }}
    this.sessions.set(name, {{ token, at: this.clock }});
    if (!this.held.has(name)) this.held.set(name, []);
    this.held.get(name)!.push(token);
    return token;
  }}
  async has(name: string, list: string): Promise<void> {{
    await this.person(name);
    this.lists.set(list, {{ id: this.ok(await act(this.s, this.deps(), "make list", await this.session(name), {{ name: list }})), author: name }});
  }}
  async holds(list: string, words: string[]): Promise<void> {{
    for (const item of words) {{
      const [, w, note] = /^(.+?)(?: \\(note: (.+)\\))?$/.exec(item)!;
      const id = this.ok(await act(this.s, this.deps(), "add task", await this.session(this.lists.get(list)!.author),
        {{ "list id": this.lists.get(list)!.id, description: w, ...(note ? {{ note }} : {{}}) }}));
      // the words of a task of another list that already hold the name are named `<list>'s <words>`
      this.tasks.set(this.tasks.has(w) && this.tasks.get(w)!.list !== list ? `${{list}}'s ${{w}}` : w, {{ list, id }});
    }}
  }}
  /** a second task of the same words, added while the first (done) stands: the first is then `the first <words>` */
  async again(words: string): Promise<void> {{
    const first = this.tasks.get(words)!;
    this.tasks.set(`the first ${{words}}`, first);
    const id = this.ok(await act(this.s, this.deps(), "add task", await this.session(this.lists.get(first.list)!.author),
      {{ "list id": this.lists.get(first.list)!.id, description: words }}));
    this.tasks.set(words, {{ list: first.list, id }});
  }}
  async takesOut(words: string): Promise<void> {{
    const t = this.tasks.get(words)!;
    this.ok(await act(this.s, this.deps(), "delete task", await this.session(this.lists.get(t.list)!.author),
      {{ "list id": this.lists.get(t.list)!.id, "task id": t.id }}));
  }}
  async joins(name: string, list: string): Promise<void> {{
    if (this.agents.has(name)) return this.addsAgent(name, list);
    await this.person(name);
    await this.invites(name, list);
    this.ok(await act(this.s, this.deps(), "accept", await this.session(name), {{ "invitation token": this.inv(name, list).token }}));
  }}
  /** the author invites the person, whose email is `<name>@example.org`: the link the mail carries and the invitation's id are kept */
  async invites(name: string, list: string, account = true): Promise<void> {{
    if (account) await this.person(name);
    const l = this.lists.get(list)!, author = await this.session(l.author), email = this.people.get(name)?.email ?? `${{name}}@example.org`;
    this.ok(await act(this.s, this.deps(), "invite", author, {{ "list id": l.id, email }}, (m) => this.mails.push(m)));
    await this.keeps(name, list);
  }}
  /** the link the mail of an invitation just made carries, and the invitation's id: kept for the person, as `invites` keeps them */
  async keeps(name: string, list: string): Promise<void> {{
    const l = this.lists.get(list)!, author = await this.session(l.author), email = this.people.get(name)?.email ?? `${{name}}@example.org`;
    const pending = this.ok(await act(this.s, this.deps(), "read invitations", author, {{ "list id": l.id }}));
    this.invs.set(`${{name}}|${{list}}`, {{ token: this.mails.pop().token, id: pending.find((i: any) => i.invitedEmail === email)?.invitationId ?? "" }});
    this.clock += 1000;   // a second between two invitations: read invitations answers them in the order they were made
  }}
  inv(name: string, list: string): {{ token: string; id: string }} {{ return this.invs.get(`${{name}}|${{list}}`)!; }}
  async declines(name: string, list: string): Promise<void> {{
    this.ok(await act(this.s, this.deps(), "decline", await this.session(name), {{ "invitation token": this.inv(name, list).token }}));
  }}
  async cancels(name: string, list: string): Promise<void> {{
    const l = this.lists.get(list)!;
    this.ok(await act(this.s, this.deps(), "cancel invitation", await this.session(l.author), {{ "list id": l.id, "invitation id": this.inv(name, list).id }}));
  }}
  async takes(words: string, name: string): Promise<void> {{
    const t = this.tasks.get(words)!;
    this.ok(await act(this.s, this.deps(), "take", await this.session(name), {{ "list id": this.list(t.list), "task id": t.id }}));
  }}
  async dueOn(words: string, day: string): Promise<void> {{
    const t = this.tasks.get(words)!;
    this.ok(await act(this.s, this.deps(), "set due date", await this.session(this.lists.get(t.list)!.author), {{ "list id": this.list(t.list), "task id": t.id, "due day": day }}));
  }}
  async reacts(words: string, name: string, reaction: string): Promise<void> {{
    const t = this.tasks.get(words)!;
    this.ok(await act(this.s, this.deps(), "set reaction", await this.session(name), {{ "list id": this.list(t.list), "task id": t.id, "reaction name": reaction }}));
  }}
  /** the author moves the task to the list, where it then stands */
  async moves(words: string, list: string): Promise<void> {{
    const t = this.tasks.get(words)!, l = this.lists.get(t.list)!;
    this.ok(await act(this.s, this.deps(), "move to list", await this.session(l.author), {{ "list id": l.id, "task id": t.id, "new list id": this.list(list) }}));
    t.list = list;
  }}
  /** the person asked for a link of the kind, `sign-up link` (an email no person holds) or `reset link`; a link asked for again
   *  leaves the first as `first <kind>` */
  async asks(name: string, kind: "sign-up link" | "reset link"): Promise<void> {{
    if (kind === "reset link") await this.person(name);
    const sent: any[] = [], key = `${{name}}|${{kind}}`;
    this.ok(await act(this.s, this.deps(), kind === "reset link" ? "request reset" : "request sign up", null, {{ email: `${{name}}@example.org` }}, (m) => sent.push(m)));
    if (this.links.has(key)) this.links.set(`${{name}}|first ${{kind}}`, this.links.get(key)!);
    this.links.set(key, sent.pop());
  }}
  link(name: string, kind: string): {{ token: string; actorId: string }} {{ return this.links.get(`${{name}}|${{kind}}`)!; }}
  /** the person reset the password by a mailed link: the old sessions are ended with it */
  async resetsTo(name: string, password: string): Promise<void> {{
    await this.asks(name, "reset link");
    this.ok(await act(this.s, this.deps(), "finish reset", null, {{ "link token": this.link(name, "reset link").token, email: `${{name}}@example.org`, "new password": password }}));
    this.people.get(name)!.password = password;
    this.sessions.delete(name);
  }}
  async deletes(name: string): Promise<void> {{
    this.ok(await act(this.s, this.deps(), "delete account", await this.session(name), {{}}));
    this.deleted.add(name);
  }}
  /** a person who has no password: the provider signed the person up, by the person's email `<name>@example.org` */
  async providerPerson(name: string, provider: string, id: string): Promise<void> {{
    const email = `${{name}}@example.org`;
    await this.took(name, email, null, this.ok(await act(this.s, this.deps(), "sign in with a provider", null,
      {{ provider, email, "provider id": id, "provider name": name }})));
  }}
  /** a call answered a session for the person: the person is known to the stand from then on, by the email and the password it was given */
  async took(name: string, email: string | null, password: string | null, issued: any): Promise<void> {{
    assert.equal(issued.tag, "issued");
    const token: string = issued.value.sessionTokenDigest;
    const me = this.ok(await act(this.s, this.deps(), "who am I", token, {{}}));
    name = [...this.people].find(([, q]) => q.actor === me.actorId)?.[0] ?? name;   // a person found by the id the provider holds is the one already known
    let p = this.people.get(name);
    if (!p) {{ p = {{ email: email!, password: password ?? "", first: password ?? "", actor: me.actorId }}; this.people.set(name, p); }}
    else if (password !== null) p.password = password;
    this.sessions.set(name, {{ token, at: this.clock }});
    this.answered.set(name, token);
    if (!this.held.has(name)) this.held.set(name, []);
  }}
  async canSignIn(name: string, password: string): Promise<void> {{
    const out = await act(this.s, this.deps(), "sign in", null, {{ email: this.people.get(name)!.email, password }});
    assert.equal(this.ok(out).tag, "issued");
  }}
  async cannotSignIn(name: string, password: string): Promise<void> {{
    assert.equal(this.refused(await act(this.s, this.deps(), "sign in", null, {{ email: this.people.get(name)!.email, password }})), "failedVerification");
  }}
  /** every session the stand had issued to the person, before the call, answers invalid now */
  async ended(name: string): Promise<void> {{
    for (const t of this.held.get(name) ?? []) assert.equal(this.refused(await act(this.s, this.deps(), "read my email", t, {{}})), "invalid");
  }}
  /** the sessions the stand had issued to the person, before the call, stand */
  async stands(name: string): Promise<void> {{
    for (const t of this.held.get(name) ?? []) this.ok(await act(this.s, this.deps(), "read my email", t, {{}}));
  }}
  async holdsSession(name: string): Promise<void> {{ this.ok(await act(this.s, this.deps(), "read my email", this.answered.get(name)!, {{}})); }}
  async emailReads(name: string, email: string): Promise<void> {{
    assert.equal(this.ok(await act(this.s, this.deps(), "read my email", await this.session(name), {{}})), email);
  }}
  /** the account is gone: its sessions end, its password signs in no more, and its email asks to sign up again */
  async accountGone(name: string): Promise<void> {{
    await this.ended(name);
    await this.cannotSignIn(name, this.people.get(name)!.password);
    const sent: any[] = [];
    this.ok(await act(this.s, this.deps(), "request sign up", null, {{ email: this.people.get(name)!.email }}, (m) => sent.push(m)));
    assert.equal(sent.length, 1);
  }}
  /** Deletion Record's own read of the profile the person's id names answers a record, not none */
  async deletionRecordStands(name: string): Promise<void> {{
    const actor = this.people.get(name)!.actor;
    const out: any = await runApp(this.s, this.deps(), async (call) => call(ATOMS["Deletion Record"], "readDeletionRecord", ["profile", actor]), []);
    assert.equal(out.tag, "right");
    assert.equal(out.value.answer.tag, "deletionRecord", `${{name}}'s deletion record does not stand`);
    assert.equal(out.value.answer.value.destroyedId, actor);
  }}
  async credentials(name: string, provider: string): Promise<number> {{
    const out: any = await runApp(this.s, this.deps(), async (call) => call(ATOMS.Credential, "read", [{{ principalRef: this.people.get(name)!.actor, credentialType: provider }}]), []);
    return out.value.answer.length;
  }}
  async makesAgent(person: string, name: string): Promise<void> {{
    await this.person(person);
    const actor = this.ok(await act(this.s, this.deps(), "make agent", await this.session(person), {{ "user name": name }}));
    this.agents.set(name, {{ keeper: person, actor, keys: [] }});
  }}
  first: any;   // the answer of the call `called` made, for an Answer that is the first call's; the refusal's tag where it was refused
  /** a call the person made before the Run, its answer kept: a list or an agent it made stands under its name, as `has` and `makesAgent` leave one */
  async called(person: string, action: string, input: Record<string, unknown>): Promise<void> {{
    await this.person(person);
    const out = await act(this.s, this.deps(), action, await this.session(person), input, (m) => this.mails.push(m));
    this.first = out.tag === "right" ? out.value.answer : out.value.tag;
    if (out.tag !== "right") return;
    if (action === "make list") this.lists.set(String(input.name), {{ id: this.first, author: person }});
    if (action === "make agent") this.agents.set(String(input["user name"]), {{ keeper: person, actor: this.first, keys: [] }});
  }}
  async keys(name: string): Promise<void> {{
    const a = this.agents.get(name)!;
    a.keys.push(this.ok(await act(this.s, this.deps(), "issue agent key", await this.session(a.keeper), {{ agent: a.actor }})));
    this.sessions.delete(name);
  }}
  async addsAgent(name: string, list: string): Promise<void> {{
    const l = this.lists.get(list)!;
    this.ok(await act(this.s, this.deps(), "add agent", await this.session(l.author), {{ "list id": l.id, agent: this.agents.get(name)!.actor }}));
  }}
  /** the person or agent a name stands for, as an action takes it */
  actorOf(name: string): string {{ return (this.agents.get(name) ?? this.people.get(name)!).actor; }}
  /** an agent's key, the latest or an earlier one; the connector's sign in by it answers a session or none */
  async opens(name: string, key: string): Promise<boolean> {{
    return typeof (await openAgentSession(this.s, this.deps(), key)) === "string";
  }}
  /** the agents a person reads from read my lists: each by its name, whether it holds a key, and the lists it is on */
  async agentsOf(person: string): Promise<string[]> {{
    const out = this.ok(await act(this.s, this.deps(), "read my lists", await this.session(person), {{}}));
    const name = (id: string) => [...this.lists].find(([, l]) => l.id === id)?.[0] ?? id;
    return out.agents.map((a: any) => `${{a.displayName}} (${{a.keyActive ? "key" : "no key"}}, ${{a.listIds.length ? a.listIds.map(name).join(", ") : "no lists"}})`);
  }}
  /** the actor type Actor Identity's Read Actor answers for a person or an agent of the run (Actor Identity Invariant 11.1) */
  async actorTypeOf(name: string): Promise<string> {{
    const actor = (this.agents.get(name) ?? this.people.get(name))!.actor;
    const out: any = await runApp(this.s, this.deps(), async (call) => call(ATOMS["Actor Identity"], "readActor", [actor]), []);
    assert.equal(out.tag, "right");
    return out.value.answer.actorType;
  }}
  /** the clock reads the instant, in UTC */
  at(instant: string): void {{ this.clock = Date.parse(instant); }}
  async done(words: string, by?: string): Promise<void> {{
    const t = this.tasks.get(words)!;
    this.ok(await act(this.s, this.deps(), "complete", await this.session(by ?? this.lists.get(t.list)!.author),
      {{ "list id": this.lists.get(t.list)!.id, "task id": t.id }}));
  }}
  async removes(list: string): Promise<void> {{
    const l = this.lists.get(list)!;
    this.ok(await act(this.s, this.deps(), "delete list", await this.session(l.author), {{ "list id": l.id }}));
  }}
  /** the week a done task stays on the list, and a second */
  passes(ms = 7 * DAY): void {{ this.clock += ms + 1000; }}
  list(name: string): string {{ return this.lists.get(name)!.id; }}
  task(words: string): string {{ return this.tasks.get(words)!.id; }}
  async everything(): Promise<unknown> {{
    const snap = await this.s.snapshot(); return Promise.all(TABLES.map((t) => this.s.readSet(snap, t, [])));
  }}
  /** a list's author as read my lists shows the name: an agent's name, for its keeper's */
  shown(actor: string): string {{
    const agent = [...this.agents].find(([, a]) => a.actor === actor);
    return agent ? `${{agent[0]}}, for ${{agent[1].keeper}}` : this.who(actor);
  }}
  who(actor: string): string {{
    const agent = [...this.agents].find(([, a]) => a.actor === actor);
    if (agent) return agent[0];
    const name = [...this.people].find(([, p]) => p.actor === actor)![0];
    return this.deleted.has(name) ? "a former member" : this.named_.get(name) ?? name;
  }}
  /** a person's user name set to the words, which may hold a comma and `for` (Term shown name: the words are the name) */
  async named(name: string, words: string): Promise<void> {{
    this.ok(await act(this.s, this.deps(), "set user name", await this.session(name), {{ "user name": words }}));
    this.named_.set(name, words);
  }}
  /** the tasks of a read list's answer: each with its place, its words, its note and who checked it off, whose shown name
   *  is the person's own, and a pending task carries none */
  shape(out: any): Read[] {{
    return out.tasks.map((t: any) => {{
      const done = t.state.tag === "done";
      assert.equal("completedByShownName" in t, done);
      if (done) assert.equal(t.completedByShownName, this.shown(t.completedBy.value));
      const held = t.assignment ? this.who(t.assignment.assigneeRef) : null;
      if (t.assignment) {{ assert.equal(t.assignment.assigneeShownName, this.shown(t.assignment.assigneeRef)); assert.equal(t.assignment.status.tag, "active"); }}
      assert.equal("overdue" in t, t.dueDay !== null && !done);
      assert.equal("dueToday" in t, t.dueDay !== null && !done);
      if (t.reaction) assert.equal(t.reaction.setterShownName, this.shown(t.reaction.setter));
      return {{ place: t.place, words: t.description, note: t.note.tag === "given" ? t.note.value : null,
        doneBy: done ? this.who(t.completedBy.value) : null, heldBy: held, due: t.dueDay,
        mark: t.overdue ? "overdue" : t.dueToday ? "due today" : null,
        reaction: t.reaction ? `${{t.reaction.reactionName}} by ${{t.reaction.setterShownName}}` : null }};
    }});
  }}
  /** what the author reads from read list */
  async reads(list: string): Promise<Read[]> {{
    const l = this.lists.get(list)!;
    return this.shape(this.ok(await act(this.s, this.deps(), "read list", await this.session(l.author), {{ "list id": l.id }})));
  }}
  /** the lists a person reads from read my lists, in the person's order: each with its name, its author, whose shown name is
   *  the author's own, and the count of its pending tasks */
  shapeLists(out: any): string[] {{
    return out.map((l: any) => {{
      assert.equal(l.authorShownName, this.shown(l.author));
      const known = this.lists.get(l.name);   // a list read by a name the stand knows is the list made under it (a renamed one is read by its new name), where one list holds the name
      if (known && out.filter((x: any) => x.name === l.name).length === 1) assert.equal(l.listId, known.id);
      return `${{l.name}} (by ${{this.who(l.author)}}, ${{l.pendingTaskCount}} pending)`;
    }});
  }}
  /** the invited emails of a list's pending invitations, as the person reads them, each with an invitation id */
  shapeInvitations(out: any): string[] {{
    return out.map((i: any) => {{ assert.equal(typeof i.invitationId, "string"); return i.invitedEmail; }});
  }}
  async invitationsOf(person: string, list: string): Promise<string[]> {{
    return this.shapeInvitations(this.ok(await act(this.s, this.deps(), "read invitations", await this.session(person), {{ "list id": this.list(list) }})));
  }}
  /** every claim on the task, earliest first, each by its holder's shown name and its status, as the author of the list reads it */
  async claimsOf(list: string, words: string): Promise<string[]> {{
    const l = this.lists.get(list)!;
    const out = this.ok(await act(this.s, this.deps(), "read list", await this.session(l.author), {{ "list id": l.id }}));
    const row = out.tasks.find((t: any) => t.taskId === this.tasks.get(words)!.id);
    return row.history.map((h: any) => `${{h.assigneeShownName}} ${{h.status.tag}}`);
  }}
  /** the persons read list answers for the list, the author first, each by shown name */
  async peopleOf(list: string): Promise<string[]> {{
    const l = this.lists.get(list)!;
    const out = this.ok(await act(this.s, this.deps(), "read list", await this.session(l.author), {{ "list id": l.id }}));
    return out.persons.map((p: any) => {{
      // a person has no agent's parts beside the shown name, and an agent its own name and its keeper's (Term shown name)
      const agent = [...this.agents].find(([, a]) => a.actor === p.actorId);
      assert.equal(p.shownName, this.shown(p.actorId));
      assert.equal(p.agentName, agent ? agent[0] : undefined);
      assert.equal(p.keeperShownName, agent ? this.who(this.people.get(agent[1].keeper)!.actor) : undefined);
      return agent ? agent[0] : p.shownName;
    }});
  }}
  async listsOf(person: string): Promise<string[]> {{
    return this.shapeLists(this.ok(await act(this.s, this.deps(), "read my lists", await this.session(person), {{}})));
  }}
  /** the mark `author` read my lists carries on a list for the person who reads it: true where the person is its author */
  async marked(person: string, list: string): Promise<boolean> {{
    const mine = this.ok(await act(this.s, this.deps(), "read my lists", await this.session(person), {{}}));
    const l = mine.find((x: any) => x.listId === this.list(list));
    assert.ok(l, `${{person}} reads no list ${{list}}`);
    assert.equal(typeof l.authorMark, "boolean");
    return l.authorMark;
  }}
  /** nothing of the list stands: read list does not know it, and no record of the tasks, their order or the list names it */
  async gone(list: string): Promise<void> {{
    const l = this.lists.get(list)!;
    if (!this.deleted.has(l.author)) assert.equal(this.refused(await act(this.s, this.deps(), "read list", await this.session(l.author), {{ "list id": l.id }})), "notKnown");
    const ids = [l.id, ...[...this.tasks.values()].filter((t) => t.list === list).map((t) => t.id)];
    const text = JSON.stringify(await this.everything());
    for (const id of ids) assert.ok(!text.includes(`"${{id}}"`), `${{id}} still stands`);
  }}
  /** the person holds the list's two scopes, author and member, from two grants */
  async authors(person: string, list: string): Promise<void> {{
    const rows = (await this.s.readSet(await this.s.snapshot(), ATOMS.Permissions.table, [])).map((g: any) => g.record);
    const actor = (this.people.get(person) ?? this.agents.get(person))!.actor;
    const mine = rows.filter((g: any) => g.subjectRef === actor && g.actionScope.startsWith(`${{this.list(list)}}:`))
      .map((g: any) => g.actionScope).sort();
    assert.deepEqual(mine, [`${{this.list(list)}}:author`, `${{this.list(list)}}:member`]);
  }}
}}
'''


def split_top(s: str) -> list[str]:
    """`home, "milk, eggs", x` split at the commas outside a quoted string."""
    out, cur, q, depth = [], "", False, 0
    for ch in s:
        if ch == '"':
            q = not q
        if not q:
            depth += (ch == "(") - (ch == ")")
        if ch == "," and not q and depth == 0:
            out.append(cur.strip())
            cur = ""
        else:
            cur += ch
    out.append(cur.strip())
    return out


def runs_of(text: str) -> list[tuple[str, str, list[list[str]]]]:
    """Each `The runs of <action>, ...` paragraph of the Example section with the table of runs after it: the action, the
    paragraph's line and its rows (Before, Run, Answer, After)."""
    m = re.search(r"^## Example\n((?:(?!^## ).*\n)*)", text, re.M)
    out, action, lead, rows = [], None, "", []
    for line in (m.group(1) if m else "").splitlines():
        h = re.match(r"The runs of ([a-z][a-z ]*?)[,.]", line)
        if line.startswith("#") and action:      # a heading ends the table of runs above it (a job's story, below, has its own)
            out.append((action, lead, rows))
            action, lead, rows = None, "", []
        elif h:
            if action:
                out.append((action, lead, rows))
            action, lead, rows = h.group(1), line.strip(), []
        elif action and line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) == 4 and cells[0] != "Before" and not set(cells[0]) <= set("-: "):
                rows.append(cells)
            elif len(cells) == 2 and cells[0] != "Run" and not set(cells[0]) <= set("-: "):
                rows.append(["none", cells[0], cells[1], "unchanged"])   # form 8: a call that reads and writes no record
    if action:
        out.append((action, lead, rows))
    return out


def app_runs(text: str) -> list[tuple[str, list[list[str]]]]:
    """An app's tables of runs: the action and its rows (Before, Run, Answer, After)."""
    return [(action, rows) for action, _, rows in runs_of(text)]


def stories_of(text: str) -> list[tuple[int, str, list[list[str]]]]:
    """Each job's story of an app's Example: under a `### Job <n>, <title>` heading, a paragraph beginning `The story of Job <n>,`
    and one table of four columns (Before, Run, Answer, After): the job, its title and its rows. Before stands in the first row
    alone; every row after it leaves Before empty, since what stands before it is what the row above left (unit `tests: one
    job of the to-do app told as a story on its page, and its test printed from it`)."""
    m = re.search(r"^## Example\n((?:(?!^## ).*\n)*)", text, re.M)
    out, job, title, rows, told = [], None, "", [], False
    for line in (m.group(1) if m else "").splitlines():
        h = re.match(r"### Job (\d+), (.+?)\s*$", line)
        if line.startswith("#"):
            if job is not None:
                out.append((job, title, rows))
            job, title, rows, told = (int(h[1]), h[2], [], False) if h else (None, "", [], False)
        elif job is not None and re.match(rf"The story of Job {job},", line):
            told = True
        elif job is not None and told and line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) == 4 and cells[1] != "Run" and not set(cells[1]) <= set("-: "):
                rows.append(cells)
    if job is not None:
        out.append((job, title, rows))
    return out


def js(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def run_words(s: str) -> str:
    return s.replace('"', "")


def gen_app(page: Path) -> tuple[str, list[str]]:
    text = page.read_text(encoding="utf-8")
    rows = R.app_rows(text)
    inputs = {a: [p["name"] for p in (R.row_inputs(i) or [])] for a, _, i in rows}
    calls = {a: c for a, c, _ in rows}
    caps = page_caps(R.build_lexicon(ROOT / "library" / "atoms" / "task.idd"))
    caps["nameCap"] = page_caps(R.build_lexicon(ROOT / "library" / "atoms" / "list.idd"))["stringCap"]
    tests, stops = [], []
    inputs["agent sign in"], calls["agent sign in"] = ["bearer key"], "(App permission 49, App permission 50)"   # the connector's, no Actions row
    caps.update(profile_caps())
    for action, table in app_runs(text):
        if action not in inputs:
            stops.append(f"the runs of {action}: no such action in the Actions table")
            continue
        for before, run, answer, after in table:
            try:
                tests.append(app_test(action, before, run, answer, after, inputs[action], calls[action], caps, text, inputs))
            except Stop as e:
                stops.append(f"the runs of {action}, `{run}`: {e}")
    for job, title, table in stories_of(text):
        try:
            tests.append(story_test(job, title, table, inputs, caps))
        except Stop as e:
            stops.append(f"the story of Job {job}: {e}")
    head = APP_HEAD.format(app=page.parent.name)
    return head + "\n" + "\n\n".join(tests) + "\n", stops


def profile_caps() -> dict[str, int]:
    """The email cap and the user name cap Profile declares, by the runtime's name for each."""
    t = (ROOT / "library" / "atoms" / "profile.idd").read_text(encoding="utf-8")
    return {n: int(re.search(rf"^Term {w} cap: .*?; (\d+) where a deployment declares none", t, re.M)[1])
            for n, w in (("emailCap", "email"), ("userNameCap", "user name"))}


def password_expr(a: str) -> str | None:
    """A password as a cell writes it: `"words"`, `<person>'s password`, `a password of <n> emoji` or `not a string`."""
    if m := re.fullmatch(r'"([^"]*)"', a):
        return js(m[1])
    if m := re.fullmatch(r"(\w+)'s password", a):
        return js(f"{m[1]} pass phrase long")
    if m := re.fullmatch(r"a password of (\d+) emoji", a):
        return f'"\\u{{1F600}}".repeat({m[1]})'
    return "7" if a == "not a string" else None


def story_test(job: int, title: str, table: list[list[str]], inputs: dict[str, list[str]], caps: dict[str, int]) -> str:
    """One test for a job's story: its rows one after another on one store, the first row's Before made first, each row's call
    made by its person, its answer and what stands after read as a row of the actions' runs reads them (`app_step`); the
    store each row's `unchanged` is held to is the store the call found."""
    if not table or not table[0][0]:
        raise Stop("the first row's Before is empty")
    body = ["  const w = await Stand.make();"]
    facts, given = app_before(table[0][0], inputs)
    body += facts
    said: list[str] = []
    signed: list[str] = []
    for n, (before, run, answer, after) in enumerate(table, 1):
        if n > 1 and before:
            raise Stop(f"row {n} has a Before: only the first row's stands, the rest leave it empty")
        m = re.fullmatch(r"(?:no session|the connector|\w+): ([a-z ]+)\(.*\)", run)
        if not m or m[1].strip() not in inputs:
            raise Stop(f"row {n}: a Run of an action the Actions table does not name (`{run}`)")
        step, _, _, ans = app_step(m[1].strip(), given, run, answer, after, inputs[m[1].strip()], caps, story=True, known=tuple(signed))
        if m[1].strip() == "accept and sign up" and (ms := re.search(r"\((\w+)'s link to \w+", run)):
            signed.append(ms[1])      # a person who signs up on the way stands for the rows below
        body += [f"  {{ // row {n}: {run}"] + step + ["  }"]
        said.append(f"{run} answers {ans}")
    plain = ["a week and a second have passed" if f == "a week and a second pass" else f for f in given]
    gv = plain[0] if len(plain) == 1 else ", ".join(plain[:-1]) + " and " + plain[-1]
    name = f"given {gv}, when {said[0]}, " + ", ".join(f"then {x}" for x in said[1:]) + f" (the story of Job {job}, {title})"
    return f"test({js(name)}, async () => {{\n  // Job {job}'s story, the page's own table, one run after another on one store\n" + "\n".join(body) + "\n});"


def app_labels(action: str, tag: str | None, calls: str) -> str:
    """The rules a row rests on: for a refusal the atom's own rules that answer it (`[Add] MUST answer invalid-note`) or,
    where the app says it, the app's; for a success, what the action's row cites."""
    cites = sorted({c.strip() for g in re.findall(r"\(([^()]*)\)", calls) for c in re.split(r"[;,]", g)
                    if re.match(r"(?:[A-Z]\w+ )+\d+$", c.strip())})
    return ", ".join(cites)


def read_item(item: str) -> str:
    """`1 milk (note: the oat kind) (done by bo) (held by cy) (due 2026-12-12, overdue) (heart by bo)` as the test's record of a task."""
    mi = re.fullmatch(r"(\d+) (.+?)((?: \([^()]*\))*)", item.strip())
    if not mi:
        raise Stop(f"a task of After in no form: `{item}`")
    f: dict[str, str | None] = {"note": None, "doneBy": None, "heldBy": None, "due": None, "mark": None, "reaction": None}
    for part in re.findall(r" \(([^()]*)\)", mi[3]):
        if m := re.fullmatch(r"note: (.+)", part): f["note"] = m[1]
        elif m := re.fullmatch(r"done by (a former member|\w+)", part): f["doneBy"] = m[1]
        elif m := re.fullmatch(r"held by (a former member|\w+)", part): f["heldBy"] = m[1]
        elif m := re.fullmatch(r"due (\d{4}-\d\d-\d\d)(?:, (overdue|due today))?", part): f["due"], f["mark"] = m[1], m[2]
        elif m := re.fullmatch(r"([a-z-]+) by (\w+)", part): f["reaction"] = part
        else: raise Stop(f"a mark of a task of After in no form: `({part})`")
    return f"{{ place: {mi[1]}, words: {js(mi[2])}, " + ", ".join(f"{k}: {js(v) if v else 'null'}" for k, v in f.items()) + " }"


def called_input(names: list[str], args: list[str]) -> str:
    """The inputs of a call made before the run (`<person> called <action>(<inputs>)`), an object literal: a quoted string, a
    whole number, or a list by its name where the action's row names a list id; an input the call leaves out is not said."""
    if len(args) > len(names):
        raise Stop("more inputs than the action's row names")
    ins = []
    for name, a in zip(names, args):
        key = js(name) if " " in name else name
        if name in ("list id", "new list id") and re.fullmatch(r"\w+", a):
            ins.append(f"{key}: w.list({js(a)})")
        elif re.fullmatch(r'"[^"]*"', a):
            ins.append(f"{key}: {js(json.loads(a))}")
        elif re.fullmatch(r"-?\d+", a):
            ins.append(f"{key}: {a}")
        else:
            raise Stop(f"an input of a call made before the run in no form: `{a}`")
    return "{ " + ", ".join(ins) + " }"


def app_before(before: str, acts: dict[str, list[str]] | None = None) -> tuple[list[str], list[str]]:
    """What stands before a run, from its Before cell: the lines of the test that make it, and the facts in the page's words.
    `acts` holds each action's inputs by the Actions table's row, for a call made before the run."""
    body: list[str] = []
    given: list[str] = []
    for fact in [f.strip() for f in before.split(";")]:
        given.append(fact)
        if m := re.fullmatch(r"(\w+) has the list (\w+)", fact):
            body.append(f"  await w.has({js(m[1])}, {js(m[2])});")
        elif m := re.fullmatch(r"(\w+) holds (.+)", fact):
            body.append(f"  await w.holds({js(m[1])}, {js([x.strip() for x in m[2].split(',')])});")
        elif m := re.fullmatch(r"(\w+) is on (\w+)", fact):
            body.append(f"  await w.joins({js(m[1])}, {js(m[2])});")
        elif m := re.fullmatch(r"(\w+) is signed in", fact):
            body.append(f"  await w.person({js(m[1])});")
        elif m := re.fullmatch(r'(\w+) is named ("[^"]*")', fact):
            body.append(f"  await w.named({js(m[1])}, {js(json.loads(m[2]))});")
        elif m := re.fullmatch(r"(\w+) is done(?: by (\w+))?", fact):
            body.append(f"  await w.done({js(m[1])}{', ' + js(m[2]) if m[2] else ''});")
        elif m := re.fullmatch(r"(\w+) is deleted", fact):
            body.append(f"  await w.removes({js(m[1])});")
        elif m := re.fullmatch(r"(\w+) is removed", fact):
            body.append(f"  await w.takesOut({js(m[1])});")
        elif m := re.fullmatch(r"another (\w+) is added", fact):
            body.append(f"  await w.again({js(m[1])});")
        elif m := re.fullmatch(r"(\w+) is invited to (\w+)", fact):
            body.append(f"  await w.invites({js(m[1])}, {js(m[2])});")
        elif m := re.fullmatch(r"(\w+) declined the invitation to (\w+)", fact):
            body.append(f"  await w.declines({js(m[1])}, {js(m[2])});")
        elif m := re.fullmatch(r"the invitation to (\w+) to (\w+) is cancelled", fact):
            body.append(f"  await w.cancels({js(m[1])}, {js(m[2])});")
        elif m := re.fullmatch(r"(\w+) is held by (\w+)", fact):
            body.append(f"  await w.takes({js(m[1])}, {js(m[2])});")
        elif m := re.fullmatch(r"(\w+) is due (\d{4}-\d\d-\d\d)", fact):
            body.append(f"  await w.dueOn({js(m[1])}, {js(m[2])});")
        elif m := re.fullmatch(r"(\w+) carries ([a-z-]+) from (\w+)", fact):
            body.append(f"  await w.reacts({js(m[1])}, {js(m[3])}, {js(m[2])});")
        elif m := re.fullmatch(r"(\w+) is moved to (\w+)", fact):
            body.append(f"  await w.moves({js(m[1])}, {js(m[2])});")
        elif m := re.fullmatch(r"the clock reads (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)", fact):
            body.append(f"  w.at({js(m[1])});")
        elif fact == "a week and a second pass":
            body.append("  w.passes();")
        elif fact == "no one has an account":
            body.append("  // no person stands")
        elif fact == "an hour and a second pass":
            body.append("  w.passes(3_600_000);")
        elif m := re.fullmatch(r"(\w+) asked to sign up", fact):
            body.append(f'  await w.asks({js(m[1])}, "sign-up link");')
        elif m := re.fullmatch(r"(\w+) asked to reset(?: again)?", fact):
            body.append(f'  await w.asks({js(m[1])}, "reset link");')
        elif m := re.fullmatch(r"(\w+) is invited to (\w+) without an account", fact):
            body.append(f"  await w.invites({js(m[1])}, {js(m[2])}, false);")
        elif m := re.fullmatch(r'(\w+) reset the password to ("[^"]*")', fact):
            body.append(f"  await w.resetsTo({js(m[1])}, {js(json.loads(m[2]))});")
        elif m := re.fullmatch(r"(\w+) deleted the account", fact):
            body.append(f"  await w.deletes({js(m[1])});")
        elif m := re.fullmatch(r"(\w+) signed in with (\w+) as ([\w-]+)", fact):
            body.append(f"  await w.providerPerson({js(m[1])}, {js(m[2])}, {js(m[3])});")
        elif m := re.fullmatch(r"(\w+) made the agent (\w+)", fact):
            body.append(f"  await w.makesAgent({js(m[1])}, {js(m[2])});")
        elif m := re.fullmatch(r"(\w+) called ([a-z ]+)\((.*)\)", fact):
            if m[2] not in (acts or {}):
                raise Stop(f"`{fact}`: no action of the Actions table named `{m[2]}`")
            body.append(f"  await w.called({js(m[1])}, {js(m[2])}, {called_input(acts[m[2]], split_top(m[3]) if m[3].strip() else [])});")
        elif m := re.fullmatch(r"(\w+) has a key", fact):
            body.append(f"  await w.keys({js(m[1])});")
        else:
            raise Stop(f"a fact of Before in no form: `{fact}`")
    return body, given


def app_step(action: str, given: list[str], run: str, answer: str, after: str, names: list[str],
             caps: dict[str, int], story: bool = False, known: tuple[str, ...] = ()) -> tuple[list[str], str, list[str], str]:
    """One call of a run, from its Run, Answer and After cells: the lines of the test that make it and check its answer and what
    stands after, who makes it, what it says of its inputs and the answer. In a job's story (`story`) the call of invite hands
    its mail to the stand, and a successful one keeps the link for the person it names; `known` are the people an earlier row
    of the story signed up."""
    body: list[str] = []
    m = re.fullmatch(r"(no session|the connector|\w+): ([a-z ]+)\((.*)\)", run)
    if not m or m[2].strip() != action:
        raise Stop("a Run in no form (`<who>: <action>(<inputs>)`)")
    who, args = m[1], (split_top(m[3]) if m[3].strip() else [])
    if len(args) > len(names):
        raise Stop("more inputs than the action's row names")
    ins, said = [], []
    for name, a in zip(names, args):
        if name in ("list id", "new list id"):
            ins.append(f'{js(name)}: ' + ('"no-such-list"' if a == "a list no one made" else f"w.list({js(a)})"))
            said.append(f"on {a}" if name == "list id" else f"{'and' if len(said) > 1 else 'with'} {a}")
        elif name == "invitation token":
            if a == "a link no one sent":
                ins.append('"invitation token": "no-such-token-at-all-xx"')
            elif m4 := re.fullmatch(r"(\w+)'s link to (\w+)", a):
                ins.append(f'"invitation token": w.inv({js(m4[1])}, {js(m4[2])}).token')
            else:
                raise Stop(f"an invitation token in no form: `{a}`")
            said.append(f"with {a}")
        elif name == "invitation id":
            if m4 := re.fullmatch(r"(\w+)'s invitation to (\w+)", a):
                ins.append(f'"invitation id": w.inv({js(m4[1])}, {js(m4[2])}).id')
            else:
                raise Stop(f"an invitation id in no form: `{a}`")
            said.append(f"{'and' if len(said) > 1 else 'with'} {a}")
        elif a == "omitted":
            said.append(f"{'and' if len(said) > 1 else 'with'} no {name}")
        elif name == "link token":
            if a == "a link no one sent":
                ins.append('"link token": "no-such-link-token-at-all-xx"')
            elif m4 := re.fullmatch(r"(\w+)'s (sign-up|reset|first reset) link", a):
                ins.append(f'"link token": w.link({js(m4[1])}, {js(m4[2] + " link")}).token')
            else:
                raise Stop(f"a link token in no form: `{a}`")
            said.append(f"{'and' if len(said) > 1 else 'with'} {a}")
        elif name == "email" and a == "an email one over the cap":
            ins.append(f'email: "a".repeat({caps["emailCap"]}) + "@example.org"')
            said.append(f"with {a}")
        elif name in ("password", "current password", "new password") and (pe := password_expr(a)):
            ins.append(f'{js(name) if " " in name else name}: {pe}')
            said.append(f"{'and' if len(said) > 1 else 'with'} {a}")
        elif name in ("user name", "provider name") and a == "a user name one over the cap":
            ins.append(f'{js(name) if " " in name else name}: "x".repeat({caps["userNameCap"] + 1})')
            said.append(f"{'and' if len(said) > 1 else 'with'} {a}")
        elif name == "agent":
            ins.append("agent: " + ('"no-such-agent"' if a == "an agent no one made" else f"w.actorOf({js(a)})"))
            said.append(f"{'and' if len(said) > 1 else 'with'} {a}")
        elif name == "person":        # remove person's (the author takes a person off a list): the person, as the actor the world stands them for
            ins.append(f"person: w.actorOf({js(a)})")
            said.append(f"{'and' if len(said) > 1 else 'with'} {a}")
        elif name == "bearer key":
            keys = "w.agents.get({0})!.keys"
            if m4 := re.fullmatch(r"(\w+)'s key", a):
                ins.append("key: " + (keys + ".at(-1)!").format(js(m4[1])))
            elif m4 := re.fullmatch(r"(\w+)'s first key", a):
                ins.append("key: " + (keys + "[0]").format(js(m4[1])))
            elif m4 := re.fullmatch(r"a wrong key for (\w+)", a):
                ins.append(f'key: `${{w.agents.get({js(m4[1])})!.actor}}.not-the-key-at-all-xx`')
            elif a == "a key with no dot":
                ins.append('key: "nodots"')
            else:
                raise Stop(f"a key in no form: `{a}`")
            said.append(f"with {a}")
        elif name == "new assignee":
            ins.append(f'"new assignee": w.people.get({js(a)})!.actor')
            said.append(f"{'and' if len(said) > 1 else 'with'} {a}")
        elif name == "task id":
            if a == "a task no one added":
                ins.append('"task id": "no such task"')
            else:
                ins.append(f'"task id": w.task({js(a)})')
            said.append(f"{'and' if len(said) > 1 else 'with'} {a}")
        elif re.fullmatch(r"a (description|note|name) one over the cap", a):
            kind = re.match(r"a (\w+)", a)[1]
            ins.append(f'{js(name) if " " in name else name}: "x".repeat({caps[kind + "Cap"] + 1})')
            said.append(f"{'and' if len(said) > 1 else 'with'} {a}")
        elif re.fullmatch(r"-?\d+", a):
            ins.append(f'{js(name) if " " in name else name}: {a}')
            said.append(f"{'and' if len(said) > 1 else 'with'} {a}")
        elif re.fullmatch(r'"[^"]*"', a):
            ins.append(f'{js(name) if " " in name else name}: {js(json.loads(a))}')
            said.append(f"{'and' if len(said) > 1 else 'with'} {a}")
        else:
            raise Stop(f"an input of the call in no form: `{a}`")
    if who not in ("no session", "the connector") and who not in known and not any(re.search(rf"\b{who}\b", f) for f in given):
        raise Stop(f"{who} stands nowhere in Before")
    if (who == "the connector") != (action == "agent sign in"):
        raise Stop("only the connector signs an agent in, and it does nothing else")
    connector = who == "the connector"
    sess = "null" if who in ("no session", "the connector") else "await w.session(" + js(who) + ")"
    if not connector:
        body.append(f"  const session = {sess};")
    body.append("  const before = await w.everything();")
    if connector:
        body.append(f"  const opened = await openAgentSession(w.s, w.deps(), {ins[0].split(': ', 1)[1]});")
    else:
        body.append(f"  const input: any = {{ {', '.join(ins)} }};")
        body.append("  const sent: any[] = [];")
        mail = "(m) => { sent.push(m); w.mails.push(m); }" if story and action == "invite" else "(m) => sent.push(m)"
        body.append(f"  const out = await act(w.s, w.deps(), {js(action)}, session, input, {mail});")
    # the answer
    ans = answer.strip()
    if connector:
        if ans not in ("a session", "no session"):
            raise Stop(f"an Answer of the connector in no form (`a session` or `no session`): `{ans}`")
        body.append(f"  assert.equal(typeof opened, {js('string' if ans == 'a session' else 'undefined')});")
    elif ans == "a session":
        body.append("  const issued = w.ok(out);")
        if action in ("sign in", "finish sign up", "sign in with a provider"):
            person = 'String(input.email).trim().toLowerCase().split("@")[0]'
            email, pw = 'String(input.email).trim().toLowerCase()', ("null" if action != "finish sign up" else "input.password")
        elif action == "accept and sign up":
            m5 = re.fullmatch(r"(\w+)'s link to \w+", args[0])
            person, email, pw = js(m5[1]), js(m5[1] + "@example.org"), "input.password"
        elif action == "change password":
            person, email, pw = js(who), "null", 'input["new password"]'
        else:
            raise Stop(f"`a session` answered by {action}, which signs no one in")
        body.append(f"  await w.took({person}, {email}, {pw}, issued);")
    elif ans == "the bearer key":
        body.append("  const key = w.ok(out);")
        body.append(f"  const agent = w.agents.get({js(args[0])})!;")
        body.append("  assert.equal(key.slice(0, agent.actor.length + 1), `${agent.actor}.`);")
        body.append("  assert.equal(key.length, agent.actor.length + 1 + 22);")
        body.append("  assert.ok(!agent.keys.includes(key));")
        body.append("  agent.keys.push(key);")
        body.append(f"  w.sessions.delete({js(args[0])});")
    elif ans == "the first call's":      # the answer of the call Before says the person made (`<person> called <action>(...)`)
        if not any(re.fullmatch(r"\w+ called .+", f) for f in given):
            raise Stop("`the first call's` answers a call Before names, and no call of Before is named")
        body.append("  assert.deepEqual(w.ok(out), w.first);")
    elif ans == "the new agent's id":
        body.append("  const id = w.ok(out);")
        body.append("  assert.equal(typeof id, \"string\");")
        body.append(f"  w.agents.set({js(json.loads(args[0]).strip())}, {{ keeper: {js(who)}, actor: id, keys: [] }});")
    elif ans == "the new task's id":
        body.append("  const id = w.ok(out);")
        body.append("  assert.equal(typeof id, \"string\");")
        words = re.search(r'\(\w+, "([^"]*)"', run)[1].strip()
        body.append(f"  assert.ok(![...w.tasks.values()].some((t) => t.id === id));")
        body.append(f"  w.tasks.set({js(words)}, {{ list: {js(args[0])}, id }});")
    elif ans == "the new list's id":
        body.append("  const id = w.ok(out);")
        body.append("  assert.equal(typeof id, \"string\");")
        body.append("  assert.ok(![...w.lists.values()].some((l) => l.id === id));")
        body.append(f"  w.lists.set({js(json.loads(args[0]))}, {{ id, author: {js(who)} }});")
    elif m2 := re.fullmatch(r"the place (\d+)", ans):
        body.append(f"  assert.equal(w.ok(out), {m2[1]});")
    elif ans == "no lists":
        body.append("  assert.deepEqual(w.shapeLists(w.ok(out)), []);")
    elif m2 := re.fullmatch(r"the lists: (.+)", ans):
        for item in split_top(m2[1]):
            if not re.fullmatch(r".+ \(by \w+, \d+ pending\)", item):
                raise Stop(f"a list of an Answer in no form (`<name> (by <person>, <n> pending)`): `{item}`")
        body.append(f"  assert.deepEqual(w.shapeLists(w.ok(out)), {js(split_top(m2[1]))});")
    elif m2 := re.fullmatch(r"the tasks: (.+)", ans):
        body.append(f"  assert.deepEqual(w.shape(w.ok(out)), [{', '.join(read_item(i) for i in split_top(m2[1]))}]);")
    elif ans == "no tasks":
        body.append("  assert.deepEqual(w.shape(w.ok(out)), []);")
    elif m2 := re.fullmatch(r"the id of (.+)", ans):
        body.append(f"  assert.equal(w.ok(out), w.task({js(m2[1])}));")
    elif ans == "ok":
        body.append("  const answer = w.ok(out);")
        body.append('  assert.ok(answer === "ok" || answer?.tag === "ok", JSON.stringify(answer));')
        if story and action == "invite":      # the link the mail carried, for the person the email is of
            mi = re.fullmatch(r'"(\w+)@example\.org"', args[1]) if len(args) > 1 else None
            if not mi:
                raise Stop(f"an invite of a story to an email no person's (`<person>@example.org`): `{run}`")
            body.append(f"  await w.keeps({js(mi[1])}, {js(args[0])});")
        if action == "delete account":
            body.append(f"  w.deleted.add({js(who)});")   # the person has left: a task the person held or checked off is read as a former member's
    elif ans in ("accepted", "declined"):
        body.append("  const answer = w.ok(out);")
        body.append(f'  assert.equal(answer?.tag ?? answer, {js(ans)});')
    elif ans == "the assignment\'s id":
        body.append("  assert.equal(typeof w.ok(out), \"string\");")
    elif ans == "no invitations":
        body.append("  assert.deepEqual(w.shapeInvitations(w.ok(out)), []);")
    elif m2 := re.fullmatch(r"the invitations: (.+)", ans):
        body.append(f"  assert.deepEqual(w.shapeInvitations(w.ok(out)), {js(split_top(m2[1]))});")
    elif m2 := re.fullmatch(r"([a-z]+(?:-[a-z]+)*) \(([a-z]+(?:-[a-z]+)*)\)", ans):
        body.append(f"  assert.equal(w.refused(out), {js(T.lower_camel(m2[1]))});")
        body.append(f"  assert.equal(out.value.value?.tag, {js(T.lower_camel(m2[2]))});")
    elif re.fullmatch(r"[a-z]+(?:-[a-z]+)*", ans):
        body.append(f"  assert.equal(w.refused(out), {js(T.lower_camel(ans))});")
    else:
        raise Stop(f"an Answer in no form: `{ans}`")
    # what stands after: `unchanged`, or facts joined by `; `
    for fact in [f.strip() for f in after.split(";")]:
        if fact == "unchanged":
            body.append("  assert.deepEqual(await w.everything(), before);")
        elif m3 := re.fullmatch(r"(\w+) reads: (.+)", fact):
            items = [] if m3[2] == "none" else split_top(m3[2])
            body.append(f"  assert.deepEqual(await w.reads({js(m3[1])}), [{', '.join(read_item(i) for i in items)}]);")
        elif m3 := re.fullmatch(r"(\w+)'s lists read: (.+)", fact):
            lists = [] if m3[2] == "none" else split_top(m3[2])
            for item in lists:
                if not re.fullmatch(r".+ \(by \w+, \d+ pending\)", item):
                    raise Stop(f"a list of an After in no form (`<name> (by <person>, <n> pending)`): `{item}`")
            body.append(f"  assert.deepEqual(await w.listsOf({js(m3[1])}), {js(lists)});")
        elif m3 := re.fullmatch(r"(\w+)'s invitations to (\w+) read: (.+)", fact):
            body.append(f"  assert.deepEqual(await w.invitationsOf({js(m3[1])}, {js(m3[2])}), {js([] if m3[3] == 'none' else split_top(m3[3]))});")
        elif m3 := re.fullmatch(r"(\w+)'s (\w+) claims read: (.+)", fact):
            body.append(f"  assert.deepEqual(await w.claimsOf({js(m3[1])}, {js(m3[2])}), {js([] if m3[3] == 'none' else split_top(m3[3]))});")
        elif m3 := re.fullmatch(r"(\w+)'s people read: (.+)", fact):
            body.append(f"  assert.deepEqual(await w.peopleOf({js(m3[1])}), {js([x[1:-1] if len(x) > 1 and x[0] == x[-1] == '"' else x for x in split_top(m3[2])])});")
        elif m3 := re.fullmatch(r"a (sign-up link|reset link) was mailed to ([\w.@-]+)", fact):
            body.append(f"  assert.deepEqual(sent.map((m) => [m.kind, m.email]), [[{js(m3[1])}, {js(m3[2])}]]);")
        elif fact == "no mail was sent":
            body.append("  assert.equal(sent.length, 0);")
        elif m3 := re.fullmatch(r"(\w+) (can|cannot) sign in with (.+)", fact):
            if not (pe := password_expr(m3[3])):
                raise Stop(f"a password of After in no form: `{m3[3]}`")
            body.append(f"  await w.{'canSignIn' if m3[2] == 'can' else 'cannotSignIn'}({js(m3[1])}, {pe});")
        elif m3 := re.fullmatch(r"(\w+)'s sessions ended", fact):
            body.append(f"  await w.ended({js(m3[1])});")
        elif m3 := re.fullmatch(r"(\w+)'s sessions stand", fact):
            body.append(f"  await w.stands({js(m3[1])});")
        elif m3 := re.fullmatch(r"(\w+) holds the session the call answered", fact):
            body.append(f"  await w.holdsSession({js(m3[1])});")
        elif m3 := re.fullmatch(r"(\w+)'s email reads (\S+)", fact):
            body.append(f"  await w.emailReads({js(m3[1])}, {js(m3[2])});")
        elif m3 := re.fullmatch(r"(\w+)'s account is gone", fact):
            body.append(f"  await w.accountGone({js(m3[1])});")
        elif m3 := re.fullmatch(r"(\w+)'s deletion record stands", fact):
            body.append(f"  await w.deletionRecordStands({js(m3[1])});")
        elif m3 := re.fullmatch(r"(\w+) holds (\d+) (\w+) credentials?", fact):
            body.append(f"  assert.equal(await w.credentials({js(m3[1])}, {js(m3[3])}), {m3[2]});")
        elif m3 := re.fullmatch(r"(\w+)'s actor type reads (human|ai)", fact):
            body.append(f"  assert.equal(await w.actorTypeOf({js(m3[1])}), {js(m3[2])});")
        elif m3 := re.fullmatch(r"(\w+)'s agents read: (.+)", fact):
            body.append(f"  assert.deepEqual(await w.agentsOf({js(m3[1])}), {js([] if m3[2] == 'none' else split_top(m3[2]))});")
        elif m3 := re.fullmatch(r"(\w+)'s (key|first key) opens (a session|no session)", fact):
            k = "keys.at(-1)!" if m3[2] == "key" else "keys[0]"
            body.append(f"  assert.equal(await w.opens({js(m3[1])}, w.agents.get({js(m3[1])})!.{k}), {'true' if m3[3] == 'a session' else 'false'});")
        elif m3 := re.fullmatch(r"(\w+) is gone", fact):
            body.append(f"  await w.gone({js(m3[1])});")
        elif m3 := re.fullmatch(r"(\w+) is author and member of (\w+)", fact):
            body.append(f"  await w.authors({js(m3[1])}, {js(m3[2])});")
        elif m3 := re.fullmatch(r"(\w+)'s lists mark (\w+) as (not )?authored", fact):
            body.append(f"  assert.equal(await w.marked({js(m3[1])}, {js(m3[2])}), {'false' if m3[3] else 'true'});")
        else:
            raise Stop(f"an After in no form: `{after}`")
    return body, who, said, ans


def app_test(action: str, before: str, run: str, answer: str, after: str, names: list[str], calls: str,
             caps: dict[str, int], text: str, acts: dict[str, list[str]] | None = None) -> str:
    body = ["  const w = await Stand.make();"]
    facts, given = app_before(before, acts)
    body += facts
    step, who, said, ans = app_step(action, given, run, answer, after, names, caps)
    body += step
    plain = [re.sub(r"(\w+) holds (.+)", lambda x: f"{x[1]} holds " + re.sub(r", (?=[^,]*$)", " and ", x[2]).replace(",", ",")
                    if "," in x[2] else x[0], f) for f in given]
    plain = ["a week and a second have passed" if f == "a week and a second pass" else f for f in plain]
    gv = plain[0] if len(plain) == 1 else ", ".join(plain[:-1]) + " and " + plain[-1]
    then = "nothing changes" if after.strip() == "unchanged" else after.strip().replace(" reads: ", " reads ")
    name = (f"given {gv}, when {who if who != 'no session' else 'no one'} calls {action}{' ' + ' '.join(said) if said else ''}, "
            f"then it answers {ans} and {then}")
    cite = app_labels(action, None, calls)
    return f"test({js(name)}, async () => {{\n  // rules: {cite}\n" + "\n".join(body) + "\n});"


# ---- an atom's tests, printed from its table of runs ---------------------------------------------------
# An atom page whose `## Example` holds `The runs of <action>, with <setting>[; <setting>]:` and a table of runs under
# each (how/spec-format.md, *The runs of an action*) is tested by that table: one test for each row, through the
# runner and the store GRACE_STORE names, on the atom's own service, table and read plans (unit `atom: Reaction, near zero
# prose by the template, and its tests printed from its table of runs`). The reader is the app's (`runs_of`); what a cell
# says is read off the page: the record's fields, in the order of their entries, each a string, an instant or a member of
# the value set its entry names; an action's inputs and answer, from its signature; a setting, a Term the page's
# Capability requirements say a deployment MAY declare.

ATOM_HEAD = """// Generated by tools/grace/gen_tests.py from library/atoms/@STEM@.idd, its table of runs: one test for each row. Never edited.
import { after, test } from "node:test";
import assert from "node:assert/strict";
import * as service from "./@STEM@.service.js";
import { plans, table } from "./@STEM@.store.js";
import { rt as runtime } from "../runtime/runtime.js";
import { run, type Atom } from "../store/runner.js";
import { keyOf, type Store } from "../store/store.js";
import { end, fresh } from "../store/fixtures.js";

after(end);
const NOW = "2026-12-16T12:00:00Z";
const inKeyOrder = (rs: any[]) => [...rs].sort((a, b) => (keyOf(table, a) < keyOf(table, b) ? -1 : 1));

/** The store a run starts from: the records of Before, each committed as it stands, then the call through the runner. */
class World {
  s: Store = fresh();
  atom: Atom;
  n = 0;
  constructor(settings: Record<string, unknown>) {
    this.atom = { service: service as any, table, plans, rt: { ...runtime, ...settings } };
  }
  static async make(settings: Record<string, unknown> = {}): Promise<World> {
    const w = new World(settings);
    await w.s.declare(table);
    return w;
  }
  async seed(rs: any[]): Promise<void> {
    for (const record of rs) await this.s.commit([{ kind: "put", table, record }], []);
  }
  /** every record the store holds, in key order, and every commit it has made */
  async state(): Promise<{ records: any[]; positions: number[] }> {
    const snap = await this.s.snapshot();
    return { records: inKeyOrder((await this.s.readSet(snap, table, [])).map((f) => f.record)), positions: await this.s.positions() };
  }
  call(action: string, args: unknown[]): Promise<any> {
    return run(this.s, this.atom, { clock: () => NOW, id: () => `id${++this.n}` }, action, args);
  }
}
"""


def snake_camel(s: str) -> str:
    parts = re.split(r"[_\- ]+", s.strip())
    return parts[0] + "".join(p[:1].upper() + p[1:] for p in parts[1:])


def atom_shape(text: str) -> dict:
    """What a cell of an atom's table is read against: the record's fields in the order of their entries (a string, an
    instant, or a member of a value set), the members of each value set, the settings a deployment MAY declare, the string
    cap's default."""
    fields = [m[1] for m in re.finditer(r"^Kind:\s+Field\nField of:\s+[^\n]+\nProjection: (\w+)$", text, re.M)]
    members: dict[str, list[str]] = {}
    for m in re.finditer(r"^Kind:\s+Member\nMember of:\s+the ([a-z ]+)\nProjection: ([\w-]+)$", text, re.M):
        members.setdefault(m[1].replace(" ", "_"), []).append(m[2])
    settings = sorted(set(re.findall(r"MAY (?:declare|configure) (?:the |a )?([a-z ]+?) (?:PER|ONLY IF)", text)), key=len, reverse=True)
    cap = re.search(r"^Term (?:string cap|maximum length): .*?(\d[\d,]*) code points where a deployment declares none", text, re.M)
    # a page whose records have more fields than a row can carry names them once above its tables, each field by its
    # words (a table headed `Name`); a field's key is its entry's projection, or its words where no entry names it
    keys = {m[1].lower(): snake_camel(m[2]) for m in re.finditer(r"^#### ([^\n]+)\n\nKind:\s+Field\nField of:\s+[^\n]+\nProjection: (\w+)$", text, re.M)}
    header, named, in_table = [], {}, False
    ex = re.search(r"^## Example\n((?:(?!^## ).*\n)*)", text, re.M)
    for line in (ex.group(1) if ex else "").splitlines():
        if not line.startswith("|"):
            in_table = False
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells[0] == "Name":
            header, in_table = cells[1:], True
        elif in_table and not set(cells[0]) <= set("-: "):
            named[cells[0]] = dict(zip(header, cells[1:]))
    # the fields of each type, in the order of their entries (`Field of: Place`): a record a call answers or a store keeps
    types: dict[str, list[str]] = {}
    for m in re.finditer(r"^Kind:\s+Field\nField of:\s+([^\n]+)\nProjection: (\w+)$", text, re.M):
        types.setdefault(m[1].strip().lower(), []).append(snake_camel(m[2]))
    return {"fields": fields, "members": members, "settings": settings, "cap": int(cap[1].replace(",", "")) if cap else 1024,
            "keys": keys, "header": header, "named": named, "types": types}


def atom_signature(text: str, sig: str) -> tuple[list[str], str, list[str]]:
    """An action's signature: its inputs, the name its answer takes (`ok`, or a list's name) and the fields of one element."""
    m = re.search(rf"^{sig}\(([^)]*)\)\n  answers (\w+)(?:\(([^)]*)\))?$", text, re.M)
    if not m:
        raise Stop(f"no signature of {sig} on the page")
    return [x.strip() for x in m[1].split(",") if x.strip()], m[2], [x.strip() for x in (m[3] or "").split(",") if x.strip()]


def atom_setting(seg: str, shape: dict) -> tuple[str, str]:
    for name in shape["settings"]:
        if seg.startswith(name + " "):
            v = seg[len(name) + 1:].strip()
            if re.fullmatch(r"-?\d[\d,]*", v):
                return snake_camel(name), str(int(v.replace(",", "")))
            if re.fullmatch(r"-?\d+\.\d+", v):
                return snake_camel(name), v
            if re.fullmatch(r'"[^"]*"', v):
                return snake_camel(name), js(json.loads(v))
            if not v:
                break
            if m := re.fullmatch(r"\((.*)\)", v):   # a record: its fields' words, each with its value (`time zone UTC, week start sunday`)
                pairs = []
                for part in split_top(m[1]):
                    words, _, val = part.rpartition(" ")
                    if not words or not val:
                        raise Stop(f"a setting's field in no form: `{part}` (the field's words, then its value)")
                    pairs.append(f"{snake_camel(words)}: {js(json.loads(val)) if val.startswith(chr(34)) else val if re.fullmatch(r'-?\d+', val) else js(val)}")
                return snake_camel(name), "{ " + ", ".join(pairs) + " }"
            return snake_camel(name), js(re.split(r", | and ", v))
    raise Stop(f"a setting in no form: `{seg}` (a Term the page's Capability requirements say a deployment MAY declare, and its value)")


def atom_record(cell: str, shape: dict) -> str:
    """One reaction of Before or After as the store holds it: `(a, b, c, held, now)`, a value for each field."""
    m = re.fullmatch(r"\((.*)\)", cell.strip())
    vals = [v.strip() for v in m[1].split(", ")] if m else []
    if not m or len(vals) != len(shape["fields"]):
        raise Stop(f"a record in no form: `{cell}` (its {len(shape['fields'])} fields, in the order of their entries, between brackets)")
    out = []
    for f, v in zip(shape["fields"], vals):
        key = snake_camel(f)
        if f in shape["members"]:
            if v not in shape["members"][f]:
                raise Stop(f"`{v}` is no member of {f} in `{cell}`")
            out.append(f"{key}: {{ tag: {js(v)} }}")
        elif f.endswith("_instant"):
            if v == "now":
                out.append(f"{key}: NOW")
            elif re.fullmatch(r"\d{4}-\d\d-\d\d", v):
                out.append(f"{key}: {js(v + 'T00:00:00Z')}")
            else:
                raise Stop(f"an instant in no form: `{v}` (now, or a date)")
        else:
            out.append(f"{key}: {js(v)}")
    return "{ " + ", ".join(out) + " }"


def atom_records(cell: str, shape: dict) -> list[str]:
    if cell.strip() == "none":
        return []
    return [atom_record(c, shape) for c in re.findall(r"\([^()]*\)", cell)]


def atom_test(action: str, lead: str, before: str, run_: str, answer: str, after: str, text: str, shape: dict) -> str:
    sig = action.replace(" ", "_")
    names, answers, element = atom_signature(text, sig)
    m = re.fullmatch(rf"`{sig}\((.*)\)`", run_.strip())
    if not m:
        raise Stop(f"a Run in no form (`{sig}(<inputs>)`)")
    args = split_top(m[1]) if m[1].strip() else []
    if len(args) != len(names):
        raise Stop(f"{len(args)} inputs where the action's signature has {len(names)}")
    h = re.fullmatch(r"The runs of [a-z ]+?, with (no setting|.+?):", lead)
    if not h:
        raise Stop("a lead-in in no form (`The runs of <action>, with <setting>[; <setting>]:` or `with no setting:`)")
    sets = {} if h[1] == "no setting" else dict(atom_setting(s.strip(), shape) for s in h[1].split(";"))
    cap = int(sets["stringCap"]) if "stringCap" in sets else shape["cap"]
    ins = []
    for a in args:
        if a == "not a string":
            ins.append("42")
        elif a == "a string one over the cap":
            ins.append(f'"x".repeat({cap + 1})')
        elif re.fullmatch(r'"[^"]*"', a):
            ins.append(js(json.loads(a)))
        else:
            raise Stop(f"an input of the call in no form: `{a}`")
    body = [f"  const w = await World.make({{ {', '.join(f'{k}: {v}' for k, v in sets.items())} }});".replace("{  }", "{}")]
    seeded = atom_records(before, shape)
    if seeded:
        body.append(f"  await w.seed([{', '.join(seeded)}]);")
    body.append("  const before = await w.state();")
    body.append(f"  const out = await w.call({js(snake_camel(sig))}, [{', '.join(ins)}]);")
    ans = answer.strip()
    if ans == "ok" and answers == "ok":
        body.append('  assert.equal(out.tag, "right");')
        body.append('  assert.equal(out.value.answer, "ok");')
    elif re.fullmatch(r"[a-z]+(?:-[a-z]+)+", ans):
        body.append('  assert.equal(out.tag, "left");')
        body.append(f"  assert.equal(out.value.tag, {js(snake_camel(ans))});")
    elif ans == "an empty list" and answers != "ok":
        body.append('  assert.equal(out.tag, "right");')
        body.append("  assert.deepEqual(out.value.answer, []);")
    elif answers != "ok" and ans:
        # one form for a record and for an element of a list: an element of one field is a word, the elements joined by
        # `, `; an element of more than one field is written as a record is, its values between brackets, the elements
        # joined by `; ` (`(angry, 1); (like, 2)`)
        items = []
        if len(element) <= 1:
            for it in [x.strip() for x in ans.split(", ")]:
                if not it or re.search(r"[ ()]", it):
                    raise Stop(f"an element of the answer in no form: `{it}` (a word, the elements joined by `, `)")
                items.append(js(it))
        else:
            found = re.findall(r"\([^()]*\)", ans)
            if "; ".join(found) != ans:
                raise Stop(f"an Answer in no form: `{ans}` (the elements between brackets, joined by `; `)")
            for it in found:
                vals = [v.strip() for v in it[1:-1].split(", ")]
                if len(vals) != len(element):
                    raise Stop(f"an element of the answer in no form: `{it}` ({len(element)} values)")
                items.append("{ " + ", ".join(f"{snake_camel(f)}: {v if re.fullmatch(r'\d+', v) else js(v)}"
                                              for f, v in zip(element, vals)) + " }")
        body.append('  assert.equal(out.tag, "right");')
        body.append(f"  assert.deepEqual(out.value.answer, [{', '.join(items)}]);")
    else:
        raise Stop(f"an Answer in no form: `{answer}`")
    if after.strip() == "unchanged":
        body.append("  assert.deepEqual(await w.state(), before);")
    else:
        recs = atom_records(after, shape)
        body.append(f"  assert.deepEqual((await w.state()).records, inKeyOrder([{', '.join(recs)}]));")
    shown = "no setting" if not sets else h[1]
    then = "nothing changes" if after.strip() == "unchanged" else after.strip()
    name = f"given {before.strip()}, with {shown}, when {m[0].strip('`')}, then it answers {ans} and {then}"
    return f"test({js(name)}, async () => {{\n" + "\n".join(body) + "\n});"


# ---- an atom whose records have more fields than a row can carry ---------------------------------------------
# The page names its records once, above the tables, each field by its words (a table headed `Name`); a row of Before and
# After says `cap_01`, or `cap_01 with status redeemed, remaining redemptions 0`. A host that supplies an id, a token and
# its digest at the seam (a page with a Term token digest) is played by the world below: the token material of an
# Allocate is `the new <its words>`, a digest is `the digest of <the token>`. Unit `atom: Capability, near zero prose by
# the template, and its tests printed from its table of runs`.

HOST_HEAD = """// Generated by tools/grace/gen_tests.py from library/atoms/@STEM@.idd, its table of runs: one test for each row. Never edited.
@NOT_BUILT@import { after, test } from "node:test";
import assert from "node:assert/strict";
import * as service from "./@STEM@.service.js";
import { plans, table } from "./@STEM@.store.js";
import { rt as runtime } from "../runtime/runtime.js";
import { runApp, type Atom } from "../store/runner.js";
import { keyOf, type Store } from "../store/store.js";
import { end, fresh } from "../store/fixtures.js";

after(end);
const NOW = "2026-12-16T12:00:00Z";
const at = (seconds: number) => new Date(Date.parse(NOW) + seconds * 1000).toISOString();
const inKeyOrder = (rs: any[]) => [...rs].sort((a, b) => (keyOf(table, a) < keyOf(table, b) ? -1 : 1));
const words = (camel: string) => camel.replace(/([A-Z])/g, " $1").toLowerCase().trim();
const digestOf = (token: unknown) => `the digest of ${token}`;

/** The store a run starts from: the records of Before, each committed as it stands, then the call through the runner,
 *  the host supplying at the seam what the page says it supplies. */
class World {
  s: Store = fresh();
  atom: Atom;
  n = 0;
  constructor(settings: Record<string, unknown>) {
    this.atom = { service: service as any, table, plans, rt: { ...runtime, ...settings } };
  }
  static async make(settings: Record<string, unknown> = {}): Promise<World> {
    const w = new World(settings);
    await w.s.declare(table);
    return w;
  }
  /** a record as the table holds it, from its fields' values: `null` for a field that carries nothing */
  rec(plain: Record<string, string | number | null>): any {
    const out: any = {};
    for (const c of (table as any).columns) {
      const v = plain[c.field];
      out[c.field] = c.kind === "optional" ? (v === null ? { tag: "none" } : { tag: "given", value: v })
        : c.kind === "member" ? { tag: v } : c.kind === "int" ? Number(v) : v;
    }
    return out;
  }
  async seed(rs: any[]): Promise<void> {
    for (const record of rs) await this.s.commit([{ kind: "put", table, record }], []);
  }
  /** every record the store holds, in key order, and every commit it has made */
  async state(): Promise<{ records: any[]; positions: number[] }> {
    const snap = await this.s.snapshot();
    return { records: inKeyOrder((await this.s.readSet(snap, table, [])).map((f) => f.record)), positions: await this.s.positions() };
  }
  /** what the host supplies at the seam for a call: for an action that allocates, the token material, its digest and the
   *  id, each `the new <its words>`; for an action that reads by the token the call carries, the digest of that token */
  seam(action: string, args: unknown[]): Record<string, unknown> {
    const out: Record<string, unknown> = {};
    const plan = JSON.stringify((plans as any)[action]);
    const keys: string[] = [(table as any).read.allocated, ...((table as any).read.allocatedMore ?? [])].filter(Boolean);
    if (plan.includes('"allocated')) {
      for (const k of keys.filter((k) => !k.endsWith("Digest"))) out[k] = `the new ${words(k.slice("allocated".length))}`;
      for (const k of keys.filter((k) => k.endsWith("Digest"))) out[k] = digestOf(out[keys.find((x) => x.endsWith("Token"))!]);
    }
    if (plan.includes('"tokenDigest"')) {
      const first: any = args[0];
      const token = first && typeof first === "object" ? Object.entries(first).find(([k]) => /token$/i.test(k))?.[1] : first;
      if (token !== undefined) out.tokenDigest = digestOf(token);
    }
    return out;
  }
  call(action: string, args: unknown[]): Promise<any> {
    return runApp(this.s, { clock: () => NOW, id: () => `id${++this.n}` },
                  async (call) => call(this.atom, action, args, { seam: this.seam(action, args) }), []);
  }
}
"""


# ---- an atom that keeps two kinds of record -----------------------------------------------------------------
# A page that keeps two kinds of record (Delegation's delegations and tokens; the store exports `tables` beside `table`)
# writes each record as its kind and its values between brackets, in the order of the store's columns:
# `delegation (dlg_01, a1, cred_c31, read-write, now - 7200 seconds, granted, none)`, `token (cap_07, dlg_01)`; the records
# of a cell are joined by `; `. A host that allocates the id of a record at the seam (the delegation id of a Grant) is
# played by the world below, `the new <its words>`. Unit `atom: Delegation, near zero prose by the template, and its tests
# printed from its table of runs`.

KINDED_HEAD = """// Generated by tools/grace/gen_tests.py from library/atoms/@STEM@.idd, its table of runs: one test for each row. Never edited.
@NOT_BUILT@import { after, test } from "node:test";
import assert from "node:assert/strict";
import * as service from "./@STEM@.service.js";
import { plans, table, tables } from "./@STEM@.store.js";
import { rt as runtime } from "../runtime/runtime.js";
import { runApp, type Atom } from "../store/runner.js";
import { keyOf, type Store } from "../store/store.js";
import { end, fresh } from "../store/fixtures.js";

after(end);
const NOW = "2026-12-16T12:00:00Z";
const at = (seconds: number) => new Date(Date.parse(NOW) + seconds * 1000).toISOString();
const kinds: Record<string, any> = Object.fromEntries([table as any, ...Object.values(tables)].map((t: any) => [t.record, t]));
const inKeyOrder = (kind: string, rs: any[]) => [...rs].sort((a, b) => (keyOf(kinds[kind], a) < keyOf(kinds[kind], b) ? -1 : 1));
const words = (camel: string) => camel.replace(/([A-Z])/g, " $1").toLowerCase().trim();

/** The store a run starts from: the records of Before, each committed as it stands, then the call through the runner,
 *  the host supplying at the seam the id the page says it supplies. */
class World {
  s: Store = fresh();
  atom: Atom;
  n = 0;
  constructor(settings: Record<string, unknown>) {
    this.atom = { service: service as any, table, tables, plans, rt: { ...runtime, ...settings } };
  }
  static async make(settings: Record<string, unknown> = {}): Promise<World> {
    const w = new World(settings);
    for (const t of Object.values(kinds)) await w.s.declare(t);
    return w;
  }
  /** a record of a kind, from its values in the order of the kind's columns: `null` for a field that carries nothing */
  rec(kind: string, vals: (string | null)[]): { kind: string; record: any } {
    const t = kinds[kind];
    assert.equal(vals.length, t.columns.length, `${kind} takes ${t.columns.length} values`);
    const record: any = {};
    t.columns.forEach((c: any, i: number) => {
      const v = vals[i];
      record[c.field] = c.kind === "optional" ? (v === null ? { tag: "none" } : { tag: "given", value: v })
        : c.kind === "member" ? { tag: v } : c.kind === "int" ? Number(v) : v;
    });
    return { kind, record };
  }
  async seed(rs: { kind: string; record: any }[]): Promise<void> {
    for (const { kind, record } of rs) await this.s.commit([{ kind: "put", table: kinds[kind], record }], []);
  }
  /** the records of each kind, in key order */
  group(rs: { kind: string; record: any }[]): Record<string, any[]> {
    return Object.fromEntries(Object.keys(kinds).map((k) => [k, inKeyOrder(k, rs.filter((r) => r.kind === k).map((r) => r.record))]));
  }
  /** every record the store holds, and every commit it has made */
  async state(): Promise<{ records: Record<string, any[]>; positions: number[] }> {
    const snap = await this.s.snapshot();
    const all: { kind: string; record: any }[] = [];
    for (const [kind, t] of Object.entries(kinds)) for (const f of await this.s.readSet(snap, t, [])) all.push({ kind, record: f.record });
    return { records: this.group(all), positions: await this.s.positions() };
  }
  /** what the host supplies at the seam: the id a Grant records, `the new <its words>` */
  seam(): Record<string, unknown> {
    const k = (table as any).read.allocated;
    return k ? { [k]: `the new ${words(k.slice("allocated".length))}` } : {};
  }
  call(action: string, args: unknown[]): Promise<any> {
    return runApp(this.s, { clock: () => NOW, id: () => `id${++this.n}` },
                  async (call) => call(this.atom, action, args, { seam: this.seam() }), []);
  }
}
"""


def kinded_value(v: str, cap: int, shape: dict) -> str:
    """One value of a record of a page with kinds: as a field of a Capability's record, an instant written whole in UTC
    (`2026-03-08T06:00Z`) read to the second."""
    if re.fullmatch(r"\d{4,}-\d\d-\d\dT\d\d:\d\dZ", v):
        return js(v[:-1] + ":00Z")
    if re.fullmatch(r"\d{4,}-\d\d-\d\dT\d\d:\d\d:\d\dZ", v):
        return js(v)
    return host_value(v, cap, shape)


def kinded_records(cell: str, shape: dict, cap: int) -> list[tuple[dict[str, str], str]]:
    """The records of a cell: each a kind and its values between brackets (a page of one kind writes the brackets alone),
    and the JS that builds it. The values stand in the order of the page's entries for the kind where they name the store's
    columns whole, else in the order of the store's columns."""
    if cell.strip() == "none":
        return []
    kinds = shape["kinds"]
    out = []
    for one in cell.split("; "):
        m = re.fullmatch(r"(?:(\w+) )?\((.*)\)", one.strip(), re.S)
        kind = m[1] or (next(iter(kinds)) if len(kinds) == 1 else None) if m else None
        if not m or kind not in kinds:
            raise Stop(f"a record in no form: `{one}` (its kind, one of {', '.join(sorted(kinds))}, then its values between brackets)")
        vals = split_top(m[2])
        cols, order = kinds[kind], shape["types"].get(kind, [])
        if len(vals) != len(cols):
            raise Stop(f"{len(vals)} values where `{kind}` has {len(cols)} columns in `{one}`")
        if sorted(order) == sorted(cols):
            by = dict(zip(order, vals))
            vals = [by[c] for c in cols]
        out.append(({"kind": kind, "id": vals[0]}, f"w.rec({js(kind)}, [{', '.join(kinded_value(v, cap, shape) for v in vals)}])"))
    return out


def host_signature(text: str, sig: str) -> tuple[list[str], dict[str, list[str]]]:
    """An action's inputs and the alternatives of its answers line, each with its fields."""
    m = re.search(rf"^{sig}\(([^)]*)\)\n  answers (.+)$", text, re.M)
    if not m:
        raise Stop(f"no signature of {sig} on the page")
    alts = {}
    for a in m[2].split(" | "):
        am = re.fullmatch(r"(\w+)(?:\(([^)]*)\))?", a.strip())
        if am:
            alts[am[1]] = [x.strip() for x in (am[2] or "").split(",") if x.strip()]
        else:   # `the matching capabilities`: the answer is a list, its elements written by their ids
            alts[a.strip()] = []
    return [x.strip() for x in m[1].split(",") if x.strip()], alts


def host_input(a: str, cap: int, shape: dict) -> str:
    """One input of a call, or one value of a field, as the test writes it."""
    a = a.strip()
    if a == "omitted":
        return "undefined"
    if a == "not a string":
        return "42"
    if a == "a string one over the cap":
        return f'"x".repeat({cap + 1})'
    if a == "a string at the cap":
        return f'"x".repeat({cap})'
    if a == "an ill-formed string":
        return '"x\\udc00"'
    if re.fullmatch(r'"[^"]*"', a):
        return js(json.loads(a))
    if re.fullmatch(r"-?\d+(\.\d+)?", a):
        return a
    if a == "a filter naming no field":
        return "{}"
    if m := re.fullmatch(r"a filter naming (.+)", a):
        parts = []
        for seg in split_top(m[1]):
            sm = re.fullmatch(r'(.+?) ("[^"]*"(?: and "[^"]*")?|a string one over the cap)', seg)
            if not sm:
                raise Stop(f"a filter in no form: `{a}` (`a filter naming <field> <value>[, <field> <value>]`)")
            key = shape["keys"].get(sm[1], snake_camel(sm[1]))
            vals = re.findall(r'"([^"]*)"', sm[2])
            val = host_input(sm[2], cap, shape) if not vals else (js(vals[0]) if len(vals) == 1 else js(vals))
            parts.append(f"{key}: {val}")
        return "{ " + ", ".join(parts) + " }"
    raise Stop(f"an input of the call in no form: `{a}`")


def host_value(v: str, cap: int, shape: dict) -> str:
    """One field of a record: `none`, an instant, a digest of an input, or text (as written, a space inside it kept)."""
    if v == "none":
        return "null"
    if v == "now":
        return "NOW"
    if m := re.fullmatch(r"now ([+-]) (\d+) seconds?", v):
        return f"at({m[1]}{m[2]})"
    if m := re.fullmatch(r"the digest of (.+)", v):
        try:
            return f"digestOf({host_input(m[1], cap, shape)})"
        except Stop:
            return js(v)
    if v in ("a string one over the cap", "a string at the cap", "an ill-formed string"):
        return host_input(v, cap, shape)
    return js(v)


def host_records(cell: str, shape: dict, cap: int) -> list[tuple[dict[str, str], str]]:
    """The records of a cell: each as its fields' keys and values, and the JS that builds it."""
    if cell.strip() == "none":
        return []
    names = sorted(shape["header"], key=len, reverse=True)
    out = []
    for one in cell.split("; "):
        m = re.fullmatch(r"(\w+)(?: with (.*))?", one.strip(), re.S)
        if not m or m[1] not in shape["named"]:
            raise Stop(f"a record in no form: `{one}` (a name of the table of capabilities, then `with` and fields)")
        row = dict(shape["named"][m[1]])
        for seg in [s for s in (m[2] or "").split(", ") if s]:
            name = next((n for n in names if seg.startswith(n + " ")), None)
            if name is None:
                raise Stop(f"a field of `{one}` in no form: `{seg}` (its words from the table of capabilities, then its value)")
            row[name] = seg[len(name) + 1:]
        vals = {shape["keys"].get(h, snake_camel(h)): row[h] for h in shape["header"]}
        js_ = "w.rec({ " + ", ".join(f"{k}: {host_value(v, cap, shape)}" for k, v in vals.items()) + " })"
        out.append((vals, js_))
    return out


def atom_hosted_test(action: str, lead: str, before: str, run_: str, answer: str, after: str, text: str, shape: dict) -> str:
    sig = action.replace(" ", "_")
    names, alts = host_signature(text, sig)
    m = re.fullmatch(rf"`{sig}\((.*)\)`", run_.strip())
    if not m:
        raise Stop(f"a Run in no form (`{sig}(<inputs>)`)")
    args = split_top(m[1]) if m[1].strip() else []
    # a filter naming several fields is one input: its fields' commas are not the inputs'
    for i, a in enumerate(args):
        if a.startswith("a filter naming ") and len(args) > len(names):
            k = len(args) - len(names)
            args[i:i + k + 1] = [", ".join(args[i:i + k + 1])]
            break
    if len(args) != len(names):
        raise Stop(f"{len(args)} inputs where the action's signature has {len(names)}")
    h = re.fullmatch(r"The runs of [a-z ]+?, with (no setting|.+?):", lead)
    if not h:
        raise Stop("a lead-in in no form (`The runs of <action>, with <setting>[; <setting>]:` or `with no setting:`)")
    sets = {} if h[1] == "no setting" else dict(atom_setting(s.strip(), shape) for s in h[1].split(";"))
    cap = int(sets["stringCap"]) if "stringCap" in sets else shape["cap"]
    ins = [host_input(a, cap, shape) for a in args]
    body = [f"  const w = await World.make({{ {', '.join(f'{k}: {v}' for k, v in sets.items())} }});".replace("{  }", "{}")]
    records = kinded_records if shape.get("kinds") else host_records
    seeded = records(before, shape, cap)
    if seeded:
        body.append(f"  await w.seed([{', '.join(j for _, j in seeded)}]);")
    body.append("  const before = await w.state();")
    act = snake_camel(sig)
    call = f"w.call({js(act)}, [{', '.join(ins)}])"
    ans = answer.strip()
    if ans == "the instance does not start":
        body.append(f"  await assert.rejects(() => {call}, /{'does not start|Capability requirement' if shape.get('kinds') else 'does not start'}/);")
    else:
        body.append(f"  const out = await {call};")
        if shape.get("kinds") and ans.startswith("the new "):
            # an id the host supplies at the seam, written as the seam supplies it
            body.append('  assert.equal(out.tag, "right");')
            body.append(f"  assert.equal(out.value.answer, {js(ans)});")
        elif shape.get("kinds") and shape["fields"] and list(alts) == [shape["fields"][0]] and any(v.get("id") == ans for v, _ in seeded):
            # the id of a record of Before, where the signature answers that id alone (`answers memo_id`)
            body.append('  assert.equal(out.tag, "right");')
            body.append(f"  assert.equal(out.value.answer, {js(ans)});")
        elif shape.get("kinds") and re.fullmatch(r"\(.*\)", ans) and len(alts) == 1:
            # the one record the signature answers: its type's fields in the order of the entries, the values between brackets
            name = next(iter(alts))
            fields, vals = shape["types"].get(name.replace("_", " "), []), split_top(ans[1:-1])
            if len(vals) != len(fields):
                raise Stop(f"{len(vals)} values where `{name}` has {len(fields)} fields in `{ans}`")
            body.append('  assert.equal(out.tag, "right");')
            body.append("  assert.deepEqual(out.value.answer, { " + ", ".join(f"{f}: {kinded_value(v, cap, shape)}" for f, v in zip(fields, vals)) + " });")
        elif re.fullmatch(r"[a-z]+(?:-[a-z]+)+", ans):
            body.append('  assert.equal(out.tag, "left");')
            body.append(f"  assert.equal(out.value.tag, {js(snake_camel(ans))});")
        elif ans == "an empty list":
            body.append('  assert.equal(out.tag, "right");')
            body.append("  assert.deepEqual(out.value.answer, []);")
        elif am := re.fullmatch(r"(\w+)\((.*)\)", ans):
            if am[1] not in alts:
                raise Stop(f"an Answer `{ans}` the signature's answers line does not give")
            fields, vals = alts[am[1]], split_top(am[2])
            if len(vals) != len(fields):
                raise Stop(f"{len(vals)} values where `{am[1]}` of the signature has {len(fields)}")
            if len(fields) == 1 and " " in fields[0]:
                tm = re.search(rf"^Term {re.escape(fields[0])}: (.+?) —", text, re.M)
                members = [x.strip() for x in tm[1].split(" | ")] if tm else []
                if vals[0] not in members and _LX is not None and fields[0] in _LX.vsets:
                    members = _LX.vsets[fields[0]].split(" | ")  # a declaration said once: the set's members are the vocabulary line's
                if vals[0] not in members:
                    raise Stop(f"`{vals[0]}` is no member of {fields[0]} in `{ans}`")
                value = f"{{ tag: {js(snake_camel(vals[0]))} }}"
            else:
                value = "{ " + ", ".join(f"{snake_camel(f)}: {js(v)}" for f, v in zip(fields, vals)) + " }"
            body.append('  assert.equal(out.tag, "right");')
            body.append(f"  assert.deepEqual(out.value.answer, {{ tag: {js(am[1])}, value: {value} }});")
        elif ans in alts and not alts[ans]:
            # (a member that carries nothing is its tag alone in a service the lowering printed)
            body.append('  assert.equal(out.tag, "right");')
            body.append(f"  assert.equal(out.value.answer{'.tag' if shape.get('lowered') else ''}, {js(ans)});")
        elif re.fullmatch(r"\w+ reads \w+(?:; \w+ reads \w+)*", ans):
            items = []
            for el in ans.split("; "):
                ident, status = el.split(" reads ")
                rec = next((j for vals_, j in seeded if vals_[shape["keys"].get(shape["header"][0], snake_camel(shape["header"][0]))] == ident), None)
                if rec is None:
                    raise Stop(f"`{ident}` of an Answer is no capability of Before")
                items.append(f"{{ ...{rec}, effectiveStatus: {js(status)} }}")
            body.append('  assert.equal(out.tag, "right");')
            body.append(f"  assert.deepEqual(out.value.answer, [{', '.join(items)}]);")
        else:
            raise Stop(f"an Answer in no form: `{answer}`")
    if after.strip() == "unchanged":
        body.append("  assert.deepEqual(await w.state(), before);")
    else:
        if shape.get("kinds"):
            body.append(f"  assert.deepEqual((await w.state()).records, w.group([{', '.join(j for _, j in records(after, shape, cap))}]));")
        else:
            body.append(f"  assert.deepEqual((await w.state()).records, inKeyOrder([{', '.join(j for _, j in records(after, shape, cap))}]));")
    shown = "no setting" if not sets else h[1]
    then = "nothing changes" if after.strip() == "unchanged" else after.strip()
    name = f"given {before.strip()}, with {shown}, when {m[0].strip('`')}, then it answers {ans} and {then}"
    return f"test({js(name)}, async () => {{\n" + "\n".join(body) + "\n});"


def gen_atom_runs(page: Path, out: Path | None = None) -> tuple[str, list[str]]:
    text = page.read_text(encoding="utf-8")
    shape = atom_shape(text)
    # a store that exports `tables` beside `table` keeps two kinds of record: each cell's records say their kind
    store = out / f"{page.stem}.store.ts" if out else None
    lowered = out / "gen" / f"{page.stem.replace('-', '_')}_store.ts" if out else None
    if lowered and lowered.exists():
        # an atom the lowering printed: its store is the one <atom>.store.ts hands on, its keys quoted as JSON has them
        store = lowered
        shape["lowered"] = True
    store_text = re.sub(r'"(\w+)": ', r"\1: ", store.read_text(encoding="utf-8")) if store and store.exists() else ""
    # (or a store whose host allocates the id of its record, on a page that names no record by a name)
    if re.search(r"^export const tables\b", store_text, re.M) or (not shape["named"] and re.search(r'allocated: "', store_text)):
        shape["kinds"] = {m[1]: re.findall(r'field: "(\w+)"', m[2])
                          for m in re.finditer(r'record: "(\w+)"[^\[]*columns:\s*\[(.*?)\]\s*,\s*read', store_text, re.S)}
    hosted = bool(shape["named"]) or bool(shape.get("kinds"))
    # an action the service does not hold is not printed: its tables stand on the page, and the file names them at its head
    service = (out / "gen" / f"{page.stem.replace('-', '_')}_service.ts" if shape.get("lowered") else out / f"{page.stem}.service.ts") if out else None
    built = service.read_text(encoding="utf-8") if hosted and service and service.exists() else None
    tests, stops, unbuilt = [], [], {}
    for action, lead, table in runs_of(text):
        if built is not None and not re.search(rf"export function {snake_camel(action)}\b", built):
            unbuilt[action] = unbuilt.get(action, 0) + len(table)
            continue
        for before, run_, answer, after in table:
            try:
                make = atom_hosted_test if hosted else atom_test
                tests.append(make(action, lead, before, run_, answer, after, text, shape))
            except Stop as e:
                stops.append(f"the runs of {action}, `{run_}`: {e}")
    if hosted:
        note = ("// Not built, so not printed: " + "; ".join(f"{a} ({n} runs)" for a, n in unbuilt.items()) + ". Their tables stand on the page.\n"
                if unbuilt else "")
        head = (KINDED_HEAD if shape.get("kinds") else HOST_HEAD).replace("@STEM@", page.stem).replace("@NOT_BUILT@", note)
        if shape.get("kinds") and not re.search(r"^export const tables\b", store_text, re.M):   # one table: `tables` holds none beside it
            head = head.replace("import { plans, table, tables }", "import { plans, table }").replace(
                "\nafter(end);", "\nconst tables: Record<string, any> = {};\nafter(end);", 1)
    else:
        head = ATOM_HEAD.replace("@STEM@", page.stem)
    return head + "\n" + "\n\n".join(tests) + "\n", stops


# The atoms whose tests are named in plain words, given, when, then, with no label and no number in a name (unit `tests: two
# of the to-do app's actions, given, when and then from its page`, step 5): `given the name equals blank, when Make List is
# called, then it answers invalid-name`. Every other atom's names are still `Operation 2 fires (1 of 2): [Make List] answers
# invalidName`, until its own unit changes them; the label stays in a comment of each test.
PLAIN = {"list"}
PLAIN_ON = False


def kebab(s: str) -> str:
    """`invalidName` -> `invalid-name`, `[Unknown List]` -> `unknown-list`."""
    s = re.sub(r"\[([A-Za-z ]+)\]", lambda m: m[1].lower().replace(" ", "-"), s)
    return re.sub(r"(?<=[a-z])([A-Z])", lambda m: "-" + m[1].lower(), s)


def atom_words(a: dict, neg: bool = False) -> str:
    """One atom of a guard's condition in the words of the page, or its opposite."""
    if "cmp" in a:
        verb = re.sub(r"(?<=[a-z])([A-Z])", lambda m: " " + m[1].lower(), a["cmp"]).lower()
        if neg:
            verb = verb.removeprefix("does not ") if verb.startswith("does not ") else "does not " + verb.removesuffix("s")
        return f"{a['left']['text']} {verb} {a['right']['text']}"
    if "pred" in a:
        t = a["pred"]["text"]
        if not neg:
            return t
        return t.replace(" is ", " is not ", 1) if " is " in t else f"it is not so that {t}"
    if "exists" in a:
        who, of = a["exists"][0]["text"], a["exists"][1]["text"]
        if who.startswith("no "):
            return f"{who[3:] if neg else who} exists for {of}" if not neg else f"a {who[3:]} exists for {of}"
        return f"no {who.removeprefix('a ').removeprefix('the ')} exists for {of}" if neg else f"{who} exists for {of}"
    raise Stop(f"a condition in no plain form ({form(a)})")


def plain_inputs(act, w) -> str:
    """What is odd about a call's inputs, in words: `with a blank list id` (a case row of several ways to be so is named by
    the way each test takes)."""
    out = []
    for i in act.inputs:
        v = w.inputs.get(i)
        if not isinstance(v, str):
            if v is not None:
                out.append(f"a non-string {i}")
        elif v.strip() == "":
            out.append(f"a blank {i}")
        elif "\udc00" in v:
            out.append(f"a malformed {i}")
        elif len(v) > 64:
            out.append(f"an over-cap {i}")
    return (" with " + " and ".join(out)) if out else ""


def plain_title(name: str, ds: list, how: str, exp: str, ref: str) -> str:
    want = ref.split("(")[0].strip()
    if how.startswith("fires"):
        m = re.fullmatch(r"fires(?: \((\d+) of \d+\))?(?: \((.*)\))?", how)
        conj = ds[int(m[1]) - 1] if m[1] else ds[0]
        given = " and ".join(atom_words(a) for a in conj) + (f", {m[2]}" if m[2] else "")
        then = f"it answers {kebab(exp[5:])}"
    else:
        parts = [atom_words(a) for a in ds[0][:-1]] + [atom_words(ds[0][-1], True)] if len(ds) == 1 \
            else [atom_words(c[-1], True) for c in ds]
        given = " and ".join(parts)
        then = f"it does not answer {want}" + (f" but {kebab(exp[5:])}" if exp.startswith("left:") else "")
    return f"given {given}, when {name} is called, then {then}"


def page_caps(lx: R.Lexicon) -> dict[str, int]:
    """Each bound the page declares at its own default (`256 code points where a deployment declares none`), by the
    runtime's name for it (emit_demo.py writes the same into the demo's test-runtime shim)."""
    caps = {}
    for t, defn in sorted(lx.terms.items()):
        m = re.search(r"(\d[\d,]*) (?:code ?points|codepoints|bytes) where a deployment declares none", defn or "")
        if t.endswith(" cap") and m:
            caps[T.lower_camel(t)] = int(m.group(1).replace(",", ""))
    return caps


def main(argv: list[str]) -> int:
    page, out, names = Path(argv[1]), Path(argv[2]), argv[3:]
    if R.is_app_page(page.read_text(encoding="utf-8")):
        # an app page: its tests are its tables of runs, and the file beside gen/ that runs them
        src, stops = gen_app(page)
        out.mkdir(parents=True, exist_ok=True)
        stem = page.parent.name.replace("-", "_")
        (out / f"{stem}.test.ts").write_text(src, encoding="utf-8")
        (out.parent / f"{stem}.test.ts").write_text(
            "// A file the build writes beside the generated module; never edited. It runs the generated tests.\n"
            f'import "./gen/{stem}.test.js";\n', encoding="utf-8")
        print(f"{out / (stem + '.test.ts')}: {src.count(chr(10) + 'test(')} tests")
        for s in stops:
            print(f"stop: {s}")
        return 1 if stops else 0
    if runs_of(page.read_text(encoding="utf-8")):
        # an atom page with tables of runs: its tests are its rows, run through its own service, table and read plans
        src, stops = gen_atom_runs(page, out)
        out.mkdir(parents=True, exist_ok=True)
        (out / f"{page.stem}.test.ts").write_text(src, encoding="utf-8")
        print(f"{out / (page.stem + '.test.ts')}: {src.count(chr(10) + 'test(')} tests")
        for s in stops:
            print(f"stop: {s}")
        return 1 if stops else 0
    p = subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(page)],
                       check=True, capture_output=True, text=True)
    src, stops = gen(page, json.loads(p.stdout), names)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{page.stem}.test.ts").write_text(src, encoding="utf-8")
    shared = (HERE / "testdata" / "test-runtime.ts.txt").read_text(encoding="utf-8")
    # a bound the page declares at another value than the shared runtime holds under its name (Permissions' string
    # cap, 256, where List's is 1024): the page's own, as emit_demo.py's shim sets it
    own = {k: v for k, v in page_caps(R.build_lexicon(page)).items()
           if (m := re.search(rf"^  {k}: (\d+),", shared, re.M)) and int(m[1]) != v}
    if own:
        shared += ("// the page's own bounds, where the shared runtime holds another atom's value under the name\n"
                   f"Object.assign(rt, {{ {', '.join(f'{k}: {v}' for k, v in sorted(own.items()))} }});\n")
    (out / f"{page.stem}-test-runtime.ts").write_text(shared, encoding="utf-8")
    print(f"{out / (page.stem + '.test.ts')}: {src.count(chr(10) + 'test(') + src.startswith('test(')} tests")
    for s in stops:
        print(f"stop: {s}")
    return 1 if stops else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
