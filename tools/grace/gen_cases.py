#!/usr/bin/env python3
"""An example test for each case-table row of an atom's page, with no AI (unit `build: Task lowers by form`,
step 4; assets/design/lowering-task.md, *Tests, generated with no AI*). gen_tests.py calls `gen_cases` and writes
the tests into the same <atom>.test.ts, after the guard tests.

A row's four cells are read by form, from the page's own lexicon (its actions' inputs, the record's fields, the
value-set members), never by guessing:

- **Call**: the bracketed actions it names (one test per action), or `any` / `any writing call` with a Case of
  the database's own (the database refuses, the read fails): that row is the runtime's arm (Execution Contract
  Read 1, 3 and 4), not the service's, and is listed, not tested.
- **Case**: clauses, each one form of CLAUSES below, joined by `,` and `and` (both hold) or `or` (each is one
  world). A clause makes the test's world (gen_tests.World) so, and states what must hold there; a clause that
  does not hold in the finished world stops the row. An input's list of values (`blank, over the cap or
  malformed`) and `whatever the <input>` give one world each.
- **Answer**: one form of ANSWERS. A refusal member is checked against the guard oracle too (gen_tests.expected,
  the first guard in the refuses line's order whose condition holds): the row and the guards are two statements
  of the page, and a disagreement stops the row.
- **Effect**: clauses of EFFECTS (the cited labels in parentheses dropped), each an assertion on the writes the
  service answers. `its task id is not reused` is the host's (Identity 5: the host allocates), and is noted.

Two value witnesses besides gen_tests' MALFORMED and BLANK: a duration (an input whose Term says it is one)
takes DURATION, a length other than the default's, and a duration's malformed witness is NOT_DURATION.
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timedelta, timezone

import gen_tests as GT
import lower_types as T
import resolve as R

DURATION, NOT_DURATION = "P6D", "a week or so"


class NonString:
    """An input value that is no string (Execution Contract Input 3): rendered as a number the signature refuses."""
    non_string = True   # gen_tests.truth reads it as malformed

    def __repr__(self):
        return "(7 as any)"


NON_STRING = NonString()


def ts_arg(v) -> str:
    return "undefined" if v is None else repr(v) if v is NON_STRING else v.ts() if isinstance(v, GT.Bytes) \
        else json.dumps(v)
NUMBERS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
           "ten": 10, "fourteen": 14, "thirty": 30}
Stop = GT.Stop


class NoCall(Stop):
    """A row no call of the build reaches (a cache the build does not keep, which a MAY rule lets it keep or not):
    listed with the runtime's rows, not tested and not stopped."""


# -- small readers --

def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def case_rows(text: str) -> list[tuple[int, list[str]]]:
    out, lines, i = [], text.splitlines(), 0
    while i < len(lines):
        if re.match(r"^\| *Call *\| *Case *\| *Answer *\| *Effect", lines[i]):
            i += 2
            while i < len(lines) and lines[i].startswith("|"):
                out.append((i + 1, cells(lines[i])))
                i += 1
        i += 1
    return out


def strip_cites(s: str) -> str:
    return re.sub(r"\s*\([^)]*\)", "", s).strip()


def plain_tail(act, w, case: str, n: int, of: int) -> str:
    """A case row of several ways to be so (its alternatives, one test each) names the way a test takes: by what is odd
    about the call's inputs, or by the last alternative's own words (`, or the list was deleted`), or as the plain one."""
    if of == 1:
        return ""
    if odd := GT.plain_inputs(act, w):
        return odd
    last = re.search(r", or (.+)$", strip_cites(case))
    return f" (that is, {last[1]})" if n == of and last else " (that is, a list id no list carries)"


def alt(names) -> str:
    return "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True))


def duration(v) -> timedelta | None:
    m = re.fullmatch(r"P(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?)?", v or "")
    if not m or v in ("P", "PT"):
        return None
    return timedelta(days=int(m[1] or 0), hours=int(m[2] or 0), minutes=int(m[3] or 0))


def iso(t: datetime) -> str:
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def at(s: str) -> datetime:
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


# -- the case world --

class Case:
    """One world of one row: gen_tests.World plus what the clauses named."""

    def __init__(self, lx: R.Lexicon, text: str, act: R.Action, guards):
        self.w = GT.World(lx, text, act)
        self.lx, self.act, self.guards = lx, act, guards
        self.holds: list[tuple[str, callable]] = []
        self.that = None          # a record a clause named (`that task`, `the task is left out`)
        for i in act.inputs:
            if self.is_duration(i):
                self.w.inputs[i] = DURATION

    def is_duration(self, i: str) -> bool:
        return "a duration" in self.lx.terms.get(i, "")

    # guard atoms of this action over one input, by gen_tests' forms
    def atoms_on(self, i: str) -> list[dict]:
        out = []
        for g, r in self.guards:
            for a in (a for conj in GT.disjuncts(r["cond"]) for a in conj):
                f = GT.form(a)
                src = a["pred"]["detail"]["of"]["detail"]["input"] if f == "malformed" else \
                    GT.side_input(a["pred"]["detail"]["left"]) if f == "matches-another" else \
                    a["exists"][1]["detail"]["input"] if f == "absent" else GT.side_input(a.get("left", {})) \
                    if "cmp" in a else None
                if src == i:
                    out.append(a)
        return out

    def atom(self, i: str, f: str) -> dict:
        a = next((a for a in self.atoms_on(i) if GT.form(a) == f), None)
        if a is None:
            raise Stop(f"no guard of [{self.act.name}] reads {i} in the {f} form")
        return a

    def text_input(self) -> str:
        i = next((i for i in self.act.inputs if any(GT.form(a) == "exceeds" for a in self.atoms_on(i))), None)
        if i is None:
            raise Stop(f"[{self.act.name}] has no input under a bound")
        return i

    def group(self) -> str:
        return self.w.inputs.get(self.w.group_field) if self.w.group_field in self.act.inputs else \
            (self.w.addressed() or {}).get(self.w.group_field)

    def window_start(self) -> datetime:
        i = next(i for i in self.act.inputs if self.is_duration(i))
        v = self.w.inputs[i]
        if v is None or GT.normalize(v) == "":
            v = self.default_duration(i)
        d = duration(v)
        if d is None:
            raise Stop(f"the window start of a malformed {i}")
        return at(GT.NOW) - d

    def default_duration(self, i: str) -> str:
        term = self.lx.terms.get(self.lx.defaults.get(i, ""), "")
        m = re.search(r"\b(\w+) days? of twenty-four hours", term)
        if not m or m[1] not in NUMBERS:
            raise Stop(f"Term {self.lx.defaults.get(i)} names no count of days the generator reads")
        return f"P{NUMBERS[m[1]]}D"

    # value forms for an input: (make, holds)
    def set_form(self, i: str, f: str):
        w = self.w
        if f == "valid":
            if self.is_duration(i):
                w.inputs[i] = DURATION
            for a in self.atoms_on(i):
                if GT.form(a) in ("blank", "exceeds", "malformed", "absent"):
                    if GT.truth(w, a):
                        GT.make(w, a, False)
            self.holds.append((f"{i} valid", lambda: not any(
                GT.truth(w, a) for a in self.atoms_on(i) if GT.form(a) in ("blank", "exceeds", "malformed", "absent"))
                and (not self.is_duration(i) or duration(w.inputs[i]) is not None)))
        elif f == "malformed" and self.is_duration(i):
            w.inputs[i] = NOT_DURATION
            self.holds.append((f"{i} malformed", lambda: duration(w.inputs[i]) is None and GT.normalize(w.inputs[i]) != ""))
        elif f in ("blank", "malformed") and not any(GT.form(a) == f for a in self.atoms_on(i)):
            # no guard reads it: the value witness alone (GRACE-lang Term blank; Execution Contract Input 1)
            v = {"blank": GT.BLANK, "malformed": GT.MALFORMED}[f]
            if f == "blank" and w.is_int(i):
                v = None   # GRACE-lang Term blank, of a whole number: the call carries none (Ordering's destination)
            w.inputs[i] = v
            self.holds.append((f"{i} {f}", lambda: w.inputs[i] == v))
        elif f in ("blank", "malformed", "over the cap"):
            a = self.atom(i, {"over the cap": "exceeds"}.get(f, f))
            GT.make(w, a, True)
            self.holds.append((f"{i} {f}", lambda: GT.truth(w, a)))
        elif f == "names nothing":
            a = self.atom(i, "absent")
            GT.make(w, a, True)
            self.holds.append((f"{i} names nothing", lambda: GT.truth(w, a)))
        elif f == "blank and different":
            self.set_form(i, "blank")
            self.holds.append((f"{i} different", lambda: GT.truth(w, self.atom(i, "differs"))))
        else:
            raise Stop(f"a value form {f!r}")


# `over the note cap` (Task Operation 78, 81): the input's own cap, named
ITEMS = r"(?:is )?(?:blank and different|blank|malformed|over the (?:[a-z]+ )?cap|names nothing)"


def clause_forms(c: Case):
    """CLAUSES: (regex, handler(case, match) -> list of world-makers). Each maker takes a fresh Case."""
    lx, act = c.lx, c.act
    I, M, F = alt(act.inputs), alt(m for m, of in lx.members.items() if of == lx.state), alt(lx.fields)
    rec = re.escape(lx.record)

    def items(i, s):
        fs = [re.sub(r"^over the [a-z ]*cap$", "over the cap", re.sub(r"^is ", "", x)) for x in re.findall(ITEMS, s)]
        return [lambda k, i=i, f=f: k.set_form(i, f) for f in fs]

    def state(m):
        def mk(k):
            k.w.set_state(m)
            k.holds.append((f"the {lx.record} is {m}", lambda: (k.w.addressed() or {}).get(k.w.state) == m))
        return mk

    def whatever(i):
        fs = ["valid"] + [{"exceeds": "over the cap"}.get(GT.form(a), GT.form(a)) for a in c.atoms_on(i)
                          if GT.form(a) in ("blank", "exceeds", "malformed")]
        return [lambda k, f=f: k.set_form(i, f) for f in dict.fromkeys(fs)]

    def differs(k, want):
        i = k.text_input()
        a = k.atom(i, "differs")
        if want is False:
            k.w.inputs[i] = "  " + k.w.addressed()[a["right"]["detail"]["field"]] + " "
        k.holds.append((f"{i} {'different' if want else 'the same normalized text'}", lambda: GT.truth(k.w, a) == want))

    def within(k):
        i = k.text_input()
        k.holds.append((f"{i} within the cap and not malformed", lambda: not any(
            GT.truth(k.w, a) for a in k.atoms_on(i) if GT.form(a) in ("exceeds", "malformed"))))

    def active_match(k, want):
        i = k.text_input()
        g = k.group()

        def hits():
            me = k.w.addressed()
            v = GT.normalize(k.w.inputs[i])
            return [t for t in k.w.tasks if t is not me and t[k.w.group_field] == k.group() and GT.active(k.w, t)
                    and GT.normalize(t[k.w.desc]) == v]
        if want:
            a = k.atom(i, "matches-another")
            GT.make(k.w, a, True)
        else:
            GT.removed_decoy(k.w, k.w.addressed(), g, k.w.desc, k.w.inputs[i])
        k.holds.append((f"{'a' if want else 'no'} match in the list's active set", lambda: bool(hits()) == want))
        del g

    def own_match(fld, want):
        # Task Operation 64 (Reopen): the addressed record's own field against the other active records of its list
        def mk(k):
            me = k.w.addressed()
            if me is None:
                raise Stop(f"`its {fld}` against no addressed {lx.record}")
            others = [t for t in k.w.tasks if t is not me and t[k.w.group_field] == me[k.w.group_field]
                      and GT.active(k.w, t)]
            if want:
                if not others:
                    raise Stop(f"no other active {lx.record} of the list in the world")
                others[0][fld] = me[fld]
            else:
                for o in others:
                    if GT.normalize(o[fld]) == GT.normalize(me[fld]):
                        o[fld] = f"another {fld}"
                GT.removed_decoy(k.w, me, me[k.w.group_field], fld, me[fld])
            k.holds.append((f"{'a' if want else 'no'} match of its {fld} in the list's active set", lambda: any(
                t is not k.w.addressed() and t[k.w.group_field] == k.w.addressed()[k.w.group_field]
                and GT.active(k.w, t) and GT.normalize(t[fld]) == GT.normalize(k.w.addressed()[fld])
                for t in k.w.tasks) == want))
        return mk

    def target_match(fld, want):
        # Task Operation 90 (Move): the addressed record's own field against the active records of the list the call's
        # list id names, the addressed record left out; the call names another list than the record's own, so the
        # record leaves its list
        def mk(k):
            me = k.w.addressed()
            g = k.w.group_field
            if me is None or g not in act.inputs:
                raise Stop(f"`the {g} the call carries` against no addressed {lx.record}")
            if k.w.inputs[g] == me[g]:
                k.w.inputs[g] = next((t[g] for t in k.w.tasks if t[g] != me[g]), f"another {g}")
            to = k.w.inputs[g]
            others = [t for t in k.w.tasks if t is not me and t[g] == to and GT.active(k.w, t)]
            if want:
                if not others:
                    raise Stop(f"no active {lx.record} of the other list in the world")
                others[0][fld] = me[fld]
            else:
                for o in others:
                    if GT.normalize(o[fld]) == GT.normalize(me[fld]):
                        o[fld] = f"another {fld}"
                GT.removed_decoy(k.w, me, to, fld, me[fld])
            k.holds.append((f"{'a' if want else 'no'} match of its {fld} in the active set of the list the call names",
                            lambda: any(t is not k.w.addressed() and t[g] == k.w.inputs[g] and GT.active(k.w, t)
                                        and GT.normalize(t[fld]) == GT.normalize(k.w.addressed()[fld])
                                        for t in k.w.tasks) == want))
        return mk

    def matches_member(i, m):
        # m None: a record of the list's active set (Term active set; Task's Add row since Final Critique 36)
        def mk(k):
            t = next((t for t in k.w.tasks if t[k.w.group_field] == k.group()
                      and (GT.active(k.w, t) if m is None else t[k.w.state] == m)), None)
            if t is None:
                raise Stop(f"no {m or 'active'} {lx.record} of the list in the world")
            k.w.inputs[i] = t[k.w.desc]
            k.that = t
            k.holds.append((f"{i} matches {'an active' if m is None else 'a ' + m} {lx.record}",
                            lambda: GT.normalize(k.w.inputs[i]) == GT.normalize(t[k.w.desc])))
        return mk

    def carries(want, i=None):
        def mk(k):
            j = i or k.w.group_field
            # the field the input is compared with: the group, the key, the key part it fills (Profile's actor id as
            # the owner), or a field held as the input's example member (the email)
            fills = next((f for f, x in k.w.key_inputs.items() if x == j and f != j), None)
            fld = k.w.group_field if j == k.w.group_field else fills or (j if j in k.w.example_fields else k.w.key)
            if not want:
                k.w.inputs[j] = "l9" if j == k.w.group_field else \
                    GT.EXAMPLES[k.w.example_fields[j]][0](f"{k.w.p}9") if j in k.w.example_fields else f"{k.w.p}9"
            elif j in k.w.example_fields or fills:
                k.w.inputs[j] = k.w.tasks[0][fld]
            k.holds.append((f"{'a' if want else 'no'} {lx.record} carries the {j}",
                            lambda: any(t[fld] == k.w.inputs[j] for t in k.w.tasks) == want))
        return mk

    def omits(i):
        def mk(k):
            if i not in act.optional:
                raise Stop(f"{i} is not optional on [{act.name}]")
            k.w.inputs[i] = None
        return mk

    def admitted(k):
        # the call is admitted: no input check refuses it (Execution Contract Input 1 to 3; the page's blank,
        # cap and malformed guards), whatever a lookup by key then finds
        for i in act.inputs:
            for a in k.atoms_on(i):
                if GT.form(a) in ("blank", "exceeds", "malformed") and GT.truth(k.w, a):
                    GT.make(k.w, a, False)
        k.holds.append(("the call is admitted", lambda: not any(
            GT.truth(k.w, a) for i in act.inputs for a in k.atoms_on(i)
            if GT.form(a) in ("blank", "exceeds", "malformed"))))

    def own(i, want):
        # the input names the addressed record's field of its name, or another value
        def mk(k):
            me = k.w.addressed()
            if me is None or i not in lx.fields:
                raise Stop(f"`the {i}` against no addressed {lx.record}'s {i}")
            k.w.inputs[i] = me[i] if want else f"another {i}"
            k.holds.append((f"the {i} {'is its own' if want else 'differs'}",
                            lambda: (k.w.inputs[i] == (k.w.addressed() or {}).get(i)) == want))
        return mk

    def cap_of(i) -> int:
        # the bound a Term states on the input's length, in code points (Term string cap)
        for t, d in lx.terms.items():
            if t.endswith("cap") and f"{i}'s length" in d:
                return GT.bound_value({"text": t, "detail": {"term": d}})
        for t, d in lx.terms.items():
            # one cap on every string input (Permissions' Term string cap: `a string input's length`)
            if t.endswith("cap") and "a string input's length" in d:
                return GT.bound_value({"text": t, "detail": {"term": d}})
        raise Stop(f"no Term states a cap on the {i}'s length")

    def value(i, v):
        def mk(k):
            if v == "blank":
                k.w.inputs[i] = GT.BLANK
            elif v == "over-cap":
                k.w.inputs[i] = "x" * (cap_of(i) + 1)
            else:
                k.w.inputs[i] = NON_STRING
            k.holds.append((f"the {i} {v}", lambda: k.w.inputs[i] is NON_STRING if v == "non-string" else
                            GT.normalize(k.w.inputs[i]) == "" if v == "blank" else len(k.w.inputs[i]) > cap_of(i)))
        return mk

    # a Term naming a record that holds an optional field (Task's Term removed: `of a task, carrying a removal
    # instant`): the field, so a clause can make the addressed record (or one of its list) so, or not so
    qterms = {t: m.group(1) for t, d in lx.terms.items()
              if (m := re.match(rf"of an? {rec}, carrying an? ([a-z ]+?)(?:;|$)", d)) and m.group(1) in lx.fields}
    QT = alt(qterms) if qterms else r"(?!)"

    def qual(q, want):
        def mk(k):
            me = k.w.addressed()
            if me is None:
                raise Stop(f"`{q}` of no addressed {lx.record}")
            f = qterms[q]
            me[f] = (GT.T1 if "instant" in f else f"a {f}") if want else None
            k.holds.append((f"the {lx.record} is {'' if want else 'not '}{q}",
                            lambda: ((k.w.addressed() or {}).get(f) is not None) == want))
        return mk

    def qual_of_list(q):
        # `a task is removed` (Task's Read row, Operation 68): a pending record of the call's list the read would
        # answer, made so; the answer cell names it `the task`
        def mk(k):
            t = next((t for t in k.w.tasks if t[k.w.group_field] == k.group() and t[k.w.state] == k.w.first_member()), None)
            if t is None:
                raise Stop(f"no {k.w.first_member()} {lx.record} of the list in the world")
            f = qterms[q]
            t[f] = GT.T1 if "instant" in f else f"a {f}"
            k.that = t
            k.holds.append((f"a {lx.record} of the list is {q}", lambda: t[f] is not None))
        return mk

    def state_of_list(mem):
        # `a task of the list is done` (Task's Read Active row, Operation 94): a record of the call's list in the first
        # member, put in the member named, carrying what the page's State rules say that member carries
        def mk(k):
            t = next((t for t in k.w.tasks if t[k.w.group_field] == k.group() and t[k.w.state] == k.w.first_member()), None)
            if t is None:
                raise Stop(f"no {k.w.first_member()} {lx.record} of the list in the world")
            t[k.w.state] = mem
            for p in GT.member_required(k.w.text, lx.record, mem):
                t[p] = GT.T1 if "instant" in p else f"a {p}"
            k.that = t
            k.holds.append((f"a {lx.record} of the list is {mem}", lambda: t[k.w.state] == mem))
        return mk

    def all_of(*mks):
        return lambda k: [mk(k) for mk in mks]

    V = r"(?:an? )?(?:blank|over-cap|non-string)"
    # the key the call carries: the allocated key, or the input filling a one-part key (Profile's actor id)
    key = c.w.key or (c.w.key_inputs[c.w.keys[0]] if len(c.w.keys) == 1 else None)

    def before_start(m, f):
        def mk(k):
            t = next(t for t in k.w.tasks if t[k.w.group_field] == k.group() and t is not k.w.tasks[0])
            t[k.w.state] = m
            for p in GT.member_required(k.w.text, lx.record, m):
                t[p] = GT.T1 if "instant" in p else f"a {p}"
            t[f] = iso(k.window_start() - timedelta(days=1))
            k.that = t
            k.holds.append((f"a {m} {lx.record}'s {f} before the window start", lambda: at(t[f]) < k.window_start()))
        return mk

    # a value the app supplies at the seam (Event Log's supplied stream) and the record's field it fills
    sup_t = next(iter(c.w.supplied), None)
    sup_f = c.w.supplied.get(sup_t) if sup_t else None
    S = re.escape(sup_t) if sup_t else r"(?!)"
    KEY = rf"(?:id|{re.escape(key)}|{re.escape(key.split()[-1])})" if key else r"(?!)"

    def of_supplied(want):
        # `an event of the supplied stream carries the id the call carries`: the addressed record, its field the
        # supplied value; `no event ...`: the addressed record stands with another value of that field
        def mk(k):
            me = k.w.addressed()
            if me is None:
                raise Stop(f"no {lx.record} carries the {key} the call carries")
            if want:
                me[sup_f] = list(k.w.seam[sup_t])
                k.that = me
            k.holds.append((f"{'an' if want else 'no'} {lx.record} of the {sup_t} carries the {key}", lambda: any(
                t[key] == k.w.inputs.get(key) and t[sup_f] == k.w.seam[sup_t] for t in k.w.tasks) == want))
        return mk

    def deadline(k, open_: bool):
        # `now short of expiry instant` / `now has reached expiry instant`: the addressed record's instant field the
        # Term lapsed compares with now, after or at the call's reading
        me = k.w.addressed()
        if me is None:
            raise Stop("a deadline on no addressed record")
        f = next((x for x in lx.fields if x.startswith("expiry") and x.endswith("instant")), None)
        if f is None:
            raise Stop("no expiry instant field")
        me[f] = "2026-12-30T00:00:00Z" if open_ else GT.NOW
        k.holds.append((f"now {'short of' if open_ else 'has reached'} {f}", lambda: (me[f] > GT.NOW) == open_))

    def string_ins(k):
        return [i for i in act.inputs if i != key and not k.w.is_int(i) and not k.w.is_bin(i)
                and i not in k.w.structured]

    def string_ins_of(_):
        return string_ins(c)

    def int_value(k, v):
        i = next((x for x in act.inputs if k.w.is_int(x)), None)
        if i is None:
            raise Stop("no whole-number input")
        k.w.inputs[i] = v

    def carrying_in(i, m, want):
        # `a session carrying the credential id stands in [Active]`: the call's value of the field on a record in that
        # state, or on none
        def mk(k):
            k.w.inputs[i] = k.w.tasks[0][i]
            for t in k.w.tasks:
                if t[i] == k.w.inputs[i]:
                    other = next(x for x, of in lx.members.items() if of == lx.state and x != m)
                    st = m if (want and t is k.w.tasks[0]) else (t[k.w.state] if want else other)
                    t[k.w.state] = st
                    for p in GT.member_required(k.w.text, lx.record, st):
                        if t.get(p) is None:
                            t[p] = GT.T1 if "instant" in p else f"a {p}"
            k.holds.append((f"{'a' if want else 'no'} {lx.record} carrying the {i} in {m}", lambda: any(
                t[i] == k.w.inputs[i] and t[k.w.state] == m for t in k.w.tasks) == want))
        return mk

    def carrying_window(i, m, window, want):
        # `a pending invitation carrying the context reads live` (Invitation's Revoke List Invitations): the call's value
        # of the field on a record in the state whose window reads so, or on none; either way the world also holds two
        # near misses carrying the value, one in the state whose window reads otherwise and one in another state
        st_, precedes, fld = k_window(window)

        def mk(k):
            ts = k.w.tasks
            v = ts[0][i]
            k.w.inputs[i] = v
            other = next(x for x, of in lx.members.items() if of == lx.state and x != m)
            for n, t in enumerate(ts[:3]):
                t[i] = v
                t[k.w.state] = m if n < 2 else other
                for p in GT.member_required(k.w.text, lx.record, t[k.w.state]):
                    if t.get(p) is None:
                        t[p] = GT.T1 if "instant" in p else f"a {p}"
            reads = GT.LATER if precedes else GT.T0
            ts[0][fld] = reads if want else (GT.T0 if precedes else GT.LATER)
            ts[1][fld] = GT.T0 if precedes else GT.LATER
            k.holds.append((f"{'a' if want else 'no'} {lx.record} carrying the {i} in {m} reading {window}", lambda: any(
                t[i] == k.w.inputs[i] and t[k.w.state] == m and (GT.NOW < t[fld]) == precedes for t in k.w.tasks) == want))
        return mk

    def k_window(window):
        d = lx.terms.get(window, "")
        mm = re.match(rf"the window reading of an? ([a-z-]+) {re.escape(lx.record)} where now (DOES NOT PRECEDE|PRECEDES) "
                      rf"the {re.escape(lx.record)}'s ([a-z ]+?)(?:;|$|\.)", d)
        if not mm or mm.group(3) not in lx.fields:
            raise Stop(f"Term {window}: no window reading the generator reads")
        return mm.group(1), mm.group(2) == "PRECEDES", mm.group(3)

    def filter_value(k, i, how):
        # Session's Term filter: a filter the matcher holds of (principal reference, one value), or one of the cases
        # it names, where it holds of no record
        pr = T.lower_camel(lx.fields.get("principal reference", "principal_ref"))
        v = k.w.tasks[0].get("principal reference")
        k.w.inputs[i] = {"match": {pr: v}, "blank": {pr: GT.BLANK}, "long": {pr: "x" * 1025},
                         "two": {pr: [v, v]}, "other": {"credentialId": v}}[how]

    def term_filter(i, how):
        def mk(k):
            fs = filter_fields(lx, i)
            if not fs or not k.w.tasks:
                raise Stop(f"Term {i} names no field of the {lx.record}, or the world holds none")
            f = fs[0]
            v = {"some": k.w.tasks[0][f], "none": f"no such {f}", "blank": GT.BLANK}[how]
            o = re.search(rf"MUST answer the matching {re.escape(lx.records)} in ([a-z ]+) order, earliest first",
                          k.w.text)
            if how == "some" and o and "instant" in o[1] and o[1] in lx.fields and len(k.w.tasks) > 2:
                # where a rule orders the matching records by an instant (Permissions' Operation 40), the filter matches
                # two: the second record carries the first's value, the first stamped later, so the order by the
                # instant is not the world's; the third matches nothing, so the filter's leaving out shows too
                k.w.tasks[1][f] = v
                k.w.tasks[0][o[1]] = GT.T1
            k.w.inputs[i] = {T.lower_camel(lx.fields[f]): v}
            k.holds.append((f"a {i} naming the {f}, {how}",
                            lambda: bool(filter_matched(k, i)) == (how == "some")))
        return mk

    def names_none(k):
        k.w.inputs[key] = f"{k.w.p}9"
        k.holds.append((f"no {lx.record} carries the {key}", lambda: all(t[key] != k.w.inputs[key] for t in k.w.tasks)))

    def key_value(v):
        def mk(k):
            k.w.inputs[key] = {"blank": GT.BLANK, "malformed": GT.MALFORMED}[v]
            k.holds.append((f"the {key} {v}", lambda: all(t[key] != k.w.inputs[key] for t in k.w.tasks)))
        return mk

    def supplied_malformed(k):
        k.w.seam[sup_t] = []   # Term supplied stream: empty is malformed
        k.holds.append((f"the {sup_t} malformed", lambda: k.w.seam[sup_t] == []))

    def included(s):
        out = []
        for item in re.split(r",\s*| or (?=an? )| or (?=not a\b)", s):
            item = re.sub(r"^an? ", "", item.strip())
            if m := re.fullmatch(rf"((?:blank|malformed)(?: or (?:blank|malformed))*) {KEY}", item):
                out += [key_value(v) for v in re.findall(r"blank|malformed", m[1])]
            elif item == f"malformed {sup_t}":
                out.append(supplied_malformed)
            elif re.fullmatch(rf"{KEY} over the (?:string )?cap", item):
                out.append(value(key, "over-cap"))
            elif item == "not a string" and key in act.inputs:
                out.append(value(key, "non-string"))
            elif item == "argument over the string cap as the seam leaves it":
                # Permissions String 7: each input as the call carries it, over the cap
                out += [value(i, "over-cap") for i in act.inputs]
            else:
                raise Stop(f"an included case in no form: {item!r}")
        return out

    # Term matches over a pair (Permissions): the call's inputs against an active record's matched fields
    pair = [(i, f) for f in GT.matched_fields(lx) if (i := GT.matched_input(lx, act, f))]

    def matching(k):
        return [t for t in k.w.tasks if GT.active(k.w, t) and all(t[f] == k.w.inputs[i] for i, f in pair)]

    def pair_match(want):
        def mk(k):
            if not pair:
                raise Stop(f"[{act.name}] takes no input Term matches compares")
            if want:
                t = next((t for t in k.w.tasks if GT.active(k.w, t)), None)
                if t is None:
                    raise Stop(f"no active {lx.record} in the world")
                for i, f in pair:
                    k.w.inputs[i] = t[f]
                k.that = t
            k.holds.append((f"{'an' if want else 'no'} active {lx.record} matches the pair",
                            lambda: bool(matching(k)) == want))
        return mk

    def input_named(phrase):
        # an input named by its own name or by its field's (`a subject reference` for the input subject ref)
        if phrase in act.inputs:
            return phrase
        i = next((i for i in act.inputs if lx.fields.get(phrase) == i.replace(" ", "_")), None)
        if i is None:
            raise Stop(f"no input of [{act.name}] is the {phrase}")
        return i

    def at_cap(want):
        # each input of the pair at the string cap, as the seam leaves it; an active record carrying them, or none
        def mk(k):
            if not pair:
                raise Stop(f"[{act.name}] takes no input Term matches compares")
            vals = {i: (i.split()[-1][0] * cap_of(i)) for i, _ in pair}
            k.w.inputs.update(vals)
            if want:
                t = next((t for t in k.w.tasks if GT.active(k.w, t)), None)
                if t is None:
                    raise Stop(f"no active {lx.record} in the world")
                for i, f in pair:
                    t[f] = vals[i]
                k.that = t
            k.holds.append((f"the pair at the cap, {'an' if want else 'no'} active {lx.record} matching",
                            lambda: bool(matching(k)) == want and all(len(k.w.inputs[i]) == cap_of(i) for i, _ in pair)))
        return mk

    def blank_of(i, v):
        # `empty or whitespace-only`: the empty string and White_Space only, each blank (GRACE-lang Term blank)
        def mk(k):
            k.w.inputs[i] = v
            k.holds.append((f"{i} {'empty' if v == '' else 'whitespace-only'}", lambda: k.w.inputs[i] == v))
        return mk

    def carries_that(k):
        me = k.w.addressed()
        if me is None:
            raise Stop(f"no {lx.record} carries the {key} the call carries")
        k.that = me
        k.holds.append((f"a {lx.record} carries the {key}", lambda: k.w.addressed() is not None))

    def supplied_ok(k):
        k.holds.append((f"the {sup_t} well-formed", lambda: isinstance(k.w.seam[sup_t], list) and len(k.w.seam[sup_t]) > 0))

    def omitted(i):
        def mk(k):
            k.w.inputs[i] = None
            k.holds.append((f"{i} omitted", lambda: k.w.inputs[i] is None))
        return mk

    def not_bytes(k):
        i = next((i for i in act.inputs if k.w.is_bin(i)), None)
        if i is None:
            raise Stop(f"[{act.name}] takes no sequence of bytes")
        k.w.inputs[i] = 42   # the page's own example of data that is no sequence of bytes
        k.holds.append((f"{i} not a sequence of bytes", lambda: k.w.inputs[i] == 42))

    # a structured input made of ranges (Term query: `a sequence number range, ...`): which records a range
    # matches, each range holding both its ends (Execution Contract Query 2), for the field the range names
    def ranged(k):
        q = next((i for i in act.inputs if i in k.w.structured), None)
        if q is None:
            raise Stop(f"[{act.name}] takes no structured input")
        fld = next((f for f in re.findall(r"an? ([a-z -]+?) range\b", lx.terms.get(q, "")) if f in lx.fields), None)
        # the example's range key for the field: the one whose name begins with the field's first word
        # (`sequence_range` for a sequence number range)
        key = next((x for x in (k.w.inputs[q] or {}) if fld and x.endswith("Range")
                    and x.lower().startswith(fld.split()[0])), None)
        lohi = (k.w.inputs[q] or {}).get(key) if key else None
        if not lohi:
            raise Stop(f"the {q} carries no {fld} range the generator reads")
        lo, hi = lohi[0], (lohi[1] if len(lohi) > 1 else None)
        return fld, lo, hi, (lambda r: r[fld] >= lo and (hi is None or r[fld] <= hi))

    def supplied_events(match):
        # the records of the supplied value: one the query matches (or none), one of the same value it does not,
        # and one of another value it would, so the filter and the exclusion each have a record to leave out
        def mk(k):
            fld, lo, hi, hits = ranged(k)
            sup = list(k.w.seam[sup_t])
            outside = (hi + 1) if hi is not None else lo - 1
            a, b, c = k.w.tasks[0], k.w.tasks[1], k.w.tasks[2]
            a[sup_f], a[fld] = sup, (lo if match else outside)
            b[sup_f], b[fld] = sup, outside
            c[sup_f], c[fld] = [97], lo
            k.expected = sorted([r for r in k.w.tasks if r[sup_f] == sup and hits(r)], key=lambda r: r[fld])
            k.holds.append((f"{'some' if match else 'no'} {lx.record} of the {sup_t} matches",
                            lambda: bool(k.expected) == match))
        return mk

    return derived_clause_forms(c) + seam_clause_forms(c) + run_clause_forms(c) + [
        # Session's rows (unit `build: Session lowers by form`)
        (rf"(?:the )?{KEY} names nothing$", lambda m: [names_none]),
        (rf"(?:the )?{KEY} names an? {rec} in \[(?P<m>{M})\](?P<past> past its deadline)?",
         lambda m: [lambda k, m=m: (state(m["m"].lower())(k), deadline(k, not m["past"]))]),
        (rf"{rec} in \[(?P<m>{M})\]", lambda m: [state(m["m"].lower())]),
        (rf"stored (?:status is (?:already )?)?\[(?P<m>{M})\]", lambda m: [state(m["m"].lower())]),
        (r"now has reached (?P<f>[a-z ]+?instant)", lambda m: [lambda k: deadline(k, False)]),
        (r"now short of (?P<f>[a-z ]+?instant)", lambda m: [lambda k: deadline(k, True)]),
        (r"attribution present", lambda m: [lambda k: [k.set_form(i, "valid") for i in string_ins(k)]]),
        (r"blank or over-long attribution",
         lambda m: [lambda k, i=i, f=f: k.set_form(i, f) for i in string_ins_of(act) for f in ("blank", "over the cap")]),
        (rf"an? malformed (?P<i>{I})", lambda m: [lambda k: k.set_form(m["i"], "malformed")]),
        (r"(?:the )?[a-z ]+(?:, (?:the )?[a-z ]+)* and (?:the )?[a-z ]+ present(?: and within the maximum length)?",
         lambda m: [lambda k: [k.set_form(i, "valid") for i in string_ins(k)]]),
        (r"duration positive or defaulted", lambda m: [lambda k, v=v: int_value(k, v) for v in (1, None)]),
        (r"an? blank or over-long reference or credential id",
         lambda m: [lambda k, i=i, f=f: k.set_form(i, f) for i in string_ins_of(act) for f in ("blank", "over the cap")]),
        (r"an? duration that is no window length or is not positive",
         lambda m: [lambda k, v=v: int_value(k, v) for v in (GT.MALFORMED, 0)]),
        (rf"an? (?P<m>{M}) {rec} carrying the (?P<i>{I}) reads (?P<w>[a-z]+)",
         lambda m: [carrying_window(m["i"], m["m"], m["w"], True)]),
        (rf"no (?P<m>{M}) {rec} carrying the (?P<i>{I}) reads (?P<w>[a-z]+)",
         lambda m: [carrying_window(m["i"], m["m"], m["w"], False)]),
        (rf"an? {rec} carrying the (?P<i>{I}) stands in \[(?P<m>{M})\]", lambda m: [carrying_in(m["i"], m["m"].lower(), True)]),
        (rf"no {rec} carrying the (?P<i>{I}) stands in \[(?P<m>{M})\]", lambda m: [carrying_in(m["i"], m["m"].lower(), False)]),
        (r"(?:the )?database accepts the write", lambda m: [lambda k: None]),
        (r"an? (?P<i>[a-z]+) outside the next row's cases", lambda m: [lambda k: filter_value(k, m["i"], "match")]),
        # Permissions' Read rows (Term filter): a filter naming the first field the Term names, at a record's own value,
        # at a value no record carries, or blank, the malformed one (Execution Contract Query 5)
        # only an input whose Term names the fields it filters on reads this way; another filter's rows keep their
        # forms (Credential's and Invitation's Read)
        *([(rf"an? (?P<i>{FI}) some {rec} matches", lambda m: [term_filter(m["i"], "some")]),
           (rf"an? (?P<i>{FI}) no {rec} matches, a malformed one included",
            lambda m: [term_filter(m["i"], "none"), term_filter(m["i"], "blank")])]
          if (FI := alt([i for i in act.inputs if filter_fields(lx, i)])) and any(filter_fields(lx, i) for i in act.inputs)
          else []),
        (r"an? (?P<i>[a-z]+) naming a blank value, or a value that EXCEEDS the maximum length of its field, or more than "
         r"one value on a named field, or a field other than [a-z ]+",
         lambda m: [lambda k, v=v: filter_value(k, m["i"], v) for v in ("blank", "long", "two", "other")]),
        (rf"(?:the )?(?P<i>{I}) well-formed", lambda m: [lambda k: k.set_form(m["i"], "valid")]),
        (rf"{rec}s of the {S} match", lambda m: [supplied_events(True)]),
        (rf"no {rec} of the {S} matches", lambda m: [supplied_events(False)]),
        (rf"(?:the )?{S} well-formed", lambda m: [supplied_ok]),
        (rf"(?:the )?{S} malformed", lambda m: [supplied_malformed]),
        # `the note within the note cap and not malformed` (Task's Add row, Final Critique 36)
        (rf"(?:the )?(?P<i>{I}) within the [a-z]+ cap and not malformed",
         lambda m: [lambda k: k.set_form(m["i"], "valid")]),
        (rf"(?:the )?(?P<i>{I}) within the cap", lambda m: [lambda k: k.set_form(m["i"], "valid")]),
        (rf"(?:the )?(?P<i>{I}) omitted", lambda m: [omitted(m["i"])]),
        # `the call gives no new note and is otherwise admitted` (Task's Edit row, Operation 80, Final Critique 30): no
        # input check refuses the call, and the optional input is omitted, which reads as blank (GRACE-lang Earned
        # vocabulary 22): the seam takes it as the empty string, as the app passes it
        (rf"the call gives no (?P<i>{I}) and is otherwise admitted", lambda m: [lambda k, i=m["i"]: (
            admitted(k), k.w.inputs.__setitem__(i, ""),
            k.holds.append((f"{i} omitted, read as blank", lambda: k.w.inputs[i] == "")))]),
        (r"not a sequence of bytes", lambda m: [not_bytes]),
        (rf"an? {rec} of the {S} carries the {KEY} the call carries", lambda m: [of_supplied(True)]),
        (rf"no {rec} of the {S} carries the {KEY} the call carries, (?P<s>.+?) included",
         lambda m: [of_supplied(False), names_none] + included(m["s"])),
        (rf"(?:the )?(?P<i>{I}) and (?:the )?(?P<j>{I}) valid", lambda m: [lambda k: (k.set_form(m["i"], "valid"),
                                                                                     k.set_form(m["j"], "valid"))]),
        (rf"(?:the )?(?P<i>{I}) (?:is )?valid", lambda m: [lambda k: k.set_form(m["i"], "valid")]),
        (rf"(?:the )?(?P<i>{I}) is not malformed", lambda m: [lambda k: k.set_form(m["i"], "valid")]),
        (rf"an? (?P<i>{I}) and an? (?P<j>{I})", lambda m: [lambda k: (k.set_form(m["i"], "valid"),
                                                                    k.set_form(m["j"], "valid"))]),
        (r"the call is admitted", lambda m: [admitted]),
        # `the note given and not blank once normalized` (Task's Add row, Operation 77): the optional input carries a
        # valid value that is not blank
        (rf"(?:the )?(?P<i>{I}) given and not blank once normalized", lambda m: [lambda k: (
            k.set_form(m["i"], "valid"),
            k.holds.append((f"the {m['i']} given, not blank", lambda: bool(k.w.inputs.get(m["i"]))
                            and GT.normalize(k.w.inputs[m["i"]]) != "")))]),
        # Task's Move rows (Operation 87 to 90, since a2dec5d5): the list the call names against the record's own and
        # its active set
        (rf"no other {rec} of the active set of the (?P<i>{I}) the call carries matches its (?P<f>{F})",
         lambda m: [target_match(m["f"], False)]),
        (rf"its (?P<f>{F}) matches another {rec} in the active set of the (?P<i>{I}) the call carries",
         lambda m: [target_match(m["f"], True)]),
        (rf"the (?P<i>{I}) the call carries is the {rec}'s own", lambda m: [own(m["i"], True)]),
        (rf"(?:the )?{KEY} names an? {rec} that is (?P<neg>not )?(?P<q>{QT})", lambda m: [qual(m["q"], not m["neg"])]),
        (rf"the (?P<i>{I}) differs", lambda m: [own(m["i"], False)]),
        (rf"the (?P<i>{I}) is its own", lambda m: [own(m["i"], True)]),
        (rf"no {rec} exists for the (?P<i>{I}), (?P<s>{V}(?:(?:, | or ){V})*) one included",
         lambda m: [carries(False, m["i"])] + [value(m["i"], re.sub(r"^an? ", "", v))
                                               for v in re.findall(V, m["s"])]),
        (rf"(?:the )?{rec} exists", lambda m: [carries(True, key)]),
        (rf"(?:the )?{rec} was deleted", lambda m: [carries(False, key)]),
        (rf"(?:the )?(?P<i>{I}) matches another {rec} in its list's active set",
         lambda m: [lambda k: active_match(k, True)]),
        (rf"(?:the )?(?P<i>{I}) matches an? \[(?P<m>{M})\] {rec} of the list",
         lambda m: [matches_member(m["i"], m["m"].lower())]),
        (rf"(?:the )?(?P<i>{I}) matches an? {rec} of the list's active set", lambda m: [matches_member(m["i"], None)]),
        (rf"(?:the )?(?P<i>{I}) (?P<s>{ITEMS}(?:(?:, or |, | or ){ITEMS})*)", lambda m: items(m["i"], m["s"])),
        (rf"(?:the )?{KEY} names an? (?P<q>{QT}) {rec}", lambda m: [qual(m["q"], True)]),
        # Task's Restore row: `task is removed and done, or removed and pending with no task of its list's active set
        # matching its description` (each arm one world)
        (rf"(?:the )?{rec} is (?P<q>{QT}) and (?P<m>{M}), or (?P=q) and (?P<n>{M}) with no {rec} of its list's active "
         rf"set matching its (?P<f>{F})",
         lambda m: [all_of(state(m["m"].lower()), qual(m["q"], True)),
                    all_of(state(m["n"].lower()), qual(m["q"], True), own_match(m["f"], False))]),
        (rf"(?:the )?{rec} is (?P<neg>not )?(?P<q>{QT})", lambda m: [qual(m["q"], not m["neg"])]),
        (rf"an? {rec} is (?P<q>{QT})", lambda m: [qual_of_list(m["q"])]),
        # Task's Read Active row (Operation 94): `a task of the list is done, or is removed`, each arm one world, a
        # record of the call's list the read would answer, made so
        (rf"an? {rec} of the list is (?P<m>{M}), or is (?P<q>{QT})",
         lambda m: [state_of_list(m["m"].lower()), qual_of_list(m["q"])]),
        (rf"not (?P<q>{QT})", lambda m: [qual(m["q"], False)]),
        (rf"(?P<q>{QT})", lambda m: [qual(m["q"], True)]),
        (rf"(?:the )?{rec} is (?P<m>{M})(?: or (?P<n>{M}))?",
         lambda m: [state(m["m"].lower())] + ([state(m["n"].lower())] if m["n"] else [])),
        (rf"whatever the (?P<i>{I})", lambda m: whatever(m["i"])),
        (r"different", lambda m: [lambda k: differs(k, True)]),
        (r"same normalized text", lambda m: [lambda k: differs(k, False)]),
        (r"within the cap and not malformed", lambda m: [within]),
        (rf"no active match in the list|no {rec} of the list's active set matches",
         lambda m: [lambda k: active_match(k, False)]),
        (rf"no {rec} of its list's active set matches its (?P<f>{F})", lambda m: [own_match(m["f"], False)]),
        (rf"its (?P<f>{F}) matches an? {rec} in its list's active set", lambda m: [own_match(m["f"], True)]),
        (r"(?:the )?database (?:accepts|answers the read)", lambda m: [lambda k: None]),
        (rf"the list carries {rec}s", lambda m: [carries(True)]),
        (rf"no {rec} carries the (?P<i>{I})", lambda m: [carries(False, m["i"])]),
        (rf"no {rec} exists for the (?P<i>{I})", lambda m: [carries(False, m["i"])]),
        (rf"an? {rec} carries the (?P<i>{I})", lambda m: [carries(True, m["i"])]),
        (rf"the call omits the (?P<i>{I})", lambda m: [omits(m["i"])]),
        (rf"an? (?P<m>{M}) {rec}'s (?P<f>{F}) lies before the window start",
         lambda m: [before_start(m["m"].lower(), m["f"].lower())]),
        # Permissions' rows: a pair Term matches compares, the key named `the id`, a member named bare
        (r"(?:the )?refs present(?: and within the (?:string )?cap)?",
         lambda m: [lambda k: [k.set_form(i, "valid") for i in act.inputs]]),
        # (Permissions Final Critique 27 to 31) `a subject reference or an action scope that is not a string`: each
        # input, by its field's name, carrying no string (Execution Contract Input 1, Input 3)
        (r"an? (?P<a>[a-z ]+?) or an? (?P<b>[a-z ]+?) that is not a string",
         lambda m: [value(input_named(m["a"]), "non-string"), value(input_named(m["b"]), "non-string")]),
        # `the call's read found no active grant matching the pair, a concurrent call's grant is in force when its
        # write is decided` (Grant concurrency 3, 4): the call decides its write on the read inside the write's
        # transaction (Execution Contract Database 2; the runner reads again on a failed check), and that read holds
        # the concurrent call's grant
        (rf"the call's read found no active {rec} matching the pair, a concurrent call's {rec} is in force when its "
         rf"write is decided", lambda m: [pair_match(True)]),
        (r"nothing matches the pair as the seam leaves it, (?P<s>.+?), that case included",
         lambda m: [pair_match(False)] + included(m["s"])),
        (r"an empty or malformed argument, a string carrying only white space included",
         lambda m: [blank_of(i, v) for i in act.inputs for v in ("", GT.BLANK)]
         + [lambda k, i=i: k.set_form(i, "malformed") for i in act.inputs]),
        # `an argument over the string cap as the call carries it and within it as the seam leaves it` (String 9, 10):
        # the atom takes the pair as the seam leaves it, so its arguments are at the cap, and an active grant carries
        # them, or none does
        (r"an argument over the string cap as the call carries it and within it as the seam leaves it",
         lambda m: [at_cap(True), at_cap(False)]),
        (rf"no active {rec} matches the pair", lambda m: [pair_match(False)]),
        (rf"an active {rec} (?:already )?matches the pair", lambda m: [pair_match(True)]),
        (r"nothing matches, (?P<s>.+?) included", lambda m: [pair_match(False)] + included(m["s"])),
        (r"nothing matches", lambda m: [pair_match(False)]),
        (r"empty or whitespace-only ref", lambda m: [blank_of(i, v) for i in act.inputs for v in ("", GT.BLANK)]),
        (r"over the cap", lambda m: [lambda k, i=i: k.set_form(i, "over the cap") for i in act.inputs]),
        (rf"(?:the )?(?:id|{KEY}) names an? (?P<m>{M}) {rec}", lambda m: [state(m["m"].lower())]),
        (rf"(?:the )?(?:id|{KEY}) names nothing, (?P<s>.+?) included", lambda m: [names_none] + included(m["s"])),
        (rf"no {rec} carries the {KEY}, an? (?P<s>(?:blank|malformed)(?: or (?:blank|malformed))*) one included",
         lambda m: [names_none] + [key_value(v) for v in re.findall(r"blank|malformed", m["s"])]),
        (rf"an? {rec} carries the {KEY}", lambda m: [carries_that]),
        (r"any call", lambda m: [lambda k: None]),
        (rf"(?P<m>{M})", lambda m: [state(m["m"].lower())]),
    ] + notification_clause_forms(c) + assignment_clause_forms(c) + pair_clause_forms(c) + setting_clause_forms(c)


def assignment_clause_forms(c: Case) -> list:
    """Assignment's case cells (unit `build: Assignment lowers by form`): `the task` is the input filling the field an
    invariant keeps two records in a state from sharing (Invariant 1.1, the task reference); a field named for its
    input (`blank task reference`, `new assignee reference present`); a record of the call in any state."""
    lx, act, w = c.lx, c.act, c.w
    rec = re.escape(lx.record)
    uniq = GT.unique_in_state(lx, w.text)
    st = next((m[1] for m in re.finditer(rf"^\s*Invariant [\d.]+: Two ([a-z-]+) {re.escape(lx.records)} MUST NOT share ",
                                         w.text, re.M)), None)
    fld = uniq[0] if uniq else None
    inp = next((i for i in act.inputs if fld and i.replace(" ", "_") == lx.fields[fld]), None)
    states = [m for m, of in lx.members.items() if of == lx.state]
    # an input named by its field (`task reference` for task_ref) or by its own Term (`new assignee reference`)
    named = {f: i for i in act.inputs for f in [next((f for f, p in lx.fields.items() if p == i.replace(" ", "_")), None),
                                                 next((t for t in lx.terms if re.search(
                                                     rf"^#### {re.escape(t)}\n\n(?:(?!#).*\n)*?Projection:\s+"
                                                     rf"{re.escape(i.replace(' ', '_'))}\b", w.text, re.M | re.I)), None)]
             if f}
    N = alt(named) if named else r"(?!)"

    def has(want):
        # a record in the state carries the input (`the task has an active assignment`), or none does, a record in a
        # terminal state carrying it beside (a near miss: a read that skipped the state would find it)
        def mk(k):
            if not inp:
                raise Stop(f"[{act.name}] takes no input filling the {fld}")
            t = k.w.tasks[0]
            k.w.inputs[inp] = t[fld]
            if want:
                t[k.w.state] = st
            else:
                other = next(x for x in states if x != st)
                t[k.w.state] = other
                for p in GT.member_required(k.w.text, lx.record, other):
                    t[p] = GT.T1 if "instant" in p else f"a {p}"
            k.that = t if want else None
            k.holds.append((f"{'a' if want else 'no'} {st} {lx.record} carries the {inp}", lambda: any(
                x[fld] == k.w.inputs[inp] and x[k.w.state] == st for x in k.w.tasks) == want))
        return mk

    def carries(f, own):
        # `the task's active assignment carries the call's assignee reference` / `... carries another assignee
        # reference` (Assignment's Release rows, Operation 66, 67): the record in the state the input fills, carrying
        # the call's value in the field named, or another
        def mk(k):
            has(True)(k)
            t, i = k.w.tasks[0], named[f]
            k.w.inputs[i] = t[f] if own else f"a {f} {k.w.p}9"
            k.holds.append((f"the {st} {lx.record} carries {'the call' if own else 'another'}'s {f}",
                            lambda: (t[f] == k.w.inputs[i]) == own))
        return mk

    def any_value(k):
        # `any task reference`: one task's chain of records, in the world's (the read's) order: the first in the state
        # stamped later, the second handed on earlier, the third sharing the first's instant, so the order by the field
        # and its tie by the read's own order (the store's, by recording commit) each show
        if not inp:
            raise Stop(f"[{act.name}] takes no input filling the {fld}")
        a, b, c3 = k.w.tasks
        inst = next((f for f in lx.fields if f in T.required_fields(k.w.text, lx.record) and f.endswith(" instant")), None)
        if inst is None:
            raise Stop(f"no required instant field of the {lx.record} to order by")
        other = [x for x in states if x != st]
        b[fld] = c3[fld] = a[fld]
        a[inst], b[inst], c3[inst] = GT.T1, GT.T0, GT.T1
        for t, m in ((b, other[-1]), (c3, other[0])):
            t[k.w.state] = m
            for p in GT.member_required(k.w.text, lx.record, m):
                t[p] = GT.T1 if "instant" in p else f"a {p}"
        k.w.inputs[inp] = a[fld]

    def in_state(m):
        def mk(k):
            k.w.set_state(m)
            k.holds.append((f"the {lx.record} is {m}", lambda: (k.w.addressed() or {}).get(k.w.state) == m))
        return mk

    if not (fld and st):
        return []
    return [
        (r"(?:the )?task (?:already )?has an? " + re.escape(st) + rf" {rec}", lambda m: [has(True)]),
        # `the task has no active assignment, a blank task reference included` (Reassign For Task's row, Operation 57):
        # each arm one world, the second the input blank, which no record carries
        (rf"(?:the )?task has no {re.escape(st)} {rec}, an? blank (?P<f>{N}) included",
         lambda m: [has(False), lambda k, i=named[m["f"]]: k.set_form(i, "blank")]),
        (rf"(?:the )?task has no {re.escape(st)} {rec}|(?:the )?task (?:is )?unassigned", lambda m: [has(False)]),
        (rf"(?:the )?task's {re.escape(st)} {rec} carries the call's (?P<f>{N})", lambda m: [carries(m["f"], True)]),
        (rf"(?:the )?task's {re.escape(st)} {rec} carries another (?P<f>{N})", lambda m: [carries(m["f"], False)]),
        (rf"blank (?P<f>{N})(?: or (?P<g>{N}))?",
         lambda m: [lambda k, i=named[x]: k.set_form(i, "blank") for x in (m["f"], m["g"]) if x]),
        (rf"(?:the )?(?P<f>{N}) present", lambda m: [lambda k: k.set_form(named[m["f"]], "valid")]),
        (rf"{rec} (?P<m>{alt(states)})", lambda m: [in_state(m["m"])]),
        (r"any task reference", lambda m: [any_value]),
        (r"in any status", lambda m: [in_state(x) for x in states]),
    ]


def pair_keyed(w) -> bool:
    """A key of two parts, each an input, no run (Deletion Record's destroyed pattern and destroyed id)."""
    return not w.key and not w.run and len(w.keys) == 2 and all(
        any(p in a.inputs for a in w.lx.actions.values()) for p in w.keys)


def pair_instant(lx) -> str | None:
    """The instant field a listing orders and windows by (Term listing key: `the destruction instant paired with ...`)."""
    m = re.match(rf"(?:the|an? {re.escape(lx.record)}'s) ([a-z ]+? instant) paired with", lx.terms.get("listing key", ""))
    return m.group(1) if m and m.group(1) in lx.fields else None


def pair_clause_forms(c: Case) -> list:
    """Deletion Record's case cells (unit `build: Deletion Record lowers by form`): the pair named together (`the
    pair`, both key parts), a field list the guards refuse as alternatives, and a listing's pattern, window and optional
    continuation key, each world with its expected page (k.listing)."""
    lx, act, w = c.lx, c.act, c.w
    if not pair_keyed(w):
        return []
    rec = re.escape(lx.record)
    a_, b_ = w.keys
    pl = GT.pairs_of(lx)
    strs = [i for i in act.inputs if not GT.instant_term(lx, i) and not GT.paired_term(lx, i)
            and not (pl and i == pl["input"])]
    kinds = {i: ks for i in act.inputs if (ks := GT.kinds_of(lx, w.text, i))}

    def pairs(v, what):
        # the list of pairs the call supplies (Deletion Record's key values), as one world makes it
        def mk(k):
            if not (pl and pl["input"] in act.inputs):
                raise Stop(f"[{act.name}] takes no list of pairs")
            k.w.inputs[pl["input"]] = v
            k.holds.append((f"{pl['input']} {what}", lambda: k.w.inputs[pl["input"]] == v))
        return mk

    def bad_pairs():
        # `key values with a blank or over-long word or value, two values under one key word, more values than the key
        # value cap or a shape that is not a list of word and value pairs` (Operation 29 to 33)
        cap = GT.bound_value({"text": "the reference cap", "detail": {"term": lx.terms.get("reference cap", "")}})
        n = GT.bound_value({"text": "the key value cap", "detail": {"term": lx.terms.get("key value cap", "")}})
        out = []
        for part in pl["fields"]:
            for v, what in ((GT.BLANK, "blank"), ("x" * (cap + 1), "over the reference cap")):
                g = GT.pair_good(pl, 2)
                g[1][part] = v
                out.append(pairs(g, f"with a {what} {part}"))
        g = GT.pair_good(pl, 2)
        g[1][pl["fields"][0]] = g[0][pl["fields"][0]]
        out.append(pairs(g, "two under one word"))
        out.append(pairs(GT.pair_good(pl, n + 1), "over the key value cap"))
        out.append(pairs("attestation id=att_5501", "a delimited string"))
        out.append(pairs({pl["fields"][0]: "attestation id", pl["fields"][1]: "att_5501"}, "one pair, not a list"))
        return out

    def pair(want):
        def mk(k):
            if want:
                k.w.inputs[a_], k.w.inputs[b_] = k.w.tasks[0][a_], k.w.tasks[0][b_]
                k.that = k.w.tasks[0]
            elif k.w.addressed() is not None:
                # each part held by some record, never the two by one (p2 and e2): a lookup by either part alone errs
                k.w.inputs[a_], k.w.inputs[b_] = k.w.tasks[2][a_], k.w.tasks[1][b_]
            k.holds.append((f"{'a' if want else 'no'} {lx.record} names the pair", lambda: (k.w.addressed() is not None) == want))
        return mk

    def valid_all(k):
        for i in act.inputs:
            if i in strs:
                k.set_form(i, "valid")

    def recognized(k):
        for i, ks in kinds.items():
            k.holds.append((f"{i} recognized", lambda i=i, ks=ks: k.w.inputs[i] in ks))

    def value(i, v, what):
        def mk(k):
            k.w.inputs[i] = v
            k.holds.append((f"{i} {what}", lambda: k.w.inputs[i] == v))
        return mk

    def capped(i):
        return any(GT.form(a) == "exceeds" for a in c.atoms_on(i))

    def refused(ins, kinds_too):
        out = [value(i, GT.BLANK, "blank") for i in ins]
        out += [lambda k, i=i: k.set_form(i, "over the cap") for i in ins if capped(i)]
        out += [value(i, GT.MALFORMED, "not a string") for i in ins]
        if kinds_too:
            out += [value(i, "not-a-kind", "not recognized") for i in kinds]
        return out

    inst = pair_instant(lx)
    win = re.match(r"the half-open span from ([a-z ]+?) to ([a-z ]+?),", lx.terms.get("window", ""))
    ck = next((i for i in act.inputs if GT.paired_term(lx, i)), None)
    patt = next((i for i in act.inputs if i in strs), None)

    def listing(how):
        # the three records' instants apart, their order by instant unlike their order by id: (p1,e2) earlier than
        # (p1,e1), so a listing sorted by id alone, or by instant with ties left unordered, answers wrong
        def mk(k):
            if not (inst and win and patt):
                raise Stop("a listing with no listing key, window or pattern the generator reads")
            k.w.tasks[0][inst], k.w.tasks[1][inst], k.w.tasks[2][inst] = GT.T1, GT.T0, GT.T0
            s_, e_ = win.group(1), win.group(2)
            k.w.inputs[patt] = "p1"
            k.w.inputs[s_], k.w.inputs[e_] = "2026-11-01T00:00:00Z", GT.LATER
            if ck:
                k.w.inputs[ck] = None
            if how == "start included":
                k.w.inputs[s_] = GT.T1          # (p1,e1) stamped at the start: inside
            elif how == "end excluded":
                k.w.inputs[e_] = GT.T1          # (p1,e1) stamped at the end: outside
            elif how == "after the continuation key":
                k.w.inputs[ck] = {"destructionInstant": GT.T0, "destroyedId": "e2"}   # the first's key: the second only
            elif how == "none match":
                k.w.inputs[patt] = "p9"
            k.listing = True
            k.holds.append((f"a listing, {how}", lambda: True))
        return mk

    def bad_listing():
        if not (win and patt):
            return []
        s_, e_ = win.group(1), win.group(2)
        out = [lambda k: (k.w.inputs.__setitem__(s_, GT.T1), k.w.inputs.__setitem__(e_, GT.T0),
                          k.holds.append(("the window ends before it starts", lambda: k.w.inputs[e_] < k.w.inputs[s_])))]
        out += [value(i, v, f"{w_} {i}") for i in (s_, e_) for v, w_ in ((GT.BLANK, "blank"), ("not an instant", "malformed"))]
        if ck:
            out += [value(ck, dict(GT.PAIR_BAD), "malformed")]
        out += [value(patt, GT.BLANK, "blank"), lambda k: k.set_form(patt, "over the cap"),
                value(patt, GT.MALFORMED, "not a string")]
        return out

    return [
        (r"a window that ends before the window starts, a blank or malformed window start or window end, a malformed "
         r"continuation key, or a blank, over-long or non-string pattern", lambda m: bad_listing()),
        (r"every field present", lambda m: [valid_all]),
        (r"within its cap", lambda m: [lambda k: None]),
        (r"a recognized kind", lambda m: [recognized] if kinds else []),
        (rf"no {rec} for the pair", lambda m: [pair(False)]),
        (rf"an? {rec} (?:already )?names the pair", lambda m: [pair(True)]),
        (rf"(?:for a pair )?no {rec} names(?: the pair)?", lambda m: [pair(False)]),
        (r"a blank field, a field over its cap, a string input that is not a string, or a kind not recognized",
         lambda m: refused(strs, True)),
        # (Deletion Record Final Critique 9 to 11: the key values' refusals beside the fields'; `an input beside the six
        # the signature names` (Invariant 3.2) is no world of a call of the generated function, whose signature takes
        # the six alone: CORNERS.md names it)
        (r"a blank field, a field over its cap, a string input that is not a string, a kind not recognized, or key values "
         r"with a blank or over-long word or value, two values under one key word, more values than the key value cap or "
         r"a shape that is not a list of word and value pairs, or an input beside the six the signature names",
         lambda m: refused(strs, True) + bad_pairs()),
        (r"key values none or more and well-formed",
         lambda m: [pairs([], "none"), pairs(GT.pair_good(pl, 2), "two, well-formed")]),
        (r"a blank pattern or id, a pattern or id over its cap, or a pattern or id that is not a string",
         lambda m: refused([a_, b_], False)),
        (r"a pattern, a window, an optional continuation key",
         lambda m: [listing(h) for h in ("the whole window", "start included", "end excluded",
                                         "after the continuation key", "none match")]),
    ]


def setting_clause_forms(c: Case) -> list:
    """Case cells over a setting the deployment declares per value of a word (Credential's rows 329 and 452, Operation
    87 and 88: `a blank expiry instant, for a credential type naming no default validity`): an input named by the
    field it fills, a value of the word naming no setting, and the addressed record of a class of the page's Terms
    with no other record of its pair in the class beside it (`the credential effective-active and alone`, Operation 28
    and 65), each by the guard atoms gen_tests reads."""
    lx, act = c.lx, c.act
    # (read straight off the atom, not by GT.form, which stops on an atom in no form: another atom's rows stop as
    # they did)
    sets = [a for _, r in c.guards for conj in GT.disjuncts(r["cond"]) for a in conj
            if "pred" in a and a["pred"]["detail"].get("setting") and a["pred"]["detail"].get("predicate") == "declares"]
    if not sets:
        return []
    rec = re.escape(lx.record)
    by_field = {f: i for f in lx.fields for i in act.inputs if i == f or i.replace(" ", "_") == lx.fields[f]}
    Fi = alt(by_field) if by_field else r"(?!)"
    words = {a["pred"]["detail"]["setting"]: a for a in sets}

    def setting(b):
        def mk(k):
            a = next(x for x in sets if x["pred"]["detail"]["setting"] == b)
            GT.make(k.w, a, True)
            k.holds.append((f"no {b} declared", lambda: GT.truth(k.w, a)))
        return mk

    def classed(t):
        # the addressed record in the class, and no other record of its pair in it: the guards of each false
        def mk(k):
            ats = [a for _, r in c.guards for conj in GT.disjuncts(r["cond"]) for a in conj
                   if GT.form(a) in ("class-exists", "class-other")
                   and ((a.get("exists") or [{}])[0].get("detail", {}).get("term") == t
                        or (a.get("pred") or {}).get("detail", {}).get("term") == t)]
            if not ats:
                raise Stop(f"no guard of [{act.name}] reads the {t} class")
            for a in ats:
                if GT.truth(k.w, a):
                    GT.make(k.w, a, False)
            k.holds.append((f"the {lx.record} {t} and alone", lambda: not any(GT.truth(k.w, a) for a in ats)))
        return mk

    # a class Term `<adjective> <record>` (Term effective-active credential), named by its adjective after the record
    adjs = {t[:-len(lx.record) - 1]: t for t in lx.terms if t.endswith(" " + lx.record) and GT.class_term(lx, t)}
    return [
        (rf"an? blank (?P<f>{Fi})", lambda m: [lambda k, i=by_field[m["f"]]: k.set_form(i, "blank")]),
        (rf"(?:for an? |its )(?:[a-z ]+?) naming no (?P<b>{alt(words)})", lambda m: [setting(m["b"])]),
        (rf"(?:the )?{rec} (?P<t>{alt(adjs) if adjs else '(?!)'}) and alone", lambda m: [classed(adjs[m["t"]])]),
    ]


def pair_listing(k: Case) -> list[dict]:
    """The page a listing world expects, by Term matching and Term listing key, as the page states them."""
    lx, w = k.lx, k.w
    inst = pair_instant(lx)
    win = re.match(r"the half-open span from ([a-z ]+?) to ([a-z ]+?),", lx.terms.get("window", ""))
    a_, b_ = w.keys
    patt = next(i for i in k.act.inputs if i == a_)
    ck = next((i for i in k.act.inputs if GT.paired_term(lx, i)), None)
    s_, e_ = w.inputs[win.group(1)], w.inputs[win.group(2)]
    c = w.inputs.get(ck) if ck else None
    out = [t for t in w.tasks if t[a_] == w.inputs[patt] and s_ <= t[inst] < e_
           and (c is None or (t[inst], t[b_]) > (c["destructionInstant"], c["destroyedId"]))]
    return sorted(out, key=lambda t: (t[inst], t[b_]))


def pair_answer(k: Case, s: str):
    """Deletion Record's answers: `the <record>` (the one the pair names, whole, under its tag) and the listing's page."""
    lx, w = k.lx, k.w
    if not pair_keyed(w):
        return None
    if s in k.act.answers and len(k.act.answers) == 1 and re.fullmatch(r"[a-z-]+", s) and s not in k.act.refuses:
        # a bare word the action answers on success (Record Destruction's `answers recorded`)
        return "right", [f"assert.equal(r.value.answer, {json.dumps(s)});"]
    if s == f"the {lx.record}" and k.that is not None:
        return "right", [f"assert.deepEqual(r.value.answer, {{ tag: {json.dumps(T.lower_camel(lx.record))}, "
                         f"value: {w.ts_record(k.that)} }});"]
    if s.startswith(f"the matching {lx.records} with the earliest listing keys") and getattr(k, "listing", False):
        want = pair_listing(k)
        return "right", [f"assert.deepEqual(r.value.answer, [{', '.join(w.ts_record(t) for t in want)}]);",
                         f"assert.equal(r.value.answer.length, {len(want)});"]
    return None


def pair_effects(k: Case) -> list:
    """Deletion Record's Effect cells: one record lands carrying the call's inputs, its instant stamped from now."""
    lx, w = k.lx, k.w
    if not pair_keyed(w):
        return []
    rec = re.escape(lx.record)
    inst = next((p for p in T.required_fields(w.text, lx.record) if p.endswith(" instant") and p not in k.act.inputs), None)

    def lands(m):
        out = ["assert.equal(recs.length, 1);"]
        for i in k.act.inputs:
            if i in lx.fields:
                out.append(f"assert.deepEqual(recs[0].{T.lower_camel(lx.fields[i])}, {json.dumps(w.inputs[i])});")
        return out
    return [
        (rf"one {rec} lands", lands),
        (rf"(?P<f>[a-z ]+ instant) stamped from now",
         lambda m: [f"assert.equal(recs[0].{T.lower_camel(lx.fields[m['f']])}, inj.now);"] if m["f"] == inst
         else (_ for _ in ()).throw(Stop(f"{m['f']} stamped, not the record's own instant"))),
        # a single call cannot show a field unchanged afterward; Invariant 1.1 holds by its Check over sequences
        (r"no field of it changes afterward", lambda m: ["// no field of it changes afterward: Check 1.1, over seeded sequences"]),
        # `carrying the call's key values, empty where the call supplied none` (Deletion Record Operation 1)
        (r"carrying the call's (?P<i>[a-z ]+)", lambda m: [
            f"assert.deepEqual(recs[0].{T.lower_camel(lx.fields[m['i']])}, {json.dumps(w.inputs[m['i']])});"]
         if m["i"] in lx.fields and m["i"] in k.act.inputs else (_ for _ in ()).throw(Stop(f"no input {m['i']!r} the record carries"))),
        (r"empty where the call supplied none", lambda m: [
            f"assert.deepEqual(recs[0].{T.lower_camel(lx.fields[pl])}, []);" if w.inputs.get(pl) == [] else
            "// the call supplied some: the clause before holds them"] if (pl := (GT.pairs_of(lx) or {}).get("input"))
         else (_ for _ in ()).throw(Stop("no list of pairs to be empty"))),
    ]


def notification_clause_forms(c: Case) -> list:
    """Notification's case cells (unit `build: Notification lowers by form`): an input named by its first word (`recipient`
    for the recipient ref), a key named bare (`id`), a list read's recipient with pending records or none, and a case the
    atom cannot see (`attempted or not`: no input carries a delivery attempt, Operation 13)."""
    lx, act, w = c.lx, c.act, c.w
    by_word = {i.split()[0]: i for i in act.inputs if len({x.split()[0] for x in act.inputs}) == len(act.inputs)}
    W = alt(by_word) if by_word else r"(?!)"
    key = w.key
    rec = re.escape(lx.record)
    first = next((m for m, of in lx.members.items() if of == lx.state), None)
    terminal = lx.state_adjs.get("terminal", [])
    if first is None or not key:
        return []

    def form(i, f):
        return lambda k: k.set_form(i, f)

    def blank_value(i, v):
        def mk(k):
            k.w.inputs[i] = v
            k.holds.append((f"{i} {'empty' if v == '' else 'only white space'}", lambda: k.w.inputs[i] == v))
        return mk

    def blank_payload(i):
        def mk(k):
            k.w.inputs[i] = ""
            k.holds.append((f"{i} empty", lambda: k.w.inputs[i] == ""))
        return mk

    def names(want):
        def mk(k):
            if want:
                me = k.w.addressed()
                if me is None:
                    raise Stop(f"no {lx.record} carries the {key} the call carries")
                k.that = me
            else:
                k.w.inputs[key] = f"{k.w.p}9"
            k.holds.append((f"{'a' if want else 'no'} {lx.record} carries the {key}",
                            lambda: (k.w.addressed() is not None) == want))
        return mk

    def key_malformed(k):
        k.w.inputs[key] = GT.MALFORMED
        k.holds.append((f"the {key} malformed", lambda: k.w.inputs[key] == GT.MALFORMED))

    # a list read by a field the call carries (Pending For, by the recipient reference): the records carrying it
    lf = next((f for f in lx.fields if len(act.inputs) == 1 and act.inputs[0].replace(" ", "_") == lx.fields[f]), None)

    def carrying(how):
        def mk(k):
            i = act.inputs[0]
            v = k.w.tasks[0][lf]
            if how == "none":
                k.w.inputs[i] = f"{v} nobody"
            else:
                k.w.inputs[i] = v
                mine = [t for t in k.w.tasks if t[lf] == v]
                if how == "terminal":
                    for t, m in zip(mine, terminal * len(mine)):
                        t[k.w.state] = m
                        for f in GT.member_required(k.w.text, lx.record, m):
                            t[f] = GT.T1 if "instant" in f else f"a {f}"
                elif not any(t[k.w.state] == first for t in mine):
                    raise Stop(f"no {first} {lx.record} carries the {lf}")
            k.holds.append((f"the {lf} {how}", lambda: k.w.inputs[i] is not None))
        return mk

    def witness(i, how):
        # a read's argument the page answers with the empty answer and no guard (Operation 33, String 8, 9): the value
        # itself, over the bound whose Term names the field's length where over-length
        def mk(k):
            if how == "over the cap":
                f = lf or i
                t = next((t for t, d in lx.terms.items() if t.endswith("cap") and f"{f}'s length" in d), None)
                if t is None:
                    raise Stop(f"no Term states a cap on the {f}'s length")
                k.w.inputs[i] = "x" * (GT.bound_value({"text": t, "detail": {"term": lx.terms[t]}}) + 1)
            else:
                k.w.inputs[i] = {"blank": GT.BLANK, "malformed": GT.MALFORMED}[how]
            v = k.w.inputs[i]
            k.holds.append((f"{i} {how}", lambda: k.w.inputs[i] == v))
        return mk

    return [
        (rf"(?P<w>{W}) present", lambda m: [form(by_word[m["w"]], "valid")]),
        (rf"blank or malformed (?P<w>{W}), or over the cap",
         lambda m: [form(by_word[m["w"]], f) for f in ("blank", "malformed", "over the cap")]),
        # `empty payload` (Create): the input empty, every other input valid
        (rf"empty (?P<w>{W})", lambda m: [lambda k, i=by_word[m["w"]]: ([k.set_form(x, "valid") for x in act.inputs
                                                                          if x != i], blank_payload(i)(k))]),
        # `blank payload — absent, empty or only white space` (Create, at 717b3999): the input empty, then only white
        # space, every other input valid
        (rf"blank (?P<w>{W}) — absent, empty or only white space",
         lambda m: [lambda k, i=by_word[m["w"]], v=v: ([k.set_form(x, "valid") for x in act.inputs if x != i],
                                                       blank_value(i, v)(k)) for v in ("", GT.BLANK)]),
        (r"attempted or not|whether or not a delivery attempt was made", lambda m: [lambda k: None]),
        (rf"(?:the )?id names an? {rec}", lambda m: [names(True)]),
        (r"(?:the )?id names nothing", lambda m: [names(False)]),
        (r"is malformed", lambda m: [key_malformed] if key else []),
        (rf"(?P<w>{W}) has {first} {rec}s", lambda m: [carrying("pending")] if lf else []),
        (rf"(?P<w>{W}) has none", lambda m: [carrying("none")] if lf else []),
        (r"only terminal ones", lambda m: [carrying("terminal")] if lf and terminal else []),
        (rf"malformed, over-length or blank (?P<w>{W})",
         lambda m: [witness(by_word[m["w"]], f) for f in ("malformed", "over the cap", "blank")]),
    ]


# -- the run (Ordering 1): a group's records whose run field runs from the first value to the last, none missing --

def seam_clause_forms(c: Case) -> list:
    """Actor Identity's case cells (unit `build: Actor Identity lowers by form`): each phrase names a value the host
    reads at the seam (gen_tests.World.seam_sets, seam_names) as the page's case tables word it, the Term it reads
    being the one its rows cite (Operation 9, 16 to 19, 31, 33, 36, 40, 41; Term credential check, Term proof
    check). Empty for an atom that reads no value at the seam."""
    lx, act, w = c.lx, c.act, c.w
    if not w.seam_sets:
        return []
    key = w.key

    def seam(t, m):
        def mk(k):
            if t not in k.w.seam_sets:
                raise Stop(f"Term {t}: no value the host reads at the seam")
            k.w.seam_sets[t] = m
            k.holds.append((f"{t} {m}", lambda: k.w.seam_sets[t] == m))
        return mk

    def revoked(want):
        def mk(k):
            n = next(iter(k.w.seam_names), None)
            if n is None:
                raise Stop("no revocation instant the host reads at the seam")
            k.w.seam_names[n] = GT.NOW if want else None
            k.holds.append((f"{'a' if want else 'no'} revocation as of now", lambda: (k.w.seam_names[n] is not None) == want))
        return mk

    def inp_of(f):
        # an input named for the field it fills (`action ref` for the action reference, Operation 38)
        i = next((i for i in act.inputs if i == f or i.replace(" ", "_") == lx.fields.get(f)), None)
        if i is None:
            raise Stop(f"[{act.name}] takes no input for the {f}")
        return i

    def fields_of(s):
        return re.split(r", | and | or ", s)

    def found(k):
        k.that = next((t for t in k.w.tasks if t[key] == k.w.inputs[key]), None)
        k.holds.append((f"an {lx.record} carries the {key}", lambda: any(t[key] == k.w.inputs[key] for t in k.w.tasks)))

    def none_found(k):
        k.w.inputs[key] = f"{k.w.p}9"
        k.holds.append((f"no {lx.record} carries the {key}", lambda: all(t[key] != k.w.inputs[key] for t in k.w.tasks)))

    def key_is(v):
        def mk(k):
            k.w.inputs[key] = {"blank": GT.BLANK, "malformed": GT.MALFORMED}[v]
        return mk

    def no_call(m):
        raise NoCall("the build keeps no verification result (Verification caching 1 lets it keep none), so no call "
                     "finds a cached one")

    def other(want):
        def mk(k):
            o, (kk, fs) = next(iter(T.other_records(lx).items()))
            if kk not in act.inputs:
                raise Stop(f"[{act.name}] takes no {kk}")
            k.w.inputs[kk] = k.w.others[o.lower()][0][kk] if want else f"{o.lower()[0]}9"
            k.holds.append((f"{'an' if want else 'no'} {o.lower()} carries the {kk}", lambda: any(
                r[kk] == k.w.inputs[kk] for r in k.w.others[o.lower()]) == want))
        return mk
    F = alt(list(lx.fields) + [i for i in act.inputs if i not in lx.fields])
    rec = re.escape(lx.record)
    ra, cc, pc = "registry answer", "credential check", "proof check"
    undated = r"a revocation status says (?:the credential|it) is revoked with no effective instant"
    down = r"a live revocation service the mechanism rests on being down included"
    return [
        (rf"(?P<fs>(?:{F})(?:, (?:{F}))* and (?:{F})) not blank",
         lambda m: [lambda k, fs=fields_of(m["fs"]): [k.set_form(inp_of(f), "valid") for f in fs]]),
        (rf"blank (?P<fs>(?:{F})(?:, (?:{F}))* or (?:{F}))",
         lambda m: [lambda k, f=f: k.set_form(inp_of(f), "blank") for f in fields_of(m["fs"])]),
        (r"a string input over the string cap",
         lambda m: [lambda k, i=i: k.set_form(i, "over the cap") for i in act.inputs]),
        # Term credential check since Final Critique 28: failed where no era the registry answer carries holds now
        (r"an era it carries holds now", lambda m: [lambda k: None]),
        (r"no era it carries holds now", lambda m: [seam(cc, "failed")]),
        (r"registry unreachable", lambda m: [seam(ra, "unreachable")]),
        (r"registry answers material|material in hand", lambda m: [seam(ra, "material")]),
        (r"registry holds no material for the actor", lambda m: [seam(ra, "unknown-actor")]),
        (r"credential validates", lambda m: [seam(cc, "held")]),
        (r"credential fails against the actor's current material",
         lambda m: [lambda k: (seam(ra, "material")(k), seam(cc, "failed")(k))]),
        (rf"the credential mechanism supplies no credential check or no proof, {down}", lambda m: [seam(cc, "unavailable")]),
        (rf"the credential does not fail while {undated}",
         # Term credential check: unavailable there, the revocation carrying no effective instant (none at the seam)
         lambda m: [lambda k: (seam(cc, "unavailable")(k), revoked(False)(k))]),
        (rf"the credential mechanism supplies no proof check, {down}", lambda m: [seam(pc, "unavailable")]),
        (rf"the proof does not fail while {undated}",
         # Term proof check since Final Critique 32's row: unavailable there, failed ahead of it
         lambda m: [seam(pc, "unavailable")]),
        (undated, lambda m: [seam(pc, "unavailable") if pc in w.seam_sets and "attestation id" in act.inputs
                             else seam(cc, "unavailable")]),
        (r"no revocation status names the credential revoked as of attestation instant or says it is revoked with no "
         r"effective instant", lambda m: [lambda k: None]),   # held by the proof check the host injects (Term proof check)
        (r"no live revocation service the mechanism rests on is down", lambda m: [lambda k: None]),
        (r"no revocation status names the credential revoked or says it is revoked with no effective instant",
         lambda m: [revoked(False)]),
        (r"a revocation status names the credential revoked as of attestation instant",
         lambda m: [seam(pc, "failed")]),   # Term proof check: failed there (Operation 42)
        (r"a revocation status names the credential revoked", lambda m: [revoked(True)]),
        (r"proof does not hold", lambda m: [seam(pc, "failed")]),
        (r"proof holds", lambda m: [seam(pc, "held")]),
        (r"(?:the )?database accepts(?: the write)?", lambda m: [lambda k: None]),
        (rf"no {rec} under that id", lambda m: [none_found]),
        (rf"{rec} found", lambda m: [found]),
        (rf"an? {rec} carries the id", lambda m: [found]),
        (rf"no {rec} exists for the id, (?:an? )?(?P<vs>(?:blank|malformed)(?: or (?:blank|malformed))*) one included",
         lambda m: [none_found] + [key_is(v) for v in re.findall(r"blank|malformed", m["vs"])]),
        # the key's parts, the credential mechanism among them since Final Critique 29
        (r"a cached verification result stands for the attestation id(?:,| and) the registry view"
         r"(?: and the credential mechanism)?", no_call),
        *[(rf"an? {re.escape(o.lower())} carries the {re.escape(kk)}", lambda m: [other(True)])
          for o, (kk, fs) in T.other_records(lx).items()],
        *[(rf"no {re.escape(o.lower())} exists for the {re.escape(kk)}", lambda m: [other(False)])
          for o, (kk, fs) in T.other_records(lx).items()],
    ]


def run_names(w) -> dict | None:
    """The page's own nouns for a run: the record (entry), the group record (sequence) and its key (list id), the
    other key part (item id) and its owner word (item), the run field (place), and a whole-number input naming a
    value of the field (destination: Term `— a [Place]`)."""
    if not w.run:
        return None
    lx = w.lx
    grp = next((g for g, k in lx.identities.items() if k == w.run["group"]), None)
    item = next(k for k in w.keys if k != w.run["group"])
    to = next((i for i in w.act.inputs if i not in lx.fields and w.is_int(i)), None)
    return {"rec": lx.record, "grp": grp, "gkey": w.run["group"], "item": item, "owner": item[:-3],
            "fld": w.run["field"], "to": to, "first": w.run["first"]}


def run_group(w, g) -> list[dict]:
    f = w.run["field"]
    return sorted((t for t in w.tasks if t[w.run["group"]] == g), key=lambda t: t[f])


def run_clause_forms(c: Case) -> list:
    n = run_names(c.w)
    if not n:
        return []
    rec, grp, owner, fld, gkey, item, to = (re.escape(n[k] or "(?!)") for k in
                                            ("rec", "grp", "owner", "fld", "gkey", "item", "to"))

    def holds_entry(want):
        def mk(k):
            if not want:
                k.w.inputs[n["item"]] = "z9"
            k.holds.append((f"the {n['owner']} holds {'an' if want else 'no'} {n['rec']}",
                            lambda: (k.w.addressed() is not None) == want))
        return mk

    def to_in_range(k):
        me = k.w.addressed()
        if me is None:
            raise Stop("the destination against no addressed record")
        # a destination other than its own, the nearest the middle of the run, so the others land on both sides
        cands = [v for v in range(n["first"], k.w.run_last() + 1) if v != me[n["fld"]]]
        k.w.inputs[n["to"]] = cands[(len(cands) - 1) // 2] if cands else me[n["fld"]]
        k.holds.append(("the destination lies in the sequence",
                        lambda: n["first"] <= k.w.inputs[n["to"]] <= k.w.run_last()))

    def to_own(want):
        def mk(k):
            me = k.w.addressed()
            if me is None:
                raise Stop("the destination against no addressed record")
            if want:
                k.w.inputs[n["to"]] = me[n["fld"]]
            k.holds.append((f"the destination {'is' if want else 'is not'} the entry's own place",
                            lambda: (k.w.inputs[n["to"]] == (k.w.addressed() or {}).get(n["fld"])) == want))
        return mk

    def to_out(k):
        k.w.inputs[n["to"]] = k.w.run_last() + 1
        k.holds.append(("the destination is no whole number from the first place to the last",
                        lambda: not (n["first"] <= k.w.inputs[n["to"]] <= k.w.run_last())))

    def to_not_whole(v):
        # a destination that is no whole number (`as 2.5 or "abc"`, Ordering Final Critique 11): malformed by its
        # declared type (Execution Contract Input 1)
        def mk(k):
            k.w.inputs[n["to"]] = v
            k.holds.append((f"the destination is no whole number ({v!r})",
                            lambda: not (isinstance(k.w.inputs[n["to"]], int) and not isinstance(k.w.inputs[n["to"]], bool))))
        return mk

    def examples(m):
        # `as 2.5 or "abc"`: each example its own world
        return [to_not_whole(json.loads(x)) for x in re.findall(r'"[^"]*"|-?\d+(?:\.\d+)?', m.group(1))]

    def held_anywhere(want):
        def mk(k):
            if want:  # two groups hold the item: the second gets it at its end
                g2 = next(t[n["gkey"]] for t in k.w.tasks if t[n["gkey"]] != k.w.inputs[n["item"]] and
                          t[n["gkey"]] != k.w.tasks[0][n["gkey"]])
                k.w.inputs[n["item"]] = k.w.tasks[0][n["item"]]
                k.w.tasks.append(k.w.parts({n["gkey"]: g2, n["item"]: k.w.inputs[n["item"]],
                                            n["fld"]: len(run_group(k.w, g2)) + n["first"]}))
            else:
                k.w.inputs[n["item"]] = "z9"
            k.holds.append((f"{'one or more' if want else 'no'} {n['grp']}s hold an entry for the {n['owner']}",
                            lambda: any(t[n["item"]] == k.w.inputs[n["item"]] for t in k.w.tasks) == want))
        return mk

    def group_holds(want):
        def mk(k):
            if not want:
                k.w.inputs[n["gkey"]] = "l9"
            k.holds.append((f"the {n['grp']} holds {'entries' if want else 'no entry'}",
                            lambda: bool(run_group(k.w, k.w.inputs[n["gkey"]])) == want))
        return mk

    def blank_group(k):
        k.w.inputs[n["gkey"]] = GT.BLANK
        k.holds.append(("a blank list id", lambda: GT.normalize(k.w.inputs[n["gkey"]]) == ""))

    return [
        (rf"the {owner} holds no {rec} in the {grp}", lambda m: [holds_entry(False)]),
        (rf"the {owner} holds an {rec} in the {grp}", lambda m: [holds_entry(True)]),
        (rf"the {to} lies in the {grp}", lambda m: [to_in_range]),
        (rf"is not the {rec}'s own {fld}", lambda m: [to_own(False)]),
        (rf"the {to} is the {rec}'s own {fld}", lambda m: [to_own(True)]),
        (rf"no {rec} exists for the {owner} in the {grp}", lambda m: [holds_entry(False)]),
        (rf"the {to} is no whole number from the first {fld} to the last", lambda m: [to_out]),
        # (Ordering Final Critique 10, 11: `the destination is blank or a whole number outside the first place to the
        # last`, and `the destination is no whole number, as 2.5 or "abc"`)
        (rf"(?:the {to} is )?an? whole number outside the first {fld} to the last", lambda m: [to_out]),
        (rf"the {to} is no whole number, as ([^,]+)", examples),
        (rf"one or more {grp}s hold an {rec} for the {owner}", lambda m: [held_anywhere(True)]),
        (rf"no {grp} holds an {rec} for the {owner}", lambda m: [held_anywhere(False)]),
        (rf"the list's {grp} holds {rec[:-1]}ies", lambda m: [group_holds(True)]),
        (rf"the list's {grp} holds no {rec}", lambda m: [group_holds(False)]),
        (rf"the {grp} holds {rec[:-1]}ies", lambda m: [group_holds(True)]),
        (rf"the {grp} holds no {rec}", lambda m: [group_holds(False)]),
        (rf"no {rec}, an? blank {gkey} among the cases", lambda m: [group_holds(False), blank_group]),
    ]


def run_answer(k: Case, s: str) -> tuple[str, list[str]] | None:
    n = run_names(k.w)
    if not n:
        return None
    w, me = k.w, k.w.addressed()
    if s == "ok":
        return "right", ['assert.equal(r.value.answer, "ok");']
    if s == f"its new {n['fld']}, at the bottom":
        return "right", [f"assert.equal(r.value.answer, {w.run_last() + 1});"]
    if s == f"its {n['fld']}, as it stands" or s == f"the {n['rec']}'s {n['fld']}":
        return "right", [f"assert.equal(r.value.answer, {json.dumps(me[n['fld']])});"]
    if s == f"the new {n['fld']}":
        return "right", [f"assert.equal(r.value.answer, {json.dumps(w.inputs[n['to']])});"]
    if s == f"their {n['item']}s, first {n['fld']} to last" or re.fullmatch(rf"its \[[A-Z][a-z]+\], first {n['fld']} to last", s):
        # (`its [Items], first place to last`, Ordering Final Critique 11: the answer's Term, the item ids in order)
        ids = [t[n["item"]] for t in run_group(w, w.inputs[n["gkey"]])]
        return "right", [f"assert.deepEqual(r.value.answer, {json.dumps(ids)});"]
    if s == "an empty list":
        return "right", ["assert.deepEqual(r.value.answer, []);"]
    return None


RUN_HELPERS = (
    "// the run (Ordering 1): the records after the call's writes, keyed by every key field; a group's run field\n"
    "const keyOfRec = (keys: string[], r: any) => JSON.stringify(keys.map((k) => r[k]));\n"
    "const applyWrites = (keys: string[], before: any[], ws: any[]) => {\n"
    "  const m = new Map(before.map((r) => [keyOfRec(keys, r), r]));\n"
    "  for (const w of ws) {\n"
    "    if (w.tag === \"record\") m.set(keyOfRec(keys, w.value), w.value);\n"
    "    if (w.tag === \"takeOut\") m.delete(keyOfRec(keys, w.value));\n"
    "  }\n"
    "  return [...m.values()];\n"
    "};\n"
    "const runOf = (recs: any[], g: string, gk: string, f: string) =>\n"
    "  recs.filter((r) => r[gk] === g).sort((a, b) => a[f] - b[f]);\n"
    "const runs = (recs: any[], g: string, gk: string, f: string, first: number) =>\n"
    "  runOf(recs, g, gk, f).every((r, i) => r[f] === first + i);\n")


def run_effects(k: Case) -> list:
    n = run_names(k.w)
    if not n:
        return []
    w, lx = k.w, k.lx
    cf = lambda p: T.lower_camel(lx.fields[p])  # noqa: E731
    keys = json.dumps([cf(x) for x in w.keys])
    gk, ik, f = cf(n["gkey"]), cf(n["item"]), cf(n["fld"])
    recs_name = T.lower_camel(lx.records)
    after = f"applyWrites({keys}, inj.{recs_name}, ws)"
    g = json.dumps(w.inputs.get(n["gkey"], (w.addressed() or {}).get(n["gkey"])))
    me = w.addressed()
    others_before = json.dumps([t[n["item"]] for t in run_group(w, me[n["gkey"]]) if t is not me]) if me else "[]"
    rec, grp, owner, fld, to = (re.escape(n[x] or "(?!)") for x in ("rec", "grp", "owner", "fld", "to"))
    item_v = json.dumps(w.inputs.get(n["item"]))
    return [
        (rf"one {rec} lands", lambda m: [
            "assert.equal(recs.length, 1);",
            f"assert.equal(recs[0].{gk}, {g});", f"assert.equal(recs[0].{ik}, {item_v});",
            f"assert.equal(recs[0].{f}, {w.run_last() + 1});",
            f"assert.ok(runs({after}, {g}, {json.dumps(gk)}, {json.dumps(f)}, {n['first']}));"]),
        (rf"the {rec} stands at the {to}", lambda m: [
            f"assert.equal({after}.find((x: any) => x.{gk} === {g} && x.{ik} === {item_v})?.{f}, "
            f"{json.dumps(w.inputs.get(n['to']))});"]),
        (r"the others (?:shift to )?keep their order", lambda m: [
            f"assert.deepEqual(runOf({after}, {g}, {json.dumps(gk)}, {json.dumps(f)}).map((x: any) => x.{ik})"
            f".filter((x: any) => x !== {item_v}), {others_before});",
            f"assert.ok(runs({after}, {g}, {json.dumps(gk)}, {json.dumps(f)}, {n['first']}));"]),
        (rf"the {rec} is gone and the {grp} closes", lambda m: [
            f"assert.ok(!{after}.some((x: any) => x.{gk} === {g} && x.{ik} === {item_v}));",
            f"assert.deepEqual(runOf({after}, {g}, {json.dumps(gk)}, {json.dumps(f)}).map((x: any) => x.{ik}), "
            f"{others_before});",
            f"assert.ok(runs({after}, {g}, {json.dumps(gk)}, {json.dumps(f)}, {n['first']}));"]),
        (rf"each such {rec} is gone and each {grp} closes", lambda m: [
            f"assert.ok(!{after}.some((x: any) => x.{ik} === {item_v}));",
            f"for (const g of new Set(inj.{recs_name}.map((x: any) => x.{gk}))) "
            f"assert.ok(runs({after}, g as string, {json.dumps(gk)}, {json.dumps(f)}, {n['first']}));"]),
        # (`every entry carrying the sequence key is gone; no other sequence changes`, Ordering Final Critique 9)
        (rf"every {rec} (?:of the list|carrying the {re.escape(n['gkey'])}) is gone", lambda m: [
            f"assert.ok(!{after}.some((x: any) => x.{gk} === {g}));"]),
        (rf"no other (?:list's {grp}|{grp}) changes", lambda m: [
            f"assert.deepEqual({after}.filter((x: any) => x.{gk} !== {g}), "
            f"inj.{recs_name}.filter((x: any) => x.{gk} !== {g}));"]),
    ]


def derived_clause_forms(c: Case):
    """Rows naming an input by a value derived from it (Profile: `the normalized email`, `the trimmed user name`), a
    set an outside standard defines (`not a valid email`), a cap on the derived value (`over the email cap`), and a key
    filled by an input of another name. None on a page with neither a trimmed Term nor an example field."""
    lx, act, w0 = c.lx, c.act, c.w
    trimmed = GT.trimmed_terms(lx)
    if not trimmed and not w0.example_fields:
        return []
    rec = re.escape(lx.record)
    I = alt(act.inputs)
    # a derived phrase -> the input it is taken from
    der = {t: i for t, i in trimmed.items() if i in act.inputs}
    der.update({f"normalized {i}": i for i in act.inputs if f"normalized {i}" in lx.terms})
    D = alt(der) if der else "(?!)"
    # a cap -> the input its Term measures (`the bound on a normalized email's length`)
    caps = {}
    for t, d in lx.terms.items():
        m = re.match(r"the bound on an? (?:normalized |trimmed )?([a-z ]+?)'s length", d)
        if t.endswith("cap") and m and m.group(1) in act.inputs:
            caps[t] = m.group(1)
    B = alt(caps) if caps else "(?!)"
    sets = {t[:-1]: t for t in GT.EXAMPLES if t in lx.terms}   # `valid email` -> Term valid emails
    S = alt(sets) if sets else "(?!)"
    ex_in = next((i for i in act.inputs if i in w0.example_fields), None)
    fills = {v: k for k, v in w0.key_inputs.items() if v != k}

    def put(i, v, what, test):
        def mk(k):
            k.w.inputs[i] = v(k) if callable(v) else v
            k.holds.append((what, lambda: test(k)))
        return mk

    def item(i, x):
        # one alternative of `is blank, not a valid email, or over the email cap`
        if x == "blank":
            return put(i, GT.BLANK, f"the {i} blank", lambda k: GT.trim(k.w.inputs[i]) == "")
        if x == "non-string":
            return put(i, NON_STRING, f"the {i} no string", lambda k: k.w.inputs[i] is NON_STRING)
        if x in ("invalid",) or x.startswith("not "):
            t = sets[re.sub(r"^not an? ", "", x)] if x.startswith("not ") else w0.example_fields[i]
            return put(i, GT.EXAMPLES[t][1], f"the {i} no member of the {t}",
                       lambda k: not GT.EXAMPLE_TEST[t](GT.page_normalize(lx, i, k.w.inputs[i])))
        b = re.sub(r"^over the ", "", x)
        n = GT.bound_value({"text": b, "detail": {"term": lx.terms[b]}})
        if i in w0.example_fields:
            tail = GT.EXAMPLES[w0.example_fields[i]][0]("")
            v = "x" * (n + 1 - len(tail)) + tail   # a member over the cap: the cap alone answers
        else:
            v = "x" * (n + 1)
        return put(i, v, f"the {i} over the {b}", lambda k: len(GT.trim(k.w.inputs[i])) > n)

    def fresh(i):
        t = w0.example_fields.get(i)
        return put(i, lambda k: GT.EXAMPLES[t][0](f"{k.w.p}9") if t else f"{k.w.p}9", f"no {lx.record} carries the {i}",
                   lambda k: not any(x.get(fills.get(i, i)) == k.w.inputs[i] for x in k.w.tasks))

    def carried(i):
        f = fills.get(i, i)
        return put(i, lambda k: k.w.tasks[0][f], f"a {lx.record} carries the {i}",
                   lambda k: any(x.get(f) == GT.page_normalize(lx, i, k.w.inputs[i]) for x in k.w.tasks))

    def field_set(f, v):
        def mk(k):
            me = k.w.addressed()
            if me is None:
                raise Stop(f"the {lx.record}'s {f} with no addressed {lx.record}")
            me[f] = v
            k.holds.append((f"the {lx.record}'s {f} {'set' if v else 'none'}", lambda: (k.w.addressed() or {}).get(f) == v))
        return mk

    ALT = rf"(?:blank|not an? (?:{S})|over the (?:{B}))"
    VAL = r"(?:an? )?(?:blank|non-string|invalid)"
    return [
        (rf"the (?P<d>{D}) is (?P<s>{ALT}(?:(?:, or |, | or ){ALT})*)",
         lambda m: [item(der[m["d"]], x) for x in re.findall(ALT, m["s"])]),
        (rf"the (?P<d>{D}) is the {rec}'s own, or blank where the {rec} carries none",
         lambda m: [lambda k, i=der[m["d"]]: (field_set(i, f"a {i}")(k), put(i, f"  a {i} ", f"the {i} its own",
                                                                            lambda k: True)(k)),
                    lambda k, i=der[m["d"]]: (field_set(i, None)(k), item(i, "blank")(k))]),
        (rf"the (?P<d>{D}) is new",
         lambda m: [put(der[m["d"]], f"a new {der[m['d']]}", f"the {der[m['d']]} new",
                        lambda k, i=der[m["d"]]: GT.trim(k.w.inputs[i]) != (k.w.addressed() or {}).get(i))]),
        (rf"the {rec} carries an? (?P<f>{alt(lx.fields)})", lambda m: [field_set(m["f"], f"a {m['f']}")]),
        (rf"an? {rec} (?:already )?carries the (?P<i>{I}|{D})", lambda m: [carried(der.get(m["i"], m["i"]))]),
        (rf"a new (?P<i>{I})", lambda m: [fresh(m["i"])]),
        (rf"no (?P<i>{I})", lambda m: [put(m["i"], None, f"the {m['i']} omitted", lambda k, i=m["i"]: k.w.inputs[i] is None)]
         if m["i"] in act.optional else []),
        (rf"with an? (?P<i>{I})", lambda m: [put(m["i"], f"a {m['i']}", f"a {m['i']}", lambda k: True)]),
        (rf"no {rec} carries the (?P<i>{I}), (?P<s>{VAL}(?:(?:, | or ){VAL})*) one included",
         lambda m: [fresh(m["i"])] + [item(m["i"], re.sub(r"^an? ", "", x)) for x in re.findall(VAL, m["s"])]),
        (rf"no {rec} carries it, (?P<s>{VAL}(?:(?:, | or ){VAL})*) one, or one whose (?P<d>{D}) is over the (?P<b>{B}), "
         r"included",
         lambda m: [fresh(ex_in or act.inputs[0])] + [item(ex_in or act.inputs[0], re.sub(r"^an? ", "", x))
                                                      for x in re.findall(VAL, m["s"])]
         + [item(der[m["d"]], f"over the {m['b']}")]),
        (rf"(?:the )?{rec} was destroyed", lambda m: [fresh(next(iter(fills), act.inputs[0]))]),
    ]


def read_case(c: Case, s: str) -> list[list]:
    """The Case cell as groups of alternatives: a world takes one maker from each group."""
    forms = clause_forms(c)
    groups: list[list] = []
    # a field or an input said as a link to its own term entry (`[Task Id] names nothing`: a page that declares the field in a Field entry has
    # the entry's marker where it is said) is read as its words (unit `spec-first: a declaration is said once, first on List, Credential and Task`)
    named = set(c.lx.fields) | set(c.act.inputs)
    s = re.sub(r"\[([A-Za-z ]+)\]", lambda m: m[1].lower() if m[1].lower() in named else m[0], s)
    rest, first = strip_cites(s), True
    while rest:
        sep = re.match(r"(, or |, and |, | and | or )", rest) if not first else None
        if not first and not sep:
            raise Stop(f"a Case clause in no form: {rest!r}")
        is_or = bool(sep and "or" in sep.group(1).split())
        if sep:
            rest = rest[sep.end():]
        for rx, h in forms:
            m = re.match(rx + r"(?=$|,| and | or )", rest, re.I)
            if m:
                makers = h(m)
                if is_or and groups:
                    groups[-1].extend(makers)
                else:
                    groups.append(makers)
                rest = rest[m.end():]
                break
        else:
            raise Stop(f"a Case clause in no form: {rest!r}")
        first = False
    return groups


def worlds(groups: list[list]) -> list[list]:
    out = [[]]
    for g in groups:
        out = [o + [mk] for o in out for mk in g]
    return out


# -- answers and effects, as TypeScript assertions --

def projection_of(w, name: str) -> str:
    """A member's projection from its entry's heading (`[Invalid Expired]` -> expired)."""
    e = re.search(rf"^####? {re.escape(name)}\n(?:(?!#).*\n)*?Projection:\s+(\S+)", w.text, re.M)
    return e[1] if e else name.lower().replace(" ", "-")


def carried_fields(lx, s: str) -> list[str]:
    """`its principal reference, credential id, ..., revocation instant once revoked, revoked by reference and
    revocation reason where [Revoke] stood it in revoked, effective status and session id`: the fields, in order."""
    out = []
    for item in re.split(r",\s*|\s+and\s+", s):
        item = re.sub(r"^(?:its |every |the )", "", item.strip())
        item = re.sub(r"\s+(?:once revoked|where \[[A-Za-z ]+\] stood it in [a-z]+|it carries)$", "", item)
        if item not in lx.fields:
            raise Stop(f"a carried field {item!r} the record does not hold")
        out.append(item)
    return out


def effective(w, t: dict) -> str:
    """Term effective status: expired where the record is lapsed (active, and now no earlier than its expiry
    instant), the stored status otherwise."""
    st = t[w.state]
    return "expired" if st == "active" and t.get("expiry instant") and t["expiry instant"] <= GT.NOW else st


def filter_fields(lx, i: str) -> list[str]:
    """The fields a structured input's Term names (Permissions' `Term filter: ... — a [Filter] naming subject reference,
    action scope and status, any combination of them, ...`), each a field of the record, in the Term's order."""
    m = re.search(r"\ban? \[[A-Za-z ]+\] naming (.+?), any combination\b", lx.terms.get(i, ""))
    fs = [f.strip() for f in re.split(r", | and ", m[1])] if m else []
    return fs if fs and all(f in lx.fields for f in fs) else []


def filter_matched(k, i: str) -> list[dict]:
    """The records a filter the case made (term_filter) matches: each carrying every value it names, none where a value
    is blank (Execution Contract Query 5, as the page's Term filter cites it)."""
    lx, w = k.lx, k.w
    f = w.inputs.get(i)
    by = {T.lower_camel(lx.fields[x]): x for x in filter_fields(lx, i)}
    if not isinstance(f, dict) or any(p not in by for p in f):
        raise Stop(f"no filter on the fields Term {i} names")
    if any(not isinstance(v, str) or GT.normalize(v) == "" for v in f.values()):
        return []
    return [t for t in w.tasks if all(t[by[p]] == v for p, v in f.items())]


def session_answer(k, s: str):
    """Session's answers (unit `build: Session lowers by form`): a union's arms, a carrying member, a bare member,
    and a record or records of named fields, a derived one among them."""
    lx, w, act = k.lx, k.w, k.act
    cam = T.lower_camel
    union = None
    if len(act.answers) == 2 and (m2 := re.match(r"^([a-z]+)\(([a-z ]+)\)$", act.answers[1])) \
            and m2[2] in lx.terms and (m1 := re.match(r"^([a-z]+)\(([a-z_, ]+)\)$", act.answers[0])):
        union = (m1[1], [x.strip() for x in m1[2].split(",")], m2[1],
                 [x.strip() for x in lx.terms[m2[2]].split(" — ")[0].split("|")])
    if union and (m := re.fullmatch(r"\[([^\]]+)\], carrying ((?:\[[A-Za-z ]+\])(?: and \[[A-Za-z ]+\])*)", s)):
        if projection_of(w, m[1]) != union[0] or w.addressed() is None:
            raise Stop(f"[{m[1]}] carrying, not the union's carrying arm or no addressed record")
        val = ", ".join(f"{cam(p)}: me.{cam(p)}" for p in union[1])
        return "right", [f"assert.deepEqual(r.value.answer, {{ tag: {json.dumps(cam(union[0]))}, value: {{ {val} }} }});"]
    if union and (m := re.fullmatch(r"\[([^\]]+)\]", s)) and projection_of(w, m[1]) in union[3]:
        return "right", [f"assert.deepEqual(r.value.answer, {{ tag: {json.dumps(cam(union[2]))}, "
                         f"value: {{ tag: {json.dumps(cam(projection_of(w, m[1])))} }} }});"]
    if (m := re.fullmatch(r"\[([^\]]+)\], the new ([a-z ]+) and the ([a-z ]+)", s)) and len(act.answers) == 1 \
            and act.answers[0].startswith(projection_of(w, m[1]) + "("):
        fs = [m[2], m[3]]
        if any(f not in lx.fields for f in fs):
            raise Stop("a carried field the record does not hold")
        val = ", ".join(f"{cam(lx.fields[f])}: recs[0].{cam(lx.fields[f])}" for f in fs)
        alloc = [f"assert.equal(recs[0].{cam(lx.fields[f])}, inj.allocated{T.camel(f)});" for f in fs]
        return "right", ["assert.equal(recs.length, 1);",
                         f"assert.deepEqual(r.value.answer, {{ tag: {json.dumps(cam(projection_of(w, m[1])))}, value: {{ {val} }} }});"] + alloc
    if len(act.answers) == 1 and s == act.answers[0] and lx.members.get(s) == lx.state:
        # `answers revoked` (Revoke): the bare member, named as the state the call leaves
        return "right", [f"assert.equal(r.value.answer, {json.dumps(s)});"]
    if s == f"no {lx.record}" and act.answers[0] == f"the matching {lx.records}":
        return "right", ["assert.deepEqual(r.value.answer, []);"]

    def shaped(t: dict, idx: int, fs: list[str]) -> str:
        parts = []
        for f in fs:
            if R.never_stored(lx, f):
                parts.append(f"{cam(lx.fields[f])}: {json.dumps(effective(w, t))}")
            else:
                parts.append(f"{cam(lx.fields[f])}: inj.{cam(lx.records)}[{idx}].{cam(lx.fields[f])}")
        return "{ " + ", ".join(parts) + " }"
    if m := re.fullmatch(rf"the matching {re.escape(lx.records)}, each carrying (?P<fs>.+), and no (?P<no>[a-z ]+)", s):
        fs = carried_fields(lx, m["fs"])
        if m["no"] in fs:
            raise Stop("a field both carried and withheld")
        order = re.search(r"in ([a-z ]+) order, earliest first, then by ([a-z ]+) ascending", w.text)
        if not order:
            raise Stop("no order the answer names")
        idx = sorted(range(len(w.tasks)), key=lambda j: (w.tasks[j][order[1]], w.tasks[j][order[2]]))
        return "right", [f"assert.deepEqual(r.value.answer, [{', '.join(shaped(w.tasks[j], j, fs) for j in idx)}]);"]
    if m := re.fullmatch(rf"the {re.escape(lx.record)}, carrying (?P<fs>.+), and no (?P<no>[a-z ]+)", s):
        fs = carried_fields(lx, m["fs"])
        me = w.addressed()
        if me is None or m["no"] in fs:
            raise Stop("the record answered, where none is addressed or a carried field is withheld")
        return "right", [f"assert.deepEqual(r.value.answer, {shaped(me, w.tasks.index(me), fs)});"]
    return None


def read_answer(k: Case, s: str, prev: str | None) -> tuple[str, list[str]]:
    """ANSWERS: the expected outcome ("left:<tag>" or "right") and the assertions on r.value.answer."""
    lx, w = k.lx, k.w
    M = alt(m for m, of in lx.members.items() if of == lx.state)
    s = strip_cites(s)
    if (ra := run_answer(k, s)) is not None:
        return ra
    if (pa := pair_answer(k, s)) is not None:
        return pa
    if (m := re.fullmatch(rf"every {re.escape(lx.record)} for the task, by (?P<f>[a-z ]+), earliest first, two sharing one by "
                          r"recording commit", s)) and m["f"] in lx.fields:
        # Assignment's History For: the records carrying the task, by the field rising, two sharing it in the read's
        # own order (the store's, by recording commit), which a stable sort keeps
        uniq = GT.unique_in_state(lx, w.text)
        inp = next((i for i in k.act.inputs if uniq and i.replace(" ", "_") == lx.fields[uniq[0]]), None)
        if not inp:
            raise Stop("History For's task: no input filling the field")
        idx = sorted((j for j, t in enumerate(w.tasks) if t[uniq[0]] == w.inputs[inp]), key=lambda j: w.tasks[j][m["f"]])
        return "right", [f"assert.deepEqual(r.value.answer, [{', '.join(f'inj.{T.lower_camel(lx.records)}[{j}]' for j in idx)}]);"]
    if (sa := session_answer(k, s)) is not None:
        return sa
    if s in k.act.refuses and s not in k.act.answers and not lx.members.get(s):
        # a refusal of the action's refuses line the page declares no entry for, written bare (Ordering's
        # `invalid-request` for a destination that is no whole number: Execution Contract Input 1, Refusal 1)
        return f"left:{T.lower_camel(s)}", []
    if m := re.fullmatch(r"\[(?P<a>[^\]]+)\] where an active [a-z ]+ matches the pair(?: as the seam leaves it)?, "
                         r"otherwise \[(?P<b>[^\]]+)\]", s):
        # (Permissions String 9, 10: `[Permitted Answer] where an active grant matches the pair as the seam leaves it,
        # otherwise [Denied]`): the arm the world's records choose, by Term matches
        pair = [(i, f) for f in GT.matched_fields(lx) if (i := GT.matched_input(lx, k.act, f))]
        hit = any(GT.active(w, t) and all(t[f] == w.inputs[i] for i, f in pair) for t in w.tasks)
        return read_answer(k, f"[{m['a'] if hit else m['b']}]", prev)
    if m := re.fullmatch(r"\[([^\]]+)\]", s):
        member = m[1].lower().replace(" ", "-")
        # by the action's own signature (Actor Identity's Verify: not-known is an answer of Verify and a refusal of
        # Read Actor; mechanism-unavailable a reason Verify's failed-verification carries and a refusal of Attest)
        shared = any(member in a.answers for a in lx.actions.values() if a is not k.act)
        if shared and member in k.act.refuses and member not in k.act.answers:
            return f"left:{T.lower_camel(member)}", []
        # a bare arm of an answer that also has an arm carrying a reason (Verify's verified, not-known)
        if member in k.act.answers and member not in k.act.refuses and any("(" in a for a in k.act.answers):
            return "right", [f"assert.deepEqual(r.value.answer, {{ tag: {json.dumps(T.lower_camel(member))} }});"]
        for a in k.act.answers:
            ca = re.fullmatch(r"([a-z][a-z-]*)\(([a-z ]+)\)", a)
            vs = GT.seam_value_sets(lx, w.text).get(ca[2]) if ca else None
            if ca and member not in k.act.refuses and (vs := [x.strip() for x in lx.terms.get(ca[2], "").split(" — ")[0]
                                                            .split("|")]) and member in vs:
                return "right", [f"assert.deepEqual(r.value.answer, {{ tag: {json.dumps(T.lower_camel(ca[1]))}, "
                                 f"value: {{ tag: {json.dumps(T.lower_camel(member))} }} }});"]
        if member not in lx.members:
            # an entry whose heading is not its projection (Permissions' [Permitted Answer], projected permitted)
            e = re.search(rf"^####? {re.escape(m[1])}\n(?:(?!#).*\n)*?Projection:\s+(\S+)", w.text, re.M)
            member = e[1] if e else member
        tag = T.lower_camel(member)
        if lx.members.get(member, "action rejection").endswith("rejection"):
            return f"left:{tag}", []
        if (lx.members.get(member) or "").endswith(f"{k.act.name} outcome"):
            # a member of the action's outcome, carrying nothing: the bare value (lower_actions.outcome_type)
            return "right", [f"assert.equal(r.value.answer, {json.dumps(member)});"]
        if len(k.act.answers) > 1:     # a member of a union answer: its tag
            return "right", [f"assert.deepEqual(r.value.answer, {{ tag: {json.dumps(tag)} }});"]
        return "right", [f"assert.equal(r.value.answer, {json.dumps(member)});"]
    if m := re.fullmatch(rf"\[([^\]]+)\], its ((?:{alt(lx.fields)})(?: and (?:{alt(lx.fields)}))*)", s):
        member = m[1].lower().replace(" ", "-")
        if lx.members.get(member) in (None, "action rejection") or w.addressed() is None:
            raise Stop(f"[{m[1]}] with fields, where no answer member of an addressed {lx.record} is")
        fs = re.split(r" and ", m[2])
        val = ", ".join(f"{T.lower_camel(lx.fields[f])}: me.{T.lower_camel(lx.fields[f])}" for f in fs)
        return "right", [f"assert.deepEqual(r.value.answer, {{ tag: {json.dumps(T.lower_camel(member))}, value: {{ {val} }} }});"]
    carried_terms = [t for t in lx.terms if re.search(r"\bits ([a-z ]+?) where it carries one, and its ([a-z ]+?) where it "
                                                         r"carries none\b", lx.terms[t])]
    X = alt(list(lx.fields) + carried_terms)
    if (m := re.fullmatch(rf"\[([^\]]+)\], its ((?:{X})(?:, (?:{X}))*,? and (?:{X}))", s)) and w.addressed() is not None:
        # `[Found], its email, user name, display name and creation instant` (Profile's reads): each field of the
        # addressed record as the record holds it, and a Term read off two fields (display name: the user name where
        # one is held, else the email)
        member = m[1].lower().replace(" ", "-")
        parts = []
        for f in re.split(r",? and |, ", m[2]):
            if f in lx.fields:
                pc = T.lower_camel(lx.fields[f])
                parts.append(f"{pc}: me.{pc}")
            else:
                a, b = re.search(r"\bits ([a-z ]+?) where it carries one, and its ([a-z ]+?) where it carries none\b",
                                 lx.terms[f]).groups()
                ac, bc = T.lower_camel(lx.fields[a]), T.lower_camel(lx.fields[b])
                parts.append(f'{T.lower_camel(f)}: me.{ac}.tag === "given" ? me.{ac}.value : me.{bc}')
        return "right", [f"assert.deepEqual(r.value.answer, {{ tag: {json.dumps(T.lower_camel(member))}, "
                         f"value: {{ {', '.join(parts)} }} }});"]
    if (m := re.fullmatch(rf"\[([^\]]+)\], the ({alt(k.act.inputs)})", s)) and \
            any(a.startswith(m[1].lower().replace(" ", "-") + "(") for a in k.act.answers):
        # `[Destroyed], the actor id` (Profile's Destroy): the member carrying the input the call carries
        member, i = m[1].lower().replace(" ", "-"), m[2]
        return "right", [f"assert.deepEqual(r.value.answer, {{ tag: {json.dumps(T.lower_camel(member))}, "
                         f"value: {{ {T.lower_camel(i)}: {json.dumps(w.inputs[i])} }} }});"]
    if m := re.fullmatch(rf"\[([^\]]+)\], carrying the ((?:{alt(lx.fields)})(?: and the (?:{alt(lx.fields)}))*) "
                         rf"the {re.escape(lx.record)} carries", s):
        # `answers appended(event_id, sequence_number)`: the member, carrying fields of the record the call leaves
        member = m[1].lower().replace(" ", "-")
        if lx.members.get(member) != f"the {k.act.name} answer":
            raise Stop(f"[{m[1]}] carrying fields, where it is no member of the {k.act.name} answer")
        val = ", ".join(f"{T.lower_camel(lx.fields[f])}: recs[0].{T.lower_camel(lx.fields[f])}" for f in m[2].split(" and the "))
        return "right", ["assert.equal(recs.length, 1);",
                         f"assert.deepEqual(r.value.answer, {{ tag: {json.dumps(T.lower_camel(member))}, value: {{ {val} }} }});"]
    if s == "ok":
        return "right", ['assert.equal(r.value.answer, "ok");']
    for o, (kk, fs) in T.other_records(lx).items():
        kc = T.lower_camel(lx.fields[kk])
        if s == f"the new {kk}" and k.act.answers in ([kk], [lx.fields[kk]]):
            # Mint Actor Id: the key the host allocated, which no record of its own carried
            return "right", [f"assert.equal(r.value.answer, inj.allocated{kc[0].upper() + kc[1:]});",
                             f"assert.ok(!inj.{T.lower_camel(o)}s.some((x: any) => x.{kc} === r.value.answer));"]
        if s == f"the {o.lower()}'s {kk}" and k.act.answers == [o.lower()]:
            return "right", [f"assert.equal(r.value.answer.{kc}, {json.dumps(w.inputs[kk])});"]
    if s in (f"a new {lx.record} id", f"the new {w.key}"):
        return "right", [f'assert.equal(r.value.answer, inj.allocated{T.camel(lx.record)}Id);',
                         f'assert.ok(!inj.{lx.record}s.some((t: any) => t.{T.lower_camel(lx.fields[w.key])} === r.value.answer));']
    if s == w.key and k.that is None and k.act.answers == [w.key]:
        # `answers grant id`, no record matched: the key the host allocates to the record the call leaves
        return "right", [f'assert.equal(r.value.answer, inj.allocated{T.camel(lx.record)}Id);',
                         f'assert.ok(!inj.{lx.record}s.some((t: any) => t.{T.lower_camel(lx.fields[w.key])} === r.value.answer));']
    if s == "none" and "none" in k.act.answers:
        return "right", ['assert.deepEqual(r.value.answer, { tag: "none" });']
    if s == f"every {lx.record}, with its stored fields":
        # Execution Contract Read 5's default order, as the lowering reads it: the instant every record is stamped
        # with at its creation, then the key; the first record stamped later, so the order is not the key's alone
        inst = next((p for p in T.required_fields(w.text, lx.record) if "instant" in p), None)
        if inst is None or not w.key:
            raise Stop("every record in Read 5's order, with no stamped instant or no key")
        w.tasks[0][inst] = GT.T1
        want = sorted(w.tasks, key=lambda t: (t[inst], t[w.key]))
        return "right", [f"assert.deepEqual(r.value.answer, [{', '.join(w.ts_record(t) for t in want)}]);"]
    if s == f"the {w.key} of that {lx.record}":
        s = f"that {lx.record}'s {w.key}"
    if s == f"that {lx.record}, with its stored fields":
        s = f"that {lx.record}"
    if s == f"that {lx.record}'s {w.key}":
        if k.that is None:
            raise Stop(f"`that {lx.record}` with no {lx.record} named by the Case")
        return "right", [f"assert.equal(r.value.answer, {json.dumps(k.that[w.key])});"]
    if s == f"that {lx.record}" and len(k.act.answers) > 1 and k.act.answers[0] == lx.record:
        # `answers <record> | none`: the record found, whole, under its member's tag
        if k.that is None:
            raise Stop(f"`that {lx.record}` with no {lx.record} named by the Case")
        return "right", [f"assert.deepEqual(r.value.answer, {{ tag: {json.dumps(T.lower_camel(lx.record))}, "
                         f"value: {w.ts_record(k.that)} }});"]
    if s in (f"the {lx.records} of that {k.w.supplied.get(next(iter(k.w.supplied), ''), '')} the query matches, ascending",
             "empty sequence"):
        # a query's answer: the records the Case made match, by the range's field, rising (Invariant 5.2)
        exp = getattr(k, "expected", None)
        if exp is None:
            raise Stop(f"{s!r} with no matching records named by the Case")
        if s == "empty sequence" and exp:
            raise Stop("an empty sequence where the Case made records match")
        return "right", [f"assert.deepEqual(r.value.answer, [{', '.join(w.ts_record(x) for x in exp)}]);"]
    if s == "the call's answer":
        return "right", []
    if s == "its stored fields" and k.act.answers == [lx.record] and w.addressed() is not None:
        # `[Status Of] ... its stored fields` (Notification): the addressed record, whole
        return "right", [f"assert.deepEqual(r.value.answer, {w.ts_record(w.addressed())});"]
    if s in k.act.refuses and s in lx.members:
        # a refusal named bare (`not-known`, Notification's Status Of)
        return f"left:{T.lower_camel(s)}", []
    vlist = re.match(r"the \[([^\]]+)\] values of every\b", lx.terms.get(k.act.answers[0], "") if k.act.answers else "")
    if vlist and s == "empty list":
        return "right", ["assert.deepEqual(r.value.answer, []);"]
    if vlist and s == "their ids, in Execution Contract Read 5's order":
        # Pending For: the key of each record carrying the call's value in the first state, by Read 5's default order
        # (the instant every record is stamped with at its creation, then the key); the first record stamped later,
        # so the order is not the key's alone
        i = k.act.inputs[0]
        lf = next(f for f in lx.fields if lx.fields[f] == i.replace(" ", "_"))
        inst = next((p for p in T.required_fields(w.text, lx.record) if "instant" in p), None)
        first = next(m for m, of in lx.members.items() if of == lx.state)
        if inst is None or not w.key or vlist[1].lower() != w.key:
            raise Stop("a list of keys in Read 5's order, with no stamped instant or no key")
        mine = [t for t in w.tasks if t[lf] == w.inputs[i] and t[w.state] == first]
        if len(mine) < 2:
            raise Stop("a list of keys in an order, with fewer than two records to order")
        mine[0][inst] = GT.T1
        want = [t[w.key] for t in sorted(mine, key=lambda t: (t[inst], t[w.key]))]
        if want == sorted(want):
            raise Stop("Read 5's order the same as the key's alone")
        return "right", [f"assert.deepEqual(r.value.answer, {json.dumps(want)});"]
    if (m := re.fullmatch(rf"the matching {re.escape(lx.records)}, each with its stored fields, in (?P<f>[a-z ]+) order", s)) \
            and len(k.act.inputs) == 1 and filter_fields(lx, k.act.inputs[0]):
        # Permissions' Read row (Operation 26, 27, 40): the records the filter matches, each whole, in the order the
        # page's rule names, its first key the one the cell names and each later one breaking the last's ties
        o = re.search(rf"MUST answer the matching {re.escape(lx.records)} in {re.escape(m['f'])} order, earliest first"
                      r"((?:, then by [a-z ]+? ascending)+)", w.text)
        keys = [m["f"]] + (re.findall(r", then by ([a-z ]+?) ascending", o[1]) if o else [])
        if not o or any(f not in lx.fields for f in keys):
            raise Stop(f"no rule orders the matching {lx.records} by {m['f']}, then by fields of the {lx.record}")
        want = sorted(filter_matched(k, k.act.inputs[0]), key=lambda t: tuple(t[f] for f in keys))
        if not want:
            raise Stop("the filter matches no record in the world")
        return "right", [f"assert.deepEqual(r.value.answer, [{', '.join(w.ts_record(t) for t in want)}]);"]
    if s == "an empty answer, never a refusal":
        return "right", ["assert.deepEqual(r.value.answer, []);"]
    if s == f"the {lx.record}, with its stored fields":
        return "right", [f"assert.deepEqual(r.value.answer, {w.ts_record(w.addressed())});"]
    if s == f"no {lx.record}s":
        return "right", ["assert.deepEqual(r.value.answer, []);"]
    if w.key and s == f"no {w.key}s":
        # `no task ids` (Task Operation 51, 59): Delete List Tasks' empty answer
        return "right", ["assert.deepEqual(r.value.answer, []);"]
    if w.key and (m := re.fullmatch(rf"the {re.escape(w.key)}s of the list's {re.escape(lx.records)}, the "
                                    rf"(?P<q>[a-z]+) ones included", s)):
        # `the task ids of the list's tasks, the removed ones included` (Task Operation 50, 51): every record of the
        # list, in Operation 51's order, by addition instant and then the key; witnesses: one record of the list made
        # so (Term removed), and the last added first, so the order is the addition instant's and not the key's
        f = next((x.group(1) for t, d in lx.terms.items() if t == m["q"]
                  and (x := re.match(rf"of an? {re.escape(lx.record)}, carrying an? ([a-z ]+?)(?:;|$)", d))), None)
        mine = [t for t in w.tasks if t[w.group_field] == k.group()]
        if f not in lx.fields or len(mine) < 2:
            raise Stop(f"`the {m['q']} ones included` with no Term {m['q']} naming a field, or one record of the list")
        mine[0][f] = GT.T1 if "instant" in f else f"a {f}"
        mine[-1]["addition instant"] = iso(at(GT.T0) - timedelta(days=1))
        want = sorted(mine, key=lambda t: (t["addition instant"], t[w.key]))
        return "right", [f"assert.deepEqual(r.value.answer, {json.dumps([t[w.key] for t in want])});"]
    if s == f"the {lx.record} is left out":
        if k.that is None:
            raise Stop(f"`the {lx.record} is left out` with no {lx.record} named by the Case")
        kf = T.lower_camel(lx.fields[w.key])
        return "right", [f"assert.ok(!r.value.answer.some((t: any) => t.{kf} === {json.dumps(k.that[w.key])}));"]
    if re.fullmatch(rf"the list's active set, each {re.escape(lx.record)} with the fields Operation \d+ names"
                    r"(?:, earliest added first)?", s):
        # Task's Read Active row (Operation 93, 95, 98): the records of the list in Term active set, each whole, by
        # addition instant and then the key, as the window read's answer above is ordered
        want = [t for t in w.tasks if t[w.group_field] == k.group() and GT.active(w, t)]
        if not want:
            raise Stop("the list's active set holds no record in the world")
        want.sort(key=lambda t: (t["addition instant"], t[w.key]))
        return "right", [f"assert.deepEqual(r.value.answer, [{', '.join(w.ts_record(t) for t in want)}]);"]
    if s.startswith("as above, the window the default window") and prev:
        return read_answer(k, prev, None)
    if m := re.fullmatch(rf"the list's (?P<a>{M}) {lx.record}s and its (?P<b>{M}) {lx.record}s inside the window, "
                         rf"(?:with their stored fields|each with the fields Operation \d+ names)(?:, earliest added first)?", s):
        # (`each with the fields Operation 29 names`, Task since bc38febb: the same answer, its fields the rule's)
        # `, earliest added first` (Operation 85): the order the answer is checked in below, addition instant then key
        start = k.window_start()
        f = "completion instant"
        mine = [t for t in w.tasks if t[w.group_field] == k.group()]
        if not any(t[w.state] == m["b"] for t in mine):     # a witness for the part the answer names
            t = mine[-1]
            t[w.state] = m["b"]
            for p in GT.member_required(w.text, lx.record, m["b"]):
                t[p] = GT.T1 if "instant" in p else f"a {p}"
            if at(t[f]) < start:
                raise Stop("the witness done task falls before the window start")
        want = [t for t in mine if t[w.state] == m["a"] or (t[w.state] == m["b"] and at(t[f]) >= start)]
        want.sort(key=lambda t: (t["addition instant"], t[w.key]))
        return "right", [f"assert.deepEqual(r.value.answer, [{', '.join(w.ts_record(t) for t in want)}]);"]
    raise Stop(f"an Answer in no form: {s!r}")


def per_noun_effects(k: Case) -> list:
    """Effects on a field the owner keeps one for each <noun> (lower_types.per_rows; Event Log's next sequence
    number of a stream), where the call's <noun> is a value the app supplies at the seam: the record lands
    carrying the supplied value and that <noun>'s field, which rises, and no other <noun>'s does."""
    lx, w = k.lx, k.w
    out = []
    for (owner, noun), flds in T.per_rows(lx).items():
        sup_t = next((st for st, f in w.supplied.items() if f == noun), None)
        if sup_t is None:
            continue
        tag = T.lower_camel(f"{owner} {noun}")
        rows = f"inj.{tag}s"
        nf = T.lower_camel(lx.fields[noun])
        sv = f"inj.{T.lower_camel(sup_t)}"
        for x in flds:
            m = re.search(rf"MUST begin the {re.escape(x)} of EVERY {re.escape(noun)} at (\w+)", w.text)
            if not m or m[1] not in NUMBERS:
                continue
            xf = T.lower_camel(lx.fields[x])
            # the record's field the per-noun field's value is (resolve.py: the field its Term names)
            names = next((f for f in lx.fields if f not in (x, noun) and f in lx.terms.get(x, "")
                          and f != lx.record), None)
            if names is None:
                continue
            rf_ = T.lower_camel(lx.fields[names])
            cur = (f"({rows}.find((x: any) => JSON.stringify(x.{nf}) === JSON.stringify({sv}))?.{xf} "
                   f"?? {NUMBERS[m[1]]})")
            mine = f"ws.filter((x: any) => x.tag === {json.dumps(tag)}).map((x: any) => x.value)"
            out += [
                (rf"one {re.escape(lx.record)} lands carrying the {re.escape(sup_t)} and that {re.escape(noun)}'s "
                 rf"{re.escape(x)}",
                 lambda m, cur=cur, rf_=rf_: [
                     "assert.equal(recs.length, 1);",
                     f"assert.equal(recs[0].{T.lower_camel(lx.fields[w.key])}, inj.allocated{T.camel(lx.record)}Id);",
                     f"assert.deepEqual(recs[0].{nf}, {sv});",
                     f"assert.equal(recs[0].{rf_}, {cur});"]),
                (r"which rises", lambda m, cur=cur, mine=mine, xf=xf: [
                    f"assert.equal({mine}.length, 1);",
                    f"assert.ok({mine}[0].{xf} > {cur});"]),
                (rf"no other {re.escape(noun)}'s does", lambda m, mine=mine: [
                    f"assert.ok({mine}.every((x: any) => JSON.stringify(x.{nf}) === JSON.stringify({sv})));"]),
                (rf"no field of the landed {re.escape(lx.record)} changes afterward", lambda m: [
                    "// afterward is a later call's: the Checks over call sequences hold it, one call cannot"]),
            ]
    return out


_LAST_EFFECT: list[str] = [""]


def session_effect(k, s: str) -> list[str] | None:
    """Session's effect cells (unit `build: Session lowers by form`): the record Issue lands, and the sweep's records."""
    lx, w, act = k.lx, k.w, k.act
    cf = lambda p: T.lower_camel(lx.fields[p])  # noqa: E731
    M = alt(m for m, of in lx.members.items() if of == lx.state)

    def inp_of(f):
        # the input that fills a field: its own name, or its projection's words (`principal_ref`, `principal ref`)
        return next((i for i in act.inputs if i == f or i == lx.fields[f].replace("_", " ")), None)
    if m := re.fullmatch(rf"one (?:record|{re.escape(lx.record)}) lands in \[(?P<m>{M})\] carrying the (?P<k>[a-z ]+) of the "
                         r"[a-z ]+ the host allocated, the (?P<a>[a-z ]+) the host allocated, the (?P<c>[a-z ]+) and both "
                         r"references, (?P<s1>[a-z ]+) and (?P<s2>[a-z ]+) stamped", s, re.I):
        dur = next((i for i in act.inputs if w.is_int(i)), None)
        if dur is None or m["k"] not in lx.fields or m["a"] not in lx.fields:
            raise Stop("Issue's landing record in no form")
        secs = w.inputs[dur] if isinstance(w.inputs[dur], int) else 43200   # Term default session duration
        end = (at(GT.NOW) + timedelta(seconds=secs)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
        refs = [f for f in lx.fields if f.endswith(" reference") and inp_of(f)]
        out = ["assert.equal(recs.length, 1);",
               f'assert.deepEqual(recs[0].{cf(w.state)}, {{ tag: {json.dumps(m["m"].lower())} }});',
               f"assert.equal(recs[0].{cf(m['k'])}, inj.allocated{T.camel(m['k'])});",
               f"assert.equal(recs[0].{cf(m['a'])}, inj.allocated{T.camel(m['a'])});",
               f"assert.equal(recs[0].{cf(m['c'])}, {json.dumps(w.inputs[inp_of(m['c'])])});"]
        out += [f"assert.equal(recs[0].{cf(f)}, {json.dumps(w.inputs[inp_of(f)])});" for f in refs]
        out += [f"assert.equal(recs[0].{cf(m['s1'])}, inj.now);",
                f"assert.equal(recs[0].{cf(m['s2'])}, {json.dumps(end)});"]
        return out
    if m := re.fullmatch(rf"each such {re.escape(lx.record)} stands in \[(?P<m>{M})\], carrying now as its "
                         r"(?P<f>[a-z ]+) and no (?P<g>[a-z ]+) or (?P<h>[a-z ]+)(?P<j>, and one [a-z ]+ record is "
                         rf"appended for each)?; every other {re.escape(lx.record)} is left as it is", s, re.I):
        i = next((x for x in act.inputs if x in lx.fields), None)
        frm = next((x for x, of in lx.members.items() if of == lx.state and x != m["m"].lower()), None)
        hit = [t for t in w.tasks if t[i] == w.inputs[i] and t[w.state] == frm]
        # (Invitation's `stand in revoked EVERY pending invitation that carries the context AND reads live`: the set
        # read in a window, by its Term)
        wm = re.search(rf"^Operation [\d.]+: \[{re.escape(act.name)}\] MUST stand in {re.escape(m['m'].lower())} EVERY "
                       rf"{re.escape(frm)} {re.escape(lx.record)} that carries the {re.escape(i)} AND reads ([a-z]+)\.$",
                       w.text, re.M)
        if wm:
            if wm.group(1) not in w.window_fields:
                raise Stop(f"Term {wm.group(1)}: no window reading the generator reads")
            hit = [t for t in hit if GT.reads_window(w, t, wm.group(1))]
        kp = w.key or w.keys[0]
        keys = sorted(t[kp] for t in hit)
        kf = cf(kp)
        out = [f"assert.deepEqual(recs.map((x: any) => x.{kf}).sort(), {json.dumps(keys)});",
               f'assert.ok(recs.every((x: any) => x.{cf(w.state)}.tag === {json.dumps(m["m"].lower())}));',
               f'assert.ok(recs.every((x: any) => JSON.stringify(x.{cf(m["f"])}) === JSON.stringify({{ tag: "given", value: inj.now }})));',
               f'assert.ok(recs.every((x: any) => x.{cf(m["g"])}.tag === "none" && x.{cf(m["h"])}.tag === "none"));']
        if m["j"]:
            # one journal record for each record stood, holding it as the call leaves it
            ev = T.lower_camel(lx.record)
            out.append(f"assert.deepEqual(appends.map((e: any) => e.value.{ev}.{kf}).sort(), {json.dumps(keys)});")
        return out
    return None


def appended_in_order(k: Case) -> list[str]:
    """The journal records a take out over a set appends, one per record taken, in order of addition instant and then
    the key (Task Operation 53): the list's records as the world now holds them, sorted so."""
    w, lx = k.w, k.lx
    mine = [t for t in w.tasks if t[w.group_field] == k.group()]
    want = [t[w.key] for t in sorted(mine, key=lambda t: (t["addition instant"], t[w.key]))]
    if len(want) < 2 or want == sorted(want):
        raise Stop("the appends' order the same as the key's alone: no witness added out of key order")
    ev, kf = T.lower_camel(lx.record), T.lower_camel(lx.fields[w.key])
    return [f"assert.deepEqual(appends.map((e: any) => e.value.{ev}.{kf}), {json.dumps(want)});"]


def read_effect(k: Case, s: str) -> list[str]:
    """EFFECTS: assertions on the writes (ws: every write; recs, appends, outs: by tag)."""
    st = strip_cites(s)
    if (m := re.fullmatch(r"as above, carrying the ([a-z ]+)", st)) and derived_effects(k):
        # `as above, carrying the trimmed user name` (Profile, Create): the row above's effects, its clause that the
        # field the value fills holds none taken out, and the value carried
        tr = GT.trimmed_terms(k.lx)
        f = tr.get(m[1]) or re.sub(r"^normalized ", "", m[1])
        base = re.sub(rf",? and no {re.escape(f)}\b", "", strip_cites(_LAST_EFFECT[0]))
        return read_effect(k, f"{base}, {st}")
    if strip_cites(s).startswith("as above"):
        # `as above — a lapse is not a stored terminal`: the row above's effects, the words after the dash its reason
        s = _LAST_EFFECT[0]
    _LAST_EFFECT[0] = s
    if (se := session_effect(k, strip_cites(s))) is not None:
        return se
    lx, w = k.lx, k.w
    F = alt(lx.fields)
    M = alt(m for m, of in lx.members.items() if of == lx.state)
    cf = lambda p: T.lower_camel(lx.fields[p])  # noqa: E731
    kf = cf(w.key) if w.key else None
    sf = cf(w.state) if w.state else "state"
    me = w.addressed()
    out, named = [], []
    rest, first = strip_cites(s), True
    rec_of_me = f"recs.find((x: any) => x.{kf} === {json.dumps(me[w.key]) if me else 'undefined'})" if w.key else None

    def stamped(n: int) -> list[str]:
        # `three fields stamped` (Session's Revoke): the optional fields the call sets, now for an instant and the
        # input the field is named for otherwise (`revoked by reference` from `revoked by ref`, `revocation reason`
        # from `reason`)
        out = [f"assert.ok({rec_of_me});"]
        fs = [f for f in lx.fields if me is not None and me.get(f) is None and f not in T.required_fields(w.text, lx.record)
              and not R.never_stored(lx, f)]
        if len(fs) != n:
            raise Stop(f"{n} fields stamped, where {len(fs)} optional fields stand empty: {fs}")
        for f in fs:
            if f.endswith(" instant"):
                out.append(f'assert.deepEqual({rec_of_me}.{cf(f)}, {{ tag: "given", value: inj.now }});')
                continue
            i = next((x for x in k.act.inputs if f.startswith(x.split()[0]) or f.endswith(x)), None)
            if i is None:
                raise Stop(f"no input fills {f}")
            out.append(f'assert.deepEqual({rec_of_me}.{cf(f)}, {{ tag: "given", value: {json.dumps(w.inputs[i])} }});')
        return out
    while rest:
        if not first:
            sep = re.match(r"(, and |, |; | and )", rest)
            if not sep:
                raise Stop(f"an Effect clause in no form: {rest!r}")
            rest = rest[sep.end():]
        first = False
        pats = [
            # `none — the call reads`: none, the words after the dash its reason, asserting nothing more
            *derived_effects(k),
            *run_effects(k),
            (r"none(?: — [^,;]+)?", lambda m: ["assert.deepEqual(ws, []);"]),
            (r"no write", lambda m: ["assert.equal(recs.length + outs.length, 0);"]),
            (r"nothing written", lambda m: ["assert.deepEqual(ws, []);"]),
            (r"(?P<n>[a-z]+) fields stamped", lambda m: stamped(int({"two": 2, "three": 3, "four": 4}[m["n"]]))),
            *per_noun_effects(k),
            *assignment_effects(k, me, rec_of_me),
            *pair_effects(k),
            (rf"no {lx.record} events record", lambda m: ["assert.equal(appends.length, 0);"]),
            (rf"one {lx.record} events record (?:is )?appended for each, earliest added first",
             # Task's Delete List Tasks row (Operation 53, Final Critique 30): one record for each taken out, in
             # Operation 51's order, by addition instant and then the key; the answer's witness (the last added first)
             # makes it differ from the key's order
             lambda m: appended_in_order(k)),
            (rf"one {lx.record} events record (?:is )?appended for each",
             lambda m: ["assert.equal(appends.length, outs.length);"]),
            (rf"one {lx.record} events record (?:is )?appended", lambda m: ["assert.equal(appends.length, 1);"]),
            (rf"one {lx.record} lands in \[(?P<m>{M})\]",
             lambda m: ["assert.equal(recs.length, 1);",
                        f'assert.deepEqual(recs[0].{sf}, {{ tag: {json.dumps(m["m"].lower())} }});',
                        f"assert.equal(recs[0].{kf}, inj.allocated{T.camel(lx.record)}Id);"]),
            (rf"one {lx.record} lands — [^,;]+",
             # `one notification lands — the payload is the caller's business` (Notification, Create): the words after
             # the dash its reason
             lambda m: ["assert.equal(recs.length, 1);",
                        f"assert.equal(recs[0].{kf}, inj.allocated{T.camel(lx.record)}Id);"]
             + [f"assert.equal(recs[0].{cf(f)}, {json.dumps(w.inputs[i])});" for f in lx.fields
                if f not in lx.field_of and (i := next((x for x in k.act.inputs if x.replace(" ", "_") == lx.fields[f]),
                                                       None))]),
            (r"holding the (?P<f>[a-z ]+) as the call carries it(?: — [^,;]+)?",
             # `one notification lands, holding the payload as the call carries it — the payload is the caller's
             # business` (Notification, Create, at 717b3999): the field as the call carried it, the dash its reason
             lambda m: [f"assert.equal(recs[0].{cf(m['f'])}, {json.dumps(w.inputs[i])});"
                        for i in [next((x for x in k.act.inputs if x == m["f"]
                                        or x.replace(" ", "_") == lx.fields.get(m["f"])), None)] if i is not None]
             if m["f"] in lx.fields else None),
            (rf"one {lx.record} lands(?: in \[(?P<s>[A-Z][a-z]+)\](?=,| and|$))?",
             # `lands in [Attested]` where the page keeps no state field: [Attested] is its one stable state
             lambda m: ["assert.equal(recs.length, 1);",
                        f"assert.equal(recs[0].{kf}, inj.allocated{T.camel(lx.record)}Id);"]
             + [f"assert.equal(recs[0].{cf(f)}, {json.dumps(w.inputs[i])});" for f in lx.fields
                if f not in lx.field_of and (i := next((x for x in k.act.inputs if x.replace(" ", "_") == lx.fields[f]
                                                        and x != f), None))]
             + [f"assert.equal(recs[0].{cf(f)}, inj.{cf(f)});" for f in getattr(w, "seam_text", {})]),
            (r"no field of it changes afterward",
             lambda m: ["// no field of it changes afterward: an invariant over later calls (Invariant 1.1), the "
                        "Checks' and the store's, no assertion on this call"]),
            *[(rf"one {re.escape(o.lower())} lands, carrying the {re.escape(kk)}",
               lambda m, o=o, kk=kk: [f'const others = ws.filter((x: any) => x.tag === {json.dumps(T.lower_camel(o))});',
                                      "assert.equal(others.length, 1);",
                                      f"assert.equal(others[0].value.{T.lower_camel(lx.fields[kk])}, "
                                      f"inj.allocated{T.camel(lx.fields[kk].replace('_', ' '))});"])
              for o, (kk, fs) in T.other_records(lx).items()],
            (rf"carrying the (?P<f>{F})(?: and the (?P<g>{F}))?",
             lambda m: [f"assert.equal(recs[0].{cf(x)}, {json.dumps(w.inputs[x])});" for x in (m["f"], m["g"]) if x]),
            (rf"the {lx.record}'s (?P<f>{F}) becomes the (?P=f) given", lambda m: named.append(m["f"]) or
             [f"assert.ok({rec_of_me});", f"assert.equal({rec_of_me}.{cf(m['f'])}, {json.dumps(w.inputs[m['f']])});"]),
            (rf"the {re.escape(lx.record)} (?:keeps its state and|stands in its state with) every other field",
             # Task Operation 20 and 74 (Delete, Restore): only the field the cell stamps or takes off changes
             lambda m: [f"assert.ok({rec_of_me});", f"assert.deepEqual(changed(me, {rec_of_me}), "
                        f"{json.dumps(sorted(cf(x) for x in re.findall(rf'({F}) (?:stamped|gone)', s)))});"]),
            (rf"its (?P<f>{F}) (?:stands|the same)",
             lambda m: [f"assert.deepEqual({rec_of_me}.{cf(m['f'])}, me.{cf(m['f'])});"]),
            (rf"its (?P<f>{F})(?: and (?P<g>{F}))? stays?",
             lambda m: [f"assert.deepEqual({rec_of_me}.{cf(x)}, me.{cf(x)});" for x in (m["f"], m["g"]) if x]),
            (rf"the {lx.record} has ended", lambda m: [f"assert.deepEqual(outs, [{json.dumps(me[w.key]) if me else 'undefined'}]);"]),
            (rf"(?P<f>{F})(?: and (?P<g>{F}))? changes?", lambda m: named.extend(x for x in (m["f"], m["g"]) if x) or
             [f"assert.ok({rec_of_me});"] + [f"assert.ok(changed(me, {rec_of_me}).includes({json.dumps(cf(x))}));"
                                             for x in (m["f"], m["g"]) if x]),
            (r"no other field", lambda m: [f"assert.deepEqual(changed(me, {rec_of_me}), "
                                           f"{json.dumps(sorted(cf(x) for x in named))});"]),
            (rf"not the (?P<f>{F})", lambda m: [f"assert.deepEqual({rec_of_me}.{cf(m['f'])}, me.{cf(m['f'])});"]),
            (r"no field changes", lambda m: [f"assert.ok(!{rec_of_me} || changed(me, {rec_of_me}).length === 0);"]),
            # Task's Move rows (Operation 91, 92): the record carries the field of the call's input, the new one;
            # `still done`, its state as it stood; the named fields, and every instant, as they stood
            (rf"the {re.escape(lx.record)} carries the new (?P<f>{F})",
             lambda m: named.append(m["f"]) or [f"assert.ok({rec_of_me});",
                                                f"assert.equal({rec_of_me}.{cf(m['f'])}, {json.dumps(w.inputs[m['f']])});"]),
            (rf"still (?P<m>{M})",
             lambda m: [f'assert.deepEqual({rec_of_me}.{sf}, {{ tag: {json.dumps(m["m"].lower())} }});',
                        f"assert.deepEqual({rec_of_me}.{sf}, me.{sf});"]),
            (rf"its (?P<fs>(?:{F})(?:, (?:{F}))*,? and (?:{F})) as they were",
             lambda m: [f"assert.deepEqual({rec_of_me}.{cf(x)}, me.{cf(x)});" for x in re.split(r",? and |, ", m["fs"])]),
            (rf"its (?P<fs>(?:{F}|state)(?:, (?:{F}|state))*),? and every instant stand",
             lambda m: [f"assert.deepEqual({rec_of_me}.{cf(x) if x != 'state' else sf}, me.{cf(x) if x != 'state' else sf});"
                        for x in re.split(r",? and |, ", m["fs"])]
             + [f"assert.deepEqual({rec_of_me}.{cf(x)}, me.{cf(x)});" for x in lx.fields if x.endswith(" instant")]),
            # `the new task carries the normalized note` (Task's Add row, Operation 77): the new record holds the input,
            # normalized, in the field of its name
            (rf"the new {re.escape(lx.record)} carries the normalized (?P<i>{alt(i for i in k.act.inputs if i in lx.fields)})",
             lambda m: ["assert.equal(recs.length, 1);",
                        f"assert.deepEqual(recs[0].{cf(m['i'])}, "
                        + json.dumps({"tag": "given", "value": GT.normalize(w.inputs[m["i"]])}) + ");"]),
            # `no field changes but the note, which takes the normalized new note` (Task's Edit row, Operation 80):
            # the one field the call may change, holding the input normalized, none where that is blank
            (rf"no field changes but the (?P<f>{F}), which takes the normalized (?P<i>{alt(k.act.inputs)})",
             lambda m: [f"assert.ok({rec_of_me});",
                        f"assert.ok(changed(me, {rec_of_me}).every((x: string) => x === {json.dumps(cf(m['f']))}));",
                        f"assert.deepEqual({rec_of_me}.{cf(m['f'])}, "
                        + json.dumps({"tag": "none"} if GT.normalize(w.inputs.get(m["i"]) or "") == ""
                                     else {"tag": "given", "value": GT.normalize(w.inputs[m["i"]])}) + ");"]),
            (rf"(?P<fs>(?:{F})(?:, (?:{F}))+,? and (?:{F})) change",
             # `description, note and last edit instant change` (Task's Edit row): each named field changes
             lambda m: named.extend(re.split(r",? and |, ", m["fs"])) or [f"assert.ok({rec_of_me});"]
             + [f"assert.ok(changed(me, {rec_of_me}).includes({json.dumps(cf(x))}));"
                for x in re.split(r",? and |, ", m["fs"])]),
            (rf"\[(?P<a>{M})\] → \[(?P<b>{M})\]",
             lambda m: [f'assert.deepEqual(me.{sf}, {{ tag: {json.dumps(m["a"].lower())} }});',
                        f'assert.deepEqual({rec_of_me}.{sf}, {{ tag: {json.dumps(m["b"].lower())} }});']),
            (rf"(?P<f>{F}) stamped",
             lambda m: [f'assert.deepEqual({rec_of_me}.{cf(m["f"])}, {{ tag: "given", value: inj.now }});']),
            (rf"(?P<f>{F}) saved",
             lambda m: [f'assert.deepEqual({rec_of_me}.{cf(m["f"])}, '
                        f'{{ tag: "given", value: {json.dumps(w.inputs[m["f"]])} }});']),
            (rf"(?P<f>{F})(?: and (?P<g>{F}))? gone",
             # Task Operation 66 (Reopen): each field left blank, the record's optional empty
             lambda m: [f'assert.deepEqual({rec_of_me}.{cf(x)}, {{ tag: "none" }});' for x in (m["f"], m["g"]) if x]),
            (rf"the (?P<fs>(?:{F})(?:, (?:{F}))*,? and (?:{F})) stand",
             # Task Operation 67 (Reopen): the named fields as they stood
             lambda m: [f"assert.deepEqual({rec_of_me}.{cf(x)}, me.{cf(x)});"
                        for x in re.split(r",? and |, ", m["fs"])]),
            (rf"the first (?P<f>{F}) stands",
             lambda m: [f"assert.ok(!{rec_of_me} || JSON.stringify({rec_of_me}.{cf(m['f'])}) === "
                        f"JSON.stringify(me.{cf(m['f'])}));"]),
            (rf"the (?P<f>{F}) stands", lambda m: [f"assert.deepEqual({rec_of_me}.{cf(m['f'])}, me.{cf(m['f'])});"]),
            (rf"(?:its|each) {re.escape(w.key or '(?!)')} (?:is )?not reused",
             lambda m: [f"// {w.key} not reused: the host's, which allocates it (Identity 5); no service assertion"]),
            (rf"every {lx.record} of the list leaves",
             lambda m: [f"assert.deepEqual([...outs].sort(), "
                        f"{json.dumps(sorted(t[w.key] for t in w.tasks if t[w.group_field] == k.group()))});"]),
            (rf"the {lx.record} leaves", lambda m: [f"assert.deepEqual(outs, [{json.dumps(me[w.key])}]);"]),
            # `the description and last edit instant change only where the normalized new description differs` (Task's
            # Edit row, Final Critique 31; Operation 12, 13): each named field changes where the input, normalized,
            # differs from the field it is new for, and stands where it does not
            (rf"the (?P<fs>(?:{F})(?:, (?:{F}))*,? and (?:{F})) change only where the normalized "
             rf"(?P<i>{alt(i for i in k.act.inputs if re.sub(r'^new ', '', i) in lx.fields)}) differs",
             lambda m: (lambda d: [f"assert.ok({rec_of_me});"]
                        + [f"assert.equal(changed(me, {rec_of_me}).includes({json.dumps(cf(x))}), {json.dumps(d)});"
                           for x in re.split(r",? and |, ", m["fs"])])(
                 GT.normalize(w.inputs.get(m["i"]) or "") != (me or {}).get(re.sub(r"^new ", "", m["i"])))),
            # `the task is left with no note, since an omitted new note reads as blank` (Task's Edit row, Operation 80):
            # the field none, the words after `since` its reason
            (rf"the {re.escape(lx.record)} is left with no (?P<f>{F})(?:, since [^,;]+)?",
             lambda m: [f"assert.ok({rec_of_me});", f'assert.deepEqual({rec_of_me}.{cf(m["f"])}, {{ tag: "none" }});']),
            # `carrying the list id and no last edit instant` (Task's Add row, Operation 84): the new record holds none
            (rf"no (?P<f>{F})",
             lambda m: ["assert.equal(recs.length, 1);", f'assert.deepEqual(recs[0].{cf(m["f"])}, {{ tag: "none" }});']),
        ]
        for rx, h in pats:
            m = re.match(rx + r"(?=$|,|;| and )", rest, re.I)
            if m:
                out.extend(h(m))
                rest = rest[m.end():]
                break
        else:
            raise Stop(f"an Effect clause in no form: {rest!r}")
    return out


def assignment_effects(k: Case, me: dict | None, rec_of_me: str | None) -> list:
    """Assignment's effect cells (unit `build: Assignment lowers by form`): the addressed record named `old`, the named
    fields standing, a field stamped, `the task is nobody's` (no record in the invariant's state carries the task once the
    call's writes land), and the new record a Reassign records."""
    lx, w = k.lx, k.w
    uniq = GT.unique_in_state(lx, w.text)
    m0 = re.search(rf"^\s*Invariant [\d.]+: Two ([a-z-]+) {re.escape(lx.records)} MUST NOT share ", w.text, re.M)
    if not (uniq and m0 and w.key and w.state):
        return []
    st, fld = m0[1], uniq[0]
    F = alt(lx.fields)
    M = alt(m for m, of in lx.members.items() if of == lx.state)
    cf = lambda p: T.lower_camel(lx.fields[p])  # noqa: E731
    kf, sf = cf(w.key), cf(w.state)
    inp = next((i for i in k.act.inputs if i.replace(" ", "_") == lx.fields[fld]), None)
    named = {t: i for i in k.act.inputs for t in lx.terms if re.search(
        rf"^#### {re.escape(t)}\n\n(?:(?!#).*\n)*?Projection:\s+{re.escape(i.replace(' ', '_'))}\b", w.text, re.M | re.I)}

    def nobodys(m):
        v = json.dumps(w.inputs[inp]) if inp else f"me.{cf(fld)}"
        return ["{ const after = [...inj." + T.lower_camel(lx.records) + ".filter((x: any) => !recs.some((y: any) => "
                f"y.{kf} === x.{kf})), ...recs];",
                f"  assert.ok(!after.some((x: any) => x.{cf(fld)} === {v} && x.{sf}.tag === {json.dumps(st)})); }}"]

    def new_one(m):
        f, n, g = m["f"], m["n"], m["g"]
        if n not in named or f not in lx.fields or g not in lx.fields:
            raise Stop(f"a new {lx.record} carrying {f!r}, {n!r}, {g!r}: no field or input of the call")
        held = next((x for x, p in lx.fields.items() if named[n].replace(" ", "_").endswith(p)), None)
        if held is None:
            raise Stop(f"the {n} fills no field of the {lx.record}")
        return ["{ const nw = recs.find((x: any) => x." + kf + f" === inj.allocated{T.camel(lx.record)}Id);",
                "  assert.ok(nw);",
                f"  assert.deepEqual(nw.{sf}, {{ tag: {json.dumps(m['m'].lower())} }});",
                f"  assert.equal(nw.{cf(f)}, me.{cf(f)});",
                f"  assert.equal(nw.{cf(held)}, {json.dumps(w.inputs[named[n]])});",
                f"  assert.equal(nw.{cf(g)}, inj.now); }}"]
    return [
        # `old → [Transferred]` (Reassign), `the active one → [Transferred]` (Reassign For Task, which looks the record
        # up by the field the invariant keeps unique in that state): the addressed record, from its state to the member
        (rf"(?:old|the (?P<a>{M}) one) → \[(?P<b>{M})\]",
         lambda m: [f"assert.ok({rec_of_me});", f'assert.deepEqual(me.{sf}, {{ tag: {json.dumps((m["a"] or st).lower())} }});',
                    f'assert.deepEqual({rec_of_me}.{sf}, {{ tag: {json.dumps(m["b"].lower())} }});']),
        (rf"its (?P<fs>(?:{F})(?:, (?:{F}))*,? and (?:{F})) stand(?:ing)?",
         lambda m: [f"assert.deepEqual({rec_of_me}.{cf(x)}, me.{cf(x)});" for x in re.split(r",? and |, ", m["fs"])]),
        (rf"its (?P<f>{F}) stamped(?: from the injected now)?",
         lambda m: [f'assert.deepEqual({rec_of_me}.{cf(m["f"])}, {{ tag: "given", value: inj.now }});']),
        (r"the task is nobody's", nobodys),
        (rf"(?:and )?a new \[(?P<m>{M})\] one carrying the same (?P<f>{F}), the (?P<n>[a-z ]+?) and an? (?P<g>{F}) "
         r"stamped from the injected now", new_one),
    ]


def call_actions(lx: R.Lexicon, call: str) -> tuple[list[str], bool, bool]:
    """(the actions, admitted only, a matched add excepted)."""
    names = re.findall(r"\[([^\]]+)\]", call)
    for n in names:
        if n not in lx.actions:
            raise Stop(f"the Call cell names [{n}], no action of the page")
    return names, call.startswith("any admitted call"), "a matched add excepted" in call


def gen_cases(page, lx: R.Lexicon, text: str, res: dict, grp: dict) -> tuple[list[str], list[str], list[str], set]:
    """(tests, stops, runtime rows, functions used)."""
    tests, stops, runtime, used = [], [], [], set()
    last_answer: str | None = None
    for line, row in case_rows(text):
        if len(row) != 4:
            stops.append(f"row at line {line}: {len(row)} cells")
            continue
        call, case, answer, effect = row
        # a field's entry named by its marker (`the [Session Id]`, Session's term-entry cut, b036b31a, keeping the entry
        # reachable) reads as the field's own words
        case, answer, effect = (re.sub(r"\bthe (new )?\[([^\]]+)\]", lambda m: f"the {m[1] or ''}{m[2].lower()}" if m[2].lower() in lx.fields else m[0], c)
                                for c in (case, answer, effect))
        if (re.match(r"any\b", call) or re.fullmatch(r"\[[^\]]+\]", call)) and (re.fullmatch(r"(?:the )?database (?:refuses|read fails)", case) or
                                          re.fullmatch(r"(?:the )?database refuses the write|its read of the database fails", case) or
                                          re.search(r", the database (?:or the journal )?refuses the write$", case)) or \
                re.fullmatch(r"the journal refuses the append of .+|either write refused", case):
            # (Assignment's rows: the journal's refusal of the append, Execution Contract Partial failure 1, over the
            # actions that append, and Reassign's two writes refused: each the runner's arm, whatever the Call cell names)
            runtime.append(f"line {line}: {case} answers {strip_cites(answer)}, the runtime's arm "
                           f"({re.search(r'[(]([^)]*)[)]', effect)[1] if '(' in effect else 'Execution Contract'})")
            continue
        try:
            names, admitted, no_matched = call_actions(lx, call)
        except Stop as e:
            stops.append(f"row at line {line}: {e}")
            continue
        if not names and (rt := run_other_group_tests(lx, text, res, grp, line, call, case, answer)) is not None:
            tests += rt[0]
            used |= rt[1]
            continue
        if not names:
            # a row over every writing action names none: its clauses are the guards' (tested above), listed
            runtime.append(f"// no test of its own, line {line}: {call}, {case} answers {strip_cites(answer)}; "
                           f"its clauses are the guards' ({re.search(r'[(]([^)]*)[)]', effect)[1] if '(' in effect else 'none cited'})")
            continue
        for name in names:
            act = lx.actions[name]
            guards = sorted(((g, g if g.get("seam") else res[g["label"]]) for g in grp[name]["guard"]),
                            key=lambda x: x[0]["order"])
            fn = GT.fn_name(act.sig)
            try:
                probe = Case(lx, text, act, guards)
                alts = worlds(read_case(probe, case))
                for n, makers in enumerate(alts, 1):
                    k = Case(lx, text, act, guards)
                    for mk in makers:
                        mk(k)
                    for what, ok in k.holds:
                        if not ok():
                            raise Stop(f"the Case clause `{what}` does not hold in the world it made")
                    exp, a_asserts = read_answer(k, answer, last_answer)
                    oracle = GT.expected(k.w, guards)
                    if admitted and oracle != "right":
                        # a row of admitted calls (`the database accepts`): the world each action admits, a guard on
                        # the addressed record's state or its own field made false (Reopen's not-done and
                        # duplicate-active: a done task, its words matching no pending task of its list; Restore's
                        # not-removed: a removed task, its removal instant made present)
                        for g, r in guards:
                            cond = None if g.get("seam") else r.get("cond")
                            if cond and GT.holds(k.w, cond):
                                for a in GT.atoms(cond):
                                    if GT.form(a) in ("state", "matches-own", "field-blank", "present") \
                                            and GT.truth(k.w, a):
                                        GT.make(k.w, a, False)
                                        break
                        oracle = GT.expected(k.w, guards)
                    if exp != oracle:
                        raise Stop(f"the row answers {exp}, the guards {oracle}")
                    if admitted and oracle != "right":
                        raise Stop(f"an admitted call the guards refuse ({oracle})")
                    if no_matched and name == "Add" and k.that is not None:
                        raise Stop("a matched add in a row that excepts it")
                    if exp != "right" and not strip_cites(effect).startswith("none"):
                        raise Stop(f"a refusal whose Effect is not none: {effect!r}")
                    e_asserts = read_effect(k, effect) if exp == "right" else []
                    args = ", ".join(ts_arg(k.w.inputs[i]) for i in act.inputs)
                    recs = ",\n      ".join(k.w.ts_record(t) for t in k.w.tasks)
                    me = k.w.addressed()
                    title = json.dumps(
                        f"given {strip_cites(case)}{plain_tail(act, k.w, case, n, len(alts))}, when {name} is called, then it answers "
                        f"{GT.kebab(strip_cites(answer))}" if GT.PLAIN_ON else
                        f"case row {line}" + (f".{n}" if len(alts) > 1 else "") + f": [{name}] {case} answers {strip_cites(answer)}")
                    body = [f"const inj = {k.w.ts_inj(recs)};",
                            f"const me: any = {k.w.ts_record(me) if me else 'undefined'};",
                            f"const r: any = await {fn}(rt, inj, {args});",
                            f"assert.equal(outcome(r), {json.dumps(exp)});"]
                    if exp == "right":
                        body += ["const ws: any[] = r.value.writes;", *writes_by_tag(), *a_asserts]
                    else:
                        body += ["// a refusal is Either's left, which carries no writes: the Effect's none holds by form"]
                    body += e_asserts
                    tests.append(f"test({title}, async () => {{\n  " + "\n  ".join(body) + "\n});\n")
                    used.add(fn)
                last_answer = answer
            except NoCall as e:
                runtime.append(f"// no test of its own, line {line}: [{name}] {case} answers {strip_cites(answer)}; "
                               f"no call reaches it: {e}")
            except Stop as e:
                stops.append(f"case row at line {line} ([{name}]): {e}")
    return tests, stops, runtime, used


def run_other_group_tests(lx, text, res, grp, line, call, case, answer):
    """`any call given a <group key> | the <owner> holds an <record> carrying another <group key> | the call answers as
    if that <record> were absent` (Ordering Operation 13): for each action given the group key and the other key part,
    a world where the item holds an entry in another group only, the call made on the first group. The expected answer
    is the one the call gives where no record is addressed (the guards' and the page's other rows' own oracle): the
    oracle's refusal, or for an admitted call the absent branch's answer, checked by the writes touching only the call's
    group. Answers (tests, functions used), or None where the row is not this form."""
    probe = GT.World(lx, text, next(iter(lx.actions.values())))
    n = run_names(probe)
    if not n or not re.fullmatch(rf"any call given an? {re.escape(n['gkey'])}", call) or not re.fullmatch(
            rf"the {re.escape(n['owner'])} holds an {re.escape(n['rec'])} carrying another {re.escape(n['gkey'])}", case):
        return None
    tests, used = [], set()
    for name, act in lx.actions.items():
        if n["gkey"] not in act.inputs or n["item"] not in act.inputs:
            continue
        guards = sorted(((g, g if g.get("seam") else res[g["label"]]) for g in grp[name]["guard"]),
                        key=lambda x: x[0]["order"])
        k = Case(lx, text, act, guards)
        w = k.w
        other = next(t for t in w.tasks if t[n["gkey"]] != w.tasks[0][n["gkey"]])
        w.inputs[n["gkey"]] = w.tasks[0][n["gkey"]]
        w.inputs[n["item"]] = other[n["item"]]
        if w.addressed() is not None or not any(t[n["item"]] == other[n["item"]] for t in w.tasks):
            raise Stop("no world where the item holds an entry in another group only")
        exp = GT.expected(w, guards)
        fn = GT.fn_name(act.sig)
        g = json.dumps(w.inputs[n["gkey"]])
        gk = T.lower_camel(lx.fields[n["gkey"]])
        recs = ",\n      ".join(w.ts_record(t) for t in w.tasks)
        body = [f"const inj = {w.ts_inj(recs)};",
                f"const r: any = await {fn}(rt, inj, {', '.join(ts_arg(w.inputs[i]) for i in act.inputs)});",
                f"assert.equal(outcome(r), {json.dumps(exp)});"]
        if exp == "right":
            body += [f"assert.ok(r.value.writes.every((x: any) => x.value.{gk} === {g}));"]
            if act.answers[0] in lx.fields.values() and n["fld"] == next(f for f, pj in lx.fields.items() if pj == act.answers[0]):
                body += [f"assert.equal(r.value.answer, {w.run_last() + 1});  // as if absent: at the call's group's bottom"]
            else:
                body += ["assert.deepEqual(r.value.writes, []);  // as if absent: nothing of the other group's entry is touched"]
        title = json.dumps(f"given {case}, when {name} is called, then it answers {GT.kebab(strip_cites(answer))}" if GT.PLAIN_ON else
                           f"case row {line}: [{name}] {case} answers {strip_cites(answer)}")
        tests.append(f"test({title}, async () => {{\n  " + "\n  ".join(body) + "\n});\n")
        used.add(fn)
    return tests, used


def derived_effects(k: Case) -> list:
    """Effects on a page whose key is filled by an input of another name and whose fields are held as values derived
    from inputs (Profile): the record that lands and what it carries, a field that becomes a derived value or is
    cleared, the fields that stay, and the erase of every version. None on any other page."""
    lx, w = k.lx, k.w
    trimmed = GT.trimmed_terms(lx)
    if w.key or (not trimmed and not w.example_fields):
        return []
    rec = re.escape(lx.record)
    key = w.keys[0]
    kc = T.lower_camel(lx.fields[key])
    kin = w.key_inputs[key]
    cf = lambda p: T.lower_camel(lx.fields[p])  # noqa: E731
    req = T.required_fields(w.text, lx.record)
    me = w.addressed()
    js = lambda v: repr(v) if isinstance(v, NonString) else json.dumps(v)  # noqa: E731
    found = f"recs.find((x: any) => x.{kc} === {js(w.inputs.get(kin))})"

    def opt(f, v):
        return json.dumps(v) if f in req else ('{ tag: "none" }' if v is None else f'{{ tag: "given", value: {json.dumps(v)} }}')

    def carried(phrase):
        """A value a new record carries, by its phrase: the field and its expected TypeScript value."""
        p = re.sub(r"^the ", "", phrase)
        if p == key:
            return key, js(w.inputs.get(kin))
        if p.endswith("instant") and p in lx.fields:
            return p, "inj.now"
        if p in trimmed and trimmed[p] in k.act.inputs:
            f = trimmed[p]
            return f, opt(f, GT.trim(w.inputs.get(f)))
        if p.startswith("normalized ") and p[len("normalized "):] in k.act.inputs:
            i = p[len("normalized "):]
            return i, opt(i, GT.page_normalize(lx, i, w.inputs.get(i)))
        raise Stop(f"a carried value in no form: {phrase!r}")

    der = alt([f"the {x}" for x in list(trimmed) + [f"normalized {i}" for i in k.act.inputs]] + [f"the {f}" for f in lx.fields])
    LIST = rf"(?:{der})(?:, (?:{der}))*,? and (?:{der})"

    def lands(m):
        out = ["assert.equal(recs.length, 1);"]
        for ph in re.split(r",? and |, ", m["fs"]):
            f, v = carried(ph)
            out.append(f"assert.deepEqual(recs[0].{cf(f)}, {v});")
        return out

    def stays(m):
        if me is None:
            raise Stop("fields that stay, with no addressed record")
        return [f"assert.ok({found});"] + [f"assert.deepEqual({found}.{cf(f)}, me.{cf(f)});"
                                           for f in re.split(r",? and |, ", m["fs"])]
    F = alt(lx.fields)
    return [
        (rf"one {rec} lands, carrying (?P<fs>{LIST})", lands),
        (rf"as above, carrying (?P<p>{der})", lambda m: (lambda f, v: ["assert.equal(recs.length, 1);",
                                                                       f"assert.deepEqual(recs[0].{cf(f)}, {v});"])(
            *carried(m["p"]))),
        (rf"no (?P<f>{F})", lambda m: [f'assert.deepEqual(recs[0].{cf(m["f"])}, {{ tag: "none" }});']
         if m["f"] not in req else (_ for _ in ()).throw(Stop(f"no {m['f']}, a required field"))),
        (rf"the (?P<f>{F}) becomes (?P<p>{der})", lambda m: (lambda f, v: [f"assert.ok({found});",
                                                                         f"assert.deepEqual({found}.{cf(f)}, {v});"])(
            *carried(m["p"]))),
        (rf"the (?P<f>{F}) is cleared", lambda m: [f"assert.ok({found});",
                                                   f'assert.deepEqual({found}.{cf(m["f"])}, {{ tag: "none" }});']),
        (rf"(?P<fs>(?:{F})(?:, (?:{F}))*,? and (?:{F})) stay", stays),
        (rf"the {rec} and every earlier version of it are erased", lambda m: [
            'const erased = ws.filter((x: any) => x.tag === "erase");',
            "assert.equal(erased.length, 1);",
            f"assert.equal(erased[0].value.{kc}, {js(w.inputs.get(kin))});",
            "assert.equal(recs.length, 0);"]),
    ]


def writes_by_tag() -> list[str]:
    return ['const recs = ws.filter((x: any) => x.tag === "record").map((x: any) => x.value);',
            'const appends = ws.filter((x: any) => x.tag === "append");',
            'const outs = ws.filter((x: any) => x.tag === "takeOut").map((x: any) => x.value);',
            'void me; void recs; void appends; void outs;']


HELPERS = ('const changed = (a: any, b: any) => Object.keys(a).filter((f) => JSON.stringify(a[f]) !== '
           'JSON.stringify(b[f])).sort();\n')
