#!/usr/bin/env python3
"""Lower an atom's actions to a Hydra term module, in Hydra's JSON module form, from group.py's grouping
(assets/design/lowering-task.md, *One action, one function*; unit `build: Task lowers by form`, step 3).

    python3 tools/grace/lower_actions.py library/atoms/task.idd <out dir> [Action ...]

Writes <out dir>/grace/<atom>_service.json beside lower_types.py's <atom>.json. One function per action,
its body in the Execution Contract's order: guards (in refuses-line order), the split on a conditional
answer, the effects that build the record, the answer, and the frame. A function is pure: what the
transaction read and the host injected come in as `read`, the shared runtime pieces (blank, malformed,
the description policy, the bounds) as `rt`, and the writes go out as a list the runtime applies in the
transaction. Every phrase lowers from its resolved shape; one the lowering has no form for stops that
action, names the rule and the shape, and the action is left out. It never guesses.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import resolve as R  # noqa: E402
import group as G  # noqa: E402
import lower_types as LT  # noqa: E402
from lower_types import camel, lower_camel, annotated, type_def  # noqa: E402

S = {"literal": "string"}
B = {"literal": "boolean"}
I32 = {"literal": {"integer": "int32"}}
BIN = {"literal": "binary"}
NUMBERS = {"zero": 0, "one": 1, "two": 2}


def int_lit(n: int) -> dict:
    return {"literal": {"integer": {"int32": n}}}


# an optional field left with no value (GRACE-lang Term blank, a value that is absent): the record's optional, empty
BLANK = {"optional": None}


class NoForm(Exception):
    def __init__(self, label: str, what: str):
        super().__init__(f"{label}: {what}")
        self.label, self.what = label, what


def V(n: str) -> dict:
    return {"variable": n}


def app(f: dict, *args: dict) -> dict:
    for a in args:
        f = {"application": {"function": f, "argument": a}}
    return f


def prim(name: str, *args: dict) -> dict:
    return app(V(f"hydra.core.lib.{name}"), *args)


def lam(p: str, dom: dict, body: dict) -> dict:
    return {"lambda": {"parameter": p, "domain": dom, "body": body}}


def fn(dom: dict, cod: dict) -> dict:
    return {"function": {"domain": dom, "codomain": cod}}


def let(bindings: list[tuple[str, dict]], body: dict) -> dict:
    return {"let": {"bindings": [{"name": n, "term": t, "typeScheme": None} for n, t in bindings], "body": body}} \
        if bindings else body


def if_else(c: dict, t: dict, e: dict) -> dict:
    return prim("logic.ifElse", c, t, e)


def left(t: dict) -> dict:
    return {"either": {"left": t}}


def right(t: dict) -> dict:
    return {"either": {"right": t}}


def inject(type_name: str, field: str, term: dict | str = "unit") -> dict:
    return {"inject": {"typeName": type_name, "field": {"name": field, "term": term}}}


def record(type_name: str, fields: list[tuple[str, dict]]) -> dict:
    return {"record": {"typeName": type_name, "fields": [{"name": n, "term": t} for n, t in fields]}}


def project(type_name: str, field: str, of: dict) -> dict:
    return app({"project": {"typeName": type_name, "fieldName": field}}, of)


def term_def(name: str, params: list[tuple[str, dict]], result: dict, body: dict, description: str) -> dict:
    for p, t in reversed(params):
        body = lam(p, t, body)
    return {"term": {"name": name, "signature": {
        "typeParameters": [],
        "parameters": [{"name": p, "type": t, "isLazy": False} for p, t in params],
        "result": {"type": result}}, "body": annotated(body, description)}}


class Lowering:
    def __init__(self, page: Path, pretest: dict):
        self.page = page
        self.text = R.above_status(page.read_text(encoding="utf-8"))
        self.lx = R.build_lexicon(page)
        self.atom = page.stem.replace("-", "_")
        self.ns = f"grace.{self.atom}"
        self.svc = f"{self.ns}_service"
        self.seam = f"{self.ns}_seam"  # the types that cross the seam; Hydra prints types and terms apart
        self.rec_t = f"{self.ns}.{camel(self.lx.record)}"
        self.state_t = f"{self.ns}.{camel(self.lx.record)}State"
        self.groups = G.group(page, pretest)
        self.resolved = {r["label"]: r for r in R.run(page, pretest) if r.get("verdict") == "resolved"}
        self.rt_t, self.read_t, self.write_t = f"{self.seam}.Runtime", f"{self.seam}.Read", f"{self.seam}.Write"
        # an action that erases EVERY version of a record (the page's own verb erase, Execution Contract Database 5)
        self.erases = any(sh.get("shape") == "effect" and sh["detail"].get("verb") == "erase"
                          for r in self.resolved.values() for sh in (r.get("shapes") or []))
        # Term <x>: `a <input> as the call carries it, with its leading and trailing whitespace taken off (GRACE-lang
        # Term blank)` (Profile's trimmed user name): the input, trimmed, by Term
        self.trimmed = {t: m.group(1) for t, d in self.lx.terms.items()
                        if (m := re.match(r"an? ([a-z ]+?) as the call carries it, with its leading and trailing "
                                          r"whitespace taken off \(GRACE-lang Term blank\)\.?$", d))}
        # Term normalized <input>: the page's own normalization of the input (Profile's normalized email: trimmed, A
        # to Z lowered), which is not the description policy `rt.normalize` holds
        self.normalized = {t[len("normalized "):]: d for t, d in self.lx.terms.items()
                           if t.startswith("normalized ") and re.match(rf"an? {re.escape(t[len('normalized '):])} as the call carries it\b", d)}
        # a set a Term defines, compared by IS IN or IS NOT IN (Profile's valid emails: the HTML Living Standard's E-mail
        # state): membership is the runtime's
        self.member_sets = sorted({c["right"]["detail"]["term"] for r in self.resolved.values()
                                   for c in self.cmps(r.get("cond") or {})
                                   if c["cmp"] in ("In", "NotIn", "IsIn") and c["right"].get("shape") == "derived"
                                   and not (c["right"].get("detail") or {}).get("range")
                                   and ((c["right"].get("detail") or {}).get("term") in self.lx.terms
                                        or (c["right"].get("detail") or {}).get("term") in self.lx.vsets)
                                   and not self.state_subset((c["right"].get("detail") or {}).get("term"))
                                   and not self.word_set((c["right"].get("detail") or {}).get("term"), c["left"])})
        # `Term bounds: empty.` names none, its closing period the lexicon's to drop (resolve.build_lexicon)
        self.bounds = [b.strip().rstrip(".").strip() for b in re.split(r"[,;]", re.sub(r"\(.*?\)", "", self.lx.terms.get("bounds", "")))]
        self.bounds = [b for b in self.bounds if b and b != "empty"]
        # the key: one field `<record> id` the host allocates (Task, List, Event Log), or a key of several parts each
        # an input of its name (Ordering's entry: list id and item id, Identity 2), which no host allocates
        self.key = next((f for f, p in self.lx.fields.items() if f == f"{self.lx.record} id"), None)
        if len(self.lx.keys) == 1 and self.lx.keys[0] in self.lx.fields and self.lx.keys[0] != self.key and self.key:
            # the page's own Identity key where it names one field the host allocates beside the record id (Session's
            # `Identity 1: The atom MUST identify a session by the session token digest`, given by Operation 58)
            self.key = self.lx.keys[0]
        self.keys = [self.key] if self.key else list(self.lx.keys)
        if not self.keys or any(k not in self.lx.fields for k in self.keys):
            raise NoForm(self.lx.record, f"no key field of the {self.lx.record} the lowering reads")
        # the input that fills each key part: the input of its name, or one the page gives under the key's name
        # (Profile's `the actor id as the profile's owner`, Term owner: the actor id of the person)
        named_as = {}
        for r in self.resolved.values():
            for m in re.finditer(r'"input": "([a-z ]+)", "as": "([a-z ]+)"', json.dumps(r)):
                named_as.setdefault(m.group(2), m.group(1))
        self.key_inputs = {k: k if k not in named_as else named_as[k] for k in self.keys}
        # the values the app supplies at the seam (a Term `the <field> the app supplies at the seam`), by Read field
        self.supplied = {t: m.group(1) for t, d in self.lx.terms.items()
                         if (m := re.match(r"the ([a-z ]+?) the app supplies at the seam\b", d)) and m.group(1) in self.lx.fields}
        # `the proof the deployment supplies at the seam` said in the rule itself (Actor Identity's Operation 1): the
        # field's value the app supplies, as a Term saying so gives it
        for r in self.resolved.values():
            for x in r.get("shapes", []):
                xd = x.get("detail") or {}
                if x["shape"] == "constant" and xd.get("constant") == "supplied" and xd.get("field") in self.lx.fields:
                    self.supplied.setdefault(xd["term"], xd["field"])
        # a key part the call never carries, its value the digest of an input computed at the seam (Invitation's `Term
        # token digest: the digest of an invitation token, computed at the seam`, Execution Contract Logic confinement
        # 8): every lookup by key reads the value the seam supplies for the call, by the Term's name
        self.seam_keys = {k: t for t, k in self.supplied.items() if k in self.keys and k not in self.key_inputs.values()
                          or k in self.keys and not any(k in a.inputs for a in self.lx.actions.values())}
        self.pretest = pretest
        self.unstored = LT.unstored(self.text, self.lx)  # fields the atom never stores (Invitation State 14)
        self.carry_values: dict[str, dict[str, tuple[str, str]]] = {}  # action -> carried field -> (input|field, name)
        # a value read at the seam: a Term defined as a value set (`Term registry answer: material | unknown-actor |
        # unreachable — what the actor registry gives ...`), no field of the record, that a rule compares with one of
        # its own members (Actor Identity's Operation 9, 33, 40): the host reads it for the call and injects it, a Read
        # field of a seam union with one arm per member (Execution Contract Logic confinement 3)
        self.seam_sets, self.seam_names = {}, {}
        for r in R.run(page, pretest):
            for c in self.cmps(r.get("cond") or {}):
                ld, rd = c["left"].get("detail") or {}, c["right"].get("detail") or {}
                t = ld.get("term")
                if c.get("cmp") in ("Equals", "NotEquals") and c["left"]["shape"] == "derived" and t \
                        and t not in self.lx.fields and c["right"]["shape"] == "member" \
                        and (vs := self.value_set(self.lx.listed(t))) and rd.get("member") in vs:
                    self.seam_sets[t] = vs
            # `a revocation status names the credential revoked` (Actor Identity's Operation 36): a Term read at the
            # seam that names a thing <word> as of an instant (its Term says so); the host injects, for the call, the
            # instant from which it names it so (the effective instant the mechanism supplies), or none
            for pr in self.preds(r.get("cond") or {}):
                pd = pr.get("detail") or {}
                t = ((pd.get("of") or {}).get("detail") or {}).get("term")
                if pd.get("predicate") == "names" and pd.get("as") and t and t not in self.lx.fields \
                        and re.search(r"\bas of an instant\b", self.lx.terms.get(t, "")):
                    self.seam_names[(t, pd["as"])] = lower_camel(f"{t} {pd['as']} from")
        # the deployment's functions the host runs at the seam (Credential Capability requirement 25 and 26, Execution
        # Contract Logic confinement 8): a function `from <input> to a <field>` (Term derivation function) is run on the
        # call's input, and the Read carries its answer as a seam set (no function for the call's type, refused, derived)
        # with the derived value beside it; a function `answering whether ... matches` (Term check function) is run for
        # the record the action names, so the Read carries it as a function of that record's field
        self.seam_fns: dict[str, tuple[str, str]] = {}
        for r in self.resolved.values():
            for m in re.finditer(r'"function": "([a-z ]+)"', json.dumps(r)):
                t = m.group(1)
                d = self.lx.terms.get(t, "")
                if (mm := re.search(r"\bfrom [a-z ]+ to an? ([a-z ]+?)(?:,|;| —|$)", d)) and mm.group(1) in self.lx.fields:
                    self.seam_fns[t] = ("derive", mm.group(1))
                    self.seam_sets[t] = ["no function", "refused", "derived"]
                elif (mm := re.search(r"answering whether [a-z ]+ matches an? (?:recorded )?([a-z ]+?)(?:\.|,|;|$)", d)) \
                        and mm.group(1) in self.lx.fields:
                    self.seam_fns[t] = ("check", mm.group(1))
                elif (mm := re.search(r"answering from an? recorded ([a-z ]+?) alone whether [a-z ]+ is ([a-z]+)", d)) \
                        and mm.group(1) in self.lx.fields:
                    # `the renewal test` (Credential Term renewal test): a function of the recorded field alone
                    self.seam_fns[t] = ("renew", mm.group(1))
        # a field the host allocates beside the key (Session's `Operation 62: [Issue] MUST give the session the session
        # id the host allocated for the call`): the Read carries it as it carries the key
        self.allocated_more = sorted({(x.get("detail") or {}).get("field") for r in self.resolved.values()
                                      for x in r.get("shapes", []) if x["shape"] == "constant"
                                      and (x.get("detail") or {}).get("constant") == "allocated"} - {self.key, None})
        self.run = self.read_run()
        # a structured input: one whose Term names its own entry and then the ranges it is made of (`Term query:
        # ... — a [Query]: a sequence number range, a wall-time range, ...`), no field of the record and no text
        # (Task's `— a [New Description]` names its entry and is text); the atom holds it opaque (the seam's <Name>
        # type) and the runtime reads it
        self.structured = {i: m.group(1) for a in self.lx.actions.values() for i in a.inputs
                           if i not in self.lx.fields and (m := re.search(
                               r"— an? \[([A-Z][A-Za-z ]*)\](?:: an? [a-z -]+ range\b| naming |, malformed where it is "
                               r"not an instant paired with )", self.lx.terms.get(i, "")))}
        # an input whose Term says when a record matches it (Credential's `Term filter: ...; a credential matches a filter
        # when ...`), its entry a Parameter heading: structured as the bracket form is, its matcher named for the record
        # too, since the shared runtime already holds Session's `filterMatches` for Session's own filter
        self.matcher_names: dict[str, str] = {}
        for a in self.lx.actions.values():
            for i in a.inputs:
                # (an input already structured by its `— a [Filter] naming` Term keeps the shared `filterMatches` where
                # its read carries named fields and the shared matcher is its own, Session's; Invitation's Read takes its
                # own, whether or not it carries a field, as it does since Operation 67 carries the invitation id)
                if i in self.matcher_names or i in self.lx.fields \
                        or i in self.structured and self.carries_of(a) and self.lx.record == "session" \
                        or not re.search(rf"\ban? {re.escape(self.lx.record)} matches an? {re.escape(i)} when\b",
                                         self.lx.terms.get(i, "")):
                    continue
                m = re.search(rf"^#### ([A-Z][A-Za-z ]*)\n\n(?:(?!#).*\n)*?Kind:\s+Parameter\n(?:.*\n){{0,2}}?Projection:\s+"
                              rf"{re.escape(i.replace(' ', '_'))}\s*$", self.lx.text, re.M)
                if m:
                    self.structured[i] = m.group(1)
                    self.matcher_names[i] = lower_camel(f"{self.lx.record} {i}") + "Matches"
        # a record of its own beside the main one (lower_types.other_records: Actor Identity's actor): its type, key,
        # Read list and Write tag, as an owner's rows have
        self.others = {o.lower(): {"fields": fs, "key": k, "type": f"{self.ns}.{camel(o)}", "tag": lower_camel(o),
                                   "records": lower_camel(o) + "s"} for o, (k, fs) in LT.other_records(self.lx).items()}
        # an owner's rows, one per <noun> (lower_types.per_rows): (owner, noun) -> fields; their type, Read list, Write tag
        self.rows = {k: {"fields": fs, "type": f"{self.ns}.{camel(k[0])}{camel(k[1])}",
                         "tag": lower_camel(f"{k[0]} {k[1]}"), "records": lower_camel(f"{k[0]} {k[1]}") + "s"}
                     for k, fs in LT.per_rows(self.lx).items()}
        # a bound whose Term is the calendar dates between two, with the page's own Terms for a calendar date, its month
        # length and the calendar (Due Date's Term date range, calendar date, month length, calendar): a range of dates,
        # no whole number; membership is generated (date_range_of)
        self.date_range = self.date_range_of()
        # a field the call supplies as a list of pairs (resolve.pair_list: Deletion Record's key values, each a key word
        # paired with an opaque value): the field, its element's type and its two parts (unit `proof: generated checks
        # for Deletion Record`)
        self.pairs = R.pair_list(self.lx)
        if self.pairs:
            self.pairs = {**self.pairs, "type": f"{self.ns}.{camel(self.pairs['element'])}"}

    @staticmethod
    def value_set(d: str) -> list[str] | None:
        """The members of a Term defined as a value set, `a | b | c — ...`, or None."""
        m = re.match(r"^([a-z][a-z-]*(?: \| [a-z][a-z-]*)+)(?: —|\.|$)", d)
        return [x.strip() for x in m.group(1).split("|")] if m else None

    def cited_set(self, term: str) -> list[str] | None:
        """The members of a value set the page cites from Shared vocabulary (Term cited) and gives no Term line of its
        own, as the page's Term value sets line names them (`credential failure = material-mismatch |
        no-active-credential`, a word Shared vocabulary declares), or None."""
        if term in self.lx.terms or term not in self.lx.declared \
                or not re.search(rf"^Term cited:.*\b{re.escape(term)}\b[^.]*: Shared vocabulary\.", self.text, re.M):
            return None
        mems = [m for m, s in self.lx.members.items() if s == term]
        return mems if len(mems) > 1 else None

    @classmethod
    def cmps(cls, c: dict) -> list[dict]:
        """Every comparison a condition holds, through AND and OR."""
        if "cmp" in c:
            return [c]
        return [y for x in (c.get("and") or c.get("or") or []) for y in cls.cmps(x)]

    @classmethod
    def preds(cls, c: dict) -> list[dict]:
        """Every predicate a condition holds, through AND, OR and NOT."""
        if "pred" in c:
            return [c["pred"]]
        return [y for x in (c.get("and") or c.get("or") or []) for y in cls.preds(x)]

    @classmethod
    def cmps(cls, c: dict) -> list[dict]:
        if "cmp" in c:
            return [c]
        return [y for x in (c.get("and") or c.get("or") or []) for y in cls.cmps(x)]

    def seam_set_t(self, term: str) -> str:
        return f"{self.seam}.{camel(term)}"

    # ---- the shared pieces every action takes (Execution Contract's layer, built once) ----------------
    def runtime_types(self) -> list[dict]:
        rt = [("isBlank", fn(S, B), "GRACE-lang Term blank: absent, empty, or White_Space only"),
              ("isMalformed", fn(S, B), "Execution Contract Input 1: not well-formed text for its kind"),
              ("normalize", fn(S, S), f"the {self.lx.terms.get('description', 'description')[:0]}description policy "
                                     "(Term description): trim, then normal form C")]
        rt += [(lower_camel(b), {"optional": I32} if self.unbounded_bound(b) else I32,
                f"Term {b}" + (": none where the deployment declares it unbounded" if self.unbounded_bound(b) else ""))
               for b in self.bounds if not self.range_bound(b) and not self.computed_bound(b)
               and not (self.date_range and b == self.date_range["bound"]) and not self.per_value(b)]
        # a bound the deployment declares one value of for each value of a word, some values naming none (Credential's
        # Term default validity, for a credential type): the declarations hand it as a value for each, the runtime's
        rt += [(self.per_value_fn(b), fn(S, {"optional": I32}), f"Term {b}: the value the deployment declares for a "
                f"{self.per_value(b)}; none for a {self.per_value(b)} it declares none for")
               for b in sorted(self.bounds) if self.per_value(b)]
        # a bound that is a range the deployment admits (Invitation's Term lifespan bounds: `the deployment's admitted
        # range for a lifespan`): whether a value lies in it, the runtime's, at the page's default or the deployment's
        rt += [("in" + camel(b), fn(I32, B), f"Term {b}: whether the value lies in the range") for b in self.bounds
               if self.range_bound(b)]
        # a value the call carries with its leading and trailing whitespace taken off (Profile's Term trimmed user
        # name), the page's own normalization of an input (Term normalized email), and a set a Term defines by an
        # outside standard, read as membership (Term valid emails): the runtime's, each named by its Term
        if self.date_range:
            # (Due Date's due day: the year, the month and the day it names, read from it as written, the runtime's;
            # whether they make a date of the date range is generated, date_range_def)
            rt.append(("readDate", fn(S, V(f"{self.seam}.CalendarDate")), "Term calendar date: the year, the month and "
                       "the day a value names, read from it as written (Execution Contract Input 1 reads its form)"))
        if self.trimmed:
            rt.append(("trim", fn(S, S), "GRACE-lang Term blank: the value with its leading and trailing White_Space "
                                         "taken off"))
        for inp in sorted(self.normalized):
            rt.append(("normalize" + camel(inp), fn(S, S), f"Term normalized {inp}: {self.normalized[inp]}"))
        for t in sorted(self.member_sets):
            rt.append(("in" + camel(t), fn(S, B), f"Term {t}: whether the value is one of them"))
        # the query's pieces: a default an optional input takes, a malformed test the page's Term gives an input,
        # and the instant layer (an instant as a key whose order is time order; an instant less a duration)
        for inp, term in sorted(self.lx.defaults.items()):
            rt.append((lower_camel(term), S, f"Term {term}"))
            if "malformed" in self.lx.terms.get(inp, ""):
                rt.append(("isMalformed" + camel(inp), fn(S, B), f"Term {inp}: what makes a {inp} malformed"))
        # a structured input (Term query): its malformed test and whether a record matches it, the runtime's
        for inp, nm in sorted(self.structured.items()):
            q = V(f"{self.seam}.{camel(nm)}")
            if "malformed" in self.lx.terms.get(inp, ""):
                rt.append(("isMalformed" + camel(inp), fn(q, B), f"Term {inp}: what makes a {inp} malformed"))
            if any((ls := self.listing_of(a)) and ls["after"] == inp for a in self.lx.actions.values()):
                # (Deletion Record's continuation key: Term listing key's pair, compared with a record's listing key;
                # and, since the call may leave it out, whether it is blank, GRACE-lang Term blank, of the seam's type:
                # unit `proof: generated checks for Deletion Record`)
                rt.append(("isBlank" + camel(inp), fn(q, B), f"GRACE-lang Term blank, of a {inp}: absent from the call"))
                rt.append(("listingKeyAfter", fn(q, fn(S, fn(S, B))),
                           f"Term listing key: whether a record's listing key (its instant, then its id) comes after the {inp}"))
                continue
            rt.append((self.matcher(inp), fn(q, fn(V(self.rec_t), B)),
                       f"Term {inp}: whether {'an' if self.lx.record[0] in 'aeiou' else 'a'} {self.lx.record} matches "
                       f"the {inp} (each range holds both its ends, "
                       "Execution Contract Query 2)"))
        if self.pairs and "malformed" in self.lx.terms.get(self.pairs["input"], ""):
            # (Deletion Record's Term key values: `malformed where it is not such a list`, the runtime's, as a structured
            # input's is)
            rt.append(("isMalformed" + camel(self.pairs["input"]), fn({"list": V(self.pairs["type"])}, B),
                       f"Term {self.pairs['input']}: what makes the {self.pairs['input']} malformed"))
        if any(self.instant_input(i) for a in self.lx.actions.values() for i in a.inputs):
            rt.append(("isMalformedInstant", fn(S, B), "an input whose Term says it is malformed where it is not an "
                                                       "instant: whether it is none (Execution Contract Input 1)"))
        # a value the app supplies at the seam whose Term says what makes it malformed (Term supplied stream)
        for t, f in sorted(self.supplied.items()):
            if "malformed" in self.lx.terms.get(t, ""):
                rt.append(("isMalformed" + camel(t), fn(LT.field_type(self.lx, f), B),
                           f"Term {t}: what makes a {t} malformed"))
        # the byte layer, where an action takes a sequence of bytes (Term <input>: `sequence of bytes`)
        if any(self.input_type(i) == BIN for a in self.lx.actions.values() for i in a.inputs):
            rt += [("isOmittedBytes", fn(BIN, B), "Shared vocabulary omitted: the call carries no value for the input"),
                   ("isMalformedBytes", fn(BIN, B), "Execution Contract Input 1, by the input's declared type: not a "
                                                    "sequence of bytes"),
                   ("byteLength", fn(BIN, I32), "the number of bytes a sequence holds (a bound on bytes counts them)")]
        # a Term naming the value a call carries as an input to ask for something (Credential's Term no expiry): the
        # runtime's spelling of it, which the call carries and the rules compare with
        rt += [(lower_camel(t), S, f"Term {t}: the value a call carries as its {m.group(1)} to ask for it")
               for t, d in sorted(self.lx.terms.items()) if (m := R.ASKED.match(d)) and m.group(1) in self.lx.fields]
        if any(self.input_type(i) == I32 for a in self.lx.actions.values() for i in a.inputs):
            # a whole-number input (Ordering's place): Execution Contract Input 1 by its declared type
            rt.append(("isMalformedInt", fn(I32, B), "Execution Contract Input 1, by the input's declared type: not a "
                                                     "whole number"))
        if any(self.blank_int(i) for a in self.lx.actions.values() for i in a.inputs):
            rt.append(("isBlankInt", fn(I32, B), "GRACE-lang Term blank, of a whole number: the call carries none"))
        if any(re.match(r"\(now - the [a-z ]+\)", d) for d in self.lx.terms.values()) \
                or any(" and now is no earlier than the " in d for d in self.lx.terms.values()) or self.seam_names \
                or any(c.get("cmp") in ("Precedes", "NotPrecedes") for r in self.resolved.values()
                       for c in self.cmps(r.get("cond") or {})) or getattr(self, "instant_order", False):
            rt += [("instantKey", fn(S, S), "an instant as a key whose text order is time order (Execution Contract "
                                           "Logic confinement 10; PRECEDES)"),
                   ("instantMinus", fn(S, fn(S, S)), "an instant less a duration, the declared arithmetic (now - d)")]
        if any(self.plus_seconds(d) for d in self.lx.terms.values()) or any(self.now_plus(t) for t in self.lx.terms) \
                or self.keep_ends():
            rt.append(("instantPlusSeconds", fn(S, fn(I32, S)), "an instant and a whole number of seconds after it, the "
                                                                "declared arithmetic (`(issued_at + session_duration)`)"))
        read = [("now", S, "Term now: the deployment's clock reading at the call, injected (Logic confinement 11)")]
        read += [("allocated" + camel(self.key), S, f"Identity 2: the {self.key} the host allocates at the seam")] \
            if self.key else [("allocated" + camel(k), S, f"Term {t}: the {k} of the value the seam allocates, computed "
                                                         "at the seam") for k, t in self.seam_keys.items()]
        read += [("allocated" + camel(f), S, f"the {f} the host allocates at the seam") for f in self.allocated_more]
        read += [(lower_camel(self.lx.records), {"list": V(self.rec_t)},
                 "the records the call addresses, read inside the transaction (Database 1, 2; Read 1)")]
        read += [(lower_camel(t), LT.field_type(self.lx, f), f"Term {t}: the {f} the app supplies at the seam")
                 for t, f in sorted(self.supplied.items())]
        read += [(lower_camel(t), V(self.seam_set_t(t)), f"Term {t}: what the host reads at the seam for the call")
                 for t in sorted(self.seam_sets)]
        read += [(lower_camel(f"derived {f}"), LT.field_type(self.lx, f), f"Term {t}: the {f} it derived, where it "
                  "answers derived") for t, (k, f) in sorted(self.seam_fns.items()) if k == "derive"]
        read += [(lower_camel(t), fn(self.carried_type(f), V(self.seam_set_t(t))), f"Term {t}: the call's credential "
                  f"type's function on the call's input, which the host runs at the seam for the {f} the action names, "
                  f"given or absent, in one application (Credential Operation 21 where the record carries it, 95 where it does not)")
                 for t, (k, f) in sorted(self.seam_fns.items()) if k == "check"]
        read += [(lower_camel(t), fn(self.carried_type(f), B), f"Term {t}: the call's credential "
                  f"type's test of the {f} the record carries, answering true where it is outdated; an absent {f} is never "
                  "outdated (Credential Operation 89, 92)")
                 for t, (k, f) in sorted(self.seam_fns.items()) if k == "renew"]
        read += [(lower_camel(f"derived {f} from {inp}"), fn(S, {"optional": LT.field_type(self.lx, f)}),
                  f"Term {t}: the {f} the call's credential type's derivation function derives from the {inp}, the host "
                  f"running it only where asked, or none where it refuses it or names none (Credential Operation 89)")
                 for t, f, inp in self.derives_from()]
        read += [(lower_camel(f"{t} named"), B, f"Term {t}: whether the deployment declares one for "
                  "the call's credential type, which the host reads at the seam (Credential Operation 4)")
                 for t, (k, f) in sorted(self.seam_fns.items()) if k == "check"]
        read += [(f, {"optional": S}, f"Term {t}: the instant from which it names the thing {w} (the effective instant "
                  "the mechanism supplies), none where it names nothing so or supplies no such instant")
                 for (t, w), f in sorted(self.seam_names.items())]
        read += [(r["records"], {"list": V(r["type"])}, f"the {k[0]} rows the call addresses, one per {k[1]}, read "
                  "inside the transaction (Database 1, 2; Read 1)") for k, r in sorted(self.rows.items())]
        read += [(r["records"], {"list": V(r["type"])}, f"the {o}s the call addresses, read inside the transaction "
                  "(Database 1, 2; Read 1)") for o, r in sorted(self.others.items())]

        def rec(name, fields, doc):
            return type_def(name, annotated({"record": [
                {"name": n, "type": annotated(t, d)} for n, t, d in fields]}, doc))
        write = type_def(self.write_t, annotated({"union": [
            {"name": "record", "type": V(self.rec_t)},
            {"name": "append", "type": V(f"{self.seam}.Event")},
            {"name": "takeOut", "type": S if self.key else V(self.rec_t)}] + (
            [{"name": "erase", "type": S if self.key else V(self.rec_t)}] if self.erases else []) + [
            {"name": r["tag"], "type": V(r["type"])} for _, r in sorted(self.rows.items())] + [
            {"name": r["tag"], "type": V(r["type"])} for _, r in sorted(self.others.items())]},
            "A write the runtime applies inside the call's transaction: a record stands as given, one journal "
            "record is appended through the atom's journal need, or the record with this key is taken out" +
            ("" if self.key else f" (a key of several parts, {' and '.join(self.keys)}: the record taken out, "
                                 "whose key the store reads from it)")))
        event = rec(f"{self.seam}.Event", [("action", S, "the action whose admitted call this is"),
                                          (lower_camel(self.lx.record), V(self.rec_t), "the record as the call leaves it")],
                    f"What the journal need is handed for one admitted call; the {self.lx.record} events record itself is "
                    "opaque (Shared vocabulary), so the journal's offer gives it its form")
        # An opaque value is an empty record for TypeScript. Rocq prints an empty record as `unit`, which has one value, so a
        # statement about two such values being the same holds of any two: the Rocq print (GRACE_ROCQ=1, set by rocq-check.sh)
        # gives it a type of many values, a string (unit `proof: the key check asks about the value the write carries`, 1a).
        opaque_body = {"literal": "string"} if os.environ.get("GRACE_ROCQ") else {"record": []}
        opaque = [type_def(f"{self.seam}.{camel(nm)}", annotated(opaque_body,
                  f"Term {inp}: a [{nm}], opaque to the atom; its shape and its tests are the runtime's"))
                  for inp, nm in sorted(self.structured.items())]
        opaque += [type_def(self.seam_set_t(t), annotated({"union": [{"name": lower_camel(m), "type": "unit"} for m in vs]},
                   f"Term {t}: {' | '.join(vs)}, read at the seam")) for t, vs in sorted(self.seam_sets.items())]
        opaque += [type_def(self.seam_set_t(t), annotated({"union": [{"name": lower_camel(m), "type": "unit"}
                                                                     for m in ("match", "no match", "refused")]},
                   f"Term {t}: match | no match | refused, what the host's run answers"))
                   for t, (k, _) in sorted(self.seam_fns.items()) if k == "check"]
        if self.date_range:
            opaque.append(rec(f"{self.seam}.CalendarDate", [(x, I32, d) for x, d in (
                ("year", "the year"), ("month", "the month, a calendar date's from 1 through 12"),
                ("day", "the day, a calendar date's from 1 through the month's length"))],
                f"Term calendar date: {self.lx.terms['calendar date']}"))
        return opaque + [rec(self.rt_t, rt, "The shared runtime pieces, written once per target (lowering-task.md)"),
                rec(self.read_t, read, "What the transaction read and the host injected for one call"),
                event, write]

    def string_cap_binds_every_input(self) -> bool:
        """Whether the page's Term string cap says it bounds every string input, so that one of them malformed includes
        one over the cap (Idempotency Result Memo: `the bound on every string input's length`)."""
        return "string cap" in self.bounds and "every string input" in self.lx.terms.get("string cap", "")

    def input_type(self, inp: str) -> dict:
        """An input's type: a field's declared type where it is bytes or an integer (lower_types.field_type), else
        text, as every input of Task's and List's."""
        if inp in self.structured:
            return V(f"{self.seam}.{camel(self.structured[inp])}")
        if self.pairs and inp == self.pairs["input"]:
            # (Deletion Record's key values: a list of the element's record, empty where the call supplies none)
            return {"list": V(self.pairs["type"])}
        t = LT.field_type(self.lx, inp) if inp in self.lx.fields else S
        if inp not in self.lx.fields and (m := re.search(r"— an? \[([A-Z][A-Za-z ]*)\]\.?$", self.lx.terms.get(inp, ""))) \
                and m.group(1).lower() in self.lx.fields:
            # an input named for its job whose Term names a field's entry (Ordering's `Term destination: ... — a
            # [Place]`): the field's type
            t = LT.field_type(self.lx, m.group(1).lower())
        if t not in (BIN, I32) and (m := re.search(r", an? ([a-z][a-z ]*)$", self.lx.terms.get(inp, "").split(" — ")[0])) \
                and re.search(r"\bwhole number\b", self.lx.terms.get(m.group(1), "")):
            # an input whose Term names the Term that says what it carries (Session's `Term session duration: ..., a
            # window length — ...`, and `Term window length: a whole number of seconds`): that Term's type
            t = I32
        if t not in (BIN, I32) and inp not in self.lx.fields and any(
                re.match(r"an? whole number\b", d) and re.search(rf"— what an? {re.escape(inp)}\b[^.]*\bcarry\b", d)
                for d in self.lx.terms.values()):
            # an input a Term says it types (Invitation's `Term window length: a whole number of seconds — what a
            # lifespan, the default lifespan and the lifespan bounds carry`)
            t = I32
        if t not in (BIN, I32) and inp not in self.lx.fields \
                and re.search(r"(?:^|, )an? whole number\b", self.lx.terms.get(inp, "").split(" — ")[0]):
            # an input whose own Term says it is a whole number (Ordering's `Term destination: the place a [Move Item]
            # call asks ..., a whole number of either sign`, Final Critique 10)
            t = I32
        return t if t in (BIN, I32) else S

    def blank_not_malformed(self, inp: str) -> bool:
        """A whole-number input the page says is not malformed when blank (Ordering: `A blank destination is not
        malformed (Execution Contract Input 1)`): its malformed test holds only of a value the call carries."""
        return self.input_type(inp) == I32 and bool(re.search(rf"\bA blank {re.escape(inp)} is not malformed\b", self.text))

    def zero(self, d: dict) -> bool:
        """A constant whose Term defines it as nothing (`Term zero duration: a duration of no length`, `Term zero: the
        count of nothing`): the whole number 0, by its definition."""
        t = d.get("constant") or ""
        return bool(re.match(r"(?:an? [a-z ]+ of no length|the count of nothing)\b", self.lx.terms.get(t, "")))

    def has_successor(self, act: R.Action) -> bool:
        return any(self.role_target(((self.resolved.get(e["label"]) or {}).get("shapes") or [])[1:]) == "succ"
                   for e in self.groups.get(act.name, {}).get("effect", []))

    @staticmethod
    def role_target(objs: list[dict]) -> str | None:
        """The record an effect writes where the rule names a role (Credential's Rotate, resolve.role_of): `on <role>`
        first, else the role of its first object; "succ" for the new record, "prior" for the addressed one."""
        for o in objs[:1] + objs:
            d = o.get("detail") or {}
            r = d.get("on") or (d if d.get("role") and o is objs[0] else None)
            if r:
                return "succ" if r.get("which") == "new" else "prior"
        return None

    def matcher(self, inp: str) -> str:
        return self.matcher_names.get(inp) or lower_camel(inp) + "Matches"

    def state_subset(self, term: str | None) -> list[str] | None:
        """A Term whose definition is a value set of the status's own members (Invitation's `Term stored terminal:
        accepted | declined | revoked.`): those members, else None."""
        vs = self.value_set(self.lx.listed(term or "")) or []
        return vs if vs and all(self.lx.members.get(v) == self.lx.state for v in vs) else None

    def word_set(self, term: str | None, left: dict) -> list[str] | None:
        """A Term whose definition is a value set of the words one field's own Member entries name (`Term actor types:
        human | ai`, each a Member of the actor type, a field of the record), tested of the input of that field's name
        (`the actor type IS NOT IN the actor types`): those words, else None. The print compares the input with each
        word and asks nothing of the runtime."""
        vs = self.value_set(self.lx.listed(term or "")) or []
        of = {self.lx.members.get(v) for v in vs}
        return vs if vs and len(of) == 1 and next(iter(of)) in self.lx.fields and not self.state_subset(term) \
            and left.get("shape") == "input" and (left.get("detail") or {}).get("input") == next(iter(of)) else None

    def instant_field(self, f: str) -> bool:
        """A field of the record that holds an instant: named `... instant`, or whose Term says it is `the instant at
        which ...` (Idempotency Result Memo's Term memo end)."""
        return f in self.lx.fields and (f.endswith(" instant") or bool(re.match(r"the instant\b", self.lx.terms.get(f, ""))))

    def instant_input(self, inp: str) -> bool:
        """An input whose Term says it is an instant (Deletion Record's `Term window start: ... — a [Window Start],
        malformed where it is not an instant`)."""
        return bool(re.search(r"\bmalformed where it is not an instant\.?$", self.lx.terms.get(inp, "")))

    DATE_RANGE = re.compile(r"the calendar dates from (\d{4})-(\d{2})-(\d{2}) through (\d{4})-(\d{2})-(\d{2})\.?$")

    def date_range_of(self) -> dict | None:
        """Due Date's `Term date range: the calendar dates from 0001-01-01 through 9999-12-31`, read with the Terms that say
        what a calendar date is (`a year, a month from 1 through 12 and a day from 1 through the month's length`), what a
        month length is (`28, 29, 30 or 31`) and which calendar holds them (`the Gregorian calendar of ISO ... 8601, run
        back before 1582 as if always in force`): the bound, its two ends as (year, month, day), or None. Only a page
        carrying all four Terms so worded takes it (unit `proof: generated checks for Due Date`)."""
        t = self.lx.terms
        if not (re.match(r"a year, a month from 1 through 12 and a day from 1 through the month's length\b",
                         t.get("calendar date", ""))
                and re.match(r"the number of days a month of the calendar holds: 28, 29, 30 or 31\.?$", t.get("month length", ""))
                and re.match(r"the Gregorian calendar of ISO\b.*\b8601, run back before 1582 as if always in force\.?$",
                             t.get("calendar", ""))):
            return None
        for b in self.bounds:
            # held to a range a rule tests a value of the record's own field against (Due Date Operation 3: `the due day
            # IS NOT IN the date range`, the due day a field of the due date), so Calendar Time, whose Terms read the
            # same and whose range tests dates no record holds, lowers as before
            if (m := self.DATE_RANGE.match(t.get(b, ""))) and any(
                    c.get("cmp") in ("In", "NotIn") and (c["right"].get("detail") or {}).get("bound") == b
                    and c["left"].get("shape") == "input" and (c["left"].get("detail") or {}).get("input") in self.lx.fields
                    for r in self.resolved.values() for c in self.cmps(r.get("cond") or {})):
                g = [int(x) for x in m.groups()]
                return {"bound": b, "from": tuple(g[:3]), "to": tuple(g[3:])}
        return None

    def date_range_def(self) -> dict:
        """The generated membership of the date range (date_range_of), over the year, month and day the runtime reads from
        a value as written (rt.readDate): a calendar date (Term calendar date: a month from 1 through 12, a day from 1
        through the month's length; Term month length by Term calendar, the Gregorian calendar of ISO 8601 run back:
        February 29 days in a leap year, one divisible by 4 and not by 100 unless by 400, else 28; April, June,
        September and November 30; every other month 31) that comes no earlier than the range's first date and no later
        than its last, year, then month, then day."""
        dr = self.date_range
        cd = f"{self.seam}.CalendarDate"
        y, mo, d = (project(cd, x, V("date")) for x in ("year", "month", "day"))

        def divides(n: int) -> dict:
            return prim("equality.equal", prim("math.mod", y, int_lit(n)), {"optional": int_lit(0)})

        def eq(a: dict, n: int) -> dict:
            return prim("equality.equal", a, int_lit(n))

        def ors(xs: list[dict]) -> dict:
            t = xs[0]
            for x in xs[1:]:
                t = prim("logic.or", t, x)
            return t

        def ands(xs: list[dict]) -> dict:
            t = xs[0]
            for x in xs[1:]:
                t = prim("logic.and", t, x)
            return t
        leap = prim("logic.or", prim("logic.and", divides(4), prim("logic.not", divides(100))), divides(400))
        length = if_else(eq(mo, 2), if_else(leap, int_lit(29), int_lit(28)),
                         if_else(ors([eq(mo, 4), eq(mo, 6), eq(mo, 9), eq(mo, 11)]), int_lit(30), int_lit(31)))
        calendar = ands([prim("ordering.gte", mo, int_lit(1)), prim("ordering.lte", mo, int_lit(12)),
                         prim("ordering.gte", d, int_lit(1)), prim("ordering.lte", d, length)])

        def no_earlier(e: tuple) -> dict:  # (y, m, d) no earlier than e, year, then month, then day
            return ors([prim("ordering.gt", y, int_lit(e[0])),
                        ands([eq(y, e[0]), prim("ordering.gt", mo, int_lit(e[1]))]),
                        ands([eq(y, e[0]), eq(mo, e[1]), prim("ordering.gte", d, int_lit(e[2]))])])

        def no_later(e: tuple) -> dict:
            return ors([prim("ordering.lt", y, int_lit(e[0])),
                        ands([eq(y, e[0]), prim("ordering.lt", mo, int_lit(e[1]))]),
                        ands([eq(y, e[0]), eq(mo, e[1]), prim("ordering.lte", d, int_lit(e[2]))])])
        body = ands([calendar, no_earlier(dr["from"]), no_later(dr["to"])])
        f, t = ("-".join(f"{x:0{w}d}" for x, w in zip(e, (4, 2, 2))) for e in (dr["from"], dr["to"]))
        doc = (f"Term {dr['bound']}: whether a calendar date lies in it, from {f} through {t}; Term calendar date (a month "
               "from 1 through 12, a day from 1 through the month's length); Term month length by Term calendar, the "
               "Gregorian calendar of ISO 8601 run back (February 29 days in a year divisible by 4 and not by 100 unless "
               "by 400, else 28; April, June, September, November 30; every other month 31)")
        return term_def(f"{self.svc}.in{camel(dr['bound'])}", [("date", V(cd))], B, body, doc)

    def range_bound(self, b: str) -> bool:
        """A bound whose Term is a range the deployment admits (Invitation's Term lifespan bounds)."""
        return bool(re.match(r"the deployment's admitted range for an? ", self.lx.terms.get(b, "")))

    def computed_bound(self, b: str) -> bool:
        """A bound whose Term is a value computed from fields and inputs (Invitation's `Term expiry bound: (initiation
        instant + lifespan)`), no value the deployment declares."""
        return bool(re.match(r"`?\([a-z_ ]+ \+ [a-z_ ]+\)`?(?: —|$)", self.lx.terms.get(b, "")))

    def unbounded_bound(self, b: str) -> bool:
        """A bound whose Term lets it be unbounded (Credential's `Term default validity: ... which EXCEEDS zero OR EQUALS
        unbounded`): lowered as an optional whole number of seconds, none being unbounded."""
        return "EQUALS unbounded" in self.lx.terms.get(b, "")

    def now_plus(self, t: str) -> str | None:
        """A Term of declared arithmetic `(now + <bound>)` (Credential's Term default expiry): the bound; or `(now + the
        <bound> of the call's <word>)`, the bound a setting per value of the word (per_value)."""
        m = re.match(r"\(now \+ ([a-z ]+)\)", self.lx.terms.get(t or "", ""))
        if m and m.group(1) in self.bounds:
            return m.group(1)
        m = re.match(r"\(now \+ the ([a-z ]+) of the call's ([a-z ]+)\)", self.lx.terms.get(t or "", ""))
        return m.group(1) if m and m.group(1) in self.bounds and self.per_value(m.group(1)) == m.group(2) else None

    def per_value(self, b: str) -> str | None:
        """A bound of Term bounds the deployment declares one value of for each value of a word (Credential's `Term
        default validity: the duration the deployment declares for a credential type, ...`): the word, or None."""
        m = R.PER_VALUE.match(self.lx.terms.get(b, "")) if b in self.bounds else None
        return m.group(1) if m and (m.group(1) in self.lx.fields or any(m.group(1) in a.inputs
                                                                         for a in self.lx.actions.values())) else None

    @staticmethod
    def per_value_fn(b: str) -> str:
        """The runtime's piece for a setting per value: `<bound>For`, the bound for a value (`defaultValidityFor`), a name
        apart from a bound of one value (the unbounded form's `defaultValidity`, which a page at its pin still reads)."""
        return lower_camel(b) + "For"

    def per_value_of(self, b: str, act: R.Action, addressed: str | None) -> dict:
        """The value of the word a setting per value is declared for, in a call: the call's input of that word, else
        the addressed record's field of it (`the call's credential type`: Register takes it, Rotate's credential
        carries it)."""
        w = self.per_value(b)
        if w in act.inputs:
            return V(lower_camel(w))
        if addressed and w in self.lx.fields:
            return project(self.rec_t, lower_camel(self.lx.fields[w]), V(addressed))
        raise NoForm(act.name, f"the {w} the {b} is declared for: no input and no addressed record carries it")

    def plus_seconds(self, d: str) -> tuple[str, str] | None:
        """A Term defined by the declared sum of an instant field and a whole number of seconds, in the page's code
        names (Session's `Term expiry deadline: \`(issued_at + session_duration)\``): the field and the input."""
        m = re.match(r"`\(([a-z_]+) \+ ([a-z_]+)\)`", d or "")
        # (Invitation's `Term expiry bound: (initiation instant + lifespan)`: the same sum in the page's own words)
        mp = re.match(r"\(([a-z ]+ instant) \+ ([a-z ]+)\)(?: —|$)", d or "")
        if mp and mp.group(1) in self.lx.fields:
            fld, inp = mp.group(1), mp.group(2)
            if not any(inp in a.inputs and self.input_type(inp) == I32 for a in self.lx.actions.values()):
                return None
            return fld, inp
        if not m:
            return None
        fld = next((f for f, c in self.lx.fields.items() if c == m.group(1) and "instant" in f), None)
        inp = m.group(2).replace("_", " ")
        if not fld or not any(inp in a.inputs and self.input_type(inp) == I32 for a in self.lx.actions.values()):
            return None
        return fld, inp

    def blank_int(self, inp: str) -> bool:
        """A whole-number input a rule of the page compares to blank (Session's session duration, which the call may
        leave out): GRACE-lang Term blank, of a whole number, is its absence (the runtime's isBlankInt)."""
        return self.input_type(inp) == I32 and (
            bool(re.search(rf"\b{re.escape(inp)} (?:EQUALS|DOES NOT EQUAL) blank\b", self.text))
            or self.blank_not_malformed(inp))

    def row_value(self, d: dict, label: str, env: dict) -> dict:
        """`the <field> of <phrase>`, a field of one <owner> row per <noun> (lower_types.per_rows): the row whose
        <noun> EQUALS the phrase, read in the transaction, bound once; where none stands, the value the page begins
        the field at (`The log MUST begin the <field> of EVERY <noun> at one`)."""
        key = (d["owner"], d["per"])
        if key not in self.rows or "of" not in d:
            raise NoForm(label, f"a field of {d.get('owner')!r} per {d.get('per')!r} with no row form")
        r = self.rows[key]
        m = re.search(rf"MUST begin the {re.escape(d['field'])} of EVERY {re.escape(d['per'])} at (\w+)\.", self.text)
        if not (m and m.group(1) in NUMBERS):
            raise NoForm(label, f"no rule begins the {d['field']} of a {d['per']} at a number the lowering reads")
        of = self.value(d["of"], label, env)
        name = lower_camel(d["per"]) + "Row"
        if name in env.setdefault("rows_of", {}) and not self.same_term(env["rows_of"][name], of):
            raise NoForm(label, f"two {d['per']} rows in one call")
        if name not in env["lets"]:
            x = "r"
            env["lets"][name] = prim("lists.find", lam(x, V(r["type"]), prim(
                "equality.equal", project(r["type"], lower_camel(self.lx.fields[d["per"]]), V(x)), of)),
                project(self.read_t, r["records"], V("reads")))
            env["rows_of"][name] = of
        x = "row"
        return prim("optionals.match", V(name), int_lit(NUMBERS[m.group(1)]),
                    lam(x, V(r["type"]), project(r["type"], lower_camel(self.lx.fields[d["field"]]), V(x))))

    def following(self, sh: dict, of: dict, label: str, env: dict) -> dict:
        """A Term defined `of a <noun>, (<field> + <n>)`: the declared arithmetic (GRACE-lang Closed vocabulary 9) on
        the <noun>'s <field>, for the <noun> the effect names."""
        d = sh.get("detail") or {}
        m = re.match(r"of an? ([a-z]+), \(([a-z ]+) \+ (\d+|one|two)\)", d.get("definition", ""))
        if not (m and m.group(2) in self.lx.field_of):
            raise NoForm(label, f"Term {d.get('term')} in no arithmetic form the lowering reads")
        n = int(m.group(3)) if m.group(3).isdigit() else NUMBERS[m.group(3)]
        base = self.row_value({"field": m.group(2), "owner": self.lx.field_of[m.group(2)], "per": m.group(1),
                               "of": of}, label, env)
        return prim("math.add", base, int_lit(n))

    def outcome_type(self, act: R.Action) -> list[dict]:
        name = f"{self.seam}.{camel(act.name)}Outcome"
        ans = act.answers[0] if act.answers else "ok"
        return [type_def(name, annotated({"record": [
            {"name": "answer", "type": self.answer_kind(act)[1]}, {"name": "writes", "type": {"list": V(self.write_t)}}]},
            f"What {act.name} answers when admitted ({ans}), and the writes it asks of the transaction"))]

    def carried_state(self, m: str) -> str | None:
        """A refusal carrying a value of the status (Invitation's `already-resolved(stored terminal)`, Term stored
        terminal: accepted | declined | revoked, each a member of the status): the Term that names the value, else None."""
        mm = re.fullmatch(r"[a-z-]+\(([a-z ]+)\)", m)
        if not mm:
            return None
        vs = self.value_set(self.lx.listed(mm.group(1))) or []
        return mm.group(1) if vs and all(self.lx.members.get(v) == self.lx.state for v in vs) else None

    def rejection(self, rej_t: str, m: str, env: dict | None = None) -> dict:
        """One refusal: its member, carrying the addressed record's status where the refusal names a value of it
        (Invitation Operation 17: `A resolving write answering already-resolved MUST name the invitation's status`)."""
        if "(" not in m:
            return inject(rej_t, lower_camel(m))
        if not self.carried_state(m) or not (env or {}).get("addressed"):
            raise NoForm(m, f"a refusal carrying a value the lowering does not read: {m}")
        return inject(rej_t, lower_camel(m.split("(")[0]),
                      project(self.rec_t, lower_camel(self.lx.state_proj), V(env["addressed"])))

    def rejection_type(self, act: R.Action, members: list[str]) -> dict:
        return type_def(f"{self.seam}.{camel(act.name)}Rejection", annotated(
            {"union": [{"name": lower_camel(m.split("(")[0]), "type": V(self.state_t) if self.carried_state(m) else "unit"}
                       for m in members]},
            f"The refusals {act.name}'s guards answer, in its refuses line's order"))

    # ---- the run: a field whose values run from the first to the last with none missing -------------------------
    def read_run(self) -> dict | None:
        """`For each <x>, the atom MUST hold ONE <group record>, the <field>s running from the first <field> to the
        last with none missing` (Ordering 1): the <field> of the records one <group record> holds (Identity: the group
        record by its key) runs from the value Term first <field> gives (`the place 1`) up by one, none missing. Every
        write that changes which records a group holds, or the field of one of them, renumbers the group so the run
        holds, keeping the others' relative order (Ordering's Invariant 2.1, 2.2): one form, read once."""
        # `For each sequence key, ...` (Ordering 1 since unit `app: lists keep the person's order, a new list at the
        # bottom`, 2026-12-08): the <x> may be a phrase of several words
        m = re.search(r"^(\w[\w ]*? \d+): For each \w[\w ]*?, the atom MUST hold ONE (\w+), the (\w+)s running from the first "
                      r"\3 to the last with none missing\.$", self.text, re.M)
        if not m:
            return None
        label, grp, fld = m.groups()
        gkey = self.lx.identities.get(grp)
        mf = re.match(rf"the {re.escape(fld)} (\d+)\b", self.lx.terms.get(f"first {fld}", ""))
        if not (gkey in self.keys and fld in self.lx.fields and mf):
            raise NoForm(label, f"a run of {fld!r} in {grp!r} with no key, field or first {fld} the lowering reads")
        return {"label": label, "group": grp, "key": gkey, "field": fld, "first": int(mf.group(1))}

    def run_proj(self, f: str, x: dict) -> dict:
        return project(self.rec_t, lower_camel(self.lx.fields[f]), x)

    def run_members(self, gval: dict, exclude: list[dict] | dict | None = None) -> dict:
        """The records of one group the transaction read, in the run's order, those the call takes out left out:
        `exclude` is one record or a list term of them, compared by every key part."""
        r, x = "r", "x"
        run = self.run
        cond = prim("equality.equal", self.run_proj(run["key"], V(r)), gval)

        def same(a, b):
            c = None
            for k in self.keys:
                e = prim("equality.equal", self.run_proj(k, a), self.run_proj(k, b))
                c = e if c is None else prim("logic.and", c, e)
            return c
        if isinstance(exclude, dict) and "variable" in exclude:
            cond = prim("logic.and", cond, prim("logic.not", same(V(r), exclude)))
        elif exclude is not None:
            cond = prim("logic.and", cond, prim("logic.not", prim("optionals.isGiven", prim(
                "lists.find", lam(x, V(self.rec_t), same(V(r), V(x))), exclude["list"]))))
        return prim("lists.sortBy", lam(r, V(self.rec_t), self.run_proj(run["field"], V(r))),
                    prim("lists.filter", lam(r, V(self.rec_t), cond), project(self.read_t, lower_camel(self.lx.records), V("reads"))))

    def run_writes(self, seq: dict, name: str) -> dict:
        """Renumber a group: the records in `seq` take the run's values from the first up, and each whose value
        changes is written (a record stands as given)."""
        run, r, n = self.run, "r", "n"
        fld = lower_camel(self.lx.fields[run["field"]])
        moved = record(self.rec_t, [(lower_camel(p), V(n) if lower_camel(p) == fld else project(self.rec_t, lower_camel(p), V(r)))
                                    for ph, p in self.lx.fields.items() if ph not in self.lx.field_of])
        body = if_else(prim("equality.equal", project(self.rec_t, fld, V(r)), V(n)), {"list": []},
                       {"list": [inject(self.write_t, "record", moved)]})
        first = int_lit(run["first"])
        return let([(name, seq)], prim("lists.concat", prim(
            "lists.zipWith", lam(r, V(self.rec_t), lam(n, I32, body)), V(name),
            prim("math.range", first, prim("math.add", first, prim("lists.length", V(name)))))))

    def run_value(self, term: str, label: str, env: dict) -> dict:
        """A Term of the run read as arithmetic (GRACE-lang Closed vocabulary 9 keeps arithmetic in declarations):
        `the <field> <n>`; `the <field> equal to the number of <records> a <group> holds` (the length of the group
        the call names); `the <field> one after the <term>`."""
        run, d = self.run, self.lx.terms.get(term, "")
        f = re.escape(run["field"])
        if (m := re.match(rf"the {f} (\d+)\b", d)):
            return int_lit(int(m.group(1)))
        if re.match(rf"the {f} equal to the number of {re.escape(self.lx.records)} an? {re.escape(run['group'])} holds\b", d):
            if run["key"] not in env.get("inputs", []):
                raise NoForm(label, f"Term {term}: the call names no {run['group']} by its {run['key']}")
            return prim("lists.length", self.run_members(V(lower_camel(run["key"]))))
        if (m := re.match(rf"the {f} one after the ([a-z ]+?)(?:,|\.|$)", d)) and m.group(1) in self.lx.terms:
            return prim("math.add", self.run_value(m.group(1), label, env), int_lit(1))
        raise NoForm(label, f"Term {term} in no arithmetic form of the run: {d[:60]!r}")

    # ---- values and conditions ------------------------------------------------------------------------
    def value(self, sh: dict, label: str, env: dict) -> dict:
        k, d = sh["shape"], sh.get("detail") or {}
        if k == "input" and d.get("each") and env.get("pair") and self.pairs:
            # (a part of the pair the condition is tested on: Deletion Record Operation 29, 30)
            return project(self.pairs["type"], lower_camel(d["each"]), V(env["pair"]))
        if k == "input":
            return V(lower_camel(d["input"]))
        if k == "member" and d.get("member") in env.get("inputs", []) and d.get("member") in self.lx.fields \
                and self.lx.members.get(d["member"]) != self.lx.state:
            # `IF context EQUALS blank` (Invitation Operation 2): a member of a Term's value set of fields (Term
            # property: ... | context | ...) that the action takes as an input is that input (resolve.as_input)
            return V(lower_camel(d["member"]))
        if k == "derived" and d.get("by") == "normalize":
            inner = self.value(d["of"], label, env)
            inp = d["of"]["detail"]["input"]
            n = "normalized" + camel(inp)
            piece = "normalize" + camel(inp) if inp in self.normalized else "normalize"
            env.setdefault("lets", {})[n] = app(project(self.rt_t, piece, V("rt")), inner)
            return V(n)
        if k == "derived" and d.get("term") in self.trimmed and self.trimmed[d["term"]] in env.get("inputs", []):
            n = lower_camel(d["term"])
            env.setdefault("lets", {})[n] = app(project(self.rt_t, "trim", V("rt")),
                                                V(lower_camel(self.trimmed[d["term"]])))
            return V(n)
        if k == "constant" and (d.get("constant") == "injected now" or (d.get("constant") == "now" and re.search(
                r"\bclock reading at the call\b", self.lx.terms.get("now", "")))):
            # `now` where Term now is the clock reading at the call (Credential: `as Execution Contract Logic
            # confinement 11 declares it`): the injected now
            return project(self.read_t, "now", V("reads"))
        if k == "constant" and d.get("constant") == "allocated" and (d.get("field") == self.key
                                                                     or d.get("field") in self.allocated_more):
            # GRACE-lang Term effect verbs, give: a value the host allocates (the page's Identity rule allocating it)
            return project(self.read_t, "allocated" + camel(d["field"]), V("reads"))
        if k == "constant" and d.get("constant") == "supplied" and d.get("term") in self.supplied:
            # Execution Contract Logic confinement 3: the host injects the value the app supplies at the seam
            return project(self.read_t, lower_camel(d["term"]), V("reads"))
        if k == "field" and d.get("per") and "of" in d:
            return self.row_value(d, label, env)
        if k == "constant" and self.zero(d):
            return int_lit(0)
        if k == "constant" and d.get("bound") in self.bounds and self.computed_bound(d["bound"]) \
                and (ps := self.plus_seconds(self.lx.terms.get(d["bound"], ""))) and ps[1] in env.get("inputs", []):
            # `record the expiry bound as expiry instant` (Invitation Operation 12, Term expiry bound: (initiation
            # instant + lifespan)): the sum, as the derived form below reads it
            return self.value({"shape": "derived", "detail": {"term": d["bound"],
                                                              "definition": self.lx.terms[d["bound"]]}}, label, env)
        if k == "constant" and d.get("bound") in self.bounds:
            return project(self.rt_t, lower_camel(d["bound"]), V("rt"))
        if k == "derived" and (bnd := self.keep_ends().get(d.get("term"))):
            # `the end bound` (Idempotency Result Memo Term end bound: `(now + the memo window)`): the call's one reading of
            # now and the deployment's bound in seconds, as the runtime adds them
            return app(project(self.rt_t, "instantPlusSeconds", V("rt")), project(self.read_t, "now", V("reads")),
                       project(self.rt_t, lower_camel(bnd), V("rt")))
        if k == "derived" and (ps := self.plus_seconds(d.get("definition", ""))) and ps[1] in env.get("inputs", []):
            # the instant the action stamps the field from (one stamp rule of the action), and the input as the call
            # carries it or as its default takes its place
            fld, inp = ps
            src = [x for r in self.resolved.values() if r["label"] in env.get("effects", [])
                   for sh in [r["shapes"]] if sh and sh[0]["shape"] == "effect" and sh[0]["detail"].get("verb") == "stamp"
                   and len(sh) == 3 and (sh[1].get("detail") or {}).get("field") == fld for x in [sh[2]]]
            # (Invitation Operation 11: `record now as initiation instant`, the record verb's form of a stamp)
            src += [{"shape": "constant", "text": "now", "detail": {"constant": "now"}}
                    for r in self.resolved.values() if r["label"] in env.get("effects", []) and not r.get("cond")
                    for sh in [r["shapes"]] if sh and sh[0]["shape"] == "effect" and sh[0]["detail"].get("verb") == "record"
                    and any((x.get("detail") or {}).get("constant") == "now" and (x.get("detail") or {}).get("as") == fld
                            for x in sh[1:])]
            if len(src) != 1:
                raise NoForm(label, f"Term {d['term']}: no one stamp of {fld} in the action")
            x = lower_camel(inp)
            return app(project(self.rt_t, "instantPlusSeconds", V("rt")), self.value(src[0], label, env),
                       V(x + "Taken") if inp in env.get("taken", ()) else V(x))
        if k == "derived" and d.get("term") and self.run and not d.get("by"):
            return self.run_value(d["term"], label, env)
        if k == "derived" and d.get("by") == "derive" and any(v == ("derive", d.get("field")) for v in self.seam_fns.values()):
            # `the verifier derived from the credential material as the verifier` (Credential Operation 11, 59): what the host's run of the derivation function derived
            return project(self.read_t, lower_camel(f"derived {d['field']}"), V("reads"))
        if k == "field" and d.get("which") == "new" and d.get("role") and d.get("field") == self.key and self.key:
            # `the successor's credential id` (Credential Operation 39, 41): the key the host allocates for the call,
            # which the successor is assigned (Operation 58)
            return project(self.read_t, "allocated" + camel(self.key), V("reads"))
        if k == "field" and d.get("which") == "addressed" and env.get("addressed"):
            return project(self.rec_t, lower_camel(self.lx.fields[d["field"]]), V(env["addressed"]))
        if k == "field" and d.get("which") == "addressed" and not env.get("addressed") and d.get("field") in self.lx.fields \
                and (x := next((i for i in env.get("inputs", []) if i == d["field"]
                                or i.replace(" ", "_") == self.lx.fields[d["field"]]), None)):
            # `An admitted initiate MUST record inviter reference, context and offered scope` (Invitation Operation 9):
            # a call that looks up no record records each field from the input of its name or its Projection
            # (Execution Contract Input 4)
            return V(lower_camel(x))
        if k == "field" and d.get("which") == "that" and "that" in env:
            return project(self.rec_t, lower_camel(self.lx.fields[d["field"]]), V(env["that"]))
        raise NoForm(label, f"no value form for the {k} shape {json.dumps(d)[:80]}")

    def cond(self, c: dict, label: str, env: dict) -> dict:
        if "and" in c or "or" in c:
            xs = c.get("and") or c.get("or")
            if "or" in c and "inputs" in env:
                # `IF a list id OR an item id a writing action is given EQUALS blank` (Ordering Operation 1), a rule of
                # several actions: an arm on an input this action is not given holds of no call of it
                xs = [x for x in xs if not ("cmp" in x and x["left"].get("shape") == "input"
                                            and x["left"]["detail"]["input"] not in env["inputs"])]
                if not xs:
                    raise NoForm(label, "no arm of the OR names an input of the action")
                if len(xs) == 1:
                    return self.cond(xs[0], label, env)
            parts = [self.cond(x, label, env) for x in xs]
            op = "logic.and" if "and" in c else "logic.or"
            t = parts[0]
            for p in parts[1:]:
                t = prim(op, t, p)
            return t
        if "cmp" in c:
            if c["cmp"] == "IsIn":
                # `credential material IS IN the empty materials` (Credential Operation 2, 31): the grammar's IS IN, the
                # positive of the IS NOT IN the other atoms write
                c = {**c, "cmp": "In"}
            lt, rt = c["left"], c["right"]
            sup = [x for x in (lt, rt) if x["shape"] == "input" and (x.get("detail") or {}).get("supplied")
                   and (x.get("detail") or {}).get("optional")]
            if c["cmp"] in ("Precedes", "NotPrecedes") and sup:
                # `IF now DOES NOT PRECEDE a supplied expiry instant` (Credential Operation 5, 63): an optional instant the
                # call carries, compared in time order (rt.instantKey); a call that carries none supplies none, so the
                # comparison holds of no such call (Earned vocabulary 28, `a supplied X`)
                key = project(self.rt_t, "instantKey", V("rt"))
                cmp = prim("ordering.lt", app(key, self.value(lt, label, env)), app(key, self.value(rt, label, env)))
                if c["cmp"] == "NotPrecedes":
                    cmp = prim("logic.not", cmp)
                given = prim("logic.not", app(project(self.rt_t, "isBlank", V("rt")), self.value(sup[0], label, env)))
                for term in self.asked_terms(sup[0]["detail"].get("field")):
                    # Term supplied expiry instant: DOES NOT EQUAL blank AND DOES NOT EQUAL no expiry
                    given = prim("logic.and", given, prim("logic.not", self.asked_eq(self.value(sup[0], label, env), term)))
                return prim("logic.and", given, cmp)
            if c["cmp"] == "Equals" and (rt.get("detail") or {}).get("constant") == "asked value":
                # `expiry instant EQUALS no expiry` (Credential Operation 85, 86): the input carries the Term's value
                return self.asked_eq(self.value(lt, label, env), rt["detail"]["term"])
            if c["cmp"].startswith("Not"):
                return prim("logic.not", self.cond({**c, "cmp": c["cmp"][3:]}, label, env))
            if lt["shape"] == "input" and (lt.get("detail") or {}).get("each") and self.pairs \
                    and lt["detail"]["input"] == self.pairs["input"] and not env.get("pair"):
                # `IF a key word EQUALS blank`, `... a key value's value EXCEEDS the reference cap` (Deletion Record
                # Operation 29, 30): the comparison holds of one pair of the list the call supplies, its part tested on
                # its own (value() reads the part of the pair `p`) (unit `proof: generated checks for Deletion Record`)
                body = self.cond(c, label, {**env, "pair": "p"})
                return prim("optionals.isGiven", prim("lists.find", lam("p", V(self.pairs["type"]), body),
                                                      V(lower_camel(lt["detail"]["input"]))))
            if c["cmp"] == "Exceeds" and lt["shape"] == "derived" and self.pairs \
                    and (lt.get("detail") or {}).get("count of") == self.pairs["input"] and (rt.get("detail") or {}).get("bound"):
                # `IF the count of the call's key values EXCEEDS the key value cap` (Deletion Record Operation 32): how
                # many pairs the call supplies, against the bound
                return prim("ordering.gt", prim("lists.length", V(lower_camel(self.pairs["input"]))),
                            self.value(rt, label, env))
            if lt["shape"] == "inputs" and (lt.get("detail") or {}).get("any"):
                # `IF a string input EXCEEDS the string cap` (Permissions String 6): the comparison holds of any one of
                # the action's string inputs, each compared on its own
                # a whole-number input is no string input (Session's session duration beside String 7)
                ins = [i for i in lt["detail"]["inputs"] if i in env.get("inputs", lt["detail"]["inputs"])
                       and self.input_type(i) != I32]
                if not ins:
                    raise NoForm(label, "a string input: the action takes none of the rule's inputs")
                return self.cond({"or": [{**c, "left": {"shape": "input", "detail": {"input": i}}} for i in ins]},
                                 label, {**env, "inputs": env.get("inputs", ins)})
            if c["cmp"] == "Equals" and (rt.get("detail") or {}).get("constant") == "unbounded" \
                    and self.unbounded_bound((lt.get("detail") or {}).get("bound", "")):
                # `the default validity EQUALS unbounded` (Credential Operation 13, 71): the deployment declared none
                return prim("logic.not", prim("optionals.isGiven", project(self.rt_t, lower_camel(lt["detail"]["bound"]),
                                                                           V("rt"))))
            if c["cmp"] == "Equals" and (rt.get("detail") or {}).get("constant") == "blank" and lt["shape"] == "field" \
                    and (lt.get("detail") or {}).get("record") == self.lx.record \
                    and lt["detail"].get("field") in self.lx.fields and not self.is_required(lt["detail"]["field"]):
                # `the task's removal instant EQUALS blank` (Task Operation 71): an optional field of the record holds
                # none (GRACE-lang Term blank: a value that is absent), not a string's blankness
                return prim("logic.not", prim("optionals.isGiven", self.value(lt, label, env)))
            if c["cmp"] == "Equals" and (rt.get("detail") or {}).get("constant") == "blank":
                piece = "isBlankInt" if lt["shape"] == "input" and self.blank_int(lt["detail"]["input"]) else "isBlank"
                if lt["shape"] == "input" and self.blank_structured(lt["detail"]["input"]):
                    # (Deletion Record Operation 26: `continuation key DOES NOT EQUAL blank`, a structured input)
                    piece = "isBlank" + camel(lt["detail"]["input"])
                return app(project(self.rt_t, piece, V("rt")), self.value(lt, label, env))
            if c["cmp"] == "Exceeds" and lt["shape"] == "input" and self.input_type(lt["detail"]["input"]) == I32 \
                    and rt["shape"] == "constant" and self.zero(rt.get("detail") or {}):
                # `the session duration DOES NOT EXCEED the zero duration` (Session Operation 8): whole numbers compared
                return prim("ordering.gt", self.value(lt, label, env), self.value(rt, label, env))
            if c["cmp"] == "Equals" and rt["shape"] == "member" and lt["shape"] == "derived" \
                    and (lt.get("detail") or {}).get("term") in self.seam_sets \
                    and (rt.get("detail") or {}).get("member") in self.seam_sets[lt["detail"]["term"]]:
                # a value read at the seam against one of its members (Actor Identity's `registry answer EQUALS
                # unreachable`)
                t = lt["detail"]["term"]
                return prim("equality.equal", project(self.read_t, lower_camel(t), V("reads")),
                            inject(self.seam_set_t(t), lower_camel(rt["detail"]["member"])))
            if c["cmp"] == "Equals" and rt["shape"] == "member" and self.lx.members.get((rt.get("detail") or {}).get("member")) == self.lx.state:
                return prim("equality.equal", self.value(lt, label, env), inject(self.state_t, rt["detail"]["member"]))
            if c["cmp"] == "Exceeds" and (rt.get("detail") or {}).get("bound"):
                ld = lt.get("detail") or {}
                if lt["shape"] == "input" and self.input_type(ld.get("input", "")) == BIN:
                    return prim("ordering.gt", app(project(self.rt_t, "byteLength", V("rt")), self.value(lt, label, env)),
                                self.value(rt, label, env))
                return prim("ordering.gt", prim("strings.length", self.value(lt, label, env)),
                            self.value(rt, label, env))
            if c["cmp"] == "Precedes" and lt["shape"] == "input" and rt["shape"] == "input" \
                    and all(self.instant_input(x["detail"]["input"]) for x in (lt, rt)):
                # `IF window end PRECEDES window start` (Deletion Record Operation 18): two instants the call carries,
                # compared as instants (Execution Contract Logic confinement 10)
                key = project(self.rt_t, "instantKey", V("rt"))
                return prim("ordering.lt", app(key, self.value(lt, label, env)), app(key, self.value(rt, label, env)))
            if c["cmp"] == "Precedes" and lt["shape"] == "constant" and (lt.get("detail") or {}).get("constant") == "now" \
                    and rt["shape"] == "field" and (rt.get("detail") or {}).get("which") == "addressed" \
                    and env.get("addressed") and self.instant_field((rt.get("detail") or {}).get("field", "")):
                # `IF now PRECEDES the memo's memo end` (Idempotency Result Memo Operation 4, 8, 9, 10, 12): the call's one
                # reading of now against an instant field of the record the call found, as window_cond compares them
                # (Execution Contract Logic confinement 10), with no state's half
                key = project(self.rt_t, "instantKey", V("rt"))
                return prim("ordering.lt", app(key, self.value(lt, label, env)), app(key, self.value(rt, label, env)))
            if c["cmp"] == "In" and rt["shape"] == "constant" and self.date_range \
                    and (rt.get("detail") or {}).get("bound") == self.date_range["bound"]:
                # `the due day IS NOT IN the date range` (Due Date Operation 3): the generated membership (date_range_def)
                # of the year, month and day the runtime reads from the value
                return app(V(f"{self.svc}.in{camel(self.date_range['bound'])}"),
                           app(project(self.rt_t, "readDate", V("rt")), self.value(lt, label, env)))
            if c["cmp"] == "In" and rt["shape"] == "constant" and self.range_bound((rt.get("detail") or {}).get("bound", "")):
                # `the lifespan IS NOT IN the lifespan bounds` (Invitation Operation 3): the deployment's range, the
                # runtime's
                return app(project(self.rt_t, "in" + camel(rt["detail"]["bound"]), V("rt")), self.value(lt, label, env))
            if c["cmp"] == "In" and rt["shape"] == "derived" and (ms := self.state_subset((rt.get("detail") or {}).get("term"))):
                # `the invitation's status IS IN the stored terminals` (Invitation Operation 16; Term stored terminal:
                # accepted | declined | revoked, each a member of the status): the status equals one of them
                lv = self.value(lt, label, env)
                t = None
                for mem in ms:
                    e = prim("equality.equal", lv, inject(self.state_t, mem))
                    t = e if t is None else prim("logic.or", t, e)
                return t
            if c["cmp"] == "In" and rt["shape"] == "derived" and (ws := self.word_set((rt.get("detail") or {}).get("term"), lt)):
                # `the actor type IS NOT IN the actor types` (Actor Identity Operation 52; Term actor types: human | ai, each a
                # Member of the field): the value equals one of the words, compared with each in turn
                lv = self.value(lt, label, env)
                t = None
                for w in ws:
                    e = prim("equality.equal", lv, {"literal": {"string": w}})
                    t = e if t is None else prim("logic.or", t, e)
                return t
            if c["cmp"] == "In" and rt["shape"] == "derived" and (rt.get("detail") or {}).get("term") in self.member_sets:
                # `the normalized email IS NOT IN the valid emails` (Profile Operation 2): the Term's set, the runtime's
                return app(project(self.rt_t, "in" + camel(rt["detail"]["term"]), V("rt")), self.value(lt, label, env))
            if c["cmp"] == "In" and rt["shape"] == "derived" and (rt.get("detail") or {}).get("range") and self.run:
                # `IS IN the whole numbers from the first place to the last`: both ends inside
                rg, v = rt["detail"]["range"], self.value(lt, label, env)
                return prim("logic.and", prim("ordering.gte", v, self.run_value(rg["from"], label, env)),
                            prim("ordering.lte", v, self.run_value(rg["to"], label, env)))
            if c["cmp"] == "Equals" and rt["shape"] in ("field", "derived", "input") \
                    and lt["shape"] in ("field", "derived", "input"):
                lv, rv = self.value(lt, label, env), self.value(rt, label, env)
                opt = [x["shape"] == "field" and (x.get("detail") or {}).get("field") in self.lx.fields
                       and not self.is_required(x["detail"]["field"]) for x in (lt, rt)]
                if opt[0] != opt[1]:
                    # `the trimmed user name EQUALS the profile's user name` (Profile Operation 11, 13): the value as
                    # given against the optional field, so a field that holds none equals no value
                    lv, rv = (lv, {"optional": rv}) if opt[0] else ({"optional": lv}, rv)
                return prim("equality.equal", lv, rv)
            raise NoForm(label, f"no comparison form for {c['cmp']} against {json.dumps(rt.get('detail'))[:60]}")
        if "pred" in c:
            return self.pred(c["pred"], label, env)
        if "exists" in c and self.class_term(((c["exists"][0].get("detail") or {}).get("term"))):
            # `IF an effective-active credential EXISTS for the pair` (Credential Operation 6, 18), `... for the
            # credential id` (Operation 28, 29, the addressed record): the class's condition on the records the call read
            rec, of = (c["exists"] + [{}])[:2]
            t, neg = rec["detail"]["term"], rec["text"].startswith("no ")
            if (of.get("detail") or {}).get("input") == self.key and env.get("addressed"):
                x = self.class_cond(t, V(env["addressed"]), label)
            else:
                pr = self.pair_of(of, env, label)
                if pr is None:
                    raise NoForm(label, f"EXISTS ... for {of.get('text')!r}: no pair form")
                body = self.class_cond(t, V("r"), label)
                for f, val in pr:
                    body = prim("logic.and", prim("equality.equal",
                                                  project(self.rec_t, lower_camel(self.lx.fields[f]), V("r")), val), body)
                x = prim("optionals.isGiven", prim("lists.find", lam("r", V(self.rec_t), body),
                                                   project(self.read_t, lower_camel(self.lx.records), V("reads"))))
            return prim("logic.not", x) if neg else x
        if "exists" in c and (ke := self.key_exists(c)) is not None:
            # `IF a deletion record EXISTS for the destroyed pattern and the destroyed id` (Deletion Record
            # Operation 4): the lookup by the key's parts finds a record
            x = prim("optionals.isGiven", self.lookup_by_key())
            return prim("logic.not", x) if ke else x
        if "exists" in c and (ke := self.key_input_exists(c)) is not None:
            # `IF a due date EXISTS for the item reference` (Due Date Operation 6, 7, 13): the lookup by key finds a record
            x = prim("optionals.isGiven", self.lookup_by_key())
            return prim("logic.not", x) if ke else x
        if "exists" in c and (fe := self.field_exists(c)):
            # `IF an active assignment EXISTS for the task reference` (Assignment Operation 6, 49, 52): some record the
            # call read stands in the state and carries the value in the field
            _, f, val, st, neg = fe
            x = prim("optionals.isGiven", self.field_find(f, self.value(val, label, env), st))
            return prim("logic.not", x) if neg else x
        raise NoForm(label, f"no condition form for {list(c)}")

    def pred(self, p: dict, label: str, env: dict) -> dict:
        d = p.get("detail") or {}
        if d.get("predicate") == "carries other" and d.get("record") == self.lx.record and d.get("state") \
                and d.get("field") in self.lx.fields and all(f in self.lx.fields for f in d.get("where") or {}):
            # `the active assignment of the task reference carries an assignee reference other than the assignee
            # reference of the call` (Assignment Operation 66): a record the call read, in the state, carrying the
            # values named, whose field holds another value than the call's
            body = prim("logic.not", prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[d["field"]]),
                                                                    V("r")), self.value(d["than"], label, env)))
            for f, val in reversed(list(d["where"].items())):
                body = prim("logic.and", prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[f]), V("r")),
                                              self.value(val, label, env)), body)
            body = prim("logic.and", prim("equality.equal", project(self.rec_t, lower_camel(self.lx.state_proj), V("r")),
                                          inject(self.state_t, d["state"])), body)
            return prim("optionals.isGiven", prim("lists.find", lam("r", V(self.rec_t), body),
                                                  project(self.read_t, lower_camel(self.lx.records), V("reads"))))
        if d.get("predicate") == "exists" and d.get("except") == "addressed" and self.class_term(d.get("term")) \
                and env.get("addressed"):
            # `another effective-active credential EXISTS for the pair` (Credential Operation 65):
            # another record than the addressed one, of the class, for the addressed record's pair
            body = self.class_cond(d["term"], V("r"), label)
            for f, val in self.pair_of({"detail": {"term": d["for"]}}, {**env, "inputs": []}, label):
                body = prim("logic.and", prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[f]),
                                                                        V("r")), val), body)
            body = prim("logic.and", prim("logic.not", prim("equality.equal", project(
                self.rec_t, lower_camel(self.lx.fields[self.key]), V("r")), project(
                self.rec_t, lower_camel(self.lx.fields[self.key]), V(env["addressed"])))), body)
            x = prim("optionals.isGiven", prim("lists.find", lam("r", V(self.rec_t), body),
                                                project(self.read_t, lower_camel(self.lx.records), V("reads"))))
            return prim("logic.not", x) if d.get("negated") else x
        if d.get("predicate") == "declares" and self.per_value(d.get("setting") or ""):
            # `the credential type names no default validity` (Credential Operation 87, 88): the deployment's
            # declaration for the value named holds none
            x = prim("optionals.isGiven", app(project(self.rt_t, self.per_value_fn(d["setting"]), V("rt")),
                                              self.value(d["for"], label, env)))
            return prim("logic.not", x) if d.get("negated") else x
        if d.get("function") in self.seam_fns and d.get("predicate") in ("declares", "refuses", "answers"):
            # the deployment's function at the seam (Credential Operation 4, 22, 23, 66, 67, 68): the host's answer,
            # compared by equality with one of its members
            t = d["function"]
            kind, f = self.seam_fns[t]
            mem = "no function" if d["predicate"] == "declares" and d.get("negated") else "refused" \
                if d["predicate"] == "refuses" else ("no " + d["answer"] if d.get("negated") else d.get("answer", ""))
            if kind == "derive" and d["predicate"] == "declares" and not d.get("negated"):
                # `the credential type names a derivation function` (Credential Operation 2, 11, State 17): the host's
                # answer is any but no function, so the refused one names a function too
                return prim("logic.not", prim("equality.equal", project(self.read_t, lower_camel(t), V("reads")),
                                              inject(self.seam_set_t(t), lower_camel("no function"))))
            if kind == "derive" and mem in self.seam_sets[t]:
                return prim("equality.equal", project(self.read_t, lower_camel(t), V("reads")),
                            inject(self.seam_set_t(t), lower_camel(mem)))
            if kind == "check" and d["predicate"] == "declares":
                # `the credential type names no check function` (Credential Operation 4): whether the host's declaration
                # for the call's credential type holds one
                named = project(self.read_t, lower_camel(f"{t} named"), V("reads"))
                return named if not d.get("negated") else prim("logic.not", named)
            if kind == "check" and mem in ("match", "no match", "refused") and env.get("checked"):
                ans = V(env["check answer"]) if env.get("check answer") else \
                    app(project(self.read_t, lower_camel(t), V("reads")),
                        project(self.rec_t, lower_camel(self.lx.fields[f]), V(env["checked"])))
                return prim("equality.equal", ans, inject(self.seam_set_t(t), lower_camel(mem)))
            raise NoForm(label, f"Term {t}: no reading of {d['predicate']} {mem!r} here")
        if d.get("predicate") == "term" and d.get("record") == self.lx.record and d.get("which") == "addressed":
            return self.term_cond(d["term"], label, env)
        if d.get("predicate") == "window" and d.get("record") == self.lx.record and d.get("which") == "addressed" \
                and (w := self.window_term(d["term"])) and env.get("addressed"):
            # `the invitation reads lapsed` (Invitation Operation 20): the window reading its Term defines, of the
            # addressed record
            t = self.window_cond(w, V(env["addressed"]))
            return prim("logic.not", t) if d.get("negated") else t
        if d.get("predicate") == "malformed" and (d.get("of") or {}).get("shape") == "inputs" \
                and (d["of"].get("detail") or {}).get("any"):
            # `IF a string input of the call is malformed` (Deletion Record Operation 14, 19, 28): any one of the
            # action's string inputs malformed, each tested on its own, as a string input's cap is (Permissions String 6)
            ins = [i for i in d["of"]["detail"]["inputs"] if i in env.get("inputs", []) and self.input_type(i) != I32]
            if not ins:
                raise NoForm(label, "a string input: the action takes none of the rule's inputs")
            t = None
            for i in ins:
                x = self.pred({"detail": {**d, "of": {"shape": "input", "text": i, "detail": {"input": i}}}}, label, env)
                t = x if t is None else prim("logic.or", t, x)
            for e in d["of"]["detail"].get("each") or []:
                # (Deletion Record Operation 28: a key word or a key value's value of one pair the call supplies, each
                # a string input; unit `proof: generated checks for Deletion Record`)
                if self.pairs and e["input"] == self.pairs["input"] and e["input"] in env.get("inputs", []):
                    x = prim("optionals.isGiven", prim("lists.find", lam("p", V(self.pairs["type"]), app(
                        project(self.rt_t, "isMalformed", V("rt")), project(self.pairs["type"], lower_camel(e["each"]), V("p")))),
                        V(lower_camel(e["input"]))))
                    t = prim("logic.or", t, x)
            return prim("logic.not", t) if d.get("negated") else t
        if d.get("predicate") == "share" and self.pairs and (d.get("of") or {}).get("detail", {}).get("input") == self.pairs["input"] \
                and d.get("part") == self.pairs["parts"][0] and self.pairs["input"] in env.get("inputs", []):
            # `IF two key values of the call share a key word` (Deletion Record Operation 31): some pair of the list
            # whose word more than one pair carries (unit `proof: generated checks for Deletion Record`)
            kvs = V(lower_camel(self.pairs["input"]))
            word = lambda x: project(self.pairs["type"], lower_camel(d["part"]), V(x))  # noqa: E731
            same = prim("lists.filter", lam("q", V(self.pairs["type"]), prim("equality.equal", word("q"), word("p"))), kvs)
            return prim("optionals.isGiven", prim("lists.find", lam("p", V(self.pairs["type"]),
                                                                    prim("ordering.gt", prim("lists.length", same), int_lit(1))), kvs))
        if d.get("predicate") == "malformed" and self.pairs and (d.get("of") or {}).get("shape") == "input" \
                and (d["of"].get("detail") or {}).get("input") == self.pairs["input"] and not d["of"]["detail"].get("each"):
            # `IF the call's key values are malformed` (Deletion Record Operation 33): the runtime's test of the list
            # (Term key values: `malformed where it is not such a list`)
            return app(project(self.rt_t, "isMalformed" + camel(self.pairs["input"]), V("rt")), V(lower_camel(self.pairs["input"])))
        if d.get("predicate") in ("malformed", "omitted"):
            of = d["of"]
            od = of.get("detail") or {}
            if od.get("constant") == "supplied" and d["predicate"] == "malformed":
                piece = "isMalformed" + camel(od["term"])
                if "malformed" not in self.lx.terms.get(od["term"], ""):
                    raise NoForm(label, f"Term {od['term']} does not say what makes it malformed")
            elif of["shape"] == "input" and self.instant_input(od.get("input", "")) and d["predicate"] == "malformed":
                piece = "isMalformedInstant"   # (Deletion Record Operation 27: `window start is malformed`)
            elif of["shape"] == "input" and od.get("input") in self.structured and d["predicate"] == "malformed":
                piece = "isMalformed" + camel(od["input"])
                if "malformed" not in self.lx.terms.get(od["input"], ""):
                    raise NoForm(label, f"Term {od['input']} does not say what makes it malformed")
            elif of["shape"] == "input" and self.input_type(od.get("input", "")) == BIN:
                piece = "isMalformedBytes" if d["predicate"] == "malformed" else "isOmittedBytes"
            elif of["shape"] == "input" and self.input_type(od.get("input", "")) == I32 and d["predicate"] == "malformed":
                piece = "isMalformedInt"
                if (self.blank_int(od["input"]) and (of.get("text") or "").startswith("a supplied ")) \
                        or self.blank_not_malformed(od["input"]):
                    # `a supplied session duration is malformed` (Session Operation 55): one the call carries; and an
                    # input the page says is not malformed when blank (Ordering's destination, Execution Contract Input 1)
                    v = self.value(of, label, env)
                    return prim("logic.and", prim("logic.not", app(project(self.rt_t, "isBlankInt", V("rt")), v)),
                                app(project(self.rt_t, piece, V("rt")), v))
            elif d["predicate"] == "malformed" and d.get("optional"):
                # an optional string input the call may omit (Profile's `create(actor_id, email, optional user_name)`):
                # malformed only where it carries one; GRACE-lang Term blank holds of an absent value
                v = self.value(of, label, env)
                return prim("logic.and", prim("logic.not", app(project(self.rt_t, "isBlank", V("rt")), v)),
                            app(project(self.rt_t, "isMalformed", V("rt")), v))
            elif d["predicate"] == "malformed" and of["shape"] == "input" and self.string_cap_binds_every_input():
                # `IF the key is malformed` on a page whose Term string cap bounds every string input (Idempotency
                # Result Memo Operation 1, 2): malformed is the runtime's well-formed test, or a length over the string
                # cap (Shared vocabulary Term malformed: `over a cap`, Execution Contract Input 2)
                v = self.value(of, label, env)
                # (the length is asked of a string only: an input that is no string is malformed and is not measured)
                return if_else(app(project(self.rt_t, "isMalformed", V("rt")), v), {"literal": {"boolean": True}},
                               prim("ordering.gt", prim("strings.length", v), project(self.rt_t, "stringCap", V("rt"))))
            elif d["predicate"] == "malformed":
                piece = "isMalformed"
            else:
                raise NoForm(label, f"`omitted` of {of.get('text')!r}, an input of no type the lowering tests")
            return app(project(self.rt_t, piece, V("rt")), self.value(of, label, env))
        t = ((d.get("of") or {}).get("detail") or {}).get("term")
        if d.get("predicate") == "names" and (t, d.get("as")) in self.seam_names:
            # names it <word> as of the instant the rule gives, or as of now where it gives none (the Term says when
            # each action reads it): the instant it names it so from is given and no later than that instant
            at = self.value(d["as of"], label, env) if d.get("as of") else project(self.read_t, "now", V("reads"))
            key = project(self.rt_t, "instantKey", V("rt"))
            return prim("optionals.match", project(self.read_t, self.seam_names[(t, d["as"])], V("reads")),
                        {"literal": {"boolean": False}},
                        lam("from", S, prim("logic.not", prim("ordering.lt", app(key, at), app(key, V("from"))))))
        if d.get("predicate") == "matches":
            found = self.match_lookup(d, label, env)
            t = prim("optionals.isGiven", V(found))
            # `no active grant matches the pair` (Permissions Operation 1): the lookup quantified none negates
            none = ((d.get("left") or {}).get("detail") or {}).get("quant") == "none"
            return prim("logic.not", t) if d.get("negated") != none else t
        if d.get("predicate") == "term":
            return self.term_pred(d, label, env)
        if d.get("predicate") == "present" and d.get("record") == self.lx.record and d.get("which") == "addressed" \
                and d.get("field") in self.lx.fields and not self.is_required(d["field"]) and env.get("addressed"):
            # `the profile carries a user name` (Profile Operation 12, 23): the optional field holds a value
            t = prim("optionals.isGiven", project(self.rec_t, lower_camel(self.lx.fields[d["field"]]), V(env["addressed"])))
            return prim("logic.not", t) if d.get("negated") else t
        if d.get("predicate") == "exists" and d.get("record") == self.lx.record and d.get("where") \
                and not d.get("state") and all(f in self.lx.fields for f in d["where"]):
            # `a profile carries the normalized email` (Profile Operation 5): some record the call read carries each
            # value in its field
            r = "r"
            c = None
            for f, v in d["where"].items():
                e = prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[f]), V(r)),
                         self.value(v, label, env))
                c = e if c is None else prim("logic.and", c, e)
            t = prim("optionals.isGiven", prim("lists.find", lam(r, V(self.rec_t), c),
                                               project(self.read_t, lower_camel(self.lx.records), V("reads"))))
            return prim("logic.not", t) if d.get("negated") else t
        raise NoForm(label, f"no predicate form for {json.dumps(d)[:80]}")

    def term_pred(self, d: dict, label: str, env: dict) -> dict:
        """A predicate named by a Term (`a call that is no matched add`): lower the Term's own condition."""
        text = self.lx.terms.get(d["term"], "")
        m = re.search(r"\bwhose (.+?)(?:;|$)", text)
        if not m:
            raise NoForm(label, f"Term {d['term']} gives no `whose ...` condition the lowering reads")
        acts = [a for a in self.lx.actions.values() if f"[{a.name}]" in text]
        ws = ["the"] + m.group(1).split()
        pr = R.resolve_pred(ws, self.lx, acts)
        t = self.pred(pr.__dict__, label, env)
        return prim("logic.not", t) if d.get("negated") else t

    def match_lookup(self, d: dict, label: str, env: dict) -> str:
        """`<derived> matches a <record> in the <set> of <input>`: find the record in the set the Term defines
        whose field matches (Term matches), bound once as `matched<Record>`."""
        r = d.get("right") or {}
        rd = r.get("detail") or {}
        filt = rd.get("filter") or {}
        if (d.get("left") or {}).get("shape") == "lookup" and r.get("shape") == "derived" and rd.get("term"):
            return self.pair_lookup(d, label, env)
        if r.get("shape") != "lookup" or "in" not in filt:
            raise NoForm(label, f"a match against {json.dumps(r)[:80]}")
        name = "matched" + camel(self.lx.record)
        if name not in env.setdefault("lets", {}):
            left_v = self.value(d["left"], label, env)
            subset = self.term_set(filt["in"], self.value(filt["of"], label, env), label)
            if rd.get("quant") == "another":
                # `another <record>`: every record of the set but the addressed one, compared by key
                if not env.get("addressed"):
                    raise NoForm(label, "`another` with no addressed record bound")
                k, o = lower_camel(self.lx.fields[self.key]), "o"
                subset = prim("lists.filter", lam(o, V(self.rec_t), prim("logic.not", prim(
                    "equality.equal", project(self.rec_t, k, V(o)), project(self.rec_t, k, V(env["addressed"]))))),
                    subset)
            elif rd.get("quant"):
                raise NoForm(label, f"a lookup quantified {rd['quant']!r}")
            try:
                fld = self.match_field(d["left"])
            except NoForm:
                # an input that is no field (`new description`): the field is what Term matches compares,
                # `of two <field>s`
                m = re.match(r"of two ([\w ]+?)s\b", self.lx.terms.get("matches", ""))
                if not (m and m.group(1) in self.lx.fields):
                    raise NoForm(label, "a match of an input that is no field, and Term matches names none")
                fld = m.group(1)
            t = "t"
            matches = self.term_matches(left_v, project(self.rec_t, lower_camel(self.lx.fields[fld]), V(t)), label)
            env["lets"][name] = prim("lists.find", lam(t, V(self.rec_t), matches), subset)
        env["that"] = "that" + camel(self.lx.record)
        env["that_of"] = name
        return name

    def pair_lookup(self, d: dict, label: str, env: dict) -> str:
        """`an active grant matches the pair` (Permissions Operation 1, 17, 33): the record of the state the lookup
        names whose fields equal the call's, each pair Term matches names (`the grant's <field> EQUALS the pair's
        <field>`, AND), the pair's member the input its field projects; bound once as `matched<Record>`."""
        left, term = d["left"]["detail"], d["right"]["detail"]["term"]
        text, rec = self.lx.terms.get("matches", ""), self.lx.record
        flds = re.findall(rf"the {re.escape(rec)}'s ([a-z ]+?) EQUALS the {re.escape(term)}'s \1\b", text)
        if not flds or any(f not in self.lx.fields for f in flds):
            raise NoForm(label, f"Term matches names no field of {rec!r} against the {term}: {text[:80]!r}")
        ins = env.get("inputs", [])
        name = "matched" + camel(rec)
        if name not in env.setdefault("lets", {}):
            t = "t"
            conds = []
            st = (left.get("filter") or {}).get("state")
            if st:
                if self.lx.members.get(st) != self.lx.state:
                    raise NoForm(label, f"{st!r} is no state of {rec!r}")
                conds.append(prim("equality.equal", project(self.rec_t, lower_camel(self.lx.state_proj), V(t)),
                                  inject(self.state_t, st)))
            for f in flds:
                x = next((i for i in ins if i == f or i.replace(" ", "_") == self.lx.fields[f]), None)
                if not x:
                    raise NoForm(label, f"the {term}'s {f}: the action takes no input carrying it")
                conds.append(prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[f]), V(t)),
                                  V(lower_camel(x))))
            c = conds[0]
            for x in conds[1:]:
                c = prim("logic.and", c, x)
            env["lets"][name] = prim("lists.find", lam(t, V(self.rec_t), c),
                                     project(self.read_t, lower_camel(self.lx.records), V("reads")))
        env["that"] = "that" + camel(rec)
        env["that_of"] = name
        return name

    def pair_fields(self, o: dict, env: dict) -> list[tuple[str, str]] | None:
        """A Term defined `one <field> with one <field>` (Term pair): each field and the action's input that carries
        it (the field's name, or its Projection); None where the phrase is no such Term or an input is missing."""
        d = o.get("detail") or {}
        if o.get("shape") != "derived" or not d.get("term"):
            return None
        parts = re.findall(r"\bone ([a-z ]+?)(?= with\b|,| —|$)", self.lx.terms.get(d["term"], ""))
        if len(parts) < 2 or any(p not in self.lx.fields for p in parts):
            return None
        out = []
        for p in parts:
            x = next((i for i in env.get("inputs", []) if i == p or i.replace(" ", "_") == self.lx.fields[p]), None)
            if not x:
                return None
            out.append((p, x))
        return out

    def match_field(self, left: dict) -> str:
        d = left.get("detail") or {}
        base = (d.get("of") or {}).get("detail", {}).get("input") if left["shape"] == "derived" else d.get("input")
        if base in self.lx.fields:
            return base
        # the field the value is given as or held as (resolve.held_field, the one judge: `the actor id as the
        # profile's owner`, `the normalized email` into email)
        held = R.held_field(R.Res(left.get("shape"), left.get("text"), d), self.lx)
        if held in self.lx.fields:
            return held
        raise NoForm("?", f"no field for {base!r}")

    def term_set(self, term: str, of: dict, label: str) -> dict:
        """Term <set>: `of one <x>, the <records> that carry the <x>'s <field> and whose <field> EQUALS <member>`."""
        text = self.lx.terms.get(term, "")
        # `..., whose task state EQUALS pending and that carry no removal instant` (Task's active set since Restore,
        # 8cb0c028): an optional field the set's records hold none of
        m = re.match(r"of one (\w[\w ]*?), the \w+ that carry the \1's ([\w ]+?),? and whose ([\w ]+?) EQUALS (\w+)"
                     r"(?: and that carry no ([\w ]+?)(?= —|$))?", text) \
            or re.match(r"of one (\w[\w ]*?), the \w+ that carry the \1's ([\w ]+?), whose ([\w ]+?) EQUALS (\w+)"
                        r" and that carry no ([\w ]+?)(?= —|$)", text)
        if not m:
            raise NoForm(label, f"Term {term} is in no set form the lowering reads: {text[:80]!r}")
        _, carry, whose, member, absent = m.groups()
        if carry not in self.lx.fields or whose not in self.lx.fields or member not in self.lx.members \
                or (absent and (absent not in self.lx.fields or self.is_required(absent))):
            raise NoForm(label, f"Term {term} names a field or member the lexicon lacks")
        t = "r"
        cond = prim("logic.and",
                    prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[carry]), V(t)), of),
                    prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[whose]), V(t)),
                         inject(self.state_t, member)))
        if absent:
            cond = prim("logic.and", cond, prim("logic.not", prim(
                "optionals.isGiven", project(self.rec_t, lower_camel(self.lx.fields[absent]), V(t)))))
        return prim("lists.filter", lam(t, V(self.rec_t), cond),
                    project(self.read_t, lower_camel(self.lx.records), V("reads")))

    def term_matches(self, a: dict, b: dict, label: str) -> dict:
        """Term matches: `the normalized form of the one EQUALS the normalized form of the other`."""
        text = self.lx.terms.get("matches", "")
        if "the normalized form of the one EQUALS the normalized form of the other" not in text:
            raise NoForm(label, "Term matches is in no form the lowering reads")
        norm = project(self.rt_t, "normalize", V("rt"))
        return prim("equality.equal", app(norm, a), app(norm, b))

    def left_with_none(self, fobjs: list[dict], g: dict, act: R.Action) -> str | None:
        """`[Recall] MUST leave the assignment's task reference with no active assignment` (Assignment Operation 12): the
        addressed record is the one in the state carrying its own value (an invariant of the page keeps two such from
        sharing it, and every guard that refuses the other states has passed), an effect of the action stands it in
        another member, and the action records no new record; so once the call lands no record in the state carries the
        value. Answers why, or None."""
        fd, ld = fobjs[0].get("detail") or {}, fobjs[1].get("detail") or {}
        st = (ld.get("filter") or {}).get("state")
        f = fd.get("field")
        if fobjs[0]["shape"] != "field" or fd.get("which") != "addressed" or fobjs[1]["shape"] != "lookup" \
                or ld.get("quant") != "none" or ld.get("carrying field") != f or not st or set(ld.get("filter")) != {"state"}:
            return None
        inv = re.search(rf"^\s*(Invariant [\d.]+): Two {re.escape(st)} {re.escape(self.lx.records)} MUST NOT share an? "
                        rf"{re.escape(f)}\.$", self.text, re.M)
        stands = [e["label"] for e in g["effect"] for sh in [(self.resolved.get(e["label"]) or {}).get("shapes") or []]
                  if any(x["shape"] == "effect" and x["detail"].get("verb") == "stand" for x in sh)
                  and any(x["shape"] == "member" and (x.get("detail") or {}).get("sets") == self.lx.state
                          and x["detail"]["member"] != st for x in sh) and not (self.resolved[e["label"]].get("cond"))]
        records = [e["label"] for e in g["effect"] for sh in [(self.resolved.get(e["label"]) or {}).get("shapes") or []]
                   if any(x["shape"] == "effect" and x["detail"].get("verb") == "record" for x in sh)]
        others = [m for m, of in self.lx.members.items() if of == self.lx.state and m != st]
        # every other member is refused by a guard (`IF the assignment's status EQUALS recalled THEN ... not-active`)
        def refuses(m: str) -> bool:
            return any((c := self.resolved[x["label"]].get("cond") or {}).get("cmp") == "Equals"
                       and (c["left"].get("detail") or {}).get("which") == "addressed"
                       and self.lx.fields.get((c["left"].get("detail") or {}).get("field")) == self.lx.state_proj
                       and (c["right"].get("detail") or {}).get("member") == m
                       for x in g["guard"] if not x.get("seam"))
        refused = all(refuses(m) for m in others)
        if not (inv and stands and not records and refused):
            return None
        return (f"the guards leave the {self.lx.record} {st}, the one {st} {self.lx.record} carrying its {f} ({inv.group(1)}), "
                f"{stands[0]} stands it in another member and {act.name} records no {self.lx.record}")

    def frame_by_type(self, fsh: dict, fobjs: list[dict], fr: dict, act: R.Action, g: dict) -> str | None:
        """A frame the types hold (Credential Operation 17, 25, 64: `MUST NOT retain <material> beyond the
        verifier`): no field of the record carries the input and no effect of the action writes it, so nothing of it is
        kept; what is kept is the named field, from the derivation function's run at the seam. And `MUST NOT record a
        field` (Operation 26, 54): an action with no effect writes nothing. Answers the label's reason, or None."""
        verb, modal = fsh["detail"].get("verb"), fsh["detail"].get("modal")
        if fr.get("cond") or modal != "MustNot":
            return None
        if verb == "retain" and len(fobjs) == 1 and fobjs[0]["shape"] == "input":
            inp = fobjs[0]["detail"]["input"]
            if inp in self.lx.fields or inp not in act.inputs:
                return None
            for e in g["effect"]:
                esh = (self.resolved.get(e["label"]) or {}).get("shapes", [])
                if any(x["shape"] == "effect" and (x.get("detail") or {}).get("seam") for x in esh):
                    continue  # a call at the seam (Verify's check, Operation 21, 95) uses the input and writes nothing
                # a function of the seam applied to the input (Verify's `the derivation function takes the presented
                # material`, `the verifier derived from the presented material`, Operation 89) keeps the function's
                # answer, the verifier, and not the input
                esh = [x for x in esh if not (x["shape"] == "derived" or (x["shape"] == "predicate" and (
                    x.get("detail") or {}).get("function")))]
                if f'"input": "{inp}"' in json.dumps(esh):
                    return None
            kept = ((fobjs[0]["detail"].get("beyond") or {}).get("detail") or {}).get("field")
            return f"no field of the {self.lx.record} carries the {inp} and no effect of {act.name} writes it" + (
                f"; the {kept} is what is kept" if kept else "")
        if verb == "record" and len(fobjs) == 1 and (fobjs[0].get("detail") or {}).get("any") and not g["effect"] \
                and not (fobjs[0].get("detail") or {}).get("beside"):
            return f"{act.name} has no effect, so it writes nothing"
        od = (fobjs[0].get("detail") or {}) if len(fobjs) == 1 else {}
        if verb == "read" and len(fobjs) == 1 and fobjs[0]["shape"] == "foreign":
            # `[Record Destruction] MUST NOT read a record of the destroyed pattern` (Deletion Record Operation 11):
            # the Read carries this atom's records alone, so the function has no record of another pattern to read
            return f"the Read carries only the {self.lx.records}; no record of the {od['record of']} reaches the call"
        if verb == "accept" and len(fobjs) == 1 and fobjs[0]["shape"] == "field" and od.get("from") == "caller" \
                and od.get("field") in self.lx.fields:
            # `[Record Destruction] MUST NOT accept a caller-supplied destruction instant` (Deletion Record Clock
            # dependence 2): no input of the signature carries the field
            f = od["field"]
            if any(i == f or i.replace(" ", "_") == self.lx.fields[f] for i in act.inputs):
                return None
            return f"the signature takes no {f}"
        if verb == "answer" and len(fobjs) == 1 and fobjs[0]["shape"] == "member" \
                and od.get("member") not in [m.split("(")[0] for m in act.refuses] and od.get("member") not in act.answers:
            # `[Initiate] MUST NOT answer not-known` (Invitation Operation 7): the refuses line names no such refusal,
            # so the rejection type has no arm for it
            return f"the refuses line names no {od['member']}, so the rejection type has no arm for it"
        if verb == "name" and fobjs and fobjs[0]["shape"] == "member" and od.get("not in") \
                and self.lx.members.get(od["member"]) != self.lx.state:
            # `A resolving write MUST NOT name expired as a stored terminal` (Invitation Operation 18): the refusal
            # naming a stored terminal carries a value of the status, and the member is no value of it
            carriers = [m for m in act.refuses if self.carried_state(m) == od["not in"]]
            if carriers:
                return (f"{carriers[0].split('(')[0]} carries a value of the {self.lx.state}, and {od['member']} is "
                        f"none (a member of the {od.get('of') or 'other set'})")
        if verb == "accept" and len(fobjs) == 1 and fobjs[0]["shape"] == "fields" and od.get("as inputs") \
                and (vs := od.get("fields")) and all(v in self.lx.fields for v in vs):
            # `[Decline] MUST NOT accept an acting reference` (Invitation Operation 27, Term acting reference: accepting
            # identity reference OR revoked by reference): the signature takes none of the fields the Term names
            taken = [v for v in vs if v in act.inputs or self.lx.fields[v].replace("_", " ") in act.inputs]
            if not taken:
                return f"the signature takes no {' and no '.join(vs)} (Term {od['term']})"
        return None

    def class_term(self, t: str | None) -> bool:
        """A Term naming a class of the record (Credential's `Term effective-active credential: a credential whose
        status EQUALS active that reads live`)."""
        return bool(t) and bool(re.match(rf"an? {re.escape(self.lx.record)} whose ", self.lx.terms.get(t, "")))

    def class_cond(self, t: str, v: dict, label: str) -> dict:
        """The Term's condition on the record v: `a <record> whose <state field> EQUALS <member> that reads <W>`, W a
        Term of the window (`Term live: ... whose expiry instant EQUALS blank, OR now PRECEDES expiry instant`): the
        state, and an optional instant field none or after now (the call's one reading, Logic confinement 10)."""
        rec = re.escape(self.lx.record)
        m = re.match(rf"an? {rec} whose ([a-z ]+?) EQUALS ([a-z-]+) that reads ([a-z-]+)\.?$", self.lx.terms.get(t, ""))
        if not (m and m.group(1) in self.lx.fields and self.lx.members.get(m.group(2)) == self.lx.state):
            raise NoForm(label, f"Term {t} in no class form the lowering reads")
        st = prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[m.group(1)]), v),
                  inject(self.state_t, m.group(2)))
        w = self.lx.terms.get(m.group(3), "")
        mw = re.search(r"whose ([a-z ]+?) EQUALS blank, OR now PRECEDES \1\.?$", w)
        if not (mw and mw.group(1) in self.lx.fields and not self.is_required(mw.group(1))):
            raise NoForm(label, f"Term {m.group(3)} in no window form the lowering reads: {w[:70]!r}")
        key = project(self.rt_t, "instantKey", V("rt"))
        live = prim("optionals.match", project(self.rec_t, lower_camel(self.lx.fields[mw.group(1)]), v),
                    {"literal": {"boolean": True}},
                    lam("e", S, prim("ordering.lt", app(key, project(self.read_t, "now", V("reads"))), app(key, V("e")))))
        return prim("logic.and", st, live)

    def pair_of(self, of: dict, env: dict, label: str) -> list[tuple[str, dict]] | None:
        """`for the pair` (Term pair: `principal reference and credential type together`): each field with the value
        the call gives it, an input whose name or projection is the field's, or the addressed record's own."""
        t = (of.get("detail") or {}).get("term")
        m = re.match(r"([a-z ]+?) and ([a-z ]+?) together\b", self.lx.terms.get(t or "", ""))
        if not m:
            return None
        out = []
        for f in m.groups():
            inp = next((i for i in env.get("inputs", []) if i == f or i.replace(" ", "_") == self.lx.fields.get(f)), None)
            if inp:
                out.append((f, V(lower_camel(inp))))
            elif env.get("addressed"):
                out.append((f, project(self.rec_t, lower_camel(self.lx.fields[f]), V(env["addressed"]))))
            else:
                raise NoForm(label, f"the pair's {f}: no input names it and no record is addressed")
        return out

    # ---- one action ------------------------------------------------------------------------------------
    def absence(self, c: dict, act: R.Action, label: str) -> str | None:
        """`no <record> EXISTS for the <key>`: the lookup by key (GRACE-lang's absence form, Fix 1). Answers the
        name the found record is bound to, the addressed record of every later phrase."""
        if "exists" not in c:
            # `no profile carries the actor id as the profile's owner` (Profile Operation 10): the absence form as a
            # predicate whose `where` names the key's parts, each filled by its input
            if self.is_absent_of_key(c) and all(i in act.inputs for i in self.key_inputs.values()):
                return lower_camel(self.lx.record)
            return None
        rec, key = (c["exists"] + [None, None])[:2]
        if self.class_term((rec or {}).get("detail", {}).get("term")):
            return None  # `no effective-active credential EXISTS for ...`: a condition, read by cond()
        kd = (key or {}).get("detail") or {}
        if not self.key and rec and rec["text"].startswith("no ") and kd.get("input") in self.keys \
                and (kd.get("in") or {}).get("field") in self.keys and {kd["input"], kd["in"]["field"]} == set(self.keys) \
                and all(k in act.inputs for k in self.keys):
            return lower_camel(self.lx.record)  # `the item in the sequence`: one key part, the other the sequence's
        fe = self.field_exists(c)
        if fe and fe[4] and fe[3] and (fe[2].get("detail") or {}).get("input") in act.inputs \
                and self.key and act.answers and act.answers[0] == f"new {self.key}" and self.key not in act.inputs \
                and re.search(rf"^\s*Invariant [\d.]+: Two {re.escape(fe[3])} {re.escape(self.lx.records)} MUST NOT "
                              rf"share an? {re.escape(fe[1])}\.$", self.text, re.M):
            # `IF no active assignment EXISTS for the task reference THEN [Reassign For Task] MUST answer not-known`
            # (Assignment Operation 57): in an action that answers `new <key>` and takes no key, the lookup of the one
            # record in the state carrying the value, which an invariant keeps to one at most (Invariant 1.1)
            self.by_field, self.by_state = fe[2]["detail"]["input"], fe[3]
            self.by_field_of = fe[1]
            return lower_camel(self.lx.record)
        if fe:
            return None  # `an active assignment EXISTS for the task reference`: a condition, read by cond()
        if (ke := self.key_exists(c)) is not None:
            # `no deletion record EXISTS for <the key's parts>` binds the lookup by key; the positive form is a
            # condition, read by cond()
            return lower_camel(self.lx.record) if ke and all(i in act.inputs for i in self.key_inputs.values()) else None
        if rec and key and rec["text"] == f"no {self.lx.record}" and len(self.keys) == 1 and kd.get("constant") == "supplied" \
                and kd.get("field") == self.keys[0] and self.keys[0] in self.seam_keys:
            # `no invitation EXISTS for the token digest of the call` (Invitation Operation 15): the key is the digest
            # of the call's token, computed at the seam (Execution Contract Logic confinement 8), so the lookup by key
            # reads the value the seam supplies (lookup_by_key)
            return lower_camel(self.lx.record)
        if self.key_input_exists(c) is True and self.key_inputs[self.keys[0]] in act.inputs:
            # `no due date EXISTS for the item reference` (Due Date Operation 5, 10, 14): the lookup by key, its one
            # part the input of its name
            return lower_camel(self.lx.record)
        if rec and key and rec["text"] == f"no {self.lx.record}" and kd.get("input") in act.inputs \
                and kd.get("input") in self.lx.fields and kd["input"] not in self.keys and self.unique(kd["input"]):
            # `no invitation EXISTS for the invitation id` (Invitation Operation 69, since Revoke names the invitation by
            # its id): the record looked up by a field no two records share (Identity 16: `Two invitations MUST NOT
            # share an invitation id`), the input of its name, in place of the key
            self.by_field = kd["input"]
            return lower_camel(self.lx.record)
        if not (rec and key and rec["text"].startswith("no ") and (key.get("detail") or {}).get("input") == self.key
                and self.key in act.inputs):
            raise NoForm(label, f"an EXISTS clause in no absence form: {json.dumps(c)[:100]}")
        return lower_camel(self.lx.record)

    def absent_for_key(self, c: dict, act: R.Action) -> bool:
        """`no <record> EXISTS for the <key>`, the key an input the call carries (List Operation 5, 9), in a rule that does
        not answer a refusal: the same absence form a refusal reads (absence), so a `MUST NOT write` rule says an absence
        as `IF no list carries the list id` does (unit `tooling: the lowering reads EXISTS for in a rule that does not
        write`)."""
        ex = c.get("exists") or []
        return bool(self.key and len(ex) == 2 and ex[0].get("text") == f"no {self.lx.record}"
                    and (ex[1].get("detail") or {}).get("input") == self.key and self.key in act.inputs)

    def key_exists(self, c: dict) -> bool | None:
        """`(no) deletion record EXISTS for the destroyed pattern and the destroyed id` (Deletion Record Operation 4,
        13): the record, named by the page's record word or its Term, for the key's parts each the input of its name.
        Answers whether it is negated, or None."""
        ex = c.get("exists") or []
        if len(ex) != 2 or ex[1].get("shape") != "key":
            return None
        rd = ex[0].get("detail") or {}
        name = re.sub(r"^(?:no|an?|the) ", "", ex[0].get("text", ""))
        if name != self.lx.record and rd.get("term") != self.lx.record and rd.get("record") != self.lx.record:
            return None
        parts = (ex[1].get("detail") or {}).get("parts") or {}
        if sorted(parts) != sorted(self.keys) or any((v.get("detail") or {}).get("input") != self.key_inputs[k]
                                                     for k, v in parts.items()):
            return None
        return ex[0].get("text", "").startswith("no ")

    def key_input_exists(self, c: dict) -> bool | None:
        """`(no) due date EXISTS for the item reference` (Due Date Operation 5, 6, 7, 10, 13, 14): the record, by the
        page's record word, for the key of one field no host allocates, filled by the input of its name. Answers whether
        it is negated, or None (unit `proof: generated checks for Due Date`)."""
        ex = c.get("exists") or []
        if self.key or len(self.keys) != 1 or self.seam_keys or len(ex) != 2 or ex[1].get("shape") != "input":
            return None
        if (ex[1].get("detail") or {}).get("input") != self.key_inputs[self.keys[0]] or (ex[1].get("detail") or {}).get("in"):
            return None
        m = re.fullmatch(rf"(no|an?) {re.escape(self.lx.record)}", ex[0].get("text", ""))
        if not m or (ex[0].get("detail") or {}).get("term") != self.lx.record:
            return None
        return m.group(1) == "no"

    def field_exists(self, c: dict) -> tuple[dict, str, dict, str | None, bool] | None:
        """`an active assignment EXISTS for the task reference`, `no active assignment EXISTS for ...` (Assignment
        Operation 6, 49, 52): records of the page in at most one state, found by a field other than the key the value
        after `for` fills. Answers (lookup, field, value, state, negated) or None."""
        ex = c.get("exists") or []
        if len(ex) != 2 or ex[0].get("shape") != "lookup":
            return None
        rd, vd = ex[0].get("detail") or {}, ex[1].get("detail") or {}
        filt = rd.get("filter") or {}
        f = R.held_field(R.Res(ex[1]["shape"], ex[1].get("text", ""), vd), self.lx)
        if rd.get("record") != self.lx.record or set(filt) - {"state"} or f not in self.lx.fields or f in self.keys:
            return None
        neg = ex[0]["text"].startswith("no ") or rd.get("quant") == "none"
        return ex[0], f, ex[1], filt.get("state"), neg

    def field_find(self, f: str, val: dict, state: str | None) -> dict:
        """The first record the call read carrying the value in the field, standing in the state where one is named."""
        body = prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[f]), V("r")), val)
        if state:
            body = prim("logic.and", prim("equality.equal", project(self.rec_t, lower_camel(self.lx.state_proj), V("r")),
                                          inject(self.state_t, state)), body)
        return prim("lists.find", lam("r", V(self.rec_t), body),
                    project(self.read_t, lower_camel(self.lx.records), V("reads")))

    @staticmethod
    def same_cond(a: dict, b: dict) -> bool:
        """Two resolved conditions alike but for their source text (`the session 's status` and `the session's status`)."""
        def strip(x):
            if isinstance(x, dict):
                return {k: strip(v) for k, v in x.items() if k != "text"}
            if isinstance(x, list):
                return [strip(v) for v in x]
            return x
        return strip(a) == strip(b)

    def absence_quiet(self, c: dict, act: R.Action) -> bool:
        """Whether a condition is the absence form `no <record> EXISTS for the <key>` (absence, answering no stop)."""
        try:
            return bool(self.absence(c, act, ""))
        except NoForm:
            return False

    def unique(self, field: str) -> bool:
        """A field the page says no two records share (`Two invitations MUST NOT share an invitation id`)."""
        rec = self.lx.record
        return bool(re.search(rf"^(?:\s*)\S+ [\d.]+: Two {re.escape(rec)}s MUST NOT share an? {re.escape(field)}\.", self.text,
                              re.M))

    def lookup_by_key(self) -> dict:
        t = "r"
        if getattr(self, "by_field", None) and getattr(self, "by_state", None):
            # the one record in the state carrying the input's value (absence: Assignment Operation 57)
            c = prim("logic.and", prim("equality.equal", project(self.rec_t, lower_camel(self.lx.state_proj), V(t)),
                                       inject(self.state_t, self.by_state)),
                     prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[self.by_field_of]), V(t)),
                          V(lower_camel(self.by_field))))
            return prim("lists.find", lam(t, V(self.rec_t), c), project(self.read_t, lower_camel(self.lx.records), V("reads")))
        if getattr(self, "by_field", None):
            f = self.by_field
            c = prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[f]), V(t)), V(lower_camel(f)))
            return prim("lists.find", lam(t, V(self.rec_t), c), project(self.read_t, lower_camel(self.lx.records), V("reads")))
        eqs = [prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[k]), V(t)),
                    project(self.read_t, lower_camel(self.seam_keys[k]), V("reads")) if k in self.seam_keys
                    else V(lower_camel(self.key_inputs[k]))) for k in self.keys]
        c = eqs[0]
        for e in eqs[1:]:
            c = prim("logic.and", c, e)
        return prim("lists.find", lam(t, V(self.rec_t), c), project(self.read_t, lower_camel(self.lx.records), V("reads")))

    def answer_field(self, act: R.Action) -> str:
        """The field phrase an action answers (`answers place`)."""
        return next(f for f, p in self.lx.fields.items() if p == act.answers[0])

    def is_absent_of_key(self, c: dict) -> bool:
        d = (c.get("pred") or {}).get("detail") or {}
        return d.get("predicate") == "exists" and bool(d.get("negated")) and d.get("record") == self.lx.record \
            and self.is_key_where(d.get("where") or {})

    def take_out_write(self, rec: dict) -> dict:
        """The write that takes a record out: its key (one field), or the record (a key of several parts)."""
        return inject(self.write_t, "takeOut", project(self.rec_t, lower_camel(self.lx.fields[self.key]), rec)
                      if self.key else rec)

    def is_key_where(self, where: dict) -> bool:
        """An exists clause's `where` names exactly the key's parts, each the input of its name."""
        return set(where) == set(self.keys) and all(
            (where[k].get("detail") or {}).get("input") == self.key_inputs[k] for k in self.keys)

    def answer_kind(self, act: R.Action) -> tuple[str, dict]:
        a = act.answers[0] if act.answers else None
        if a == f"the {self.lx.record}":
            # `answers the deletion record | none` (Deletion Record's Read Deletion Record): the record, its article off
            a = self.lx.record
        if a == self.key:
            return "key", S
        if a in self.unstored and a in self.allocated_more and a not in act.inputs:
            # `answers invitation_token` (Invitation's Initiate, Operation 14, Identity 2, State 14): the token material
            # the seam supplies for the call, answered unchanged and never stored; the record carries its digest
            return "allocated", LT.field_type(self.lx, a)
        if self.key and a == f"new {self.key}" and self.has_successor(act):
            # `answers new credential id` (Credential's Rotate): the key of the record the action records in a role
            return "successor key", S
        if self.run and a in self.lx.fields.values() and a != self.lx.state_proj:
            # `answers place`: a field of the record the call leaves (Ordering's Place Item and Move Item)
            ph = next(f for f, p in self.lx.fields.items() if p == a)
            return "field", LT.field_type(self.lx, ph)
        if a == self.lx.record and len(act.answers) == 2 and self.own_none(act):
            # `answers event | none`: the whole record, or a member carrying nothing (Event Log's Read Event)
            return "found", V(f"{self.seam}.{camel(act.name)}Answer")
        if a == self.lx.record and self.withheld(act):
            # `answers session`, with a field the action MUST NOT answer (Session's Read Session, Operation 78): the
            # fields its rules name, in a record of their own
            return "read one", V(f"{self.seam}.{camel(act.name)}Answer")
        if a == self.lx.record:
            return "record", V(self.rec_t)
        if a == f"the matching {self.lx.records}" and (self.carries_of(act) or (
                len(act.inputs) == 1 and act.inputs[0] in self.matcher_names)):
            # (Credential's Read: no carry rule, the records answered whole, by the matcher its filter's Term gives)
            # `answers the matching sessions` whose rules carry named fields (Session's Read): each answered record
            # as the fields it carries, in a record type of its own
            return "filter read", {"list": V(f"{self.seam}.{camel(act.name)}{camel(self.lx.record)}")}
        if a and len(act.answers) == 1 and (vf := self.value_list_field(act)):
            # `answers notification_ids`, a Term `the [Notification Id] values of every pending notification ...`
            # (Notification's Pending For): one field of each record the read admits, a list, in Read 5's order
            return "value list", {"list": LT.field_type(self.lx, vf)}
        if a == self.lx.records or a == f"every {self.lx.record}" or a == f"the matching {self.lx.records}":
            # `answers the matching sessions` (Session's Read): the records its filter matches
            # `answers grants`, or `answers every grant` (Permissions' Read)
            return "records", {"list": V(self.rec_t)}
        if a and len(act.answers) == 1 and self.lx.members.get(a) == self.lx.state and a in act.answers \
                and not self.run:
            # `answers revoked` (Session's Revoke): one bare arm, named as the state the call leaves the record in
            return "member", S
        if a and self.lx.members.get(a) == f"{act.name} answer" or a == "ok":
            return "member", S
        if len(act.answers) > 1 and all(" " not in x and "(" not in x for x in act.answers) \
                and len({self.lx.members.get(x) for x in act.answers}) == 1 \
                and (self.lx.members.get(a) or "").endswith(f"{act.name} outcome"):
            # `answers permitted | denied` (Permissions' Permitted): members of the action's outcome, carrying nothing
            return "verdict", S
        if self.chosen_arms(act):
            # `answers verified(principal_ref, credential_id) | failed-verification(verification failure)` (Credential's
            # Verify): one arm carrying fields of a record the action chooses among several, one carrying a member
            return "chosen union", V(f"{self.seam}.{camel(act.name)}Answer")
        if self.union_arms(act):
            # `answers valid(principal_ref, expires_at) | invalid(validation failure)` (Session's Validate): one arm
            # carrying fields of the record, one carrying a member of a value set a Term declares
            return "union", V(f"{self.seam}.{camel(act.name)}Answer")
        m = re.match(r"^([a-z]+)\(([a-z_ ,]+)\)$", a or "")
        if m and len(act.answers) == 1 and self.lx.members.get(m.group(1)) == f"{act.name} answer" and self.run \
                and "," not in m.group(2) and m.group(2) in self.lx.fields.values():
            # `answers items(item_id)`: one field of each record the read admits, a list (Ordering's Read Order)
            ph = next(f for f, p in self.lx.fields.items() if p == m.group(2))
            return "field list", {"list": LT.field_type(self.lx, ph)}
        if m and len(act.answers) == 1 and (self.lx.members.get(m.group(1)) == f"the {act.name} answer"
                                            or (self.lx.members.get(m.group(1)) or "").lower() == f"the {act.name.lower()} outcome"
                                            or self.lx.members.get(m.group(1)) == self.lx.state and not self.run):
            # (Invitation's Accept: `answers accepted(accepting_identity_ref, offered_scope)`, a member of the status,
            # the state the call leaves the record in, carrying fields of it)
            # (`the issue outcome`, Session's Issue: the action's outcome, named in lower case, is its answer set)
            # `answers appended(event_id, sequence_number)`: one member carrying fields of the record the call leaves
            return "carrying", V(f"{self.seam}.{camel(act.name)}Answer")
        if m and (self.lx.members.get(m.group(1)) == f"the {act.name} answer"
                  or re.search(rf"(?:^|, | and )the {re.escape(act.name)} answer(?:,| and |$)", self.lx.members.get(m.group(1)) or "")
                  or self.lower_answer_of(m.group(1), act)):
            # `answers found(name, author) | none`: the record's named fields, or a member carrying nothing; a member
            # several actions' answers share (Profile's found: `the Read Profile answer and the Find By Email answer`)
            return "found", V(f"{self.seam}.{camel(act.name)}Answer")
        if self.seam_verdict_arms(act):
            return "seam verdict", V(f"{self.seam}.{camel(act.name)}Answer")
        if self.other_of(act):
            o, how = self.other_of(act)
            return ("other mint", S) if how == "key" else ("other read", V(self.others[o]["type"]))
        if self.key and a == f"{self.key}s" and len(act.answers) == 1:
            # `answers task ids` (Task's Delete List Tasks, since Restore): the key of each record a take out over a set
            # takes, in the order its answer rule states (Operation 51)
            return "foreign key values", {"list": S}
        states = sorted(x for x, of in self.lx.members.items() if of == self.lx.state)
        if self.lx.key_term and len(act.answers) > 1 and sorted(act.answers) == states:
            # `answers marked | unmarked` (Favorite's Look Up): the members of the state, the one the record its key
            # looks up stands in (unit `proof: generated checks for Favorite`)
            return "state verdict", S
        if self.lx.key_term and m and len(act.answers) == 1 \
                and self.lx.members.get(m.group(1)) == f"{act.name} answer" \
                and all(x.strip() in self.lx.fields.values() for x in m.group(2).split(",")):
            # `answers favorites(item_reference, first_marked_instant)` (Favorite's List): a list of the answer's member,
            # each carrying the fields it names, in a record type of its own (unit `proof: generated checks for Favorite`)
            return "member list", {"list": V(f"{self.seam}.{camel(act.name)}{camel(m.group(1))}")}
        if a and len(act.answers) == 2 and re.match(r"^[a-z]+$", a) and self.member_of(a, act) and self.own_none(act) and not self.carries_of(act):
            # `answers found | none`, found carrying nothing (Idempotency Result Memo's Read Memo): the lookup by key, matched both ways
            return "found", V(f"{self.seam}.{camel(act.name)}Answer")
        raise NoForm(act.name, f"an admitted answer of {a!r}, which the lowering does not build yet")

    def sorted_by(self, order: tuple[list[dict], str], records):
        """The records in the order a rule states, each key a field rising (Task Operation 51's answer, Operation 53's
        appends): the last key sorted first, so the first key decides (lists.sortBy is stable)."""
        for o in reversed(order[0]):
            if o["dir"] != "rising":
                raise NoForm(order[1], "an order falling, which the lowering does not build yet")
            k = project(self.rec_t, lower_camel(self.lx.fields[o["field"]]), V("o"))
            if o["field"].endswith(" instant"):
                k = app(project(self.rt_t, "instantKey", V("rt")), k)
            records = prim("lists.sortBy", lam("o", V(self.rec_t), k), records)
        return records

    def value_list_field(self, act: R.Action) -> str | None:
        """The field a list answer's Term names (`Term notification ids: the [Notification Id] values of every ...`)."""
        m = re.match(r"the \[([^\]]+)\] values of every\b", self.lx.terms.get(act.answers[0], "") if act.answers else "")
        return m.group(1).lower() if m and m.group(1).lower() in self.lx.fields else None

    def other_of(self, act: R.Action) -> tuple[str, str] | None:
        """An action on a record of its own beside the main one: `answers actor_id` (its key, the host allocating it:
        Mint Actor Id) or `answers actor` (the record, by its key: Read Actor). (the record, `key` or `record`)."""
        a = act.answers[0] if len(act.answers) == 1 else None
        for o, r in self.others.items():
            if a in (r["key"], self.lx.fields[r["key"]]) and r["key"] in self.allocated_more \
                    and all(i in r["fields"] and i != r["key"] for i in act.inputs):
                # a mint: the host allocates the key, and every input the call takes is a field of the record it writes
                # that is not the key (Actor Identity's `mint_actor_id(optional actor_type)`)
                return o, "key"
            if a == o and act.inputs == [r["key"]]:
                return o, "record"
        return None

    def seam_verdict_arms(self, act: R.Action) -> list[tuple[str, str | None]] | None:
        """`answers verified | failed-verification(verification failure) | not-known` (Actor Identity's Verify): bare
        members and at most one member carrying a Term's value set, each arm (member, the Term it carries or None)."""
        if len(act.answers) < 2 or act.refuses:
            return None
        out = []
        for x in act.answers:
            m = re.fullmatch(r"([a-z][a-z-]*)(?:\(([a-z ]+)\))?", x)
            if not m or (m.group(2) and not (self.value_set(self.lx.listed(m.group(2)))
                                             or self.cited_set(m.group(2)))):
                return None
            out.append((m.group(1), m.group(2)))
        if not self.seam_sets or sum(1 for _, t in out if t) > 1 or all(t for _, t in out):
            return None
        return out

    def carried(self, act: R.Action) -> tuple[str, list[str]]:
        """The member and the field phrases of an answer `<member>(<field>, ...)`, a field named by its projection."""
        mem, flds = re.match(r"^([a-z]+)\(([a-z_ ,]+)\)$", act.answers[0]).groups()
        by_proj = {p: f for f, p in self.lx.fields.items()}
        out = []
        for x in (y.strip() for y in flds.split(",")):
            f = x if x in self.lx.fields else by_proj.get(x)
            if f is None or f in self.lx.field_of:
                raise NoForm(act.name, f"the answer carries {x!r}, no field of the {self.lx.record}")
            out.append(f)
        return mem, out

    def carrying_types(self, act: R.Action) -> list[dict]:
        mem, flds = self.carried(act)
        ans_t = f"{self.seam}.{camel(act.name)}Answer"
        car_t = f"{self.seam}.{camel(act.name)}{camel(mem)}"
        cv = self.carry_values.get(act.name, {})
        return [type_def(car_t, annotated({"record": [{"name": lower_camel(self.lx.fields[f]),
                                                       "type": self.input_type(cv[f][1]) if cv.get(f, ("",))[0] == "input"
                                                       else LT.field_type(self.lx, f)}
                                                       for f in flds]}, f"Term {mem}")),
                type_def(ans_t, annotated({"union": [{"name": lower_camel(mem), "type": V(car_t)}]},
                                          f"What {act.name} answers: {act.answers[0]}"))]

    def held_stopped(self, label: str, act: R.Action, g: dict) -> str | None:
        """A rule resolve.py stops on that the printed call holds by its form: its part of the doc, or None (unit `proof:
        generated checks for Permissions`).
        - `IF <c> when a [A] call's write is decided THEN [A] MUST <r>, a call whose read found ... included (Operation
          N, Execution Contract Database 2)` (Permissions Grant concurrency 3 and 4), where Operation N is one of A's
          own rules and reads `IF <c> THEN [A] MUST <r>`: the printed call decides its write on the read it is given,
          which Execution Contract Database 2 makes the read inside the write's transaction (a conflict is answered by
          reading again and deciding again), so Operation N lowered on that read is this rule;
        - `[A] MUST count the string cap on each value of the canonical <term> (Execution Contract Logic confinement
          13)` and `[A] MUST NOT count the string cap on a value as the call carries the value` (Permissions String 9
          and 10), where Term <term> says its values are `as the seam leaves it`: the printed call takes its inputs as
          the seam leaves them, never as the call carries them, so a cap a rule of A counts is counted on the
          canonical value and on no other.
        - `EVERY call of [A] MUST <do> ...` in a Composition note (Credential Composition note 12, 14 and 15): who calls
          A, and what the caller passes, bind the composing pattern's part and no guard of the action's; the printed
          call lists the line as the caller's."""
        a = re.escape(act.name)
        if label.startswith("Composition note ") and (m := re.search(
                rf"^{re.escape(label)}: EVERY call of \[{a}\] MUST (.+?)\.$", self.text, re.M)):
            return f"{label} (the caller's: every call of {act.name} MUST {m.group(1)})"
        m = re.search(rf"^{re.escape(label)}: IF (.+?) when a \[{a}\] call's write is decided THEN \[{a}\] MUST (.+?), "
                      r"a call whose read found .+? included \((Operation \d+), Execution Contract Database 2\)\.$",
                      self.text, re.M)
        if m:
            cond, rest, op = m.groups()
            own = {x["label"] for k in ("guard", "effect", "answer", "frame") for x in g[k]}
            if op in own and re.search(rf"^{re.escape(op)}: IF {re.escape(cond)} THEN \[{a}\] MUST {re.escape(rest)}\.$",
                                       self.text, re.M):
                return (f"{label} (as {op}: the call decides its write on the read it is given, the read inside the "
                        f"write's transaction, Execution Contract Database 2)")
            return None
        canon = re.compile(rf"^(String \d+|[A-Z][a-z]+ \d+): \[{a}\] MUST count the string cap on each value of the "
                           r"canonical ([a-z ]+?) \(Execution Contract Logic confinement 13\)\.$", re.M)
        seamed = [x for x in canon.finditer(self.text)
                  if "as the seam leaves it" in self.lx.terms.get(x.group(2), "")]
        if not seamed:
            return None
        if any(x.group(1) == label for x in seamed):
            return f"{label} (seam: the call takes the {seamed[0].group(2)} as the seam leaves it, so a cap is counted there)"
        if re.search(rf"^{re.escape(label)}: \[{a}\] MUST NOT count the string cap on a value as the call carries the "
                     r"value\b", self.text, re.M):
            return f"{label} (seam: the call never takes a value as the call carries it)"
        return None

    def lower_action(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        act = self.lx.actions[name]
        self.by_field = None  # the unique field an absence of this action looks its record up by, where not the key
        self.by_state = None  # and the state it is unique in, where an invariant keeps it unique in one state only
        g = self.groups[name]
        if self.answer_kind(act)[0] in ("records", "value list"):
            return self.lower_query(name)
        if self.answer_kind(act)[0] == "found":
            return self.lower_found(name)
        if self.answer_kind(act)[0] == "field list":
            return self.lower_field_list(name)
        if self.answer_kind(act)[0] == "verdict":
            return self.lower_verdict(name)
        if self.answer_kind(act)[0] == "state verdict":
            return self.lower_state_verdict(name)
        if self.answer_kind(act)[0] == "member list":
            return self.lower_member_list(name)
        if self.answer_kind(act)[0] == "union":
            return self.lower_union(name)
        if self.answer_kind(act)[0] == "chosen union":
            return self.lower_chosen_union(name)
        if self.answer_kind(act)[0] == "seam verdict":
            return self.lower_seam_verdict(name)
        if self.answer_kind(act)[0] in ("other mint", "other read"):
            return self.lower_other(name)
        if self.sweep_of(g):
            return self.lower_sweep(name)
        if (kp := self.keep_of(act, g)):
            return self.lower_keep(name, kp)
        if self.answer_kind(act)[0] == "read one":
            return self.lower_read_one(name)
        if self.answer_kind(act)[0] == "filter read":
            return self.lower_filter_read(name)
        labels: list[str] = []
        for s in g["stopped"]:
            # a seam rule, `[A] MUST NOT take <input> from the business caller`, holds by the signature:
            # checked here at build time, and the function takes no such input
            m = re.search(rf"^{re.escape(s['label'])}: \[{re.escape(name)}\] MUST NOT take (?:a |an |the )?(.+?) "
                          r"from the business caller\.$", self.text, re.M)
            if m and m.group(1) not in act.inputs:
                labels.append(f"{s['label']} (seam: the signature takes no {m.group(1)})")
                continue
            if held := self.held_stopped(s["label"], act, g):
                labels.append(held)
                continue
            raise NoForm(s["label"], f"resolve stopped: {s['phrase']!r}")
        env: dict = {"lets": {}, "inputs": act.inputs, "effects": [e["label"] for e in g["effect"]]}
        rej_t = f"{self.seam}.{camel(act.name)}Rejection"
        out_t = f"{self.seam}.{camel(act.name)}Outcome"
        addressed = lower_camel(self.lx.record)
        kind, _ = self.answer_kind(act)

        # guards, in refuses-line order; an absence guard binds the addressed record
        steps: list[tuple] = []
        members: list[str] = []
        passed: list[tuple[dict, str]] = []  # the conditions every admitted call has been found not to meet
        bound = False
        only_ifs = []
        for gd in g["guard"]:
            r = gd if gd.get("seam") else self.resolved[gd["label"]]
            if not r.get("cond") and r.get("only if"):
                # `[Revoke] MUST answer already-terminal ONLY IF the session's status EQUALS revoked` (Session
                # Operation 24): checked once every guard is read, against each guard answering that member
                only_ifs.append((gd, r))
                continue
            if not r.get("cond"):
                raise NoForm(gd["label"], "a guard with no IF condition")
            m = act.refuses[gd["order"]]
            if m not in members:
                members.append(m)
            # `IF no task EXISTS for the task id OR the task is removed THEN ... not-known` (Task Operation 7, 15, 18, 61,
            # since Restore): the absence binds the addressed record, and the rest of the OR, a condition on that
            # record, answers the same member where the lookup finds it
            ors = r["cond"].get("or") or []
            b = self.absence(r["cond"], act, gd["label"])
            rest_of_or = None
            if not b and len(ors) == 2 and not bound and (b := self.absence(ors[0], act, gd["label"])):
                rest_of_or = ors[1]
            if b:
                if bound:
                    raise NoForm(gd["label"], "a second absence guard")
                env["lets"]["lookup" + camel(self.lx.record)] = self.lookup_by_key()
                env["addressed"] = b
                steps.append(("bind", "lookup" + camel(self.lx.record), m, gd["label"], gd["order"]))
                bound = True
                labels.append(f"{gd['label']} (guard, {m}: the lookup by key)")
                if rest_of_or is not None:
                    c = self.cond(rest_of_or, gd["label"], env)
                    steps.append(("if", c, m, gd["label"], gd["order"]))
                    passed.append((rest_of_or, gd["label"]))
                    labels.append(f"{gd['label']} (guard, {m}: where the lookup finds the {self.lx.record})")
                continue
            later = not bound and any(self.absence_quiet(self.resolved[x["label"]].get("cond") or {}, act)
                                      for x in g["guard"] if not x.get("seam"))
            c = self.cond(r["cond"], gd["label"], {**env, "addressed": addressed} if later else env)
            if not bound and self.mentions(c, addressed):
                if not later:
                    raise NoForm(gd["label"], "a guard reads the addressed record before any guard looks it up")
                # `IF the session's status EQUALS active AND the revoked by reference the call carries EQUALS blank THEN
                # [Revoke] MUST answer invalid-request` (Session Operation 25), whose refusal comes before not-known in
                # the refuses line: a condition on a field of a record no record carries holds of no call, so it holds
                # where the lookup by key finds the record and the condition holds of it
                lk = "lookup" + camel(self.lx.record)
                env["lets"][lk] = self.lookup_by_key()
                c = prim("optionals.match", V(lk), {"literal": {"boolean": False}}, lam(addressed, V(self.rec_t), c))
                labels.append(f"{gd['label']} (guard, {m}, where the lookup by key finds the {self.lx.record})")
                steps.append(("if", c, m, gd["label"], gd["order"]))
                passed.append((r["cond"], gd["label"]))
                continue
            steps.append(("if", c, m, gd["label"], gd["order"]))
            passed.append((r["cond"], gd["label"]))
            labels.append(f"{gd['label']} (guard, {m})")
        for gd, r in only_ifs:
            m = act.refuses[gd["order"]]
            mine = [self.resolved[x["label"]].get("cond") for x in g["guard"] if not x.get("seam")
                    and act.refuses[x["order"]] == m and self.resolved[x["label"]].get("cond")]
            oi = r["only if"]

            def implies(c: dict) -> bool:
                return self.same_cond(c, oi) or any(self.same_cond(x, oi) for x in c.get("and", []))
            if not mine or not all(implies(c) for c in mine):
                raise NoForm(gd["label"], f"an ONLY IF on {m} that a guard answering {m} does not carry")
            labels.append(f"{gd['label']} (ONLY IF: every guard answering {m} holds only where it does)")
        # Within one refusal the guards answer the same member and write nothing, so their order is not
        # observable: a guard on the input as the call carries it goes before one on a value derived from it,
        # so no derived value (the normalized form) is computed from an input a guard refuses.
        lets0 = set(env["lets"]) - {"lookup" + camel(self.lx.record)}
        steps.sort(key=lambda st: (st[4], st[0] == "if" and any(self.mentions(st[1], n) for n in lets0),
                                   st[0] == "if" and self.counts_bytes(st[1])))
        facts, facts_by = self.guard_facts(passed, act.name)
        # binds (Session Operation 6, `IF session duration EQUALS blank THEN [Issue] MUST apply the default session
        # duration`): the input as the call carries it, or the default where it is blank, named <input>Taken for the
        # effects; a bind the lowering cannot read stops the build, never drops
        for b in g["bind"]:
            r = self.resolved[b["label"]]
            bd = next(x for x in r["shapes"] if x["shape"] == "binding")["detail"]
            cb = r.get("cond") or {}
            if not (cb.get("cmp") == "Equals" and (cb["left"].get("detail") or {}).get("input") == bd["input"]
                    and (cb["right"].get("detail") or {}).get("constant") == "blank" and bd.get("default") in self.bounds):
                raise NoForm(b["label"], "a bind in no form the lowering reads")
            x = lower_camel(bd["input"])
            blank = "isBlankInt" if self.blank_int(bd["input"]) else "isBlank"
            env["lets"][x + "Taken"] = if_else(app(project(self.rt_t, blank, V("rt")), V(x)),
                                               project(self.rt_t, lower_camel(bd["default"]), V("rt")), V(x))
            env.setdefault("taken", set()).add(bd["input"])
            labels.append(f"{b['label']} (binding: a blank {bd['input']} takes the {bd['default']})")
        every = self.every_set(g, env)  # (field phrase, input, let name, label) of a take out over a set, or None
        if not every and not bound and kind == "member" and (tg := self.toggle_of(act, g)):
            # Favorite's [Mark] and [Unmark] (Operation 3 to 12): the call's writes split by the lookup by key, the
            # absent branch and each member of the state under its own rules (unit `proof: generated checks for
            # Favorite`)
            final = self.lower_toggle(act, tg, env, labels)
            body = self.chain(steps, final, env["lets"], rej_t)
            doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
            params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), self.input_type(i))
                                                                          for i in act.inputs]
            result = {"either": {"left": V(rej_t) if members else "unit", "right": V(out_t)}}
            fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body, doc)
            return ([self.rejection_type(act, members)] if members else []) + self.outcome_type(act) + [fn_def], labels, []

        if not every and not bound and kind == "member" and (up := self.upsert_of(act, g)):
            # Due Date's [Set] (Operation 5 to 8): the lookup by its key of one part, a new record where it finds none,
            # the one field replaced where it holds another value, no write where it holds the call's (unit `proof:
            # generated checks for Due Date`)
            final = self.lower_upsert(act, up, env, labels)
            body = self.chain(steps, final, env["lets"], rej_t)
            doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
            params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), self.input_type(i))
                                                                          for i in act.inputs]
            result = {"either": {"left": V(rej_t) if members else "unit", "right": V(out_t)}}
            fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body, doc)
            return ([self.rejection_type(act, members)] if members else []) + self.outcome_type(act) + [fn_def], labels, []

        # an answer under a condition that gives the same member as an unconditional answer splits nothing
        uncond = {self.answer_member(a["label"]) for a in g["answer"] if not self.resolved[a["label"]].get("cond")}
        uncond.discard(None)

        # a conditional answer splits the call: its branch answers, writes no record, and appends the journal
        # record only where the journal rule ranges over every admitted call
        cond_answers = [a for a in g["answer"] if self.resolved[a["label"]].get("cond")]
        for a in list(cond_answers):
            m = self.answer_member(a["label"])
            if m and m in uncond:
                cond_answers.remove(a)
                labels.append(f"{a['label']} (answer: {m} whatever the condition, the unconditional answer's member)")
        if len(cond_answers) > 1:
            raise NoForm(cond_answers[1]["label"], "two conditional answers in one action")
        split = None
        frames = list(g["frame"])
        branch_frames: list[tuple[str, str]] = []
        if cond_answers:
            a = cond_answers[0]
            r = self.resolved[a["label"]]
            c, decided = self.simplify(r["cond"], facts, facts_by, a["label"], env)
            sh = r["shapes"]
            ans_sh = sh[[s["shape"] for s in sh].index("effect") + 1]
            if ans_sh["shape"] == "field" and (ans_sh.get("detail") or {}).get("which") == "that":
                if "that_of" not in env:
                    raise NoForm(a["label"], "a conditional answer names `that` record with no lookup bound")
                split = (c, self.value(ans_sh, a["label"], env), a["label"], "that")
            elif ans_sh["shape"] == "member" and (ans_sh.get("detail") or {}).get("member") in act.answers:
                split = (c, {"literal": {"string": ans_sh["detail"]["member"]}}, a["label"], "if")
            elif ans_sh["shape"] == "constant" and kind == "foreign key values" \
                    and (ans_sh.get("detail") or {}).get("constant") == "empty list" \
                    and ans_sh["detail"].get("of") == self.key:
                # `IF the list id is malformed THEN [Delete List Tasks] MUST answer no task ids` (Task Operation 59)
                split = (c, {"list": []}, a["label"], "if")
            else:
                raise NoForm(a["label"], f"a conditional answer of the {ans_sh['shape']} shape")
            why = f"; {', '.join(decided)} decide its other conjuncts" if decided else ""
            labels.append(f"{a['label']} (answer where it holds{why})")
            for f in list(frames):
                fr = self.resolved[f["label"]]
                fsh = fr["shapes"][[s["shape"] for s in fr["shapes"]].index("effect")]
                if fsh["detail"].get("modal") != "MustNot" or not fr.get("cond"):
                    continue
                if self.same_term(self.cond(fr["cond"], f["label"], env), c):
                    branch_frames.append((f["label"], fsh["detail"]["verb"]))
                    frames.remove(f)
        # a frame that writes nothing under a condition whose negation is every conditional effect's: the call
        # splits there, its branch answering the action's one answer and writing nothing (the no-op of a change
        # to the value the record already holds), the effects standing in the other branch
        # `IF no <record> carries the <key> THEN [A] MUST NOT write`, with no guard looking the record up: the
        # lookup by key, its absent branch answering the action's one answer and writing nothing, the effects
        # standing where the record is found (the action refuses nothing for a record already gone)
        if split is None and kind == "member" and not every and not bound:
            for f in list(frames):
                fr = self.resolved[f["label"]]
                fsh = fr["shapes"][[x["shape"] for x in fr["shapes"]].index("effect")]
                d = ((fr.get("cond") or {}).get("pred") or {}).get("detail") or {}
                if fsh["detail"].get("verb") == "write" and fsh["detail"].get("modal") == "MustNot" \
                        and (d.get("predicate") == "exists" and d.get("negated") and d.get("record") == self.lx.record
                             and self.is_key_where(d.get("where") or {})
                             or self.key_input_exists(fr.get("cond") or {}) is True
                             or self.absent_for_key(fr.get("cond") or {}, act)):
                    env["lets"]["lookup" + camel(self.lx.record)] = self.lookup_by_key()
                    env["addressed"] = addressed
                    bound = True
                    split = (None, {"literal": {"string": act.answers[0]}}, f["label"], "absent")
                    branch_frames.append((f["label"], "write"))
                    frames.remove(f)
                    labels.append(f"{f['label']} (split: the lookup by key; where no {self.lx.record} carries the "
                                  f"{' and '.join(self.keys)} the call answers {act.answers[0]} and writes nothing)")
                    break
        # `IF the item holds an entry in the sequence THEN [A] MUST NOT write` (Ordering Operation 9), with no guard
        # looking the record up: the lookup by every key part, its found branch answering as the record stands and
        # writing nothing, the effects standing where none is found (a record placed once stays where it is)
        if split is None and kind == "field" and not every and not bound:
            for f in list(frames):
                fr = self.resolved[f["label"]]
                fsh = fr["shapes"][[x["shape"] for x in fr["shapes"]].index("effect")]
                d = ((fr.get("cond") or {}).get("pred") or {}).get("detail") or {}
                if fsh["detail"].get("verb") == "write" and fsh["detail"].get("modal") == "MustNot" \
                        and d.get("predicate") == "exists" and not d.get("negated") and d.get("record") == self.lx.record \
                        and self.is_key_where(d.get("where") or {}):
                    env["lets"]["lookup" + camel(self.lx.record)] = self.lookup_by_key()
                    split = (None, None, f["label"], "present")
                    branch_frames.append((f["label"], "write"))
                    frames.remove(f)
                    labels.append(f"{f['label']} (split: the lookup by key; where {'an' if self.lx.record[0] in 'aeiou' else 'a'} "
                                  f"{self.lx.record} carries the {' and '.join(self.keys)} the call answers it as it stands and "
                                  "writes nothing)")
                    break
        if split is None and kind in ("member", "field") and not every:
            for f in list(frames):
                fr = self.resolved[f["label"]]
                fsh = fr["shapes"][[x["shape"] for x in fr["shapes"]].index("effect")]
                if fsh["detail"].get("verb") != "write" or fsh["detail"].get("modal") != "MustNot" or not fr.get("cond"):
                    continue
                c = self.cond(fr["cond"], f["label"], env)
                conds = [self.resolved[e["label"]].get("cond") for e in g["effect"]]
                if conds and all(conds) and all(self.same_term(self.cond(ec, f["label"], env), prim("logic.not", c))
                                                for ec in conds):
                    sans = {"literal": {"string": act.answers[0]}} if kind == "member" else \
                        self.run_proj(self.answer_field(act), V(addressed))
                    split = (c, sans, f["label"], "if")
                    branch_frames.append((f["label"], "write"))
                    frames.remove(f)
                    labels.append(f"{f['label']} (split: where it holds the call answers {act.answers[0]} and "
                                  "writes nothing)")
                    break
        writes_nothing = False
        cond_frames: list[dict] = []  # `IF <c> THEN [A] MUST NOT write`, placed once the effects are read
        for f in frames:
            fr = self.resolved[f["label"]]
            fsh_i = [s["shape"] for s in fr["shapes"]].index("effect")
            fsh, fobjs = fr["shapes"][fsh_i], fr["shapes"][fsh_i + 1:]
            verb = fsh["detail"]["verb"]
            if ((fr.get("cond") or {}).get("pred") or {}).get("detail", {}).get("predicate") == "commit refused":
                # `IF the database refuses the write THEN [A] MUST answer storage-failure` (Notification Operation 7, 15)
                if verb != "answer" or [o["detail"].get("member") for o in fobjs] != ["storage-failure"] \
                        or "storage-failure" not in act.refuses:
                    raise NoForm(f["label"], "a commit failure answered otherwise than storage-failure")
                labels.append(f"{f['label']} (runner: Execution Contract Read 4, the runner answers storage-failure "
                              "where the commit fails)")
                continue
            if verb == "write" and fsh["detail"].get("modal") == "MustNot" and fr.get("cond") and not every \
                    and not fobjs:
                cond_frames.append(f)
            elif verb == "write" and not fr.get("cond"):
                writes_nothing = True
                labels.append(f"{f['label']} (frame: the action writes nothing)")
            elif verb == "write" and fsh["detail"].get("modal") == "MustNot" and every \
                    and self.is_set_exists(fr.get("cond"), every, negated=True):
                labels.append(f"{f['label']} (frame: every write is one of a {self.lx.record} of {every[3]}'s set, "
                              "so none where the set is empty)")
            elif verb == "leave" and not fr.get("cond") and fobjs and fobjs[-1]["shape"] == "member" \
                    and (fobjs[-1].get("detail") or {}).get("sets") == self.lx.state:
                # `[A] MUST leave the <record> standing in <member>`: no effect sets the state, and the guards
                # passed leave the addressed record in that member
                mem = fobjs[-1]["detail"]["member"]
                k = self.state_key(mem)
                if not bound or facts.get(k) is not True:
                    raise NoForm(f["label"], f"the guards do not leave the record in {mem}")
                env.setdefault("leave", []).append((f["label"], mem))
                labels.append(f"{f['label']} (frame: the state is carried over, and {facts_by[k]} leaves it {mem})")
            elif verb == "leave" and not fr.get("cond") and len(fobjs) == 1 and (fobjs[0].get("detail") or {}).get("every") \
                    and (fobjs[0]["detail"].get("owner"), fobjs[0]["detail"].get("per")) in self.rows:
                # `[A] MUST leave the <field> of EVERY <noun> other than X`: checked after the effects, where the
                # row writes are known
                env.setdefault("leave_rows", []).append((f["label"], fobjs[0]["detail"]))
            elif verb == "leave" and not fr.get("cond") and len(fobjs) == 1 and fobjs[0]["shape"] == "fields" \
                    and fobjs[0]["detail"].get("every") and fobjs[0]["detail"].get("record") == self.lx.record:
                # `[A] MUST leave EVERY field of the <record> other than X AND Y` (Task Operation 67): checked after the
                # effects, where the fields the call sets are known
                env.setdefault("leave_fields", []).append((f["label"], fobjs[0]["detail"]["except"]))
            elif verb == "leave" and not fr.get("cond") and len(fobjs) == 1 and fobjs[0]["shape"] == "lookup" \
                    and (fobjs[0].get("detail") or {}).get("every") and fobjs[0]["detail"].get("except") == "addressed" \
                    and fobjs[0]["detail"].get("record") == self.lx.record:
                # `[A] MUST leave EVERY <record> other than the <record> the <key> identifies` (Permissions Identity
                # 8): checked after the effects, that the call writes the addressed record alone
                env.setdefault("leave_others", []).append(f["label"])
            elif verb == "answer" and fsh["detail"].get("modal") == "MustNot" and fr.get("cond") and fobjs \
                    and fobjs[-1]["shape"] == "member" and fobjs[-1]["detail"]["member"] in act.refuses:
                mem = fobjs[-1]["detail"]["member"]
                why = self.no_guard_holds(fr["cond"], [self.resolved[gd["label"]] for gd in g["guard"]
                                                       if act.refuses[gd["order"]] == mem], f["label"])
                labels.append(f"{f['label']} (frame: no {mem} guard holds where it does: {why})")
            elif verb == "accept" and not fr.get("cond") and len(fobjs) == 1 and fobjs[0]["shape"] == "predicate" \
                    and (fobjs[0].get("detail") or {}).get("predicate") == "term":
                # `[Revoke] MUST accept a lapsed session` (Session Operation 27): no guard of the action reads the Term
                # or a field its definition compares, so a record the Term holds of is admitted as any other is
                t = fobjs[0]["detail"]["term"]
                d = self.lx.terms.get(t, "").split(" — ")[0]
                touched = {t} | {f for f in self.lx.fields if f != self.lx.state and re.search(rf"\b{re.escape(f)}\b", d)}
                gtext = json.dumps([self.resolved[x["label"]].get("cond") for x in g["guard"] if not x.get("seam")])
                hit = [x for x in touched if f'"{x}"' in gtext]
                if hit:
                    raise NoForm(f["label"], f"a guard of {act.name} reads {hit[0]}, which accepting {t} forbids")
                labels.append(f"{f['label']} (frame: no guard reads Term {t} or what it compares, so the call admits "
                              f"a {t} {self.lx.record} as any other)")
            elif verb == "accept" and not fr.get("cond") and len(fobjs) == 1 and fobjs[0]["shape"] == "input" \
                    and (fobjs[0].get("detail") or {}).get("input") == self.key and fobjs[0]["detail"].get("as"):
                # `[Revoke] MUST accept the session token digest as the whole authorization` (Session Operation 36):
                # the function reads no standing beside the key; its only reads are the records by that key
                if any(r != "the addressed record, by the key the call carries" for r in g.get("read", [])):
                    raise NoForm(f["label"], f"{act.name} reads more than the record its key names")
                labels.append(f"{f['label']} (frame: the {self.key} is the call's whole authorization; no guard "
                              "reads another standing)")
            elif verb == "accept" and fsh["detail"].get("modal") == "Must" and not fr.get("cond") and len(fobjs) == 1 \
                    and fobjs[0]["shape"] == "input" and fobjs[0]["detail"].get("case") == "empty":
                # `[Create] MUST accept an empty payload` (Notification Operation 5): no guard of the action reads the
                # input, the seam's included, so a call carrying it empty is admitted as any other
                # (a guard testing the input's declared type, the seam's malformed, refuses no empty value of it)
                x = fobjs[0]["detail"]["input"]

                def empties(c) -> bool:
                    if not isinstance(c, dict):
                        return False
                    if "and" in c or "or" in c:
                        return any(empties(y) for y in c.get("and", []) + c.get("or", []))
                    d = (c.get("pred") or {}).get("detail") or {}
                    if d:
                        return d.get("predicate") != "malformed" and x in json.dumps(d)
                    return (c.get("left") or {}).get("detail", {}).get("input") == x
                if any(empties(x_.get("cond") if x_.get("seam") else self.resolved[x_["label"]].get("cond"))
                       for x_ in g["guard"]):
                    raise NoForm(f["label"], f"a guard of {act.name} compares the {x}, which accepting it empty forbids")
                labels.append(f"{f['label']} (frame: no guard of {act.name} compares the {x} or measures it, the "
                              "seam's type test aside, so an empty one is admitted)")
            elif verb == "accept" and fsh["detail"].get("modal") == "MustNot" and not fr.get("cond") and len(fobjs) == 1 \
                    and fobjs[0]["shape"] == "field" and fobjs[0]["detail"].get("field") == self.key \
                    and fobjs[0]["detail"].get("from"):
                # `[Create] MUST NOT accept a notification id from the business caller` (Notification Identity 4): the
                # signature carries no input that is the key, which the host allocates at the seam
                if any(i == self.key or i.replace(" ", "_") == self.lx.fields.get(self.key) for i in act.inputs):
                    raise NoForm(f["label"], f"{act.name}'s signature takes the {self.key}")
                labels.append(f"{f['label']} (frame: the signature takes no {self.key}; the host allocates it at the "
                              "seam)")
            elif verb == "require" and fsh["detail"].get("modal") == "MustNot" and not fr.get("cond") \
                    and len(fobjs) == 1 and (fobjs[0].get("detail") or {}).get("owned by"):
                # `[Expire] MUST NOT require a delivery attempt` (Notification Operation 13): a thing another pattern
                # owns (its Term says so), which no input of the call and no field of the record carries, so no guard
                # of the action can read it
                t = fobjs[0]["detail"]["names"]
                if t in act.inputs or t in self.lx.fields or any(t in json.dumps(self.resolved[x["label"]].get("cond"))
                                                                 for x in g["guard"] if not x.get("seam")):
                    raise NoForm(f["label"], f"{act.name} reads a {t}")
                labels.append(f"{f['label']} (frame: no input of {act.name}, no field and no guard carries a {t}, the "
                              f"{fobjs[0]['detail']['owned by']}'s own, Term {fobjs[0]['detail']['term']})")
            elif verb == "recompute" and fsh["detail"].get("modal") == "MustNot" and not fr.get("cond") and len(fobjs) == 1 \
                    and fobjs[0]["shape"] == "field" and (fobjs[0].get("detail") or {}).get("from"):
                # `[Issue] MUST NOT recompute expiry instant from a later clock reading` (Session Operation 11): an
                # effect of the action stamps the field, once, from the call's one reading of now; the function reads
                # the clock nowhere else, so nothing recomputes it
                fld = fobjs[0]["detail"]["field"]
                stamps = [e["label"] for e in g["effect"] for er in [self.resolved.get(e["label"]) or {}]
                          for sh in [next((x for x in er.get("shapes", []) if x["shape"] == "effect"), None)]
                          if sh and sh["detail"].get("verb") == "stamp" and any(
                              x["shape"] == "field" and (x.get("detail") or {}).get("field") == fld for x in er["shapes"])]
                if not stamps:
                    raise NoForm(f["label"], f"no effect of {act.name} stamps {fld}")
                labels.append(f"{f['label']} (frame: {stamps[0]} stamps {fld} once, from the call's one reading of now)")
            elif verb == "read" and fsh["detail"].get("seam") and fsh["detail"].get("modal") == "MustNot" \
                    and not fr.get("cond") and len(fobjs) == 1 and fobjs[0]["shape"] == "derived" \
                    and (t := (fobjs[0].get("detail") or {}).get("term")) and t not in self.lx.fields \
                    and t not in act.inputs and t not in self.supplied and t not in self.seam_sets \
                    and not any(k[0] == t for k in self.seam_names):
                # `[Attest] MUST NOT read the action content` (Actor Identity Operation 13): no input of the call and
                # no field of the Read carries it, so the function has nothing of it to read
                labels.append(f"{f['label']} (frame: no input of {act.name} and no field of the Read carries the {t})")
            elif verb == "stamp" and fsh["detail"].get("modal") == "MustNot" and not fr.get("cond") and len(fobjs) == 1 \
                    and fobjs[0]["shape"] == "field" and fobjs[0]["detail"].get("field") in self.lx.fields:
                # `[Add] MUST NOT stamp last edit instant` (Task Operation 84): checked after the effects, that no effect
                # of the call sets the field, so a new record carries none and a looked-up one keeps its own
                env.setdefault("unstamped", []).append((f["label"], fobjs[0]["detail"]["field"]))
            elif (why := self.frame_by_type(fsh, fobjs, fr, act, g)):
                labels.append(f"{f['label']} (frame: {why})")
            elif verb == "leave" and fsh["detail"].get("modal") == "Must" and not fr.get("cond") and len(fobjs) == 2 \
                    and (why := self.left_with_none(fobjs, g, act)):
                labels.append(f"{f['label']} (frame: {why})")
            else:
                raise NoForm(f["label"], "a frame rule the lowering does not place")

        # unconditional answers: the record's fields, which must cover the record (an answer of the record)
        answered: set[str] = set()
        for a in g["answer"]:
            r = self.resolved[a["label"]]
            if r.get("cond"):
                continue
            sh = r["shapes"]
            objs = sh[[s["shape"] for s in sh].index("effect") + 1:]
            m = self.answer_member(a["label"])
            if kind == "member" and m == act.answers[0]:
                labels.append(f"{a['label']} (answer: {m})")
                continue
            if kind == "foreign key values" and every and len(objs) == 1 and objs[0]["shape"] == "lookup" \
                    and objs[0]["detail"].get("taken out") and objs[0]["detail"].get("project") == self.key \
                    and all(o["field"] in self.lx.fields for o in objs[0]["detail"].get("order") or []):
                # `[Delete List Tasks] MUST answer the task id of EVERY task the call takes out, in order of addition
                # instant, earliest first, then by task id ascending` (Task Operation 51)
                env["taken_order"] = (objs[0]["detail"].get("order") or [], a["label"])
                ks = ", then ".join(f"{o['field']} {o['dir']}" for o in env["taken_order"][0])
                labels.append(f"{a['label']} (answer: the {self.key} of every {self.lx.record} taken out"
                              + (f", by {ks}; instants as instants)" if ks else ")"))
                continue
            if kind == "carrying" and len(objs) == 1 and objs[0]["shape"] == "member" \
                    and objs[0]["detail"].get("member") == self.carried(act)[0] and objs[0]["detail"].get("carries"):
                # `[Accept] MUST answer accepted carrying the accepting identity reference the accept records AND the
                # invitation's offered scope` (Invitation Operation 61): each carried field, the input the call records
                # in it or the field of the record the call leaves
                cv = {}
                for o in objs[0]["detail"]["carries"]:
                    od_ = o.get("detail") or {}
                    if o["shape"] == "input" and od_.get("field") in self.carried(act)[1] and od_.get("input") in act.inputs:
                        cv[od_["field"]] = ("input", od_["input"])
                    elif o["shape"] == "field" and od_.get("field") in self.carried(act)[1] and od_.get("which") == "addressed":
                        cv[od_["field"]] = ("field", od_["field"])
                    else:
                        raise NoForm(a["label"], f"a carried value in no form the lowering reads: {o.get('text')!r}")
                self.carry_values[act.name] = cv
                answered.update(cv)
                labels.append(f"{a['label']} (answer: {objs[0]['detail']['member']} carrying "
                              + ", ".join(f"the {f} {'the call carries' if k == 'input' else 'of the record the call leaves'}"
                                          for f, (k, _) in cv.items()) + ")")
                continue
            if kind == "carrying" and objs and all(o["shape"] == "field" and o["detail"]["field"] in self.carried(act)[1]
                                                   for o in objs):
                # one field, or several joined by AND (Session Operation 3: the session token digest AND the session id)
                fs = [o["detail"]["field"] for o in objs]
                answered.update(fs)
                labels.append(f"{a['label']} (answer: the {' and the '.join(fs)} of the record the call leaves)")
                continue
            if kind == "allocated" and len(objs) == 1 and objs[0]["shape"] == "field" \
                    and objs[0]["detail"]["field"] == act.answers[0]:
                labels.append(f"{a['label']} (answer: the {act.answers[0]} the seam supplies for the call, unchanged; "
                              f"the record carries its {self.keys[0]})")
                continue
            if kind == "key" and len(objs) == 1 and objs[0]["shape"] == "field" \
                    and objs[0]["detail"]["field"] == self.key:
                labels.append(f"{a['label']} (answer: the {self.key} of the record the call leaves)")
                continue
            if kind == "successor key" and len(objs) == 1 and objs[0]["shape"] == "field" \
                    and objs[0]["detail"]["field"] == self.key and objs[0]["detail"].get("which") == "new":
                labels.append(f"{a['label']} (answer: the {self.key} of the successor the call records)")
                continue
            if kind == "field" and len(objs) == 1 and objs[0]["shape"] == "field" \
                    and objs[0]["detail"]["field"] == self.answer_field(act) and objs[0]["detail"].get("which") == "addressed":
                labels.append(f"{a['label']} (answer: the {objs[0]['detail']['field']} of the {self.lx.record} the call "
                              f"{'leaves' if objs[0]['detail'].get('new') else 'addresses or records'})")
                continue
            if kind == "record" and len(objs) == 1 and objs[0]["shape"] == "fields" and objs[0]["detail"].get("stored") \
                    and objs[0]["detail"].get("every"):
                # `[Status Of] MUST answer the notification's stored fields` (Notification Operation 17): every field
                answered |= set(self.lx.fields)
                labels.append(f"{a['label']} (answer: the record's stored fields, every one)")
                continue
            if kind != "record" or any(o["shape"] != "field" for o in objs):
                raise NoForm(a["label"], "an unconditional answer the lowering does not build")
            answered |= {o["detail"]["field"] for o in objs}
            labels.append(f"{a['label']} (answer: the record's fields)")
        if kind == "record" and answered != set(self.lx.fields):
            raise NoForm(name, f"the answer leaves out {sorted(set(self.lx.fields) - answered)}")
        if kind == "carrying" and answered != set(self.carried(act)[1]):
            raise NoForm(name, f"no rule answers {sorted(set(self.carried(act)[1]) - answered)}")

        # effects: a new record (record), or the addressed record changed; the journal append; take out
        fields: dict[str, tuple] = {}
        journal = None
        journal_all = False  # the journal rule ranges over every admitted call, a split's branch included
        creates = False
        take_out: set[str] = set()
        row_writes: dict[tuple, tuple] = {}  # (owner, noun) -> (the noun's value, the field, its new value, label)
        guarded: dict[str, list] = {}  # an optional field -> [(condition, value or BLANK, label)], each under its IF
        opt_ready: set[str] = set()  # fields whose value is already optional-typed
        defaulted: dict[tuple, dict] = {}  # (target, optional field) given as supplied, else a default, else none
        succ: dict[str, tuple] = {}  # the fields of a record the action records in a role (Credential's successor)
        succ_opt: set[str] = set()  # the successor's fields whose value is already optional (copied from the prior record)
        for e in g["effect"]:
            r = self.resolved[e["label"]]
            sh = r["shapes"]
            i = [s["shape"] for s in sh].index("effect")
            verb, objs = sh[i]["detail"]["verb"], sh[i + 1:]
            per_set = verb == "append" and every and (objs[0].get("detail") or {}).get("per") == \
                f"every {self.lx.record} the call takes out"
            if per_set and r.get("cond") and not self.is_set_exists(r["cond"], every, negated=False):
                raise NoForm(e["label"], "an append per record taken out under another condition")
            if r.get("cond") and split and split[3] == "present" and self.is_absent_of_key(r["cond"]):
                pass  # `IF the item holds no entry ...`: the present split's other branch
            elif r.get("cond") and verb == "record" and (dk := self.default_arm(r["cond"], objs, act)):
                # `IF expiry instant EQUALS blank AND the default validity DOES NOT EQUAL unbounded THEN an admitted
                # register MUST record the default expiry as the expiry instant` and `... EQUALS unbounded THEN ... record no expiry instant`
                # (Credential Operation 13, 71): the field's arms where the call supplies none, joined below
                f, arm, bnd = dk
                defaulted.setdefault((self.role_target(objs) or "main", f), {})[arm] = \
                    (e["label"], bnd) if arm == "default" else e["label"]
                creates = creates or self.role_target(objs) != "succ"
                continue
            elif r.get("cond") and verb == "record" and (ak := self.asked_arm(r["cond"], objs)):
                # `IF expiry instant EQUALS no expiry THEN an admitted register MUST record no expiry instant` (Credential
                # Operation 85, 86): the call asks for none, whatever the default; the field's fourth arm, joined below
                f, term = ak
                defaulted.setdefault((self.role_target(objs) or "main", f), {})["asked"] = (e["label"], term)
                creates = creates or self.role_target(objs) != "succ"
                continue
            elif r.get("cond") and not per_set and not (split and self.is_negation_of(r["cond"], split, env, e["label"])):
                fa = self.field_arms(verb, objs, e["label"], env)
                if fa is None:
                    raise NoForm(e["label"], "an effect under a condition other than the split's other branch")
                # `IF the trimmed user name DOES NOT EQUAL blank THEN [Create] MUST give the profile the trimmed user
                # name` beside `IF ... EQUALS blank THEN [Create] MUST record the profile with no user name` (Profile
                # Operation 7, 8): an optional field's value under each of two conditions, joined below
                c = self.cond(r["cond"], e["label"], env)
                for f, v in fa:
                    guarded.setdefault(f, []).append((c, v, e["label"], r["cond"]))
                if verb == "record":
                    creates = True
                continue
            lab = e["label"]
            if verb == "stamp" and len(objs) == 3 and bound and objs[0]["shape"] == objs[1]["shape"] == "field" \
                    and (objs[0].get("detail") or {}).get("which") == "new" and (objs[0]["detail"]).get("role") \
                    and (objs[1].get("detail") or {}).get("which") == "addressed" \
                    and objs[1]["detail"].get("role") in (None, "old") \
                    and (objs[2].get("detail") or {}).get("constant") in ("now", "injected now") \
                    and objs[0]["detail"]["field"] in self.lx.fields and objs[1]["detail"]["field"] in self.lx.fields:
                # `stamp the new assignment's assignment instant AND the old assignment's transfer instant from the
                # injected now` (Assignment Operation 62): the successor's field and the addressed record's, each from the call's
                # one reading of now
                succ[objs[0]["detail"]["field"]] = (project(self.read_t, "now", V("reads")), lab)
                fields[objs[1]["detail"]["field"]] = (project(self.read_t, "now", V("reads")), lab)
                labels.append(f"{lab} (effect, stamp: the successor's {objs[0]['detail']['field']} and the "
                              f"{self.lx.record}'s {objs[1]['detail']['field']}, from the call's reading of now)")
                continue
            if self.role_target(objs) == "succ":
                # a write to the record the action records in a role (Credential Operation 35, 36, 58 to 61): the
                # successor, new, beside the addressed record the other rules change
                if verb == "assign" and len(objs) == 1 and (objs[0].get("detail") or {}).get("as") == self.key:
                    succ[self.key] = (project(self.read_t, "allocated" + camel(self.key), V("reads")), lab)
                    labels.append(f"{lab} (effect, assign: the successor's {self.key}, the host's allocation)")
                elif verb == "record" and objs[0]["shape"] == "lookup" and objs[0]["detail"].get("new"):
                    got = []
                    for o in objs[1:]:
                        od = o.get("detail") or {}
                        if o["shape"] == "fields" and od.get("which") == "addressed" and bound:
                            for f in od["fields"]:
                                succ[f] = (project(self.rec_t, lower_camel(self.lx.fields[f]), V(addressed)), lab)
                                got.append(f)
                        elif o["shape"] == "member" and od.get("sets") == self.lx.state:
                            # `record EXACTLY ONE active assignment for ...` (Assignment Operation 19): the new record's
                            # state
                            fld = next(f for f, p in self.lx.fields.items() if p == self.lx.state_proj)
                            succ[fld] = (inject(self.state_t, od["member"]), lab)
                            got.append(f"{fld} {od['member']}")
                        elif o["shape"] == "field" and od.get("which") == "addressed" and od.get("field") in self.lx.fields \
                                and bound:
                            # `... for the old assignment's task reference` (Operation 19): the addressed record's field
                            f = od["field"]
                            succ[f] = (project(self.rec_t, lower_camel(self.lx.fields[f]), V(addressed)), lab)
                            got.append(f)
                        elif o["shape"] == "input" and (f := R.held_field(R.Res(o["shape"], o.get("text", ""), od),
                                                                      self.lx)) in self.lx.fields and od.get("input") in act.inputs:
                            # `... for the task reference` (Assignment Operation 60): the value the call carries, into
                            # the field it fills
                            succ[f] = (self.value(o, lab, env), lab)
                            got.append(f)
                        else:
                            raise NoForm(lab, f"a successor carrying {o.get('text')!r}, in no form")
                    labels.append(f"{lab} (effect, record: a successor carrying the {self.lx.record}'s {', '.join(got)})")
                elif verb == "stand" and objs[-1]["shape"] == "member":
                    fld = next(f for f, p in self.lx.fields.items() if p == self.lx.state_proj)
                    succ[fld] = (inject(self.state_t, objs[-1]["detail"]["member"]), lab)
                    labels.append(f"{lab} (effect, stand: the successor in {objs[-1]['detail']['member']})")
                elif verb == "stamp" and len(objs) == 2 and objs[0]["shape"] == "field" \
                        and (objs[1].get("detail") or {}).get("constant") in ("now", "injected now") \
                        and objs[0]["detail"].get("field") in self.lx.fields:
                    # `stamp the new assignment's assignment instant from the injected now` (Assignment Operation 30b)
                    succ[objs[0]["detail"]["field"]] = (project(self.read_t, "now", V("reads")), lab)
                    labels.append(f"{lab} (effect, stamp: the successor's {objs[0]['detail']['field']} from the call's "
                                  "reading of now)")
                elif verb == "set" and len(objs) == 2 and objs[0]["shape"] == "field" \
                        and objs[0]["detail"].get("field") in self.lx.fields:
                    # `set the new assignment's assignee reference to the new assignee reference` (Operation 38)
                    succ[objs[0]["detail"]["field"]] = (self.value(objs[1], lab, env), lab)
                    labels.append(f"{lab} (effect, set: the successor's {objs[0]['detail']['field']})")
                elif verb == "record":
                    got = []
                    for o in objs:
                        od = o.get("detail") or {}
                        f = R.held_field(R.Res(o["shape"], o.get("text", ""), od), self.lx)
                        if o["shape"] == "field" and (od.get("role") == "prior" or (
                                (objs[0].get("detail") or {}).get("role") == "prior" and od.get("on") and not od.get("role"))) \
                                and od.get("field") in self.lx.fields and bound:
                            # `record the prior credential's principal reference and credential name on the successor`
                            # (Credential Operation 93): the addressed record's own value, copied into the new record
                            f = od["field"]
                            succ[f] = (project(self.rec_t, lower_camel(self.lx.fields[f]), V(addressed)), lab)
                            if not self.is_required(f):
                                succ_opt.add(f)
                            got.append(f)
                            continue
                        if o["shape"] == "field" and od.get("which") == "new" and od.get("field") in self.lx.fields \
                                and not od.get("role"):
                            raise NoForm(lab, f"the successor's {od['field']} from the new record itself")
                        if o["shape"] == "input" and od.get("supplied") and od.get("optional") and not self.is_required(f):
                            defaulted.setdefault(("succ", f), {})["supplied"] = (od["input"], lab)
                            continue
                        if f not in self.lx.fields:
                            raise NoForm(lab, f"the successor's value {o.get('text')!r} goes into no field")
                        succ[f] = (self.value(o, lab, env), lab)
                        got.append(f)
                    if got:
                        labels.append(f"{lab} (effect, record: the successor's {', '.join(got)})")
                else:
                    raise NoForm(lab, f"a write to the successor in no form: {verb}")
                continue
            if verb == "assign" and len(objs) == 1 and (objs[0].get("detail") or {}).get("as") == self.key \
                    and not objs[0]["detail"].get("on") and self.key:
                # `An admitted register MUST assign a fresh credential id` (Credential Operation 9; Term fresh credential
                # id, Identity 2): the key the host allocates at the seam, so a new record
                creates = True
                fields[self.key] = (project(self.read_t, "allocated" + camel(self.key), V("reads")), lab)
                labels.append(f"{lab} (effect, assign: the {self.key} the host allocates at the seam)")
                continue
            od0 = (objs[0].get("detail") or {}) if len(objs) == 1 else {}
            if verb == "assign" and od0.get("constant") == "allocated" and od0.get("field") in self.unstored \
                    and od0.get("digest") in self.seam_keys and len(self.keys) == 1 and od0["digest"] == self.keys[0]:
                # `An admitted initiate MUST assign a fresh invitation token, one whose token digest no invitation of
                # the database instance holds` (Invitation Operation 8, Identity 2, 5): the token material the seam
                # allocates for the call, never stored (State 14); the new record's key is its digest, computed at the
                # seam beside it, and a digest the database holds is the database's refusal, the runner's (Identity 6)
                creates = True
                fields[self.keys[0]] = (project(self.read_t, "allocated" + camel(self.keys[0]), V("reads")), lab)
                labels.append(f"{lab} (effect, assign: the {od0['field']} the seam allocates, answered and never stored; "
                              f"the record keyed by its {self.keys[0]}, the seam's)")
                continue
            if verb == "record" and objs and objs[0]["shape"] != "lookup" and not any(
                    ((o.get("detail") or {}).get("on") or {}).get("which") == "new" for o in objs) \
                    and (len(objs) > 1 or any(o["shape"] == "derived" or (o.get("detail") or {}).get("as")
                                              or (o.get("detail") or {}).get("supplied") for o in objs)) \
                    and all(R.held_field(R.Res(o["shape"], o.get("text", ""), o.get("detail") or {}), self.lx)
                            in self.lx.fields for o in objs):
                # `An admitted register MUST record principal reference and credential type`, `... the derived
                # verifier`, `... now as registration instant`, `... a supplied expiry instant` (Credential Operation 10,
                # 11, 12, 14): each value into the field of the new record that holds it; a supplied optional input is
                # the field's first arm (joined below); where the call looked up its record by key (Revoke, Operation
                # 43), the values go into that record
                creates = creates or not bound
                wrote = []
                for o in objs:
                    f = R.held_field(R.Res(o["shape"], o.get("text", ""), o.get("detail") or {}), self.lx)
                    od = o.get("detail") or {}
                    if o["shape"] == "input" and od.get("supplied") and od.get("optional") and not self.is_required(f):
                        defaulted.setdefault(("main", f), {})["supplied"] = (od["input"], lab)
                        continue
                    fields[f] = (self.value(o, lab, env), lab)
                    wrote.append(f)
                if wrote:
                    labels.append(f"{lab} (effect, record: {', '.join(wrote)})")
                continue
            if verb == "give" and len(objs) == 2 and objs[0]["shape"] == "field" \
                    and objs[0]["detail"]["field"] == self.key and objs[1]["shape"] == "constant" \
                    and (objs[1]["detail"] or {}).get("constant") == "allocated":
                # a record given the key the host allocated for the call is a new record (GRACE-lang give)
                creates = True
                fields[self.key] = (self.value(objs[1], lab, env), lab)
            elif verb == "replace" and len(objs) == 2 and objs[0]["shape"] == "field" \
                    and (objs[0].get("detail") or {}).get("per") and "of" in objs[0]["detail"]:
                # a row's field replaced (State 6): the row keyed by the <noun> the rule names, written whole
                d = objs[0]["detail"]
                k = (d["owner"], d["per"])
                if k in row_writes or len(self.rows.get(k, {}).get("fields", [])) != 1:
                    raise NoForm(lab, "a second write of one row, or a row of more than one field")
                new = self.following(objs[1], d["of"], lab, env) if objs[1]["shape"] == "derived" \
                    else self.value(objs[1], lab, env)
                row_writes[k] = (self.value(d["of"], lab, env), d["field"], new, lab)
            elif verb == "replace" and len(objs) == 2 and objs[0]["shape"] == "fields" \
                    and (objs[1].get("detail") or {}).get("constant") == "blank":
                # `replace the completion instant AND the completer with blank` (Task Operation 66): each named field of
                # the addressed record left with no value (GRACE-lang Term blank: a value that is absent)
                for fld in objs[0]["detail"]["fields"]:
                    if self.is_required(fld):
                        raise NoForm(lab, f"blank for the required field {fld!r}")
                    fields[fld] = (BLANK, lab)
            elif verb == "replace" and len(objs) == 2 and objs[0]["shape"] == "field" \
                    and objs[0]["detail"].get("field") in self.lx.fields \
                    and (objs[1].get("detail") or {}).get("constant") == "blank":
                # `replace the removal instant with blank` (Task Operation 73): one field, as Operation 66's several
                if self.is_required(objs[0]["detail"]["field"]):
                    raise NoForm(lab, f"blank for the required field {objs[0]['detail']['field']!r}")
                fields[objs[0]["detail"]["field"]] = (BLANK, lab)
            elif verb == "stamp" and objs and objs[0]["shape"] == "field" and len(objs) == 2 \
                    and objs[0]["detail"].get("per action"):
                # `A terminal transition MUST stamp the transition's terminal stamp from the injected now` (Notification
                # State 8): the field of the Term's fields this action's entry says it stamps
                fld = objs[0]["detail"]["per action"].get(act.name)
                if fld not in self.lx.fields:
                    raise NoForm(lab, f"no field of Term {objs[0]['detail']['field']} is {act.name}'s to stamp")
                fields[fld] = (self.value(objs[1], lab, env), lab)
            elif verb == "replace" and len(objs) == 2 and objs[0]["shape"] == "field" \
                    and objs[0]["detail"].get("field") in self.lx.fields \
                    and not self.is_required(objs[0]["detail"]["field"]) \
                    and objs[1]["shape"] in ("input", "derived") and not r.get("cond"):
                # `[Edit] MUST replace the task's note with the normalized new note` (Task Operation 80): an optional
                # field takes a value from the call, and a blank value leaves the field with none (GRACE-lang Term
                # blank: a value that is absent; Task Term note, `blank is no note`)
                fld = objs[0]["detail"]["field"]
                v = self.value(objs[1], lab, env)
                fields[fld] = (if_else(app(project(self.rt_t, "isBlank", V("rt")), v), BLANK, {"optional": v}), lab)
                opt_ready.add(fld)
                labels.append(f"{lab} (effect, replace: the {fld}, none where the value is blank)")
                continue
            elif verb in ("stamp", "give", "replace") and objs and objs[0]["shape"] == "field" and len(objs) == 2:
                if objs[0]["detail"]["field"] not in self.lx.fields:
                    raise NoForm(lab, f"a {verb} of {objs[0]['detail']['field']!r}, no field of the record")
                fields[objs[0]["detail"]["field"]] = (self.value(objs[1], lab, env), lab)
            elif verb == "stand" and objs and objs[-1]["shape"] == "member":
                m = objs[-1]["detail"]["member"]
                fld = next((f for f, p in self.lx.fields.items() if p == self.lx.state_proj), None)
                if fld is None:
                    # (Compensating Workflow's Begin Saga, whose Operation 3 resolves since the memo's forms: a record that
                    # holds its state in no field of its own) a stop, as every form the lowering does not build is
                    raise NoForm(lab, f"a stand in {m}, the {self.lx.record} holding its state in no field")
                fields[fld] = (inject(self.state_t, m), lab)
            elif verb == "record" and objs and objs[0]["shape"] == "lookup" and (objs[0]["detail"] or {}).get("new"):
                creates = True
                for o in objs[1:]:
                    od = o.get("detail") or {}
                    if o["shape"] == "field" and od.get("per") and od.get("names") in self.lx.fields:
                        # `the event carrying the <field> of X`: the row's field, into the record field it names
                        fields[od["names"]] = (self.value(o, lab, env), lab)
                        continue
                    pf = self.pair_fields(o, env)
                    if pf:
                        # `the grant carrying the pair` (Permissions Operation 1): each field the Term names, from
                        # the input the field projects
                        for f, x in pf:
                            fields[f] = (V(lower_camel(x)), lab)
                        continue
                    tf = next((f for f in self.lx.fields if o["shape"] == "derived" and re.match(
                        rf"the {re.escape(f)}\b", self.lx.terms.get(od.get("term", ""), ""))), None)
                    if tf:
                        # `the entry carrying the bottom`: Term bottom is `the place ...`, a value of that field
                        fields[tf] = (self.value(o, lab, env), lab)
                        continue
                    fields[self.match_field(o)] = (self.value(o, lab, env), lab)
            elif per_set and (objs[0]["detail"] or {}).get("journal") and len(objs) == 1:
                journal, journal_all = lab, False
                if objs[0]["detail"].get("order"):
                    # `..., in order of addition instant, earliest first, then by task id ascending` (Task Operation 53,
                    # Final Critique 30): the records appended in that order, as the answer's are (Operation 51)
                    env["journal_order"] = (objs[0]["detail"]["order"], lab)
                ks = ", then ".join(f"{o['field']} {o['dir']}" for o in env.get("journal_order", ([], ""))[0])
                labels.append(f"{lab} (effect, append: one per {self.lx.record} taken out" +
                              (f", in order of {ks}" if ks else "") + "; its IF holds exactly when one is)")
                continue
            elif verb == "append" and objs and (objs[0]["detail"] or {}).get("journal"):
                if len(objs) > 1 and objs[1]["shape"] == "predicate":
                    d = objs[1]["detail"] or {}
                    names = re.findall(r"\[([^\]]+)\]", self.lx.terms.get(d.get("term", ""), ""))
                    if d.get("predicate") == "term" and d.get("negated") and name not in names:
                        journal_all = True  # `no matched add` on a call of another action: it holds of every call
                    else:
                        p = self.pred(objs[1], lab, env)  # the calls the append ranges over
                        if not (split and self.same_term(p, prim("logic.not", split[0]))):
                            raise NoForm(lab, "an append over calls other than the split's other branch")
                else:
                    journal_all = True
                journal = lab
            elif verb == "carry" and sh[i]["detail"].get("record type") and len(objs) == 2 \
                    and (objs[0].get("detail") or {}).get("constant") == "action name" \
                    and (((objs[1].get("detail") or {}).get("which") == "left" and objs[1]["shape"] == "lookup"
                          and not every)
                         or ((objs[1].get("detail") or {}).get("which") == "taken out" and every
                             and objs[1]["detail"].get("field") == self.key)):
                # `A task events record an admitted [Add], ... appends MUST carry the action AND the task as the call
                # leaves the task` (Task Operation 75), and Delete List Tasks' `... the task id of the task the call
                # takes out` (76): the journal record the append hands over, its Event type the action's name and the
                # record (a taken record holds its key)
                env.setdefault("carries", []).append(lab)
                labels.append(f"{lab} (effect, carry: the journal record holds the action's name and the "
                              + (f"{self.lx.record} as the call leaves it)" if not every else
                                 f"{self.lx.record} taken out, whose {self.key} it holds)"))
                continue
            elif verb == "take out" and every and lab == every[3]:
                labels.append(f"{lab} (effect, take out: every {self.lx.record} carrying the {every[1]}, every state)")
                continue
            elif verb == "take out" and len(objs) == 1 and objs[0]["shape"] == "derived" and bound \
                    and (objs[0]["detail"] or {}).get("term") == self.lx.record:
                take_out.add("*")  # `take out the <record>`: the addressed record, whatever it holds
            elif verb == "take out" and len(objs) == 1 and objs[0]["shape"] == "lookup" and bound \
                    and (objs[0]["detail"] or {}).get("addressed") and (objs[0]["detail"] or {}).get("by") == self.keys:
                take_out.add("*")  # `take out the item's entry`: the addressed record, found by every key part
            elif verb == "take out" and len(objs) == 1 and objs[0]["shape"] == "lookup" and bound \
                    and not self.key and len(self.keys) == 1 and (objs[0]["detail"] or {}).get("record") == self.lx.record \
                    and set((objs[0]["detail"].get("filter") or {})) == {"carrying"} \
                    and ((objs[0]["detail"]["filter"]["carrying"].get("detail") or {}).get("input")
                         == self.key_inputs[self.keys[0]]):
                # `take out the due date carrying the item reference` (Due Date Operation 9): the addressed record, found
                # by its key of one part (unit `proof: generated checks for Due Date`)
                take_out.add("*")
            elif verb == "take out" and len(objs) == 1 and objs[0]["shape"] == "lookup" and bound:
                st = ((objs[0]["detail"] or {}).get("filter") or {}).get("state")
                if st not in self.lx.members:
                    raise NoForm(lab, "a take out of records in no state the lexicon names")
                take_out.add(st)
            elif verb == "record" and len(objs) == 1 and objs[0]["shape"] == "constant" \
                    and (objs[0].get("detail") or {}).get("constant") == "supplied" \
                    and objs[0]["detail"].get("field") in self.lx.fields:
                # `[Attest] MUST record the proof the deployment supplies at the seam` (Actor Identity Operation 1): the
                # new record's field, from the value the host injects
                fields[objs[0]["detail"]["field"]] = (self.value(objs[0], lab, env), lab)
            elif verb == "record" and len(objs) == 1 and objs[0]["shape"] == "input" \
                    and (objs[0]["detail"].get("field") or objs[0]["detail"]["input"]) in self.lx.fields \
                    and objs[0]["detail"]["input"] in act.inputs:
                # `[Attest] MUST record the action reference the call carries PER Execution Contract Input 4` (Actor
                # Identity Operation 38, the input action_ref): the new record's field it names, as the call carries it
                fields[objs[0]["detail"].get("field") or objs[0]["detail"]["input"]] = (self.value(objs[0], lab, env), lab)
            elif sh[i]["detail"].get("seam") and verb == "consume" and len(objs) == 1 and objs[0]["shape"] == "input" \
                    and objs[0]["detail"]["input"] in act.inputs and objs[0]["detail"]["input"] not in self.lx.fields:
                # `[Attest] MUST consume the credential` (Actor Identity Operation 5; the page's record verb): the
                # mechanism uses it at the seam, and no field the call writes is made from it (checked below)
                env.setdefault("consumed", []).append((lab, objs[0]["detail"]["input"]))
                labels.append(f"{lab} (effect, consume: used at the seam, no field written from the "
                              f"{objs[0]['detail']['input']})")
                continue
            else:
                raise NoForm(lab, f"no effect form for {verb} {json.dumps([o['shape'] for o in objs])}")
            labels.append(f"{lab} (effect, {verb})")
        for lab, inp in env.get("consumed", []):
            if any(self.mentions(t, lower_camel(inp)) for t, _ in fields.values()):
                raise NoForm(lab, f"a field {act.name} writes is made from the {inp} it consumes")
        for cl in env.get("carries", []):
            if not journal:
                raise NoForm(cl, "what a journal record carries, for an action that appends none")
        if writes_nothing and (fields or journal or take_out or creates):
            raise NoForm(name, "an action whose frame writes nothing carries effects")
        state_fld = next((f for f, p in self.lx.fields.items() if p == self.lx.state_proj), None)
        for fl, mem in env.get("leave", []):
            if state_fld in fields or take_out or creates:
                raise NoForm(fl, f"an effect moves the record a frame leaves standing in {mem}")

        # the record the call leaves: a new one (its key from the host's allocation, Identity 2), or the
        # addressed one with the effects' fields replaced
        rec_name = None
        writes: list[dict] = []
        lets_after: list[tuple[str, dict]] = []
        write_when = None  # an update whose every change is under a condition writes only where one holds
        for (tgt, f), arms in defaulted.items():
            # the supplied value where the call carries one, else the default expiry where the bound is declared,
            # else none (Credential Operation 12, 13, 71; on the successor, 61, 62, 72): each call meets one arm
            into = succ if tgt == "succ" else fields
            per = "default" in arms and self.per_value(arms["default"][1])
            if set(arms) - {"asked"} != ({"supplied", "default"} if per else {"supplied", "default", "none"}) or f in into:
                raise NoForm(name, f"the {f}: arms {sorted(arms)}, not supplied, default and none")
            x, slab = arms["supplied"]
            bnd = arms["default"][1]
            now = project(self.read_t, "now", V("reads"))
            # (a setting per value, Credential's default validity of the call's credential type: the declaration for
            # the call's value; a guard has refused the call where it names none, so the none arm is never met)
            dv = app(project(self.rt_t, self.per_value_fn(bnd), V("rt")),
                     self.per_value_of(bnd, act, addressed if not creates or tgt == "succ" else None)) if per \
                else project(self.rt_t, lower_camel(bnd), V("rt"))
            dflt = prim("optionals.match", dv, BLANK,
                        lam("d", I32, {"optional": app(project(self.rt_t, "instantPlusSeconds", V("rt")), now, V("d"))}))
            v = if_else(prim("logic.not", app(project(self.rt_t, "isBlank", V("rt")), V(lower_camel(x)))),
                        {"optional": V(lower_camel(x))}, dflt)
            if "asked" in arms:
                # the call asking for none comes first: no supplied value (Term supplied expiry instant excludes it)
                v = if_else(self.asked_eq(V(lower_camel(x)), arms["asked"][1]), BLANK, v)
                labels.append(f"{arms['asked'][0]} (effect, no {f} where the call carries {arms['asked'][1]})")
            into[f] = (v, slab)
            if tgt == "main":
                opt_ready.add(f)
            labels += [f"{slab} (effect, the {f} as the call supplies it)",
                       f"{arms['default'][0]} (effect, the {f} where none is supplied: now plus the {bnd})"]
            if not per:
                labels.append(f"{arms['none']} (effect, no {f} where none is supplied and the {bnd} is unbounded)")
        for f, arms in guarded.items():
            if self.is_required(f) or f in fields:
                raise NoForm(arms[0][2], f"a field {f!r} given under a condition and also required or given outright")
            wrap = [BLANK if v is BLANK else {"optional": v} for _, v, _, _ in arms]
            if creates and len(arms) == 1 and arms[0][1] is not BLANK:
                # one arm on a new record (Invitation Operation 10): the value where its condition holds, and none
                # where it does not, since no rule records the optional field then
                fields[f] = (if_else(arms[0][0], wrap[0], BLANK), arms[0][2])
                labels.append(f"{arms[0][2]} (effect, the {f} where its condition holds; none where it does not)")
            elif creates:
                if len(arms) != 2 or not (self.same_term(arms[1][0], prim("logic.not", arms[0][0]))
                                          or self.same_term(arms[0][0], prim("logic.not", arms[1][0]))):
                    raise NoForm(arms[0][2], f"the {f} given under conditions that are not one condition and its negation")
                fields[f] = (if_else(arms[0][0], wrap[0], wrap[1]), arms[0][2])
                labels += [f"{lab} (effect, the {f} where its condition holds; {arms[1 - i][2]} holds where it does not)"
                           for i, (_, _, lab, _) in enumerate(arms)]
            elif bound:
                # `IF ... THEN [Set User Name] MUST give the profile the trimmed user name` beside `IF ... THEN ... MUST
                # clear the profile's user name` (Profile Operation 11, 12): each arm in page order, the record's own
                # value where none holds
                v = project(self.rec_t, lower_camel(self.lx.fields[f]), V(addressed))
                for (c, _, _, _), w in reversed(list(zip(arms, wrap))):
                    v = if_else(c, w, v)
                fields[f] = (v, arms[0][2])
                for c, _, lab, _ in arms:
                    write_when = c if write_when is None else prim("logic.or", write_when, c)
                    labels.append(f"{lab} (effect, the {f}, where its condition holds)")
            else:
                raise NoForm(arms[0][2], "an effect under a condition on no record the call records or looks up")
            opt_ready.add(f)
        if write_when is not None and set(fields) != set(guarded):
            raise NoForm(name, "an update changing fields both under conditions and outright")
        for f in cond_frames:
            # the frame holds by construction where its condition excludes every effect's: the call writes only
            # where an effect's condition holds
            fc = self.resolved[f["label"]]["cond"]
            for arms in guarded.values():
                for _, _, lab, ac in arms:
                    if not self.excludes(fc, ac, f["label"]):
                        raise NoForm(f["label"], f"a frame whose condition does not exclude {lab}'s")
            if write_when is None:
                raise NoForm(f["label"], "a frame rule the lowering does not place")
            labels.append(f"{f['label']} (frame: its condition excludes every effect's, and the call writes only "
                          "where an effect's holds)")
        state_members = [m for m, of in self.lx.members.items() if of == self.lx.state]
        if creates or (fields and not bound):
            if not creates:
                raise NoForm(name, "effects on a record no rule records and no guard looks up")
            if self.key:
                fields.setdefault(self.key, (project(self.read_t, "allocated" + camel(self.key), V("reads")), "Identity 2"))
            elif len(self.keys) == 1 and self.keys[0] in self.seam_keys:
                # the digest of the token the seam allocates (Invitation Identity 1, 2): computed at the seam beside it
                fields.setdefault(self.keys[0], (project(self.read_t, "allocated" + camel(self.keys[0]), V("reads")),
                                                 "Identity 1"))
            rec_name = "new" + camel(self.lx.record)
            rec_fields = []
            for phrase, proj in self.lx.fields.items():
                if phrase in self.unstored:
                    continue  # a field the atom never stores (Invitation State 14): no field of the record
                if phrase in fields:
                    t = fields[phrase][0]
                    rec_fields.append((lower_camel(proj), t if self.is_required(phrase) or phrase in opt_ready
                                       else self.given_of(act, t)))
                elif phrase in self.lx.field_of:
                    continue  # a field of another owner's row (lower_types.per_rows), no field of the record
                elif phrase in act.inputs or (creates and (ip := next((i for i in act.inputs if i not in self.lx.fields
                                                                         and i.replace(" ", "_") == proj), None))):
                    # Execution Contract Input 4: an admitted call sets the field from the input of its name, or the
                    # input named as the field's Projection (Notification's recipient_ref, Recipient Reference)
                    x = phrase if phrase in act.inputs else ip
                    rec_fields.append((lower_camel(proj), V(lower_camel(x)) if self.is_required(phrase)
                                       else {"optional": V(lower_camel(x))}))
                    labels.append(f"Execution Contract Input 4 ({phrase}: the input of its name"
                                  + ("" if x == phrase else f", {proj}") + ")")
                elif self.is_required(phrase):
                    raise NoForm(name, f"no effect gives the required field {phrase!r}")
                else:
                    rec_fields.append((lower_camel(proj), {"optional": None}))
            lets_after.append((rec_name, record(self.rec_t, rec_fields)))
        elif fields:
            rec_name = "changed" + camel(self.lx.record)
            rec_fields = []
            for phrase, proj in self.lx.fields.items():
                if phrase in self.unstored:
                    continue
                if phrase in fields:
                    t = fields[phrase][0]
                    rec_fields.append((lower_camel(proj), BLANK if t is BLANK
                                       else t if self.is_required(phrase) or phrase in opt_ready else {"optional": t}))
                else:
                    rec_fields.append((lower_camel(proj), project(self.rec_t, lower_camel(proj), V(addressed))))
            lets_after.append((rec_name, record(self.rec_t, rec_fields)))
        succ_name = None
        if succ:
            # the successor (Credential's Rotate): a new record beside the addressed one, every required field given
            if not bound or creates:
                raise NoForm(name, "a successor with no addressed record, or beside a new one")
            succ_name = "successor" + camel(self.lx.record)
            if self.key and self.key not in succ and self.key in self.lx.allocated:
                # (Assignment's Reassign: no rule names the new record's key; Identity 2 has the host allocate it at the
                # seam, as for a new record)
                succ[self.key] = (project(self.read_t, "allocated" + camel(self.key), V("reads")), "Identity 2")
                labels.append(f"Identity 2 (the successor's {self.key}, the host's allocation at the seam)")
            sfields = []
            for phrase, proj in self.lx.fields.items():
                if phrase in succ:
                    t = succ[phrase][0]
                    is_opt = any(k == ("succ", phrase) for k in defaulted) or phrase in succ_opt
                    sfields.append((lower_camel(proj), t if self.is_required(phrase) or is_opt else {"optional": t}))
                elif phrase in self.lx.field_of:
                    continue
                elif self.is_required(phrase):
                    raise NoForm(name, f"no effect gives the successor's required field {phrase!r}")
                else:
                    sfields.append((lower_camel(proj), {"optional": None}))
            lets_after.append((succ_name, record(self.rec_t, sfields)))
            writes.append(inject(self.write_t, "record", V(succ_name)))
        if take_out:
            if take_out != {"*"} and take_out != set(state_members):
                raise NoForm(name, f"a take out of {sorted(take_out)} only, not every state")
            if fields:
                raise NoForm(name, "a record both changed and taken out")
            writes.append(self.take_out_write(V(addressed)))
        if rec_name:
            writes.insert(0, inject(self.write_t, "record", V(rec_name)))
        for k, (kv, fld, new, lab) in sorted(row_writes.items()):
            r = self.rows[k]
            writes.append(inject(self.write_t, r["tag"], record(r["type"], [
                (lower_camel(self.lx.fields[k[1]]), kv), (lower_camel(self.lx.fields[fld]), new)])))
        for fl, exc in env.get("leave_fields", []):
            # the record's state is set by `stand`, and is no field the record holds (Task Record lists its fields)
            state = next((f for f, p in self.lx.fields.items() if p == self.lx.state_proj), None)
            kept = sorted(x for x in fields if x not in exc and x != state)
            if kept:
                raise NoForm(fl, f"the call sets {kept}, which the frame keeps as they stand")
            labels.append(f"{fl} (frame: the call sets no field of the {self.lx.record} but {' and '.join(exc)})")
        for fl, fld in env.get("unstamped", []):
            if fld in fields:
                raise NoForm(fl, f"an effect of {act.name} sets {fld}, which the frame forbids it to stamp")
            if creates and self.is_required(fld):
                raise NoForm(fl, f"the new {self.lx.record} must carry {fld}, which the frame forbids the call to stamp")
            labels.append(f"{fl} (frame: no effect of {act.name} sets {fld}" +
                          (f", so the new {self.lx.record} carries none)" if creates else ")"))
        for fl in env.get("leave_others", []):
            if not bound or creates or (take_out and fields):
                raise NoForm(fl, f"the call writes a {self.lx.record} other than the one its key looks up")
            labels.append(f"{fl} (frame: the one {self.lx.record} written is the one the lookup by key binds)")
        for fl, d in env.get("leave_rows", []):
            k = (d["owner"], d["per"])
            if k in row_writes and not self.same_term(row_writes[k][0], self.value(d["except"], fl, env)):
                raise NoForm(fl, f"the row {row_writes[k][3]} writes is not the one the frame excepts")
            labels.append(f"{fl} (frame: the one {d['owner']} row written is " +
                          (f"{d['except']['text']}'s ({row_writes[k][3]})" if k in row_writes else "none") + ")")
        if journal and not every:
            writes.append(inject(self.write_t, "append", record(f"{self.seam}.Event", [
                ("action", {"literal": {"string": act.name}}),
                (addressed, V(rec_name or addressed))])))
            if not (rec_name or bound):
                raise NoForm(journal, "a journal append with no record to hand it")

        writes_term = None
        run_extra = None  # the run's writes beside the call's own (Ordering 1)
        if self.run and not every and (take_out or self.run["field"] in fields) and bound:
            # a record taken out, or its run field replaced: the group renumbered, the others in their order
            gval = self.run_proj(self.run["key"], V(addressed))
            if take_out:
                run_extra = self.run_writes(self.run_members(gval, V(addressed)), "closed")
                labels.append(f"{self.run['label']} (the run: the {self.run['group']} closes, the others keep their order)")
            else:
                new_v, flab = fields[self.run["field"]]
                if set(fields) != {self.run["field"]}:
                    raise NoForm(name, "a run field replaced beside other fields")
                others, k = "others", prim("math.sub", new_v, int_lit(self.run["first"]))
                seq = prim("lists.concat2", prim("lists.concat2", prim("lists.take", k, V(others)),
                                                 {"list": [V(addressed)]}), prim("lists.drop", k, V(others)))
                run_extra = let([(others, self.run_members(gval, V(addressed)))], self.run_writes(seq, "moved"))
                writes = [w for w in writes if w != inject(self.write_t, "record", V(rec_name))]
                labels.append(f"{self.run['label']} (the run: {flab} carries the {self.lx.record} to the "
                              f"{self.run['field']}, the others keep their order)")
        elif self.run and creates and self.run["field"] in fields:
            labels.append(f"{self.run['label']} (the run: a new {self.lx.record} at "
                          f"{fields[self.run['field']][1]}'s {self.run['field']}, after every other)")
        if every:
            if bound or creates or fields or take_out:
                raise NoForm(name, "a take out over a set beside other writes")
            x = "taken"
            per = [self.take_out_write(V(x))]
            if journal:
                per.append(inject(self.write_t, "append", record(f"{self.seam}.Event", [
                    ("action", {"literal": {"string": act.name}}), (addressed, V(x))])))
            each = self.sorted_by(env["journal_order"], V(every[2])) if journal and "journal_order" in env else V(every[2])
            writes_term = prim("lists.concat", prim("lists.map", lam(x, V(self.rec_t), {"list": per}), each))
            if self.run:
                # each group a taken record stood in closes over the records the call leaves in it
                closed = prim("lists.concat", prim("lists.map", lam(x, V(self.rec_t), self.run_writes(
                    self.run_members(self.run_proj(self.run["key"], V(x)), {"list": V(every[2])}), "closed")), V(every[2])))
                writes_term = prim("lists.concat2", writes_term, closed)
                labels.append(f"{self.run['label']} (the run: each {self.run['group']} a taken {self.lx.record} stood in "
                              "closes, the others keep their order)")
            writes = []

        if kind == "successor key":
            if not succ_name:
                raise NoForm(name, "an answer of the successor's key with no successor")
            ans = project(self.rec_t, lower_camel(self.lx.fields[self.key]), V(succ_name))
        elif kind == "allocated":
            if not creates:
                raise NoForm(name, "an answer of the seam's allocation for no recorded record")
            ans = project(self.read_t, "allocated" + camel(act.answers[0]), V("reads"))
        elif kind == "key":
            if not creates:
                raise NoForm(name, "an answer of the key for no recorded record")
            ans = project(self.rec_t, lower_camel(self.lx.fields[self.key]), V(rec_name))
        elif kind == "carrying":
            cv = self.carry_values.get(act.name, {})
            if not (creates or cv and rec_name):
                raise NoForm(name, "an answer carrying fields of no recorded record")
            mem, flds = self.carried(act)
            ans = inject(f"{self.seam}.{camel(act.name)}Answer", lower_camel(mem), record(
                f"{self.seam}.{camel(act.name)}{camel(mem)}",
                [(lower_camel(self.lx.fields[f]), V(lower_camel(cv[f][1])) if cv.get(f, ("",))[0] == "input"
                  else project(self.rec_t, lower_camel(self.lx.fields[f]), V(rec_name)))
                 for f in flds]))
        elif kind == "foreign key values":
            if not every or "taken_order" not in env:
                raise NoForm(name, "an answer of the keys taken out with no take out over a set, or no rule answering them")
            taken = self.sorted_by(env["taken_order"], V(every[2]))
            ans = prim("lists.map", lam("o", V(self.rec_t), project(self.rec_t, lower_camel(self.lx.fields[self.key]),
                                                                   V("o"))), taken)
        elif kind == "record":
            if not bound:
                raise NoForm(name, "an answer of the record with no guard that looks it up")
            ans = V(rec_name or addressed)
        elif kind == "field":
            if not (rec_name or bound):
                raise NoForm(name, "an answer of a field of no record")
            ans = self.run_proj(self.answer_field(act), V(rec_name or addressed))
        else:
            ans = {"literal": {"string": act.answers[0]}}
        wt = writes_term or {"list": writes}
        if write_when is not None:
            wt = if_else(write_when, wt, {"list": []})
        if run_extra:
            wt = prim("lists.concat2", wt, run_extra)
        admitted = let(lets_after, right(record(out_t, [("answer", ans), ("writes", wt)])))
        labels.append(f"answer: {act.answers[0]} ({act.name}'s signature block)")

        final = admitted
        if split:
            c, sans, slabel, form = split
            bw = []
            # a field effect no condition holds back stands in the split's branch too (Task Operation 80, the note an
            # edit replaces whether or not the description changes): the branch writes the addressed record with
            # those fields, every other field as it stands, beside its journal append
            kept = {f: v for f, v in fields.items() if v[1] in self.resolved and not self.resolved[v[1]].get("cond")
                    and f not in self.unstored}
            branch_lets: list[tuple[str, dict]] = []
            if kept and form == "if" and bound and not creates and rec_name and rec_name.startswith("changed"):
                kname = "kept" + camel(self.lx.record)
                kf = []
                for phrase, proj in self.lx.fields.items():
                    if phrase in self.unstored or phrase in self.lx.field_of:
                        continue
                    if phrase in kept:
                        t = kept[phrase][0]
                        kf.append((lower_camel(proj), BLANK if t is BLANK else t if self.is_required(phrase)
                                   or phrase in opt_ready else {"optional": t}))
                    else:
                        kf.append((lower_camel(proj), project(self.rec_t, lower_camel(proj), V(addressed))))
                branch_lets.append((kname, record(self.rec_t, kf)))
                bw.append(inject(self.write_t, "record", V(kname)))
                labels.append(f"{slabel} (its branch writes the {self.lx.record} with its {', '.join(sorted(kept))} too: "
                              f"{', '.join(sorted({v[1] for v in kept.values()}))} hold whatever the condition)")
            if journal and journal_all:
                if not bound:
                    raise NoForm(journal, "a journal append in a split's branch with no addressed record")
                bw.append(inject(self.write_t, "append", record(f"{self.seam}.Event", [
                    ("action", {"literal": {"string": act.name}}),
                    (addressed, V(branch_lets[0][0]) if branch_lets else V(addressed))])))
            for fl, verb in branch_frames:
                if verb == "write" and bw:
                    raise NoForm(fl, f"the frame says {slabel}'s branch writes nothing, and {journal} appends in it")
                labels.append(f"{fl} (frame: {slabel}'s branch writes " +
                              ("nothing)" if not bw else f"no record, only {journal}'s journal record)"))
            matched = right(record(out_t, [("answer", sans), ("writes", {"list": bw})]))
            if branch_lets:
                matched = let(branch_lets, matched)
            if form == "that":
                final = prim("optionals.match", V(env["that_of"]), admitted, lam(env["that"], V(self.rec_t), matched))
            elif form == "present":
                found = right(record(out_t, [("answer", self.run_proj(self.answer_field(act), V(addressed))),
                                             ("writes", {"list": []})]))
                final = prim("optionals.match", V("lookup" + camel(self.lx.record)), admitted,
                             lam(addressed, V(self.rec_t), found))
            elif form == "absent":
                final = prim("optionals.match", V("lookup" + camel(self.lx.record)), matched,
                             lam(addressed, V(self.rec_t), admitted))
            else:
                final = if_else(c, matched, admitted)
        body = self.chain(steps, final, env["lets"], rej_t)
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), self.input_type(i))
                                                                      for i in act.inputs]
        # an action with no guard refuses nothing of its own (storage-failure is the runtime's, Execution
        # Contract): no rejection union, whose empty form no target prints, and a left of unit never built
        result = {"either": {"left": V(rej_t) if members else "unit", "right": V(out_t)}}
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body, doc)
        return ([self.rejection_type(act, members)] if members else []) + \
            (self.carrying_types(act) if kind == "carrying" else []) + self.outcome_type(act) + [fn_def], labels, []

    # ---- a write split by the lookup by key and the state the record stands in (Favorite's Mark, Unmark) -------------
    def toggle_of(self, act: R.Action, g: dict) -> dict | None:
        """`IF no favorite EXISTS for the pair THEN [Mark] MUST record ...`, `IF the favorite's status EQUALS unmarked THEN
        [Mark] MUST stand the favorite in marked`, `IF the favorite's status EQUALS marked THEN [Mark] MUST NOT write`
        (Favorite Operation 3 to 7, 9 to 11): every effect and every conditional frame of the action is under the absence
        of the record its key (a Term pair naming two fields, resolve's key_term) looks up, or under the record standing
        in one member of its state; the absence and each member are each owned by effects or by a frame writing nothing,
        never both and never neither. Answers {"absent": (effects, frame), member: (effects, frame), ...} or None."""
        if not self.lx.key_term or len(act.answers) != 1 or g["bind"] or g["stopped"] \
                or not g["effect"]:
            return None
        if any(self.resolved[a["label"]].get("cond") or self.answer_member(a["label"]) != act.answers[0]
               for a in g["answer"]):
            return None
        fld = next((f for f, p in self.lx.fields.items() if p == self.lx.state_proj), None)
        members = [m for m, of in self.lx.members.items() if of == self.lx.state]

        def owner(c: dict | None) -> str | None:
            if not c:
                return None
            if self.key_exists(c) is True:
                return "absent"
            ld, rd = (c.get("left") or {}).get("detail") or {}, (c.get("right") or {}).get("detail") or {}
            if c.get("cmp") == "Equals" and ld.get("field") == fld and ld.get("which") == "addressed" \
                    and ld.get("record") == self.lx.record and rd.get("member") in members:
                return rd["member"]
            return None
        out: dict[str, tuple[list[str], list[str]]] = {k: ([], []) for k in ["absent"] + members}
        for e in g["effect"]:
            o = owner(self.resolved[e["label"]].get("cond"))
            if o is None:
                return None
            out[o][0].append(e["label"])
        for f in g["frame"]:
            fr = self.resolved[f["label"]]
            i = [s["shape"] for s in fr["shapes"]].index("effect")
            d = fr["shapes"][i]["detail"]
            o = owner(fr.get("cond"))
            if o is None or d.get("verb") != "write" or d.get("modal") != "MustNot" or fr["shapes"][i + 1:]:
                return None
            out[o][1].append(f["label"])
        if any(bool(es) == bool(fs) for es, fs in out.values()):
            return None
        return out

    def lower_toggle(self, act: R.Action, tg: dict, env: dict, labels: list[str]) -> dict:
        """The lowering toggle_of reads: the lookup by key; where it finds none, the new record the absence's effects
        record (each field from the rule giving it, Execution Contract Input 4 for an input of its name) or no write;
        where it finds one, for each member of the state in order, the record standing in that member changed by its
        effects (a stand, the other fields as they stand) or no write."""
        out_t = f"{self.seam}.{camel(act.name)}Outcome"
        addressed = lower_camel(self.lx.record)
        lk = "lookup" + camel(self.lx.record)
        env["lets"][lk] = self.lookup_by_key()
        fld = next(f for f, p in self.lx.fields.items() if p == self.lx.state_proj)
        ans = {"literal": {"string": act.answers[0]}}

        def outcome(writes: list[dict]) -> dict:
            return right(record(out_t, [("answer", ans), ("writes", {"list": writes})]))
        es, fs = tg["absent"]
        if fs:
            absent = outcome([])
            labels += [f"{x} (frame: where the lookup by key finds no {self.lx.record}, the call writes nothing)"
                       for x in fs]
        else:
            given: dict[str, tuple[dict, str]] = {}
            for lab in es:
                sh = self.resolved[lab]["shapes"]
                i = [s["shape"] for s in sh].index("effect")
                verb, objs = sh[i]["detail"]["verb"], sh[i + 1:]
                if verb == "record" and objs and objs[0]["shape"] == "lookup" and objs[0]["detail"].get("new") \
                        and all(o["shape"] == "input" and o["detail"]["input"] in act.inputs
                                and o["detail"]["input"] in self.lx.fields for o in objs[1:]):
                    for o in objs[1:]:
                        given[o["detail"]["input"]] = (V(lower_camel(o["detail"]["input"])), lab)
                    labels.append(f"{lab} (effect, record: where the lookup by key finds none, one new {self.lx.record} "
                                  f"carrying the {' and the '.join(o['detail']['input'] for o in objs[1:])} of the call)")
                elif verb == "stamp" and len(objs) == 2 and objs[0]["shape"] == "field" \
                        and objs[0]["detail"].get("field") in self.lx.fields:
                    given[objs[0]["detail"]["field"]] = (self.value(objs[1], lab, env), lab)
                    labels.append(f"{lab} (effect, stamp: the new {self.lx.record}'s {objs[0]['detail']['field']})")
                elif verb == "stand" and objs and objs[-1]["shape"] == "member":
                    given[fld] = (inject(self.state_t, objs[-1]["detail"]["member"]), lab)
                    labels.append(f"{lab} (effect, stand: the new {self.lx.record} in {objs[-1]['detail']['member']})")
                else:
                    raise NoForm(lab, f"an effect where no {self.lx.record} is found in no form: {verb}")
            rec_fields = []
            for phrase, proj in self.lx.fields.items():
                if phrase in given:
                    t = given[phrase][0]
                    rec_fields.append((lower_camel(proj), t if self.is_required(phrase) else {"optional": t}))
                elif self.is_required(phrase):
                    raise NoForm(act.name, f"no effect gives the new {self.lx.record}'s required field {phrase!r}")
                else:
                    rec_fields.append((lower_camel(proj), {"optional": None}))
            rec_name = "new" + camel(self.lx.record)
            absent = let([(rec_name, record(self.rec_t, rec_fields))],
                         outcome([inject(self.write_t, "record", V(rec_name))]))
        branches = []
        for m, (es, fs) in tg.items():
            if m == "absent":
                continue
            c = self.cond({"cmp": "Equals", "left": {"shape": "field", "detail": {
                "record": self.lx.record, "field": fld, "which": "addressed"}},
                "right": {"shape": "member", "detail": {"member": m, "of": fld}}}, act.name, {**env, "addressed": addressed})
            if fs:
                branches.append((c, outcome([])))
                labels += [f"{x} (frame: where the {self.lx.record} stands in {m}, the call writes nothing)" for x in fs]
                continue
            to = None
            for lab in es:
                sh = self.resolved[lab]["shapes"]
                i = [s["shape"] for s in sh].index("effect")
                verb, objs = sh[i]["detail"]["verb"], sh[i + 1:]
                if verb != "stand" or not objs or objs[-1]["shape"] != "member" or to:
                    raise NoForm(lab, f"an effect on a {self.lx.record} standing in {m} other than one stand")
                to = objs[-1]["detail"]["member"]
                labels.append(f"{lab} (effect, stand: where the {self.lx.record} stands in {m}, it stands in {to}, every "
                              "other field as it stands)")
            cname = "changed" + camel(self.lx.record)
            cf = [(lower_camel(proj), inject(self.state_t, to) if phrase == fld
                   else project(self.rec_t, lower_camel(proj), V(addressed))) for phrase, proj in self.lx.fields.items()]
            branches.append((c, let([(cname, record(self.rec_t, cf))], outcome([inject(self.write_t, "record", V(cname))]))))
        found = branches[-1][1]  # the members are every one the state holds, so the last is where no other is
        for c, b in reversed(branches[:-1]):
            found = if_else(c, b, found)
        labels += [f"{a['label']} (answer: {act.answers[0]}, in every branch)" for a in self.groups[act.name]["answer"]]
        labels.append(f"answer: {act.answers[0]} ({act.name}'s signature block)")
        return prim("optionals.match", V(lk), absent, lam(addressed, V(self.rec_t), found))

    def upsert_of(self, act: R.Action, g: dict) -> dict | None:
        """`IF no due date EXISTS for the item reference THEN [Set] MUST record EXACTLY ONE due date carrying the item
        reference AND the due day the call carries`, `IF a due date EXISTS for the item reference AND the due date's due
        day DOES NOT EQUAL the due day the call carries THEN [Set] MUST replace the due date's due day with the due day
        the call carries`, `IF a due date EXISTS for the item reference AND the due date's due day EQUALS the due day the
        call carries THEN [Set] MUST NOT write` (Due Date Operation 5, 6, 7): a key of one field no host allocates, filled
        by the input of its name; where no record carries it, one new record carrying the call's inputs; where one does, a
        field that is no key compared with the input of its name, replaced where they differ and written nothing where
        they are equal; one answer, every rule's. Answers {"absent": label, "replace": label, "same": label, "field":
        phrase} or None (unit `proof: generated checks for Due Date`)."""
        if self.lx.key_term or self.key or len(self.keys) != 1 or len(act.answers) != 1 or g["bind"] or g["stopped"] \
                or len(g["effect"]) != 2 or len(g["frame"]) != 1:
            return None
        if any(self.resolved[a["label"]].get("cond") or self.answer_member(a["label"]) != act.answers[0]
               for a in g["answer"]):
            return None

        def split(c: dict) -> tuple[bool, dict] | None:
            # (a <record> EXISTS for the key AND <its field> (DOES NOT) EQUAL(S) the input of its name): (equal, field)
            xs = c.get("and") or []
            if len(xs) != 2 or self.key_input_exists(xs[0]) is not False or xs[1].get("cmp") not in ("Equals", "NotEquals"):
                return None
            ld, rd = xs[1]["left"].get("detail") or {}, xs[1]["right"].get("detail") or {}
            if xs[1]["left"].get("shape") != "field" or ld.get("which") != "addressed" or ld.get("record") != self.lx.record \
                    or ld.get("field") in self.keys or ld.get("field") not in self.lx.fields \
                    or xs[1]["right"].get("shape") != "input" or rd.get("input") != ld["field"] or rd["input"] not in act.inputs:
                return None
            return xs[1]["cmp"] == "Equals", ld["field"]
        out: dict = {}
        for e in g["effect"]:
            r = self.resolved[e["label"]]
            sh = r["shapes"]
            i = [x["shape"] for x in sh].index("effect")
            verb, objs = sh[i]["detail"]["verb"], sh[i + 1:]
            if self.key_input_exists(r.get("cond") or {}) is True and verb == "record" and objs \
                    and objs[0]["shape"] == "lookup" and objs[0]["detail"].get("new") and len(objs) == 1 + len(self.lx.fields) \
                    and {o["detail"].get("input") for o in objs[1:] if o["shape"] == "input"} == set(self.lx.fields) \
                    and all(f in act.inputs for f in self.lx.fields):
                out["absent"] = e["label"]
            elif (sp := split(r.get("cond") or {})) and not sp[0] and verb == "replace" and len(objs) == 2 \
                    and objs[0]["shape"] == "field" and objs[0]["detail"].get("field") == sp[1] \
                    and objs[0]["detail"].get("which") == "addressed" \
                    and objs[1]["shape"] == "input" and objs[1]["detail"].get("input") == sp[1]:
                out["replace"], out["field"] = e["label"], sp[1]
            else:
                return None
        fr = self.resolved[g["frame"][0]["label"]]
        i = [x["shape"] for x in fr["shapes"]].index("effect")
        d = fr["shapes"][i]["detail"]
        sp = split(fr.get("cond") or {})
        if not sp or not sp[0] or sp[1] != out.get("field") or d.get("verb") != "write" or d.get("modal") != "MustNot" \
                or fr["shapes"][i + 1:] or "absent" not in out:
            return None
        out["same"] = g["frame"][0]["label"]
        return out

    def lower_upsert(self, act: R.Action, up: dict, env: dict, labels: list[str]) -> dict:
        """The lowering upsert_of reads: the lookup by key; where it finds none, one new record carrying each input of a
        field's name (Execution Contract Input 4: as the call carries it); where it finds one holding the call's value in
        the field, no write; else the record with that field the call's, every other as it stands."""
        out_t = f"{self.seam}.{camel(act.name)}Outcome"
        addressed = lower_camel(self.lx.record)
        lk = "lookup" + camel(self.lx.record)
        env["lets"][lk] = self.lookup_by_key()
        ans = {"literal": {"string": act.answers[0]}}

        def outcome(writes: list[dict]) -> dict:
            return right(record(out_t, [("answer", ans), ("writes", {"list": writes})]))
        fld = up["field"]
        new_name, changed = "new" + camel(self.lx.record), "changed" + camel(self.lx.record)
        absent = let([(new_name, record(self.rec_t, [(lower_camel(pj), V(lower_camel(ph)))
                                                     for ph, pj in self.lx.fields.items()]))],
                     outcome([inject(self.write_t, "record", V(new_name))]))
        labels.append(f"{up['absent']} (effect, record: where the lookup by key finds none, one new {self.lx.record} "
                      f"carrying the {' and the '.join(self.lx.fields)} of the call)")
        same = prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[fld]), V(addressed)),
                    V(lower_camel(fld)))
        labels.append(f"{up['same']} (frame: where the {self.lx.record} holds the call's {fld}, the call writes nothing)")
        cf = [(lower_camel(pj), V(lower_camel(fld)) if ph == fld else project(self.rec_t, lower_camel(pj), V(addressed)))
              for ph, pj in self.lx.fields.items()]
        labels.append(f"{up['replace']} (effect, replace: where the {self.lx.record} holds another {fld}, the call's, "
                      "every other field as it stands)")
        found = if_else(same, outcome([]),
                        let([(changed, record(self.rec_t, cf))], outcome([inject(self.write_t, "record", V(changed))])))
        labels += [f"{a['label']} (answer: {act.answers[0]}, in every branch)" for a in self.groups[act.name]["answer"]]
        labels.append(f"answer: {act.answers[0]} ({act.name}'s signature block)")
        return prim("optionals.match", V(lk), absent, lam(addressed, V(self.rec_t), found))

    def keep_ends(self) -> dict[str, str]:
        """The Terms `(now + the <bound>)` that a keep (keep_of) sets as the end of the record's window: Term -> bound. Only a
        page with such an action reads them, so no other page's runtime or terms change (Idempotency Result Memo's Term end
        bound)."""
        if not hasattr(self, "_keep_ends"):
            self._keep_ends = {}
            for name, act in self.lx.actions.items():
                g = self.groups.get(name) if hasattr(self, "groups") else None
                if g is not None and self.keep_of(act, g):
                    for t, d in self.lx.terms.items():
                        m = re.match(r"\(now \+ the ([a-z ]+)\)", d)
                        if m and m.group(1) in self.bounds and not self.per_value(m.group(1)):
                            self._keep_ends[t] = m.group(1)
        return self._keep_ends

    def keep_of(self, act: R.Action, g: dict) -> dict | None:
        """`IF no memo carries the key THEN [Keep Result] MUST record EXACTLY ONE memo carrying ...`, `IF now DOES NOT PRECEDE
        the memo's memo end THEN [Keep Result] MUST set the memo's ... to ...`, `IF now PRECEDES the memo's memo end THEN
        [Keep Result] MUST answer already-settled`, `IF [Keep Result] records or re-keeps a memo THEN [Keep Result] MUST
        answer the memo's memo id` (Idempotency Result Memo Operation 3, 4, 12, 6): the memo found by a field no two
        memos share (Identity 2, Invariant 1.1), where the lookup by that field finds none one new memo, where it finds
        one whose window has passed the same memo with the fields the call sets, and where its window has not passed no
        write and the refusal. Answers {"field": the looked-up field, "absent": label, "reset": label, "refuse": label,
        "answer": label, "others": the guards on the inputs alone} or None (unit `tooling: the lowering reads
        Idempotency Result Memo's three actions`)."""
        if not self.key or len(self.keys) != 1 or act.answers != [self.key] or g["bind"] or g["stopped"] or g["frame"] \
                or g["read"] or len(g["answer"]) != 1:
            return None
        rec = re.escape(self.lx.record)
        idents = [e for e in g["effect"] if re.search(rf"^{re.escape(e['label'])}: \[[^\]]+\] and \[[^\]]+\] MUST identify an? "
                                                      rf"{rec} by the {rec}'s ([a-z ]+)\.$", self.text, re.M)]
        if len(idents) != 1:
            return None
        fld = re.search(rf"^{re.escape(idents[0]['label'])}: .* MUST identify an? {rec} by the {rec}'s ([a-z ]+)\.$",
                        self.text, re.M).group(1)
        if fld not in self.lx.fields or fld in self.keys or fld not in act.inputs or not self.unique(fld):
            return None
        out: dict = {"field": fld, "ident": idents[0]["label"]}
        for e in g["effect"]:
            if e is idents[0]:
                continue
            r = self.resolved[e["label"]]
            c, sh = r.get("cond") or {}, r["shapes"]
            i = [x["shape"] for x in sh].index("effect")
            verb = sh[i]["detail"]["verb"]
            d = (c.get("pred") or {}).get("detail") or {}
            if verb == "record" and d.get("predicate") == "exists" and d.get("negated") and d.get("record") == self.lx.record \
                    and set(d.get("where") or {}) == {fld} and "absent" not in out:
                out["absent"] = e["label"]
            elif verb == "set" and c.get("cmp") == "NotPrecedes" and "reset" not in out:
                out["reset"] = e["label"]
            else:
                return None
        for gd in g["guard"]:
            r = self.resolved[gd["label"]]
            c = r.get("cond") or {}
            if c.get("cmp") == "Precedes" and (c["left"].get("detail") or {}).get("constant") == "now" and "refuse" not in out:
                out["refuse"] = gd["label"]
            elif not r.get("cond") or "exists" in json.dumps(c) or "addressed" in json.dumps(c):
                return None
        a = self.resolved[g["answer"][0]["label"]]
        ad = ((a.get("cond") or {}).get("pred") or {}).get("detail") or {}
        ash = a["shapes"][[x["shape"] for x in a["shapes"]].index("effect") + 1:]
        if ad.get("predicate") != "writes" or len(ash) != 1 or ash[0]["shape"] != "field" \
                or (ash[0].get("detail") or {}).get("field") != self.keys[0] or not {"absent", "reset", "refuse"} <= set(out):
            return None
        out["answer"] = g["answer"][0]["label"]
        return out

    def lower_keep(self, name: str, kp: dict) -> tuple[list[dict], list[str], list[dict]]:
        """The lowering keep_of reads: the guards on the inputs alone, in the refuses line's order; the lookup by the field no
        two records share; where it finds none one new record carrying the values the recording rule names and the key the
        host allocates, answering that key; where it finds one, the refusal where now precedes its instant field and the
        record with the fields the set rule names, every other as it stands, answering the key it keeps (Identity 4)."""
        act = self.lx.actions[name]
        g = self.groups[name]
        rej_t, out_t = f"{self.seam}.{camel(act.name)}Rejection", f"{self.seam}.{camel(act.name)}Outcome"
        addressed = lower_camel(self.lx.record)
        lk = "lookup" + camel(self.lx.record)
        self.by_field = kp["field"]
        env: dict = {"lets": {}, "inputs": act.inputs, "effects": [e["label"] for e in g["effect"]]}
        labels: list[str] = []
        members: list[str] = []
        steps: list[tuple] = []
        for gd in g["guard"]:
            m = act.refuses[gd["order"]]
            if m not in members:
                members.append(m)
            if gd["label"] == kp["refuse"]:
                continue
            steps.append(("if", self.cond(self.resolved[gd["label"]]["cond"], gd["label"], env), m, gd["label"], gd["order"]))
            labels.append(f"{gd['label']} (guard, {m})")
        refuse_m = act.refuses[next(x for x in g["guard"] if x["label"] == kp["refuse"])["order"]]
        labels.append(f"{kp['ident']} (the lookup by the {kp['field']}, which Invariant's `MUST NOT share` keeps to one)")

        def pairs(label: str, start: int) -> list[tuple[str, dict]]:
            """(field, value shape) of each value a recording or setting rule names: a field shape names the field of the
            value after it (`now as the kept instant`), a value alone the field of its own name (`the key` into the key
            field, the host's memo id into the memo id)."""
            sh = self.resolved[label]["shapes"]
            objs = sh[[x["shape"] for x in sh].index("effect") + 1 + start:]
            out, i = [], 0
            while i < len(objs):
                o = objs[i]
                od = o.get("detail") or {}
                if o["shape"] == "field" and od.get("which") == "addressed" and i + 1 < len(objs):
                    out.append((od["field"], objs[i + 1]))
                    i += 2
                elif o["shape"] == "input" and od.get("input") in self.lx.fields:
                    out.append((od["input"], o))
                    i += 1
                elif o["shape"] == "constant" and od.get("constant") == "allocated" and od.get("field") in self.lx.fields:
                    out.append((od["field"], o))
                    i += 1
                else:
                    raise NoForm(label, f"a value of a {self.lx.record} in no form the lowering reads: {o['shape']}")
            return out
        new = dict(pairs(kp["absent"], 1))
        if set(new) != set(self.lx.fields):
            raise NoForm(kp["absent"], f"a record that does not carry every field: {sorted(set(self.lx.fields) - set(new))}")
        new_rec = record(self.rec_t, [(lower_camel(pj), self.value(new[ph], kp["absent"], env)) for ph, pj in self.lx.fields.items()])
        labels.append(f"{kp['absent']} (effect, record: where the lookup by the {kp['field']} finds none, one new "
                      f"{self.lx.record} carrying each value the rule names)")
        sets = dict(pairs(kp["reset"], 0))
        if any(f in self.keys or f == kp["field"] for f in sets):
            raise NoForm(kp["reset"], "a rule setting the key or the field the lookup is by")
        rs = self.resolved[kp["reset"]]
        cf = [(lower_camel(pj), self.value(sets[ph], kp["reset"], {**env, "addressed": addressed}) if ph in sets
               else project(self.rec_t, lower_camel(pj), V(addressed))) for ph, pj in self.lx.fields.items()]
        labels.append(f"{kp['reset']} (effect, set: where the {self.lx.record} found has its window passed, the fields the "
                      f"rule names, every other as it stands)")
        c_refuse = self.cond(self.resolved[kp["refuse"]]["cond"], kp["refuse"], {**env, "addressed": addressed})
        c_reset = self.cond(rs["cond"], kp["reset"], {**env, "addressed": addressed})
        if not self.same_term(c_reset, prim("logic.not", c_refuse)):
            raise NoForm(kp["reset"], "a setting rule whose condition is not the denial of the refusal's")
        labels.append(f"{kp['refuse']} (guard, {refuse_m}: where the {self.lx.record} found has its window yet to pass, no "
                      "write)")
        key_of = lambda rec_: project(self.rec_t, lower_camel(self.lx.fields[self.keys[0]]), rec_)  # noqa: E731
        absent = let([("new" + camel(self.lx.record), new_rec)], right(record(out_t, [
            ("answer", key_of(V("new" + camel(self.lx.record)))),
            ("writes", {"list": [inject(self.write_t, "record", V("new" + camel(self.lx.record)))]})])))
        changed = let([("changed" + camel(self.lx.record), record(self.rec_t, cf))], right(record(out_t, [
            ("answer", key_of(V(addressed))),
            ("writes", {"list": [inject(self.write_t, "record", V("changed" + camel(self.lx.record)))]})])))
        found = if_else(c_refuse, left(inject(rej_t, lower_camel(refuse_m))), changed)
        labels.append(f"{kp['answer']} (answer: the {self.keys[0]} of the {self.lx.record} recorded or re-kept)")
        labels.append(f"answer: {act.answers[0]} ({act.name}'s signature block)")
        final = prim("optionals.match", self.lookup_by_key(), absent, lam(addressed, V(self.rec_t), found))
        body = self.chain(steps, final, env["lets"], rej_t)
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), self.input_type(i)) for i in act.inputs]
        result = {"either": {"left": V(rej_t), "right": V(out_t)}}
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body, doc)
        return [self.rejection_type(act, members)] + self.outcome_type(act) + [fn_def], labels, []

    def read_kept_of(self, act: R.Action, g: dict) -> dict | None:
        """`answers kept(result) | mismatch | none` (Idempotency Result Memo's Read Result, Operation 7 to 11): a read of the
        record a field no two records share finds (Identity 2, Invariant 1.1), under guards on the inputs alone: where it
        finds none a member, and where it finds one the rules on its fields, in page order, each answering a member or
        the one carrying arm, whose conditions say every call one and only one answer. Answers {"field": the field the
        lookup is by, "absent": (member, label), "found": [(condition, answer, label)] in page order} or None."""
        if len(act.answers) != 3 or g["bind"] or g["stopped"] or g["read"]:
            return None
        m = re.match(r"^([a-z]+)\(([a-z_ ,]+)\)$", act.answers[0])
        if not m or not all(re.fullmatch(r"[a-z]+", x) for x in act.answers[1:]) \
                or not all(self.member_of(x, act) for x in [m.group(1)] + act.answers[1:]):
            return None
        rec = re.escape(self.lx.record)
        ident = [e["label"] for e in g["effect"] if re.search(
            rf"^{re.escape(e['label'])}: \[[^\]]+\] and \[[^\]]+\] MUST identify an? {rec} by the {rec}'s ([a-z ]+)\.$", self.text, re.M)]
        if len(ident) != 1 or len(g["effect"]) != 1:
            return None
        fld = re.search(rf"^{re.escape(ident[0])}: .* MUST identify an? {rec} by the {rec}'s ([a-z ]+)\.$", self.text, re.M).group(1)
        if fld not in self.lx.fields or fld not in act.inputs or not self.unique(fld):
            return None
        for gd in g["guard"]:
            c = (self.resolved[gd["label"]] or {}).get("cond")
            if not c or "exists" in json.dumps(c) or "addressed" in json.dumps(c):
                return None
        out: dict = {"field": fld, "ident": ident[0], "absent": None, "found": []}
        for a in g["answer"]:
            r = self.resolved[a["label"]]
            c, sh = r.get("cond") or {}, r["shapes"]
            last = sh[-1]
            d = (c.get("pred") or {}).get("detail") or {}
            if last["shape"] != "member" or not c:
                return None
            if d.get("predicate") == "exists" and d.get("negated") and d.get("record") == self.lx.record \
                    and set(d.get("where") or {}) == {fld} and not last["detail"].get("carries"):
                out["absent"] = (last["detail"]["member"], a["label"])
            else:
                out["found"].append((c, last, a["label"]))
        if not out["absent"] or len(out["found"]) != 3:
            return None
        # the rules on the record found say every call one answer and only one: a table of the conditions' atoms
        rows = [[(k, pol) for k, pol, _ in self.leaves(c, lab)] for c, _, lab in out["found"]]
        atoms = sorted({k for row in rows for k, _ in row})
        if len(atoms) > 6:
            return None
        for n in range(2 ** len(atoms)):
            val = {k: bool(n >> i & 1) for i, k in enumerate(atoms)}
            if sum(all(val[k] == pol for k, pol in row) for row in rows) != 1:
                return None
        return out

    def lower_read_kept(self, name: str, rk: dict) -> tuple[list[dict], list[str], list[dict]]:
        """The lowering read_kept_of reads: the guards on the inputs, in the refuses line's order; the lookup by the field
        no two records share, a miss answering the absence rule's member; a record found answering the member or the
        carrying arm its rule names, each rule's condition holding of one call only, so in page order (each an answer
        that writes nothing, Operation 11)."""
        act = self.lx.actions[name]
        g = self.groups[name]
        env: dict = {"lets": {}, "inputs": act.inputs}
        rej_t, out_t = f"{self.seam}.{camel(act.name)}Rejection", f"{self.seam}.{camel(act.name)}Outcome"
        ans_t = f"{self.seam}.{camel(act.name)}Answer"
        addressed = lower_camel(self.lx.record)
        self.by_field = rk["field"]
        labels = [f"{rk['ident']} (the lookup by the {rk['field']}, which Invariant's `MUST NOT share` keeps to one)"]
        members: list[str] = []
        steps: list[tuple] = []
        for gd in g["guard"]:
            m = act.refuses[gd["order"]]
            if m not in members:
                members.append(m)
            steps.append(("if", self.cond(self.resolved[gd["label"]]["cond"], gd["label"], env), m, gd["label"], gd["order"]))
            labels.append(f"{gd['label']} (guard, {m})")
        for f in g["frame"]:
            r = self.resolved[f["label"]]
            fsh = r["shapes"][[x["shape"] for x in r["shapes"]].index("effect")]["detail"]
            if r.get("cond") or fsh.get("verb") != "write" or fsh.get("modal") != "MustNot":
                raise NoForm(f["label"], "a frame of a read other than MUST NOT write")
            labels.append(f"{f['label']} (frame: the action writes nothing)")
        mk = re.match(r"^([a-z]+)\(([a-z_ ,]+)\)$", act.answers[0])
        kept_m, projs = mk.group(1), [x.strip() for x in mk.group(2).split(",")]
        kept_t = f"{ans_t[:-len('Answer')]}{camel(kept_m)}"

        def out(v: dict) -> dict:
            return right(record(out_t, [("answer", v), ("writes", {"list": []})]))
        fenv = {**env, "addressed": addressed}
        arms: list[tuple[dict, dict]] = []
        ftypes: list[tuple[str, dict]] = []
        for c, last, lab in rk["found"]:
            mem, carries = last["detail"]["member"], last["detail"].get("carries")
            if mem == kept_m:
                phrases = [self.carried_phrase(p) for p in projs]
                if None in phrases or [x["detail"].get("field") if x["shape"] == "field" else None for x in carries or []] != phrases:
                    raise NoForm(lab, f"the {mem} rule carries other values than {act.answers[0]}")
                shown = [self.shown_value(x, V(addressed), name) for x in carries]
                ftypes = [(lower_camel(p), t) for p, (_, t) in zip(projs, shown)]
                v = inject(ans_t, lower_camel(mem), record(kept_t, [(lower_camel(p), sv) for p, (sv, _) in zip(projs, shown)]))
            elif mem in act.answers[1:] and not last["detail"].get("carries"):
                v = inject(ans_t, lower_camel(mem))
            else:
                raise NoForm(lab, f"an answer of the record found in no form the lowering builds: {mem}")
            arms.append((self.cond(c, lab, fenv), out(v)))
            labels.append(f"{lab} (answer: {mem}, where its condition holds of the {self.lx.record} found: each call meets one)")
        none_m, none_l = rk["absent"]
        labels.append(f"{none_l} (answer: {none_m}, where the lookup by the {rk['field']} finds none)")
        found = arms[-1][1]
        for c, o in reversed(arms[:-1]):
            found = if_else(c, o, found)
        final = prim("optionals.match", self.lookup_by_key(), out(inject(ans_t, lower_camel(none_m))),
                     lam(addressed, V(self.rec_t), found))
        body = self.chain(steps, final, env["lets"], rej_t)
        labels.append(f"answer: {' | '.join(act.answers)} ({act.name}'s signature block)")
        types = ([self.rejection_type(act, members)] if members else []) + [
            type_def(kept_t, annotated({"record": [{"name": n, "type": t} for n, t in ftypes]}, f"Term {kept_m}")),
            type_def(ans_t, annotated({"union": [{"name": lower_camel(kept_m), "type": V(kept_t)}] + [
                {"name": lower_camel(x), "type": "unit"} for x in act.answers[1:]]},
                f"What {act.name} answers: {' | '.join(act.answers)}"))]
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), self.input_type(i)) for i in act.inputs]
        result = {"either": {"left": V(rej_t) if members else "unit", "right": V(out_t)}}
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        return types + self.outcome_type(act) + [term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body, doc)], labels, []

    def lower_state_verdict(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """`answers marked | unmarked` (Favorite's Look Up): a read answering a member of the state, carrying nothing.
        The answers under an IF condition on the inputs first, in page order (Operation 22, 23); then the lookup by key:
        the member a rule answers ONLY IF a record standing in it EXISTS for the key (Operation 14) where the record found
        stands in it, and the other member, the arms rule's other arm (Operation 13), everywhere else, which the Term
        entries say (Term marked: `[Look Up]'s answer for one`; Term unmarked: `... and for a pair with no favorite`).
        Where a rule answers that member IF such a record EXISTS for the key (Operation 26, `IF a marked favorite EXISTS
        for the pair THEN [Look Up] MUST answer marked`), that rule is the arm's, in place of Term marked (unit
        `tooling: the printer reads Favorite's Operation 26 to 28`)."""
        act = self.lx.actions[name]
        g = self.groups[name]
        if g["guard"] or g["effect"] or g["bind"] or g["stopped"] or len(act.answers) != 2 \
                or sorted(act.inputs) != sorted(self.key_inputs.values()):
            raise NoForm(name, "a state verdict with guards, effects, binds or stopped rules, or not one key's inputs")
        env: dict = {"lets": {}, "inputs": act.inputs}
        labels: list[str] = []
        firsts: list[tuple[dict, str, str]] = []
        found_m = found_lab = if_m = if_lab = None
        for a in g["answer"]:
            r = self.resolved[a["label"]]
            sh = r["shapes"]
            objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
            last = objs[-1] if objs else {}
            d = last.get("detail") or {}
            oi = (r.get("only if") or {}).get("exists") or []
            if last.get("shape") == "arms" and set(d.get("one of", [])) == set(act.answers) and not r.get("cond"):
                labels.append(f"{a['label']} (the answer is one of {', '.join(act.answers)}: its type)")
            elif last.get("shape") == "member" and d.get("member") in act.answers and r.get("cond") \
                    and set(r["cond"]) == {"exists"} and self.member_exists_by_key(r["cond"]["exists"]) == d["member"]:
                # `IF a marked favorite EXISTS for the pair THEN [Look Up] MUST answer marked` (Favorite Operation 26):
                # the arm where the lookup by key finds a record standing in the member, not a test before the lookup
                # (unit `tooling: the printer reads Favorite's Operation 26 to 28`)
                if if_m:
                    raise NoForm(a["label"], "two IF answers on a record found by key")
                if_m, if_lab = d["member"], a["label"]
            elif last.get("shape") == "member" and r.get("cond") and d.get("member") in act.answers:
                firsts.append((r["cond"], d["member"], a["label"]))
            elif last.get("shape") == "member" and d.get("member") in act.answers and not r.get("cond") \
                    and self.member_exists_by_key(oi) == d["member"]:
                if found_m:
                    raise NoForm(a["label"], "two ONLY IF answers")
                found_m, found_lab = d["member"], a["label"]
            else:
                raise NoForm(a["label"], "an answer of a state verdict in no form the lowering builds")
        if not found_m:
            raise NoForm(name, "a state verdict with no ONLY IF member")
        other = next(x for x in act.answers if x != found_m)
        if if_lab and if_m != found_m:
            raise NoForm(if_lab, "an IF answer on a record found by key of another member than the ONLY IF's")
        if if_lab:
            labels.append(f"{if_lab} (answer: {found_m} where the lookup by key finds a {self.lx.record} standing in "
                          f"{found_m})")
            labels.append(f"{found_lab} (answer: {other} everywhere else, the other arm: {found_m} only where one "
                          f"stands in {found_m}; Term {other})")
        else:
            labels.append(f"{found_lab} (answer: {found_m} where the lookup by key finds a {self.lx.record} standing in "
                          f"{found_m}, Term {found_m}; {other} everywhere else, the other arm, Term {other})")
        for f in g["frame"]:
            r = self.resolved[f["label"]]
            fsh = r["shapes"][[x["shape"] for x in r["shapes"]].index("effect")]["detail"]
            if r.get("cond") or fsh.get("verb") != "write" or fsh.get("modal") != "MustNot":
                raise NoForm(f["label"], "a frame of a state verdict other than MUST NOT write")
            labels.append(f"{f['label']} (frame: the action writes nothing)")
        out_t = f"{self.seam}.{camel(act.name)}Outcome"
        fld = next(f for f, p in self.lx.fields.items() if p == self.lx.state_proj)
        addressed = lower_camel(self.lx.record)

        def out(m: str) -> dict:
            return right(record(out_t, [("answer", {"literal": {"string": m}}), ("writes", {"list": []})]))
        lk = "lookup" + camel(self.lx.record)
        stands = prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[fld]), V(addressed)),
                      inject(self.state_t, found_m))
        body = let([(lk, self.lookup_by_key())], prim("optionals.match", V(lk), out(other), lam(
            addressed, V(self.rec_t), if_else(stands, out(found_m), out(other)))))
        for c, m, lab in reversed(firsts):
            body = if_else(self.cond(c, lab, env), out(m), body)
            labels.insert(0, f"{lab} (answer: {m} where it holds, before the lookup)")
        labels.append(f"answer: {' | '.join(act.answers)} ({act.name}'s signature block)")
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), self.input_type(i))
                                                                      for i in act.inputs]
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, {"either": {"left": "unit", "right": V(out_t)}},
                          body, doc)
        return self.outcome_type(act) + [fn_def], labels, []

    def member_exists_by_key(self, ex: list) -> str | None:
        """`a marked favorite EXISTS for the pair` (Favorite Operation 14, 26): a record of the atom standing in one
        member, looked up by every part of the key (a Term naming two fields, resolve's key_term), each the input of
        its name. The member, or None."""
        if len(ex) != 2 or ex[0].get("shape") != "lookup" or ex[1].get("shape") != "key" \
                or (ex[0].get("detail") or {}).get("record") != self.lx.record:
            return None
        filt = ex[0]["detail"].get("filter") or {}
        parts = (ex[1].get("detail") or {}).get("parts") or {}
        if set(filt) != {"state"} or sorted(parts) != sorted(self.keys) \
                or not all((v.get("detail") or {}).get("input") == self.key_inputs[k] for k, v in parts.items()):
            return None
        return filt["state"]

    def lower_member_list(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """`answers favorites(item_reference, first_marked_instant)` (Favorite's List): every record standing in a member
        and carrying the call's one input (Operation 16), each as the fields the answer names (Operation 17), in the
        order a rule names (Operation 25); an empty list where an IF condition on the input holds (Operation 24), and,
        by form, where no record the filter admits carries it (Operation 18). `[List] MUST NOT answer an unmarked
        favorite` and `... a favorite carrying another person reference` (Operation 27, 28) are frames the filter
        keeps by form (unit `tooling: the printer reads Favorite's Operation 26 to 28`)."""
        act = self.lx.actions[name]
        g = self.groups[name]
        if g["guard"] or g["effect"] or g["bind"] or g["stopped"] or len(act.inputs) != 1 \
                or act.inputs[0] not in self.lx.fields:
            raise NoForm(name, "a member list with guards, effects, binds or stopped rules, or not one field's input")
        inp = act.inputs[0]
        mem, names = re.fullmatch(r"([a-z]+)\(([a-z_, ]+)\)", act.answers[0]).groups()
        flds = [next(f for f, p in self.lx.fields.items() if p == x.strip()) for x in names.split(",")]
        env: dict = {"lets": {}, "inputs": act.inputs}
        labels: list[str] = []
        firsts: list[tuple[dict, str]] = []
        state = order = None
        named: list[str] = []
        empty_lab = None
        for a in g["answer"]:
            r = self.resolved[a["label"]]
            sh = r["shapes"]
            objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
            d = (objs[0].get("detail") or {}) if len(objs) == 1 else {}
            lab = a["label"]
            if len(objs) == 1 and objs[0]["shape"] == "lookup" and d.get("record") == self.lx.record \
                    and d.get("quant") == "every" and not r.get("cond") \
                    and set(d.get("filter") or {}) == {"state", "carrying"} \
                    and (d["filter"]["carrying"].get("detail") or {}).get("input") == inp \
                    and self.lx.members.get(d["filter"]["state"]) == self.lx.state:
                state = d["filter"]["state"]
                labels.append(f"{lab} (answer: every {self.lx.record} standing in {state} carrying the {inp} the call "
                              "carries)")
            elif objs and not r.get("cond") and all(o["shape"] == "field" and (o.get("detail") or {}).get("field") in flds
                                                    for o in objs):
                named += [o["detail"]["field"] for o in objs]
                labels.append(f"{lab} (answer: each one's {' and '.join(o['detail']['field'] for o in objs)})")
            elif len(objs) == 1 and objs[0]["shape"] == "order" and not r.get("cond") and d.get("ascending") \
                    and all(f in self.lx.fields for f in d.get("by", [])):
                order = ([{"field": f, "dir": "rising"} for f in d["by"]], lab)
                labels.append(f"{lab} (answer: by {', then by '.join(d['by'])}, each rising; instants as instants)")
            elif len(objs) == 1 and d.get("constant") == "empty" and r.get("cond"):
                firsts.append((r["cond"], lab))
            elif len(objs) == 1 and d.get("constant") == "empty" and not r.get("cond") and d.get("unmatched") == inp:
                empty_lab = (lab, d.get("state"))
            else:
                raise NoForm(lab, "a rule of a member list in no form the lowering reads")
        if not state or sorted(named) != sorted(flds) or not order:
            raise NoForm(name, "a member list with no rule naming its records, each field it answers, or its order")
        if empty_lab:
            if empty_lab[1] != state:
                raise NoForm(empty_lab[0], "an empty list where no record in another member carries the input")
            labels.append(f"{empty_lab[0]} (answer: an empty list where no {state} {self.lx.record} carries the {inp}, "
                          "by form: the filter answers none)")
        for f in g["frame"]:
            r = self.resolved[f["label"]]
            ei = [x["shape"] for x in r["shapes"]].index("effect")
            fsh = r["shapes"][ei]["detail"]
            fo = r["shapes"][ei + 1:]
            fd = (fo[0].get("detail") or {}) if len(fo) == 1 and fo[0]["shape"] == "lookup" else {}
            ff = fd.get("filter") or {}
            if not r.get("cond") and fsh.get("verb") == "answer" and fsh.get("modal") == "MustNot" \
                    and fd.get("record") == self.lx.record and not fd.get("quant") and set(ff) == {"state"} \
                    and self.lx.members.get(ff["state"]) == self.lx.state and ff["state"] != state:
                # `[List] MUST NOT answer an unmarked favorite` (Favorite Operation 27): the filter admits only records
                # standing in the member the answer rule names (unit `tooling: the printer reads Favorite's Operation 26
                # to 28`)
                labels.append(f"{f['label']} (frame: no {ff['state']} {self.lx.record} is answered, by form: the filter "
                              f"admits only {state} ones)")
                continue
            if not r.get("cond") and fsh.get("verb") == "answer" and fsh.get("modal") == "MustNot" \
                    and fd.get("record") == self.lx.record and not fd.get("quant") and set(ff) == {"carrying"} \
                    and (ff["carrying"].get("detail") or {}).get("input") == inp \
                    and ff["carrying"].get("text") == f"another {inp}":
                # `[List] MUST NOT answer a favorite carrying another person reference` (Favorite Operation 28): the
                # filter admits only records carrying the call's input (unit `tooling: the printer reads Favorite's
                # Operation 26 to 28`)
                labels.append(f"{f['label']} (frame: no {self.lx.record} carrying another {inp} is answered, by form: "
                              f"the filter admits only those carrying the call's)")
                continue
            if r.get("cond") or fsh.get("verb") != "write" or fsh.get("modal") != "MustNot":
                raise NoForm(f["label"], "a frame of a member list other than MUST NOT write")
            labels.append(f"{f['label']} (frame: the read writes nothing)")
        fld = next(f for f, p in self.lx.fields.items() if p == self.lx.state_proj)
        t = "t"
        scoped = prim("lists.filter", lam(t, V(self.rec_t), prim("logic.and", prim(
            "equality.equal", project(self.rec_t, lower_camel(self.lx.fields[fld]), V(t)), inject(self.state_t, state)),
            prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[inp]), V(t)), V(lower_camel(inp))))),
            project(self.read_t, lower_camel(self.lx.records), V("reads")))
        item_t = f"{self.seam}.{camel(act.name)}{camel(mem)}"
        answered = prim("lists.map", lam(t, V(self.rec_t), record(item_t, [
            (lower_camel(self.lx.fields[f]), project(self.rec_t, lower_camel(self.lx.fields[f]), V(t))) for f in flds])),
            self.sorted_by(order, scoped))
        out_t = f"{self.seam}.{camel(act.name)}Outcome"
        body = right(record(out_t, [("answer", answered), ("writes", {"list": []})]))
        for c, lab in reversed(firsts):
            body = if_else(self.cond(c, lab, env), right(record(out_t, [("answer", {"list": []}), ("writes", {"list": []})])),
                           body)
            labels.insert(0, f"{lab} (answer: an empty list where it holds, before the filter)")
        labels.append(f"answer: {act.answers[0]} ({act.name}'s signature block)")
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), self.input_type(i))
                                                                      for i in act.inputs]
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, {"either": {"left": "unit", "right": V(out_t)}},
                          body, doc)
        item = type_def(item_t, annotated({"record": [{"name": lower_camel(self.lx.fields[f]),
                                                       "type": LT.field_type(self.lx, f)} for f in flds]},
                                          f"Term value sets: {mem}, the {act.name} answer, each carrying {names}"))
        return [item] + self.outcome_type(act) + [fn_def], labels, []

    # ---- a read of one record by its key: `answers found(<fields>) | none` -------------------------------------
    def lower_verdict(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """A read-only action answering one of its outcome's members, carrying nothing (`answers permitted | denied`,
        Permissions' Permitted): the answers under an IF condition first, in page order (String 7: denied for a pair
        over the cap); then the match over a Term (`an active grant matches the pair`): the member a rule answers ONLY
        IF a record matches (Operation 17) where one does, and the member a rule answers for a Term no record matches
        (Operation 18) where none does. The arms rule (Operation 16) is the answer's type."""
        act = self.lx.actions[name]
        g = self.groups[name]
        held = [self.held_stopped(s["label"], act, g) for s in g["stopped"]]
        if g["guard"] or g["effect"] or not all(held):
            raise NoForm(name, "an outcome answer with guards, effects or stopped rules")
        env: dict = {"lets": {}, "inputs": act.inputs}
        labels: list[str] = []
        firsts: list[tuple[dict, str, str]] = []
        found_m = none_m = None
        found_p = none_p = None
        for a in g["answer"]:
            r = self.resolved[a["label"]]
            sh = r["shapes"]
            objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
            last = objs[-1] if objs else {}
            d = last.get("detail") or {}
            if last.get("shape") == "arms" and set(d.get("one of", [])) == set(act.answers):
                labels.append(f"{a['label']} (the answer is one of {', '.join(act.answers)}: its type)")
            elif last.get("shape") == "member" and r.get("cond") and d.get("member") in act.answers:
                firsts.append((r["cond"], d["member"], a["label"]))
            elif last.get("shape") == "member" and r.get("only if") and d.get("member") in act.answers \
                    and (r["only if"].get("pred") or {}).get("detail", {}).get("predicate") == "matches":
                if found_m:
                    raise NoForm(a["label"], "two ONLY IF answers")
                found_m, found_p = d["member"], r["only if"]["pred"]["detail"]
                labels.append(f"{a['label']} (answer: {found_m}, only where the match finds a {self.lx.record})")
            elif last.get("shape") == "member" and (d.get("where") or {}).get("none") and d.get("member") in act.answers:
                if none_m:
                    raise NoForm(a["label"], "two answers where nothing matches")
                none_m, none_p = d["member"], d["where"]
                labels.append(f"{a['label']} (answer: {none_m}, where the match finds none)")
            else:
                raise NoForm(a["label"], "an answer of an outcome in no form the lowering builds")
        if not (found_m and none_m) or found_m == none_m:
            raise NoForm(name, "an outcome answer with no ONLY IF member and no member where nothing matches")
        if none_p["matches"] != found_p["right"]["detail"].get("term") \
                or none_p["none"].get("filter") != found_p["left"]["detail"].get("filter"):
            raise NoForm(name, "the ONLY IF match and the none match read different records or Terms")
        for f in g["frame"]:
            r = self.resolved[f["label"]]
            fsh = r["shapes"][[x["shape"] for x in r["shapes"]].index("effect")]["detail"]
            if r.get("cond") or fsh.get("verb") != "write" or fsh.get("modal") != "MustNot":
                raise NoForm(f["label"], "a frame of an outcome answer other than MUST NOT write")
            labels.append(f"{f['label']} (frame: the action writes nothing)")
        labels += held
        out_t = f"{self.seam}.{camel(act.name)}Outcome"

        def out(m: str) -> dict:
            return right(record(out_t, [("answer", {"literal": {"string": m}}), ("writes", {"list": []})]))

        found = self.pair_lookup(found_p, name, env)
        body = prim("optionals.match", V(found), out(none_m),
                    lam(env["that"], V(self.rec_t), out(found_m)))
        for c, m, lab in reversed(firsts):
            body = if_else(self.cond(c, lab, env), out(m), body)
            labels.insert(0, f"{lab} (answer: {m} where it holds, before the match)")
        body = let(list(env["lets"].items()), body)
        labels.append(f"answer: {' | '.join(act.answers)} ({act.name}'s signature block)")
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), S) for i in act.inputs]
        result = {"either": {"left": "unit", "right": V(out_t)}}
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body, doc)
        return self.outcome_type(act) + [fn_def], labels, []

    def creation_instant(self) -> str | None:
        """The instant field the action that assigns a new record's allocated key records now as (Invitation's Initiate:
        `record now as initiation instant`, Operation 11, beside Operation 8's assign): Execution Contract Read 5's
        creation instant, where no stamp rule gives one."""
        out = set()
        for an, g in self.groups.items():
            effs = [self.resolved[e["label"]] for e in g["effect"] if e["label"] in self.resolved]
            if not any(x["shape"] == "constant" and (x.get("detail") or {}).get("constant") == "allocated"
                       for r in effs for x in r["shapes"]):
                continue
            for r in effs:
                for x in r["shapes"]:
                    xd = x.get("detail") or {}
                    if x["shape"] == "constant" and xd.get("constant") == "now" and (xd.get("as") or "").endswith(" instant") \
                            and xd["as"] in self.lx.fields and not r.get("cond"):
                        out.add(xd["as"])
        return out.pop() if len(out) == 1 else None

    def creation_field(self) -> str | None:
        """The field the action that records a new record stamps (Permissions State 4, `[Grant] MUST stamp grant
        instant from the injected now`): the record's creation instant, Execution Contract Read 5's first key."""
        out = set()
        for an, g in self.groups.items():
            effs = [self.resolved[e["label"]] for e in g["effect"]]
            if not any(any(x["shape"] == "lookup" and (x.get("detail") or {}).get("new") for x in r["shapes"])
                       for r in effs):
                continue
            for r in effs:
                sh = r["shapes"]
                i = [x["shape"] for x in sh].index("effect")
                if sh[i]["detail"]["verb"] == "stamp" and sh[i + 1:] and sh[i + 1]["shape"] == "field" \
                        and sh[i + 1]["detail"]["field"].endswith(" instant"):
                    out.add(sh[i + 1]["detail"]["field"])
        return out.pop() if len(out) == 1 else None

    def carries_of(self, act: R.Action) -> list[tuple[str, list[dict]]]:
        """The carry rules of an action (`[Read] MUST carry principal reference, ... on EVERY answered session`): label
        and their `fields` objects, each answered record's."""
        out = []
        for e in self.groups.get(act.name, {}).get("effect", []):
            sh = (self.resolved.get(e["label"]) or {}).get("shapes") or []
            if sh and sh[0]["shape"] == "effect" and sh[0]["detail"].get("verb") == "carry" \
                    and sh[0]["detail"].get("modal") == "Must" and len(sh) > 1 \
                    and all(x["shape"] == "fields" and (x.get("detail") or {}).get("each answered") for x in sh[1:]):
                out.append((e["label"], sh[1:]))
        return out

    def lower_filter_read(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """A read-only action answering the records a structured input matches (Session's Read): the runtime's
        matcher for the input's Term (`filterMatches`, Term filter), each answered record as the fields the carry rules
        name (a never-stored one from its Term), never a field a frame withholds, in the order the page names; a rule
        answering no record under a condition on the input alone is one of the cases its Term cites, where the matcher
        holds of no record."""
        act = self.lx.actions[name]
        g = self.groups[name]
        if g["guard"] or g["stopped"] or g["bind"] or len(act.inputs) != 1 or act.inputs[0] not in self.structured:
            raise NoForm(name, "a filter read with guards, binds, stopped rules, or not one structured input")
        inp = act.inputs[0]
        tdef = self.lx.terms.get(inp, "")
        t = "t"
        env: dict = {"lets": {}, "inputs": act.inputs, "addressed": t}
        labels: list[str] = []
        carried: list[str] = []
        # `[Read] MUST carry the invitation id on EVERY answered invitation` (Invitation Operation 67), the read's one
        # carry rule, of one stored field, where the signature answers the matching records themselves (`answers the
        # matching invitations`): the field is the record's own, so the answer is each record whole and the rule is
        # held by it (unit `proof: generated checks for Invitation`)
        one_stored = bool(self.carries_of(act)) and act.answers == [f"the matching {self.lx.records}"] \
            and all(len(objs) == 1 and len(objs[0]["detail"]["fields"]) == 1 and not objs[0]["detail"].get("state")
                    and objs[0]["detail"]["fields"][0] in self.lx.fields
                    and objs[0]["detail"]["fields"][0] not in self.lx.field_of
                    and not R.never_stored(self.lx, objs[0]["detail"]["fields"][0])
                    and objs[0]["detail"]["fields"][0] not in self.unstored
                    for _, objs in self.carries_of(act))
        for lab, objs in self.carries_of(act):
            fs = [f for o in objs for f in o["detail"]["fields"]]
            if any(f not in self.lx.fields for f in fs):
                raise NoForm(lab, "a carried field the record does not hold")
            if one_stored:
                labels.append(f"{lab} (carry: {fs[0]}, a field of the {self.lx.record}, which the answer holds whole)")
                continue
            st = [o["detail"].get("state") for o in objs if o["detail"].get("state")]
            carried += [f for f in fs if f not in carried]
            labels.append(f"{lab} (carry: {', '.join(fs)}" + (f", each set only on a {st[0]} {self.lx.record}, so "
                                                                 "carried where it is set" if st else "") + ")")
        def is_order(e):
            sh = (self.resolved.get(e["label"]) or {}).get("shapes") or []
            return len(sh) == 2 and sh[0]["detail"].get("verb") == "order" and sh[1]["shape"] == "order"
        if len(self.carries_of(act)) + sum(1 for e in g["effect"] if is_order(e)) != len(g["effect"]):
            raise NoForm(name, "an effect of a filter read other than a carry or the order")
        whole = not self.carries_of(act) or one_stored
        withheld_here: list[str] = []
        named_whole: list[tuple[str, set[str]]] = []   # (label, fields) of each rule naming the answered record's fields
        admitted = None
        empty: list[str] = []
        order = None
        cites = tdef + " " + (re.search(rf"^#### {re.escape(self.structured[inp])}\n\n(.*)$", self.text, re.M) or [None, ""])[1]
        # where the term-entry cut took the entry's prose (Credential, a83c3993), the action's case rows that cite the
        # Term cite the case with it (`| [Read] | ... | no credential | none (Operation 73, ..., Term filter) |`)
        cites += " " + " ".join(m[1] for m in re.finditer(rf"^\| \[{re.escape(act.name)}\] \|.*\(([^()]*\bTerm {re.escape(inp)}\b[^()]*)\) \|$",
                                                          self.text, re.M))
        for a in g["answer"] + g["frame"] + [e for e in g["effect"] if is_order(e)]:
            r = self.resolved[a["label"]]
            sh = r["shapes"]
            i = [x["shape"] for x in sh].index("effect")
            eff, objs = sh[i]["detail"], sh[i + 1:]
            lab = a["label"]
            od = (objs[0].get("detail") or {}) if objs else {}
            if eff["verb"] == "write" and eff["modal"] == "MustNot" and not objs and not r.get("cond"):
                labels.append(f"{lab} (frame: the read writes nothing)")
            elif eff["verb"] == "carry" and eff["modal"] == "MustNot" and len(objs) == 1 and od.get("each answered"):
                if set(od["fields"]) & set(carried):
                    raise NoForm(lab, "a withheld field another rule carries")
                labels.append(f"{lab} (frame: the answer's type holds no {', '.join(od['fields'])})")
            elif eff["verb"] == "answer" and eff["modal"] == "Must" and len(objs) == 1 and objs[0]["shape"] == "lookup" \
                    and od.get("matches input") == inp and od.get("every") and not od.get("project") and not r.get("cond"):
                admitted = lab
            elif eff["verb"] == "answer" and eff["modal"] == "Must" and len(objs) > 1 and objs[0]["shape"] == "lookup" \
                    and od.get("matches input") == inp and od.get("every") and not od.get("project") and not r.get("cond") \
                    and all(o["shape"] == "member" and self.lx.members.get(o["detail"].get("member")) == self.lx.state
                            for o in objs[1:]) and (objs[-1].get("detail") or {}).get("alike") \
                    and {o["detail"]["member"] for o in objs[1:]} == {x for x, of in self.lx.members.items()
                                                                     if of == self.lx.state}:
                # `[Read] MUST answer EVERY grant the filter matches, active AND revoked alike` (Permissions Operation
                # 26): every member of the state named alike, so the matcher decides over every record, one arm a
                # member, as below
                admitted = lab
                labels.append(f"{lab} (answer: a {self.lx.record} in each member of its {self.lx.state} alike, "
                              f"{' and '.join(o['detail']['member'] for o in objs[1:])})")
            elif eff["verb"] in ("answer", "order") and eff["modal"] == "Must" and len(objs) == 1 \
                    and objs[0]["shape"] == "order" and not r.get("cond") \
                    and all(f in self.lx.fields for f in od.get("by", [])) and od.get("ascending"):
                # (Credential Operation 69 in the page's own verb order: `MUST order the answer by ...`)
                order = (od["by"], lab)
            elif whole and eff["verb"] == "answer" and eff["modal"] == "MustNot" and len(objs) == 1 and not r.get("cond") \
                    and (w := R.as_field(R.Res(objs[0]["shape"], objs[0].get("text", ""), od), self.lx)).shape == "field":
                # `[Read] MUST NOT answer a verifier` (Credential Operation 53): the field the answer's type leaves out
                withheld_here.append(w.detail["field"])
                labels.append(f"{lab} (frame: the answer's type holds no {w.detail['field']})")
            elif whole and eff["verb"] == "answer" and eff["modal"] == "Must" and len(objs) == 1 \
                    and ((objs[0]["shape"] == "field" and (pf := od.get("field")))
                         or (objs[0]["shape"] == "lookup" and od.get("matches input") == inp and od.get("every")
                             and (pf := od.get("project")))) \
                    and pf in self.lx.fields and R.never_stored(self.lx, pf) \
                    and not r.get("cond"):
                # `[Read] MUST answer the effective status PER matching credential` (Credential Operation 52 at
                # 7432192b), or `... the effective status of EVERY matching credential` (at c875b182, the resolver's
                # lookup with `project`): a field never stored, from its Term, on each answered record
                carried.append(pf)
                labels.append(f"{lab} (answer: the {pf} of each answered {self.lx.record}, from its Term)")
            elif eff["verb"] == "record" and eff["modal"] == "MustNot" and (od.get("any")) and not r.get("cond"):
                labels.append(f"{lab} (frame: the read writes nothing)")
            elif eff["verb"] == "refuse" and eff["modal"] == "MustNot" and len(objs) == 1 and od.get("input") == inp \
                    and not act.refuses and not r.get("cond"):
                # `[Read] MUST NOT refuse a filter` (Invitation Operation 44): the refuses line is empty, so the outcome
                # has no refusal; a malformed filter is answered by the match
                labels.append(f"{lab} (frame: the signature refuses nothing; every {inp} is answered by the match)")
            elif eff["verb"] == "answer" and len(objs) == 1 and od.get("constant") == "empty" and r.get("cond") \
                    and inp in json.dumps(r["cond"]) and f'"record": "{self.lx.record}"' not in json.dumps(r["cond"]) \
                    and (re.search(rf"\({re.escape(lab)}\)", tdef) or re.search(rf"[(, ]{re.escape(lab)}[,)]", cites)):
                empty.append(lab)
                labels.append(f"{lab} (answer: no {self.lx.records}: a case Term {inp} cites, where its matcher holds "
                              f"of no {self.lx.record})")
            elif whole and eff["verb"] == "answer" and eff["modal"] == "Must" and objs and not r.get("cond") \
                    and all(o["shape"] == "field" and (o.get("detail") or {}).get("record") == self.lx.record
                            and o["detail"].get("which") in ("a", "an", "addressed") for o in objs) \
                    and (objs[0].get("detail") or {}).get("which") in ("a", "an"):
                # `[Read] MUST answer a grant's grant id, subject reference, action scope, grant instant, status AND
                # revocation instant` (Permissions Operation 27), as a query's answer reads it: each record whole, the
                # fields named its own, checked below
                named_whole.append((lab, {o["detail"]["field"] for o in objs}))
            else:
                raise NoForm(lab, "a rule of a filter read in no form the lowering reads")
        if not admitted and act.answers == [f"the matching {self.lx.records}"] \
                and re.match(rf"an? {re.escape(self.lx.record)} the read's {re.escape(inp)} matches\b",
                             self.lx.terms.get(f"matching {self.lx.record}", "")):
            # `answers the matching invitations` with no rule but the signature naming them (Invitation's Read; Term
            # matching invitation: an invitation the read's filter matches)
            admitted = f"Term matching {self.lx.record}"
        if not order and (cf := self.creation_field() or self.creation_instant()) and len(self.keys) == 1:
            # no order named (Execution Contract Read 5): by creation instant, earliest first, then by id ascending
            order = ([cf, self.keys[0]], "Execution Contract Read 5")
        if not (admitted and order):
            raise NoForm(name, "a filter read with no rule admitting the matched records or no order")
        if whole:
            # `[Read] MUST answer EVERY matching credential` with no carry rule (Credential Operation 51): each answered
            # record whole, its own fields but those a frame withholds, ahead of the never-stored ones the rules add
            own = [f for f in self.lx.fields if f not in self.lx.field_of and f not in withheld_here
                   and not R.never_stored(self.lx, f) and f not in carried
                   and f not in self.unstored]
            carried[:0] = own
            for lab, fs in named_whole:
                if fs != set(own):
                    raise NoForm(lab, f"the fields named are not the {self.lx.record}'s own, {sorted(own)}")
                labels.append(f"{lab} (answer: each {self.lx.record} whole, the fields named its own)")
        labels.insert(0, f"{admitted} (answer: every {self.lx.record} the {inp} matches, by Term {inp})")
        matches = app(app(project(self.rt_t, self.matcher(inp), V("rt")), V(lower_camel(inp))), V(t))
        # one arm per member of the state's value set, which is exhaustive (Term value sets), so the store reads the
        # whole table as one set per state (Permissions' Read reads so) and the matcher decides over what it answers
        arms = None
        for mem in [x for x, of in self.lx.members.items() if of == self.lx.state]:
            arm = prim("logic.and", prim("equality.equal", project(self.rec_t, lower_camel(self.lx.state_proj), V(t)),
                                         inject(self.state_t, mem)), matches)
            arms = arm if arms is None else prim("logic.or", arms, arm)
        answered = prim("lists.filter", lam(t, V(self.rec_t), arms),
                        project(self.read_t, lower_camel(self.lx.records), V("reads")))
        for f in reversed(order[0]):
            k = project(self.rec_t, lower_camel(self.lx.fields[f]), V("o"))
            if f.endswith(" instant"):
                k = app(project(self.rt_t, "instantKey", V("rt")), k)
            answered = prim("lists.sortBy", lam("o", V(self.rec_t), k), answered)
        labels.append(f"{order[1]} (the order: {', then '.join(order[0])}, rising; instants as instants)")
        item_t = f"{self.seam}.{camel(act.name)}{camel(self.lx.record)}"
        never = {f for f in carried if R.never_stored(self.lx, f)}
        req = self.required()
        tfields, vals = [], []
        for f in carried:
            proj = lower_camel(self.lx.fields[f])
            if f in never:
                tfields.append({"name": proj, "type": S})
                vals.append((proj, self.derived_value(f, admitted, env)))
            else:
                ft = V(self.state_t) if self.lx.fields[f] == self.lx.state_proj else LT.field_type(self.lx, f)
                opt = not (f in req or self.lx.fields[f] == "state")
                tfields.append({"name": proj, "type": {"optional": ft} if opt else ft})
                vals.append((proj, project(self.rec_t, proj, V(t))))
        shaped = prim("lists.map", lam(t, V(self.rec_t), record(item_t, vals)), answered)
        out_t = f"{self.seam}.{camel(act.name)}Outcome"
        body = right(record(out_t, [("answer", shaped), ("writes", {"list": []})]))
        labels.append(f"answer: {act.answers[0]} ({act.name}'s signature block)")
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t)), (lower_camel(inp), self.input_type(inp))]
        result = {"either": {"left": "unit", "right": V(out_t)}}
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body, doc)
        types = [type_def(item_t, annotated({"record": tfields}, f"One {self.lx.record} as {act.name} answers it: "
                                                                  f"{', '.join(carried)}"))]
        return types + self.outcome_type(act) + [fn_def], labels, []

    def withheld(self, act: R.Action) -> list[str]:
        """The fields an action's frame rules say it MUST NOT answer (`[Read Session] MUST NOT answer a session token
        digest`)."""
        out = []
        for f in self.groups.get(act.name, {}).get("frame", []):
            r = self.resolved.get(f["label"]) or {}
            sh = r.get("shapes") or []
            if len(sh) == 2 and sh[0]["shape"] == "effect" and sh[0]["detail"].get("verb") == "answer" \
                    and sh[0]["detail"].get("modal") == "MustNot" and sh[1]["shape"] == "field" and not r.get("cond"):
                out.append(sh[1]["detail"]["field"])
        return out

    def derived_value(self, fld: str, label: str, env: dict) -> dict:
        """A field never stored, read from its Term (`Term effective status: expired where the session is lapsed, and
        the stored status otherwise`): the member's name where the Term's condition holds, else the state's member's
        name, by the state's value set."""
        # (Invitation's `expired where a pending invitation reads lapsed, ...`: the Term lapsed holds of a pending one)
        # (Credential's `[Expired] where the credential reads lapsed, ...`, the member by its entry's marker)
        m = re.match(r"\[?([a-z-]+)\]? where (?:the|an?) (?:[a-z-]+ )?[a-z]+ (?:is|reads) ([a-z]+), and the stored ([a-z ]+) otherwise",
                     self.lx.terms.get(fld, ""), re.I)
        if not (m and m.group(3) == self.lx.state and m.group(2) in self.lx.terms):
            raise NoForm(label, f"the field {fld!r}, never stored, in no form the lowering reads")
        a = V(env["addressed"])
        states = [x for x, of in self.lx.members.items() if of == self.lx.state]
        stored = {"literal": {"string": states[-1]}}
        for x in reversed(states[:-1]):
            stored = if_else(prim("equality.equal", project(self.rec_t, lower_camel(self.lx.state_proj), a),
                                  inject(self.state_t, x)), {"literal": {"string": x}}, stored)
        w = re.match(rf"the window reading of an? ([a-z-]+) {re.escape(self.lx.record)} whose ([a-z ]+?) DOES NOT EQUAL "
                     r"blank and now DOES NOT PRECEDE \2\b", self.lx.terms.get(m.group(2), ""))
        if w and self.lx.members.get(w.group(1)) == self.lx.state and w.group(2) in self.lx.fields \
                and not self.is_required(w.group(2)):
            # `expired where the credential reads lapsed` (Credential Term effective status; Term lapsed: an active
            # credential whose expiry instant is set and now is no earlier than it), the call's one reading of now
            key = project(self.rt_t, "instantKey", V("rt"))
            lapsed = prim("logic.and", prim("equality.equal", project(self.rec_t, lower_camel(self.lx.state_proj), a),
                                            inject(self.state_t, w.group(1))),
                          prim("optionals.match", project(self.rec_t, lower_camel(self.lx.fields[w.group(2)]), a),
                               {"literal": {"boolean": False}},
                               lam("e", S, prim("logic.not", prim("ordering.lt", app(key, project(self.read_t, "now", V("reads"))),
                                                                  app(key, V("e")))))))
            return if_else(lapsed, {"literal": {"string": m.group(1).lower()}}, stored)
        return if_else(self.term_cond(m.group(2), label, env), {"literal": {"string": m.group(1).lower()}}, stored)

    def lower_read_one(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """A read-only action answering the fields its rules name of the one record a unique field names (Session's
        Read Session: by the session id, which Invariant 7.3 keeps unique), a derived field computed from its Term
        (effective status), never a field a frame withholds (Operation 78); the absence guard's member where none
        carries it (Operation 76)."""
        act = self.lx.actions[name]
        g = self.groups[name]
        if g["effect"] or g["stopped"] or g["bind"] or len(act.inputs) != 1 or len(g["guard"]) != 1:
            raise NoForm(name, "a read of one record with effects, binds, stopped rules or not one input and one guard")
        inp = act.inputs[0]
        rec = re.escape(self.lx.record)
        recs = re.escape(self.lx.records)
        if inp != self.key and not re.search(rf"^\s*Invariant [\d.]+: Two {recs} MUST NOT share an? {re.escape(inp)}\.$",
                                             self.text, re.M):
            raise NoForm(name, f"a read by {inp}, which no invariant keeps unique")
        gd = g["guard"][0]
        c = self.resolved[gd["label"]].get("cond") or {}
        ex = c.get("exists") or []
        if not (len(ex) == 2 and ex[0]["text"] == f"no {self.lx.record}" and (ex[1].get("detail") or {}).get("input") == inp):
            raise NoForm(gd["label"], f"an EXISTS clause in no absence form: {json.dumps(c)[:100]}")
        miss = act.refuses[gd["order"]]
        addressed = lower_camel(self.lx.record)
        env: dict = {"lets": {}, "inputs": act.inputs, "addressed": addressed}
        labels = [f"{gd['label']} (guard, {miss}: the lookup by the {inp}, which Invariant 7.3's form keeps to one)"]
        withheld = self.withheld(act)
        flds: list[str] = []
        for a in g["answer"]:
            r = self.resolved[a["label"]]
            sh = r["shapes"]
            objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
            if r.get("cond") or not objs or any(o["shape"] != "field" or (o.get("detail") or {}).get("which") != "addressed"
                                               for o in objs):
                raise NoForm(a["label"], "an answer of a read of one record other than its fields")
            fs = [o["detail"]["field"] for o in objs]
            if set(fs) & set(withheld):
                raise NoForm(a["label"], "a field answered that a frame withholds")
            flds += [f for f in fs if f not in flds]
            labels.append(f"{a['label']} (answer: the {self.lx.record}'s {', '.join(fs)})")
        for f in g["frame"]:
            r = self.resolved[f["label"]]
            sh = r["shapes"]
            d = sh[0]["detail"]
            if d.get("verb") == "answer" and d.get("modal") == "MustNot" and len(sh) == 2 and sh[1]["shape"] == "field":
                labels.append(f"{f['label']} (frame: the answer's type holds no {sh[1]['detail']['field']})")
            elif d.get("verb") == "write" and d.get("modal") == "MustNot" and len(sh) == 1 and not r.get("cond"):
                labels.append(f"{f['label']} (frame: the action writes nothing)")
            else:
                raise NoForm(f["label"], "a frame of a read of one record the lowering does not place")
        never = {f for f in flds if R.never_stored(self.lx, f)}
        ans_t = f"{self.seam}.{camel(act.name)}Answer"
        out_t = f"{self.seam}.{camel(act.name)}Outcome"
        req = self.required()
        tfields, vals = [], []
        for f in flds:
            proj = lower_camel(self.lx.fields[f])
            if f in never:
                tfields.append({"name": proj, "type": S})
                vals.append((proj, self.derived_value(f, gd["label"], env)))
                labels.append(f"Term {f} (the {f}, never stored, computed from its Term at the read)")
            else:
                t = LT.field_type(self.lx, f)
                opt = not (f in req or self.lx.fields[f] == "state")
                tfields.append({"name": proj, "type": {"optional": t} if opt else t})
                vals.append((proj, project(self.rec_t, proj, V(addressed))))
        found = right(record(out_t, [("answer", record(ans_t, vals)), ("writes", {"list": []})]))
        t = "r"
        lk = prim("lists.find", lam(t, V(self.rec_t), prim("equality.equal", project(self.rec_t, lower_camel(
            self.lx.fields[inp]), V(t)), V(lower_camel(inp)))), project(self.read_t, lower_camel(self.lx.records), V("reads")))
        rej_t = f"{self.seam}.{camel(act.name)}Rejection"
        body = let([("lookup" + camel(self.lx.record), lk)] + list(env["lets"].items()), prim(
            "optionals.match", V("lookup" + camel(self.lx.record)), left(inject(rej_t, lower_camel(miss))),
            lam(addressed, V(self.rec_t), found)))
        labels.append(f"answer: {act.answers[0]} ({act.name}'s signature block)")
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t)), (lower_camel(inp), S)]
        result = {"either": {"left": V(rej_t), "right": V(out_t)}}
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body, doc)
        types = [type_def(ans_t, annotated({"record": tfields}, f"What {act.name} answers: the {self.lx.record}'s "
                                                                 f"{', '.join(flds)}"))]
        return types + [self.rejection_type(act, [miss])] + self.outcome_type(act) + [fn_def], labels, []

    def sweep_of(self, g: dict) -> tuple[str, str, str, str, str] | None:
        """`[A] MUST stand in revoked EVERY active session that carries the credential id` (Session Operation 68): a
        change of state over a set, no record addressed by key. Answers the label, the state the set is read in, the
        field the set carries, the member the records are stood in, and the input that fills the field.
        `IF an active assignment EXISTS for the task reference THEN [Recall For Task] MUST stand the assignment in
        recalled` (Assignment Operation 49) is the same change over the set of such records, which an invariant of the
        page (`Two active assignments MUST NOT share a task reference`, Invariant 1.1) keeps to one at most."""
        for e in g["effect"]:
            r = self.resolved[e["label"]]
            sh = r["shapes"]
            i = [x["shape"] for x in sh].index("effect") if any(x["shape"] == "effect" for x in sh) else -1
            objs = sh[i + 1:]
            fe = self.field_exists(r.get("cond") or {}) if r.get("cond") else None
            if i >= 0 and sh[i]["detail"].get("verb") == "stand" and fe and not fe[4] and fe[3] and len(objs) == 2 \
                    and objs[1]["shape"] == "member" and (objs[1].get("detail") or {}).get("sets") == self.lx.state \
                    and re.sub(r"^(?:the|an?) ", "", objs[0].get("text", "")) == self.lx.record \
                    and (fe[2].get("detail") or {}).get("input") \
                    and re.search(rf"^\s*Invariant [\d.]+: Two {re.escape(fe[3])} {re.escape(self.lx.records)} MUST NOT "
                                  rf"share an? {re.escape(fe[1])}\.$", self.text, re.M):
                return e["label"], fe[3], fe[1], objs[1]["detail"]["member"], fe[2]["detail"]["input"]
            pd = ((r.get("cond") or {}).get("pred") or {}).get("detail") or {}
            wh = list((pd.get("where") or {}).items())
            if i >= 0 and sh[i]["detail"].get("verb") == "stand" and pd.get("predicate") == "exists" \
                    and not pd.get("negated") and pd.get("state") and pd.get("record") == self.lx.record \
                    and set(pd) <= {"predicate", "negated", "record", "state", "where"} and len(wh) > 1 \
                    and all(f in self.lx.fields and (v.get("detail") or {}).get("input") for f, v in wh) \
                    and len(objs) == 2 and objs[1]["shape"] == "member" \
                    and (objs[1].get("detail") or {}).get("sets") == self.lx.state \
                    and re.sub(r"^(?:the|an?) ", "", objs[0].get("text", "")) == self.lx.record \
                    and re.search(rf"^\s*Invariant [\d.]+: Two {re.escape(pd['state'])} {re.escape(self.lx.records)} "
                                  rf"MUST NOT share an? {re.escape(wh[0][0])}\.$", self.text, re.M):
                # `IF the active assignment of the task reference carries the assignee reference of the call THEN
                # [Release] MUST stand the assignment in recalled` (Assignment Operation 67): the same change, over the
                # records in the state carrying each value named, the first field one no two such records share
                return e["label"], pd["state"], wh[0][0], objs[1]["detail"]["member"], wh[0][1]["detail"]["input"]
            sh = self.resolved[e["label"]]["shapes"]
            if len(sh) == 3 and sh[0]["shape"] == "effect" and sh[0]["detail"].get("verb") == "stand" \
                    and sh[1]["shape"] == "lookup" and sh[2]["shape"] == "member" and not self.resolved[e["label"]].get("cond"):
                d = sh[1].get("detail") or {}
                f = d.get("filter") or {}
                carry = (f.get("carrying") or {}).get("detail") or {}
                if d.get("quant") == "every" and f.get("state") in self.lx.members and carry.get("input") in self.lx.fields:
                    return e["label"], f["state"], carry["input"], sh[2]["detail"]["member"], carry["input"]
        return None

    def lower_sweep(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """A change of state over a set (Session's Revoke Sessions For Credential): the records the read finds carrying
        the input's field and standing in the state, each written with the state the stand rule names and each field a
        stamp rule stamps on every record the call stands (Operation 69); no other record is written (Operation 72),
        so none where the set is empty (Operation 74); a field a frame says the call does not record keeps its value,
        which no record in the state carries (Operation 70, 71); the answer is the action's one member (Operation 73)."""
        act = self.lx.actions[name]
        g = self.groups[name]
        lab68, st, fld, mem, inp = self.sweep_of(g)
        # the set's further fields (Assignment Operation 67: the assignee reference beside the task reference), each
        # filled by an input of its name
        pd68 = ((self.resolved[lab68].get("cond") or {}).get("pred") or {}).get("detail") or {}
        more = [(f, (v.get("detail") or {}).get("input")) for f, v in (pd68.get("where") or {}).items() if f != fld]
        # guards are read only on a set over further fields, the form that names who holds the record (Release's
        # Operation 66); a set over one field with guards stays a stop, as it was
        if g["stopped"] or g["bind"] or (g["guard"] and not more) or inp not in act.inputs \
                or self.answer_kind(act)[0] != "member":
            raise NoForm(name, "a change over a set with guards, binds, stopped rules, or no member answer")
        if any(i not in act.inputs for _, i in more):
            raise NoForm(lab68, "a set carrying a value no input of the action fills")
        # `EVERY pending invitation that carries the context , reads live` (Invitation Operation 53): the set read in a
        # window its Term defines too
        sd = next((x.get("detail") or {} for x in self.resolved[lab68]["shapes"] if x["shape"] == "lookup"), {})
        window = (sd.get("filter") or {}).get("window")
        wt = self.window_term(window) if window else None
        if window and not wt:
            raise NoForm(lab68, f"a set read in a window no Term defines: {window}")
        labels = [f"{lab68} (effect: every {st} {self.lx.record} carrying the {fld}"
                  + "".join(f" and the {f}" for f, _ in more)
                  + (f" that reads {window}" if window else "") + f" stands in {mem})"]
        env: dict = {"lets": {}, "inputs": act.inputs}
        # guards, in refuses-line order, by the generic chain (Assignment's Release: Operation 64 to 66); none
        # reads a record the call addresses, since none is addressed
        steps: list[tuple] = []
        members: list[str] = []
        for gd in sorted(g["guard"], key=lambda x: x["order"]):
            r = gd if gd.get("seam") else self.resolved[gd["label"]]
            if not r.get("cond"):
                raise NoForm(gd["label"], "a guard with no IF condition")
            m = act.refuses[gd["order"]]
            if m not in members:
                members.append(m)
            steps.append(("if", self.cond(r["cond"], gd["label"], env), m, gd["label"], gd["order"]))
            labels.append(f"{gd['label']} (guard, {m})")

        def the_set_cond(pd: dict, negated: bool) -> bool:
            # `a pending invitation that carries the context reads live` (Invitation Operation 54, 58, 59): the set
            # is non-empty (or, negated, empty)
            return pd.get("predicate") == "exists" and bool(pd.get("negated")) == negated and pd.get("state") == st \
                and list(pd.get("where") or {}) == [fld] and pd.get("window") == window
        stamps: dict[str, tuple[dict, str]] = {}
        journal = None
        carry_lab = None

        def own_branch(pd: dict) -> bool:
            # `IF [Recall For Task] stands an assignment in recalled` (Assignment Operation 50, 53): the branch where
            # the change applies, each record of the set
            return pd.get("predicate") == "stands" and pd.get("action") == name and pd.get("member") == mem
        state_fld = next(f for f, p in self.lx.fields.items() if p == self.lx.state_proj)
        for e in g["effect"]:
            if e["label"] == lab68:
                continue
            r = self.resolved[e["label"]]
            sh = r["shapes"]
            i = [x["shape"] for x in sh].index("effect")
            eff, objs = sh[i]["detail"], sh[i + 1:]
            pd = ((r.get("cond") or {}).get("pred") or {}).get("detail") or {}
            # `IF an active session carries the credential id THEN ... stamp revocation instant from the injected now
            # on EVERY session the call stands in revoked`: the condition is the set's being non-empty, and the stamp
            # falls on each record of the set
            if eff.get("verb") == "stamp" and len(objs) == 2 and objs[0]["shape"] == "field" \
                    and (objs[1].get("detail") or {}).get("constant") == "now" \
                    and re.search(rf"on EVERY {re.escape(self.lx.record)} the call stands in {re.escape(mem)}$", objs[1]["text"]) \
                    and pd.get("predicate") == "exists" and not pd.get("negated") and pd.get("state") == st \
                    and list(pd.get("where") or {}) == [fld]:
                stamps[objs[0]["detail"]["field"]] = (project(self.read_t, "now", V("reads")), e["label"])
                labels.append(f"{e['label']} (effect: each {self.lx.record} of the set stamps "
                              f"{objs[0]['detail']['field']} from the call's reading of now)")
            elif eff.get("verb") == "stamp" and len(objs) == 2 and objs[0]["shape"] == "field" and own_branch(pd) \
                    and (objs[1].get("detail") or {}).get("constant") in ("now", "injected now") \
                    and (objs[0].get("detail") or {}).get("which") == "addressed":
                stamps[objs[0]["detail"]["field"]] = (project(self.read_t, "now", V("reads")), e["label"])
                labels.append(f"{e['label']} (effect: each {self.lx.record} the call stands in {mem} stamps "
                              f"{objs[0]['detail']['field']} from the call's reading of now)")
            elif eff.get("verb") == "record" and len(objs) == 1 and (objs[0].get("detail") or {}).get("constant") == "now" \
                    and objs[0]["detail"].get("on stood") == mem and objs[0]["detail"].get("as") in self.lx.fields \
                    and the_set_cond(pd, False):
                # `IF a pending invitation that carries the context reads live THEN ... MUST record now as revocation
                # instant on EVERY invitation the call stands in revoked` (Invitation Operation 54)
                f_ = objs[0]["detail"]["as"]
                stamps[f_] = (project(self.read_t, "now", V("reads")), e["label"])
                labels.append(f"{e['label']} (effect: each {self.lx.record} of the set records the call's reading of now "
                              f"as {f_})")
            elif eff.get("verb") == "append" and len(objs) == 1 and (objs[0].get("detail") or {}).get("journal") \
                    and objs[0]["detail"].get("per") == f"every {self.lx.record} the call stands in {mem}" \
                    and the_set_cond(pd, False) and not journal:
                # `IF ... reads live THEN ... MUST append one invitation events record ... for EVERY invitation the call
                # stands in revoked` (Invitation Operation 59)
                journal = e["label"]
                labels.append(f"{e['label']} (effect: one journal record for each {self.lx.record} the call stands in "
                              f"{mem}, holding the record as the call leaves it)")
            elif eff.get("verb") == "append" and len(objs) == 1 and (objs[0].get("detail") or {}).get("journal") \
                    and own_branch(pd) and not journal:
                journal = e["label"]
                labels.append(f"{e['label']} (effect: one journal record for each {self.lx.record} the call stands in "
                              f"{mem}, holding the record as the call leaves it)")
            elif eff.get("verb") == "carry" and sh[i]["detail"].get("record type") and len(objs) == 2 \
                    and (objs[0].get("detail") or {}).get("constant") == "action name" \
                    and objs[1]["shape"] == "lookup" and (objs[1].get("detail") or {}).get("which") == "left" \
                    and not r.get("cond"):
                # `An invitation events record an admitted [Initiate], ... and [Revoke List Invitations] appends MUST
                # carry the action AND the invitation as the call leaves the invitation` (Invitation Operation 68): each
                # journal record the call appends holds the action's name and the record it stood, as it leaves it
                # (unit `proof: generated checks for Invitation`); held only where the call appends one (below)
                carry_lab = e["label"]
                labels.append(f"{e['label']} (effect, carry: each journal record holds the action's name and the "
                              f"{self.lx.record} as the call leaves it)")
            else:
                raise NoForm(e["label"], "an effect of a change over a set in no form the lowering reads")
        if carry_lab and not journal:
            raise NoForm(carry_lab, "a carry of a journal record a change over a set appends none of")
        for f in g["frame"]:
            r = self.resolved[f["label"]]
            sh = r["shapes"]
            i = [x["shape"] for x in sh].index("effect")
            eff, objs = sh[i]["detail"], sh[i + 1:]
            pd = ((r.get("cond") or {}).get("pred") or {}).get("detail") or {}
            od = (objs[0].get("detail") or {}) if objs else {}
            if eff.get("verb") == "record" and eff.get("modal") == "MustNot" and len(objs) == 1 \
                    and objs[0]["shape"] == "field" and od.get("field") not in stamps and od.get("field") != state_fld:
                labels.append(f"{f['label']} (frame: no effect sets {od['field']}; each record keeps its own)")
            elif eff.get("verb") == "write" and eff.get("modal") == "MustNot" and len(objs) == 1 and od.get("every") \
                    and (od.get("except") or {}).get("stood in") == mem:
                labels.append(f"{f['label']} (frame: the writes are the set's records alone)")
            elif eff.get("verb") == "record" and eff.get("modal") == "MustNot" and len(objs) == 1 \
                    and objs[0]["shape"] == "fields" and od.get("except") \
                    and set(od["except"]) == set(stamps) and not set(od.get("fields") or []) & set(stamps) \
                    and state_fld not in (od.get("fields") or []):
                # `[Revoke List Invitations] MUST NOT record a resolution field but revocation instant` (Invitation
                # Operation 55): no effect sets any of the Term's fields but the one stamped; each record keeps its own
                labels.append(f"{f['label']} (frame: no effect sets {', '.join(od['fields'])}; each record keeps its own)")
            elif eff.get("verb") == "write" and eff.get("modal") == "MustNot" and not objs \
                    and pd.get("predicate") == "exists" and pd.get("negated") and pd.get("state") == st \
                    and list(pd.get("where") or {}) == [fld] and pd.get("window") == window:
                labels.append(f"{f['label']} (frame: an empty set gives no write)")
            elif eff.get("verb") == "write" and eff.get("modal") == "MustNot" and not objs \
                    and (fe := self.field_exists(r.get("cond") or {})) and fe[4] and fe[3] == st and fe[1] == fld:
                labels.append(f"{f['label']} (frame: an empty set gives no write)")
            else:
                raise NoForm(f["label"], "a frame of a change over a set the lowering does not place")
        for a in g["answer"]:
            r = self.resolved[a["label"]]
            if self.answer_member(a["label"]) != act.answers[0]:
                raise NoForm(a["label"], "an answer of a change over a set other than its one member")
            if r.get("cond") and len(act.answers) == 1 and len(g["answer"]) > 1:
                # `IF the context is malformed THEN [Revoke List Invitations] MUST answer ok` (Invitation Operation 64):
                # the action's one member under a condition, which the call answers on every input (unit `proof:
                # generated checks for Invitation`)
                labels.append(f"{a['label']} (answer: {act.answers[0]}, the one answer, whatever the condition)")
                continue
            if r.get("cond"):
                raise NoForm(a["label"], "an answer of a change over a set other than its one member")
            labels.append(f"{a['label']} (answer: {act.answers[0]})")
        t = "r"
        by_field = prim("lists.filter", lam(t, V(self.rec_t), prim(
            "equality.equal", project(self.rec_t, lower_camel(self.lx.fields[fld]), V(t)), V(lower_camel(inp)))),
            project(self.read_t, lower_camel(self.lx.records), V("reads")))
        for f, i in more:
            by_field = prim("lists.filter", lam(t, V(self.rec_t), prim(
                "equality.equal", project(self.rec_t, lower_camel(self.lx.fields[f]), V(t)), V(lower_camel(i)))), by_field)
        the_set = prim("lists.filter", lam(t, V(self.rec_t), prim(
            "equality.equal", project(self.rec_t, lower_camel(self.lx.state_proj), V(t)), inject(self.state_t, st))),
            by_field)
        if wt:
            the_set = prim("lists.filter", lam(t, V(self.rec_t), self.window_cond(wt, V(t))), the_set)
        rec_fields = []
        for phrase, proj in self.lx.fields.items():
            if phrase in self.unstored:
                continue
            if phrase == state_fld:
                rec_fields.append((lower_camel(proj), inject(self.state_t, mem)))
            elif phrase in stamps:
                v = stamps[phrase][0]
                rec_fields.append((lower_camel(proj), v if self.is_required(phrase) else {"optional": v}))
            else:
                rec_fields.append((lower_camel(proj), project(self.rec_t, lower_camel(proj), V(t))))
        writes = prim("lists.map", lam(t, V(self.rec_t), inject(self.write_t, "record", record(self.rec_t, rec_fields))),
                      V("stood"))
        if journal:
            # each record stood, then its journal record holding it as the call leaves it
            left = lower_camel(self.lx.record)
            writes = prim("lists.concat", prim("lists.map", lam(t, V(self.rec_t), let(
                [(left, record(self.rec_t, rec_fields))],
                {"list": [inject(self.write_t, "record", V(left)),
                          inject(self.write_t, "append", record(f"{self.seam}.Event", [
                              ("action", {"literal": {"string": act.name}}), (left, V(left))]))]})), V("stood")))
        out_t = f"{self.seam}.{camel(act.name)}Outcome"
        body = let([("stood", the_set)], right(record(out_t, [("answer", {"literal": {"string": act.answers[0]}}),
                                                              ("writes", writes)])))
        rej_t = f"{self.seam}.{camel(act.name)}Rejection"
        if steps:
            body = self.chain(steps, body, env["lets"], rej_t)
        labels.append(f"answer: {act.answers[0]} ({act.name}'s signature block)")
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), self.input_type(i))
                                                                      for i in act.inputs]
        # no guard: no rejection union (the writing refusal is the runner's, Execution Contract Read 4)
        result = {"either": {"left": V(rej_t) if members else "unit", "right": V(out_t)}}
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body, doc)
        return ([self.rejection_type(act, members)] if members else []) + self.outcome_type(act) + [fn_def], labels, []

    def chosen_arms(self, act: R.Action) -> tuple | None:
        """`answers <arm>(<fields>) | <inv>(<Term>)`, no refuses line and no key input, where an effect of the action
        checks against a record chosen among several (Credential Operation 70): the arm, its fields by projection, the
        other arm, its Term and the Term's members."""
        if len(act.answers) != 2 or act.refuses not in ([], ["storage-failure"]) or (self.key and self.key in act.inputs):
            return None
        m1 = re.match(r"^([a-z][a-z-]*)\(([a-z_ ,]+)\)$", act.answers[0])
        m2 = re.match(r"^([a-z][a-z-]*)\(([a-z ]+)\)$", act.answers[1])
        if not (m1 and m2) or (m2.group(2) not in self.lx.terms and not self.cited_set(m2.group(2))):
            return None
        if not any(x.get("shape") == "lookup" and (x.get("detail") or {}).get("which") == "checked"
                   and (x.get("detail") or {}).get("latest") for e in self.groups.get(act.name, {}).get("effect", [])
                   for x in (self.resolved.get(e["label"]) or {}).get("shapes", [])):
            return None
        flds = [f.strip() for f in m1.group(2).split(",")]
        mem = [x.strip() for x in self.lx.listed(m2.group(2)).split(" — ")[0].split("|")] \
            if m2.group(2) in self.lx.terms else self.cited_set(m2.group(2))
        if not all(f in self.lx.fields.values() for f in flds):
            return None
        return m1.group(1), flds, m2.group(1), m2.group(2), mem

    def lower_chosen_union(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """Credential's Verify: the record Operation 70 chooses (the latest of the class's records for the pair by an
        instant field, the least key on a tie), the answer where none is (Operation 18), a guard on the inputs ahead
        (String 11), and the seam's check function applied to the chosen record's field only, after the window
        reading that chose it (Operation 20, 21): its answers each a rule's (Operation 22, 23, 68), the carrying arm
        holding the rule's values (Operation 84)."""
        act = self.lx.actions[name]
        g = self.groups[name]
        arm, flds, inv, term, mems = self.chosen_arms(act)
        if g["guard"] or g["stopped"] or g["bind"]:
            raise NoForm(name, "a chosen union with guards, stopped rules or binds")
        labels: list[str] = []
        c = "c"
        env: dict = {"lets": {}, "inputs": act.inputs, "checked": c, "check answer": "checkAnswer"}
        choice, check, carry = None, [], None
        renew, rederive = None, None
        for e in g["effect"]:
            sh = self.resolved[e["label"]]["shapes"]
            i = [x["shape"] for x in sh].index("effect")
            verb, objs = sh[i]["detail"].get("verb"), sh[i + 1:]
            ch = next((x for x in objs if x["shape"] == "lookup" and (x.get("detail") or {}).get("latest")), None)
            if ch:
                choice = (ch["detail"], e["label"])
            elif verb == "check" and any((x.get("detail") or {}).get("function") for x in objs):
                check.append(e["label"])
            elif verb == "carry" and objs and objs[0]["shape"] == "member" and objs[0]["detail"]["member"] == arm:
                carry = (objs[0]["detail"]["carries"], e["label"])
            elif verb == "record" and len(objs) == 2 and objs[0]["shape"] == "derived" and (objs[0]["detail"] or {}).get("from") \
                    and objs[1]["shape"] == "field" and objs[1]["detail"]["field"] == objs[0]["detail"]["field"]:
                # `IF the check function answers a match AND the renewal test answers outdated AND the derivation function
                # takes the presented material THEN [Verify] MUST record the verifier derived from the presented material
                # as the credential's verifier` (Credential Operation 89)
                rederive = (objs[0]["detail"], e["label"])
            elif verb == "record" and len(objs) == 1 and objs[0]["shape"] == "field" and objs[0]["detail"].get("which") == "addressed" \
                    and [(x.get("detail") or {}).get("function") for x in sh[:i]] == ["check function", "renewal test"]:
                # `[Verify] MUST record a verifier ONLY IF the check function answers a match AND the renewal test answers
                # outdated` (Credential Operation 92): what the one write is bounded by
                renew = (objs[0]["detail"]["field"], e["label"])
            else:
                raise NoForm(e["label"], "an effect of a chosen union in no form the lowering builds")
        if not (choice and check and carry):
            raise NoForm(name, "a chosen union with no choice, no check or no carrying rule")
        if bool(renew) != bool(rederive) or (rederive and rederive[0]["field"] != renew[0]):
            raise NoForm(name, "the write of a chosen union is bounded by one rule and made by another, of one field")
        cd, clab = choice
        fn_t = next(t for t, (k, _) in self.seam_fns.items() if k == "check")
        if not (self.class_term(cd["among"]) and cd["latest"] in self.lx.fields and cd["tie"] in self.lx.fields):
            raise NoForm(clab, "a choice in no form the lowering builds")
        none_rule, pre, by_ans, blank = None, [], {}, []
        for a in g["answer"]:
            r = self.resolved[a["label"]]
            sh = r["shapes"]
            m = sh[-1]["detail"].get("member") if sh[-1]["shape"] == "member" else None
            cond = r.get("cond") or {}
            pd = (cond.get("pred") or {}).get("detail") or {}
            ex = cond.get("exists") or []
            if m in mems and ex and ex[0]["text"].startswith("no ") and (ex[0].get("detail") or {}).get("term") == cd["among"] \
                    and (ex[1].get("detail") or {}).get("term") == cd["for"]:
                none_rule = (m, a["label"])
            elif pd.get("function") == fn_t and pd.get("predicate") in ("answers", "refuses") and (m in mems or m == arm):
                ans = "refused" if pd["predicate"] == "refuses" else ("no " if pd.get("negated") else "") + pd["answer"]
                by_ans[ans] = (m, a["label"])
            elif m in mems and cond and "cmp" in cond and (cond["left"].get("detail") or {}).get("any"):
                pre.append((m, a["label"], cond))
            elif m in mems and cond.get("or") and all(
                    c.get("cmp") == "Equals" and c["left"]["shape"] == "input" and c["left"]["detail"]["input"] in act.inputs
                    and (c["right"].get("detail") or {}).get("constant") == "blank" for c in cond["or"]):
                # `IF credential type EQUALS blank OR presented id EQUALS blank THEN [Verify] MUST answer no-active-credential`
                # (Credential Operation 96, Execution Contract Input 8): a blank input finds no record, so the choice finds none and
                # the none answer is this one; it is no code of its own, and it names the member the none answer names
                blank.append((m, a["label"], [c["left"]["detail"]["input"] for c in cond["or"]]))
            else:
                raise NoForm(a["label"], "an answer of a chosen union in no form the lowering builds")
        if not none_rule or set(by_ans) != {"match", "no match", "refused"} or by_ans["match"][0] != arm:
            raise NoForm(name, f"the check function's answers {sorted(by_ans)} are not each a rule's")
        if any(b[0] != none_rule[0] for b in blank):
            raise NoForm(blank[0][1], "a blank input answers a member the none answer does not")
        for f in g["frame"]:
            r = self.resolved[f["label"]]
            fsh = r["shapes"][0]
            fobjs = r["shapes"][1:]
            v = fsh["detail"].get("verb")
            if v == "record" and len(fobjs) == 1 and (fobjs[0].get("detail") or {}).get("any") and not r.get("cond") \
                    and not (fobjs[0].get("detail") or {}).get("beside"):
                labels.append(f"{f['label']} (frame: every answer's writes list is empty)")
            elif v == "record" and len(fobjs) == 1 and (fobjs[0].get("detail") or {}).get("beside") and not r.get("cond"):
                # `[Verify] MUST NOT record a field beside the verifier` (Operation 26): the writes below change the one
                # field and copy every other (the lowering's labels name it where the write is built)
                if not rederive or rederive[0]["field"] != fobjs[0]["detail"]["beside"]:
                    raise NoForm(f["label"], "a frame beside a field no effect of the action writes")
            elif (why := self.frame_by_type(fsh, fobjs, r, act, g)):
                labels.append(f"{f['label']} (frame: {why})")
            elif v == "check" and fobjs and (fobjs[0].get("detail") or {}).get("before"):
                labels.append(f"{f['label']} (frame: the check function is applied only to the {self.lx.record} the "
                              "window reading chose, inside the match on that choice)")
            elif v == "distinguish":
                labels.append(f"{f['label']} (frame: every reason the pair has no {cd['among']} answers the one "
                              f"member {none_rule[0]}, {', '.join([none_rule[1]] + [b[1] for b in blank])} and {', '.join(x[1] for x in pre) or 'no other'})")
            else:
                raise NoForm(f["label"], "a frame of a chosen union the lowering does not place")
        ans_t = f"{self.seam}.{camel(act.name)}Answer"
        arm_t = f"{self.seam}.{camel(act.name)}{camel(arm)}"
        inv_t = f"{self.seam}.{camel(term)}"
        out_t = f"{self.seam}.{camel(act.name)}Outcome"

        def out(v: dict, writes: dict | None = None) -> dict:
            return right(record(out_t, [("answer", v), ("writes", writes or {"list": []})]))

        def fail(mem: str) -> dict:
            return out(inject(ans_t, lower_camel(inv), inject(inv_t, lower_camel(mem))))
        # the carried values, in the signature's order (Operation 84): an input by name, or the chosen record's field
        ph = {p: f for f, p in self.lx.fields.items()}
        vals = []
        for x in carry[0]:
            xd = x.get("detail") or {}
            if x["shape"] == "input" and xd["input"] in act.inputs:
                vals.append(V(lower_camel(xd["input"])))
            elif x["shape"] == "field" and xd.get("which") in ("checked", "addressed"):
                # the record Operation 70 chooses is the one the call checks against (Operation 84: `the principal
                # reference AND the credential id of the credential Operation 70 checks against`)
                vals.append(project(self.rec_t, lower_camel(self.lx.fields[xd["field"]]), V(c)))
            else:
                raise NoForm(carry[1], f"a carried value in no form: {x.get('text')!r}")
        if len(vals) != len(flds):
            raise NoForm(carry[1], f"{len(vals)} carried values against the signature's {len(flds)}")
        verified_ans = inject(ans_t, lower_camel(arm), record(arm_t, list(zip([lower_camel(f) for f in flds], vals))))
        verified = out(verified_ans)
        if rederive:
            # Operation 89, 92, 26: inside the arm where the check function answers a match, the renewal test of the
            # chosen record's verifier answering outdated, and the derivation function taking the presented material:
            # the writes hold the chosen record with that one field changed; elsewhere the list is empty. The renewal
            # test comes first and the derivation is asked for only once it holds, and a match on its answer second
            # (no `and` joins them, nothing is derived ahead): the Read carries each as a function the host runs where
            # the term applies it (Capability requirement 26)
            dd, dlab = rederive
            f, inp = dd["field"], dd["from"]
            rn_t = next(t for t, (k, ff) in self.seam_fns.items() if k == "renew" and ff == f)
            fld = lower_camel(self.lx.fields[f])
            changed = record(self.rec_t, [
                (lower_camel(pj), {"optional": V("d")} if ph_ == f else project(self.rec_t, lower_camel(pj), V(c)))
                for ph_, pj in self.lx.fields.items() if ph_ not in self.unstored])
            derived = app(project(self.read_t, lower_camel(f"derived {f} from {inp}"), V("reads")), V(lower_camel(inp)))
            renewed = prim("optionals.match", derived, verified,
                           lam("d", LT.field_type(self.lx, f), out(verified_ans, {"list": [inject(self.write_t, "record", changed)]})))
            verified = if_else(app(project(self.read_t, lower_camel(rn_t), V("reads")), project(self.rec_t, fld, V(c))),
                               renewed, verified)
            labels += [f"{renew[1]} (writes: only the {f}, only where the check function answers a match and the "
                       f"{rn_t} answers outdated)", f"{dlab} (writes: the {f} the {dd['function']} derives from the {inp}, "
                       f"asked for only where the {rn_t} answers outdated, where it takes the {inp}; the chosen "
                       f"{self.lx.record} with that one field changed)",
                       f"Operation 26 (frame: no write changes a field beside the {f}: the changed record copies every other field)"]
        body = verified
        for ans in ("refused", "no match"):
            m, lab = by_ans[ans]
            body = if_else(self.pred(self.resolved[lab]["cond"]["pred"], lab, env), fail(m), body)
        labels += [f"{by_ans['no match'][1]} (answer: {inv}({by_ans['no match'][0]}) where the check function answers no "
                   "match)", f"{by_ans['refused'][1]} (answer: {inv}({by_ans['refused'][0]}) where it refuses the "
                   "presented material)", f"{by_ans['match'][1]} (answer: {arm} where it answers match, its third "
                   "answer)", f"{check} (effect, check: the seam's check function on the chosen {self.lx.record}'s "
                   f"{self.seam_fns[fn_t][1]})", f"{carry[1]} (the {arm} arm carries "
                   + ", ".join(f"the {(x.get('detail') or {}).get('field') or x.get('text', '')}" + (
                       f" of the {self.lx.record} {x['detail']['by rule']} checks against" if (x.get("detail") or {}).get(
                           "by rule") else "") for x in carry[0]) + ")"]
        # the choice (Operation 70): the class's records for the pair, the latest by the instant field, the least key
        # on a tie (sorted by key, reversed, stably sorted by the instant, reversed: the first is the latest, least key)
        pr = self.pair_of({"detail": {"term": cd["for"]}}, env, clab)
        cls = self.class_cond(cd["among"], V("r"), clab)
        for f, val in pr:
            cls = prim("logic.and", prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[f]), V("r")), val), cls)
        cands = prim("lists.filter", lam("r", V(self.rec_t), cls),
                     project(self.read_t, lower_camel(self.lx.records), V("reads")))
        by_key = prim("lists.sortBy", lam("o", V(self.rec_t), project(self.rec_t, lower_camel(self.lx.fields[cd["tie"]]), V("o"))), cands)
        by_inst = prim("lists.sortBy", lam("o", V(self.rec_t), app(project(self.rt_t, "instantKey", V("rt")), project(
            self.rec_t, lower_camel(self.lx.fields[cd["latest"]]), V("o")))), prim("lists.reverse", by_key))
        chosen = prim("lists.find", lam("o", V(self.rec_t), {"literal": {"boolean": True}}), prim("lists.reverse", by_inst))
        # the host runs the check function once, for the chosen record (Capability requirement 26): its answer bound
        body = let([("checkAnswer", app(project(self.read_t, lower_camel(fn_t), V("reads")),
                                        project(self.rec_t, lower_camel(self.lx.fields[self.seam_fns[fn_t][1]]), V(c))))],
                   body)
        body = prim("optionals.match", chosen, fail(none_rule[0]), lam(c, V(self.rec_t), body))
        labels.insert(0, f"{clab} (the choice: the {cd['among']}s for the {cd['for']}, the latest {cd['latest']}, the "
                         f"least {cd['tie']} on a tie)")
        # one part for the none answer, whoever says it: a blank input (Operation 96) finds none, which is Operation 18's answer
        labels.insert(1, f"{' and '.join([none_rule[1]] + [b[1] for b in blank])} (answer: {inv}({none_rule[0]}) where the choice finds none"
                         + "".join(f", or {' or '.join(b[2])} is blank" for b in blank) + ")")
        for m, lab, cond in reversed(pre):
            body = if_else(self.cond(cond, lab, env), fail(m), body)
            labels.insert(0, f"{lab} (answer: {inv}({m}) where it holds, ahead of the choice)")
        if env["lets"]:
            body = let(list(env["lets"].items()), body)
        labels.append(f"answer: {' | '.join(act.answers)} ({act.name}'s signature block)")
        types = [type_def(arm_t, annotated({"record": [
                    {"name": lower_camel(f), "type": LT.field_type(self.lx, ph[f])} for f in flds]}, f"Member {arm}")),
                 type_def(inv_t, annotated({"union": [{"name": lower_camel(m), "type": "unit"} for m in mems]},
                                           f"Term {term}")),
                 type_def(ans_t, annotated({"union": [{"name": lower_camel(arm), "type": V(arm_t)},
                                                      {"name": lower_camel(inv), "type": V(inv_t)}]},
                                           f"What {act.name} answers: {' | '.join(act.answers)}"))]
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), S) for i in act.inputs]
        result = {"either": {"left": "unit", "right": V(out_t)}}
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body, doc)
        return types + self.outcome_type(act) + [fn_def], labels, []

    def union_arms(self, act: R.Action) -> tuple[str, list[str], str, str, list[str]] | None:
        """`answers valid(principal_ref, expires_at) | invalid(validation failure)`: the carrying arm, its fields by
        projection, the arm carrying a Term's value, that Term, and the Term's members (`Term validation failure:
        expired | revoked | not-known — ...`)."""
        if len(act.answers) != 2:
            return None
        m1 = re.match(r"^([a-z]+)\(([a-z_ ,]+)\)$", act.answers[0])
        m2 = re.match(r"^([a-z]+)\(([a-z ]+)\)$", act.answers[1])
        if not (m1 and m2) or m2.group(2) not in self.lx.terms:
            return None
        flds = [f.strip() for f in m1.group(2).split(",")]
        mem = [x.strip() for x in self.lx.listed(m2.group(2)).split(" — ")[0].split("|")]
        if not all(f in self.lx.fields.values() for f in flds) or len(mem) < 2 or not all(
                re.fullmatch(r"[a-z][a-z-]*", x) for x in mem):
            return None
        return m1.group(1), flds, m2.group(1), m2.group(2), mem

    def term_cond(self, term: str, label: str, env: dict) -> dict:
        """A Term that names a condition of the addressed record, read from its definition (Session's `Term lapsed:
        the session's status EQUALS active and now is no earlier than the session's expiry instant`): a state
        comparison, and the call's one reading of now against an instant field, compared as instants (Execution
        Contract Logic confinement 10)."""
        if (w := self.window_term(term)) and "addressed" in env:
            return self.window_cond(w, V(env["addressed"]))
        d = self.lx.terms.get(term, "").split(" — ")[0]
        rec = re.escape(self.lx.record)
        m = re.fullmatch(rf"the {rec}'s ([a-z ]+) EQUALS ([a-z-]+) and now is no earlier than the {rec}'s ([a-z ]+)", d)
        if not (m and m.group(1) in self.lx.fields and m.group(3) in self.lx.fields and "addressed" in env
                and self.lx.members.get(m.group(2)) == self.lx.state):
            raise NoForm(label, f"Term {term} in no condition form the lowering reads: {d[:70]!r}")
        a = V(env["addressed"])
        st = prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[m.group(1)]), a),
                  inject(self.state_t, m.group(2)))
        key = project(self.rt_t, "instantKey", V("rt"))
        late = prim("logic.not", prim("ordering.lt", app(key, project(self.read_t, "now", V("reads"))),
                                      app(key, project(self.rec_t, lower_camel(self.lx.fields[m.group(3)]), a))))
        return prim("logic.and", st, late)

    def window_term(self, term: str) -> tuple[str, bool, str] | None:
        """A window reading a Term defines (Invitation's `Term lapsed: the window reading of a pending invitation where
        now DOES NOT PRECEDE the invitation's expiry instant`, `Term live: ... where now PRECEDES ...`): the state the
        record stands in, whether now precedes the instant field, and that field. None where the Term is no such
        reading."""
        d = re.split(r";| — ", self.lx.terms.get(term, ""))[0].strip().rstrip(".")
        rec = re.escape(self.lx.record)
        m = re.fullmatch(rf"the window reading of an? ([a-z-]+) {rec} where now (DOES NOT PRECEDE|PRECEDES) the {rec}'s ([a-z ]+)", d)
        if not (m and self.lx.members.get(m.group(1)) == self.lx.state and m.group(3) in self.lx.fields):
            return None
        return m.group(1), m.group(2) == "PRECEDES", m.group(3)

    def window_cond(self, w: tuple[str, bool, str], rec: dict) -> dict:
        """The record stands in the window's state and now precedes (or does not precede) its instant field, compared
        as instants from the call's one reading of now (Execution Contract Logic confinement 10)."""
        state, precedes, f = w
        st = prim("equality.equal", project(self.rec_t, lower_camel(self.lx.state_proj), rec), inject(self.state_t, state))
        key = project(self.rt_t, "instantKey", V("rt"))
        before = prim("ordering.lt", app(key, project(self.read_t, "now", V("reads"))),
                      app(key, project(self.rec_t, lower_camel(self.lx.fields[f]), rec)))
        return prim("logic.and", st, before if precedes else prim("logic.not", before))

    def lower_union(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """A read-only action by key answering one arm carrying fields of the record or one carrying a member of a
        Term's value set (Session's Validate): the lookup by key, whose miss answers the member the absence rule
        names (Operation 14); then, in page order, each member a rule answers under a condition of the record
        (Operation 15, 16); then the carrying arm, whose rule's condition must be what is left once those fail
        (Operation 18, by Term effective status and the state's members); its fields are the arm's (Operation 19)."""
        act = self.lx.actions[name]
        g = self.groups[name]
        arm, flds, inv, term, mems = self.union_arms(act)

        def carries(e: dict) -> bool:
            # `[Validate] MUST carry principal reference and expiry instant in a valid answer` (Operation 19), which
            # the grouping places with the effects: the carrying arm's fields, no write
            sh = (self.resolved.get(e["label"]) or {}).get("shapes") or [{}]
            return sh[-1].get("shape") == "fields" and (sh[-1].get("detail") or {}).get("in member") == arm
        if g["guard"] or g["stopped"] or self.key not in act.inputs or not all(carries(e) for e in g["effect"]):
            raise NoForm(name, "a union answer with guards, effects, stopped rules or no key input")
        addressed = lower_camel(self.lx.record)
        env: dict = {"lets": {}, "inputs": act.inputs, "addressed": addressed}
        labels: list[str] = []
        miss = None
        ordered: list[tuple[str, dict, str]] = []   # (member, condition, label)
        carry = None
        only_if: list[tuple[str, str, dict]] = []
        for a in g["answer"] + g["effect"]:
            r = self.resolved[a["label"]]
            sh = r["shapes"]
            objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
            last = (objs[-1] if objs else {})
            d = last.get("detail") or {}
            c = r.get("cond") or {}
            pd = (c.get("pred") or {}).get("detail") or {}
            if last.get("shape") == "member" and d.get("member") in mems and pd.get("predicate") == "exists" \
                    and pd.get("negated") and list(pd.get("where") or {}) == [self.key] \
                    and (pd["where"][self.key].get("detail") or {}).get("input") == self.key:
                miss = (d["member"], a["label"])
            elif last.get("shape") == "member" and d.get("member") in mems and r.get("only if"):
                only_if.append((d["member"], a["label"], r["only if"]))
            elif last.get("shape") == "member" and d.get("member") in mems and c:
                ordered.append((d["member"], c, a["label"]))
            elif last.get("shape") == "member" and d.get("member") == arm and c:
                carry = (c, a["label"])
            elif last.get("shape") == "fields" and d.get("in member") == arm and not c:
                got = [self.lx.fields[f] for f in d.get("fields", []) if f in self.lx.fields]
                if got != flds:
                    raise NoForm(a["label"], f"the {arm} arm carries {got}, its signature {flds}")
                labels.append(f"{a['label']} (the {arm} arm carries {', '.join(d['fields'])}: its type)")
            else:
                raise NoForm(a["label"], "an answer of a union in no form the lowering builds")
        if not (miss and carry):
            raise NoForm(name, "a union answer with no member for a key no record carries, or no carrying rule")
        # the carrying rule's condition is what is left: `the session's effective status EQUALS active`, Term
        # effective status `expired where the session is lapsed, and the stored status otherwise`, where the state's
        # members are the ordered rules' (revoked) and the carrying one (active)
        cc, clab = carry
        eff = (cc.get("left") or {}).get("detail") or {}
        mt = re.match(r"([a-z-]+) where the [a-z]+ is ([a-z]+), and the stored ([a-z ]+) otherwise",
                      self.lx.terms.get(eff.get("field", ""), ""))
        states = {m for m, of in self.lx.members.items() if of == self.lx.state}
        conds = {(x[1].get("pred") or {}).get("detail", {}).get("term") for x in ordered} | {
            (x[1].get("right") or {}).get("detail", {}).get("member") for x in ordered if "cmp" in x[1]}
        want = (cc.get("right") or {}).get("detail", {}).get("member")
        if not (cc.get("cmp") == "Equals" and mt and mt.group(2) in conds and want in states
                and states - {want} <= conds):
            raise NoForm(clab, "a carrying arm whose condition is not what the ordered rules leave")
        for mem, lab, oi in only_if:
            # `[Validate] MUST answer expired ONLY IF the session's status EQUALS active`: the one rule that answers
            # the member reads a Term whose definition begins with that comparison
            src = [x for x in ordered if x[0] == mem]
            od = (oi.get("right") or {}).get("detail", {}).get("member")
            t = (src[0][1].get("pred") or {}).get("detail", {}).get("term") if len(src) == 1 else None
            if not (t and self.lx.terms.get(t, "").startswith(f"the {self.lx.record}'s {self.lx.state} EQUALS {od} ")):
                raise NoForm(lab, f"an ONLY IF on {mem} that the rule answering it does not carry")
            labels.append(f"{lab} (ONLY IF: {src[0][2]}, the one rule answering {mem}, reads Term {t}, which holds "
                          f"only where the {self.lx.state} EQUALS {od})")
        for f in g["frame"]:
            r = self.resolved[f["label"]]
            fsh = r["shapes"][[x["shape"] for x in r["shapes"]].index("effect")]["detail"]
            if r.get("cond") or fsh.get("verb") != "write" or fsh.get("modal") != "MustNot":
                raise NoForm(f["label"], "a frame of a union answer other than MUST NOT write")
            labels.append(f"{f['label']} (frame: the action writes nothing)")
        ans_t = f"{self.seam}.{camel(act.name)}Answer"
        arm_t = f"{self.seam}.{camel(act.name)}{camel(arm)}"
        inv_t = f"{self.seam}.{camel(term)}"
        out_t = f"{self.seam}.{camel(act.name)}Outcome"

        def out(v: dict) -> dict:
            return right(record(out_t, [("answer", v), ("writes", {"list": []})]))

        def invalid(mem: str) -> dict:
            return out(inject(ans_t, lower_camel(inv), inject(inv_t, lower_camel(mem))))
        body = out(inject(ans_t, lower_camel(arm), record(arm_t, [
            (lower_camel(f), project(self.rec_t, lower_camel(f), V(addressed))) for f in flds])))
        labels.insert(0, f"{clab} (answer: {arm}, where no earlier rule holds: by Term {eff.get('field')} and the "
                         f"{self.lx.state}'s members, exactly its condition)")
        for mem, c, lab in reversed(ordered):
            body = if_else(self.cond(c, lab, env), invalid(mem), body)
            labels.insert(0, f"{lab} (answer: {inv}({mem}) where it holds, in page order)")
        lookup = "lookup" + camel(self.lx.record)
        body = let([(lookup, self.lookup_by_key())] + list(env["lets"].items()),
                   prim("optionals.match", V(lookup), invalid(miss[0]), lam(addressed, V(self.rec_t), body)))
        labels.insert(0, f"{miss[1]} (answer: {inv}({miss[0]}), where the lookup by key finds none)")
        labels.append(f"answer: {' | '.join(act.answers)} ({act.name}'s signature block)")
        ph = {p: f for f, p in self.lx.fields.items()}
        types = [type_def(arm_t, annotated({"record": [
                    {"name": lower_camel(f), "type": LT.field_type(self.lx, ph[f])} for f in flds]}, f"Member {arm}")),
                 type_def(inv_t, annotated({"union": [{"name": lower_camel(m), "type": "unit"} for m in mems]},
                                           f"Term {term}")),
                 type_def(ans_t, annotated({"union": [{"name": lower_camel(arm), "type": V(arm_t)},
                                                      {"name": lower_camel(inv), "type": V(inv_t)}]},
                                           f"What {act.name} answers: {' | '.join(act.answers)}"))]
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), S) for i in act.inputs]
        result = {"either": {"left": "unit", "right": V(out_t)}}
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body, doc)
        return types + self.outcome_type(act) + [fn_def], labels, []

    def lower_other(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """An action on a record of its own beside the main one (Actor Identity's actor). Mint: `record EXACTLY ONE
        <record> per admitted call` (Operation 43) writes one, carrying the key the host allocated for the call, which
        it answers (Operation 44); a take of the key from the business caller is refused by the signature (Identity
        12). Read: the lookup by key in that record's list, whose miss answers the absence rule's refusal (Operation
        46), answering the record found (Operation 47) and writing nothing (Operation 48)."""
        act = self.lx.actions[name]
        g = self.groups[name]
        o, how = self.other_of(act)
        r = self.others[o]
        key, rec_t, out_t = r["key"], r["type"], f"{self.seam}.{camel(act.name)}Outcome"
        rej_t = f"{self.seam}.{camel(act.name)}Rejection"
        labels: list[str] = []
        for s in g["stopped"]:
            m = re.search(rf"^{re.escape(s['label'])}: \[{re.escape(name)}\] MUST NOT take (?:a |an |the )?(.+?) "
                          r"from the business caller\.$", self.text, re.M)
            if not (m and m.group(1) not in act.inputs):
                raise NoForm(s["label"], f"resolve stopped: {s['phrase']!r}")
            labels.append(f"{s['label']} (seam: the signature takes no {m.group(1)})")
        if g["bind"]:
            raise NoForm(name, f"a bind in an action on the {o}")
        alloc = project(self.read_t, "allocated" + camel(key), V("reads"))

        def out(ans: dict, writes: list[dict]) -> dict:
            return right(record(out_t, [("answer", ans), ("writes", {"list": writes})]))
        if how == "key":
            if g["frame"]:
                raise NoForm(name, f"a mint of a {o} with frames")
            env: dict = {"lets": {}, "inputs": act.inputs}
            # guards, in the page's order, each on the call's own inputs (Operation 52: a value the call supplies that is
            # not in the set a Term gives word by word answers the refusal; the print compares it with each word)
            steps, members = [], []
            for gd in g["guard"]:
                gr = gd if gd.get("seam") else self.resolved[gd["label"]]
                if not gr.get("cond"):
                    raise NoForm(gd["label"], f"a guard of a mint of a {o} with no IF condition")
                m = act.refuses[gd["order"]]
                if m == "storage-failure":
                    raise NoForm(gd["label"], f"a guard of a mint of a {o} answering the write's failure")
                members.append(m)
                steps.append(("if", self.cond(gr["cond"], gd["label"], env), m, gd["label"], gd["order"]))
                labels.append(f"{gd['label']} (guard, {m})")
            if set(act.refuses) - {"storage-failure"} - set(members):
                raise NoForm(name, f"a mint of a {o} refusing more than its guards and the write's failure")
            made = answered = False
            recorded: dict[str, dict] = {}   # an input recorded as the field of its name: the value the call leaves it
            given: dict[str, str] = {}       # the word a blank input takes (the Term of the default)
            for e in g["effect"]:
                er = self.resolved[e["label"]]
                sh = er["shapes"]
                d = sh[1].get("detail") or {} if len(sh) == 2 else {}
                if not er.get("cond") and len(sh) == 2 and sh[0]["detail"].get("verb") == "record" \
                        and sh[1]["shape"] == "lookup" and d.get("record") == o and d.get("new") and d.get("quant") == "one":
                    made = True
                    labels.append(f"{e['label']} (effect: one {o} written, carrying the {key} the host allocated)")
                    continue
                if not er.get("cond") and len(sh) == 2 and sh[0]["detail"].get("verb") == "record" and sh[1]["shape"] == "input" \
                        and (sh[1]["detail"] or {}).get("input") in act.inputs:
                    # `An admitted [Mint Actor Id] MUST record a supplied actor type` (Operation 53)
                    f = sh[1]["detail"]["input"]
                    recorded[f] = V(lower_camel(f))
                    labels.append(f"{e['label']} (effect: the {f} the call supplies recorded in the {o}'s {f})")
                    continue
                c = er.get("cond") or {}
                if len(sh) == 4 and c.get("cmp") == "Equals" and (c["left"].get("detail") or {}).get("input") in act.inputs \
                        and (c["right"].get("detail") or {}).get("constant") == "blank" and sh[2]["detail"].get("verb") == "record" \
                        and sh[3]["shape"] == "derived" and sh[3]["detail"].get("term") in self.lx.terms:
                    # `IF actor type EQUALS blank THEN an admitted [Mint Actor Id] MUST record the default actor type`
                    # (Operation 54): the word the default's Term names, a member of the field
                    f = c["left"]["detail"]["input"]
                    w = re.match(r"([a-z][a-z-]*)(?: —|\.|$)", sh[3]["detail"].get("definition", ""))
                    if not (w and self.lx.members.get(w.group(1)) == f):
                        raise NoForm(e["label"], f"a default of a mint of a {o} that is no member of the {f}")
                    given[f] = w.group(1)
                    labels.append(f"{e['label']} (effect: a blank {f} is recorded as the default, {w.group(1)})")
                    continue
                raise NoForm(e["label"], f"an effect of a mint of a {o} other than recording one, a supplied input or a default")
            for f in given:
                if f not in recorded:
                    raise NoForm(name, f"a default of the {f} where no rule records the {f} a call supplies")
            for f in act.inputs:
                if f not in recorded:
                    raise NoForm(name, f"an input of a mint of a {o} that no rule records")
            for a in g["answer"]:
                sh = self.resolved[a["label"]]["shapes"]
                d = sh[-1].get("detail") or {}
                if self.resolved[a["label"]].get("cond") or len(sh) != 2 or sh[1]["shape"] != "constant" \
                        or d.get("constant") != "allocated" or d.get("field") != key:
                    raise NoForm(a["label"], f"an answer of a mint of a {o} other than its allocated {key}")
                answered = True
                labels.append(f"{a['label']} (answer: the {key} the host allocated for the call)")
            if not (made and answered):
                raise NoForm(name, f"a mint of a {o} that records none or answers no {key}")
            cells = {}
            for f in r["fields"]:
                if f == key:
                    cells[f] = alloc
                elif f in recorded:
                    cells[f] = if_else(app(project(self.rt_t, "isBlank", V("rt")), recorded[f]),
                                       {"literal": {"string": given[f]}}, recorded[f]) if f in given else recorded[f]
                else:
                    cells[f] = BLANK
            final = out(alloc, [inject(self.write_t, r["tag"], record(rec_t, [
                (lower_camel(self.lx.fields[f]), cells[f]) for f in r["fields"]]))])
            body = self.chain(steps, final, env["lets"], rej_t)
            labels.append("storage-failure (Execution Contract Read 4: the runner answers it where the commit fails)")
        else:
            if g["effect"] or len(g["guard"]) != 1:
                raise NoForm(name, f"a read of a {o} with effects, or other than one absence guard")
            gd = g["guard"][0]
            c = self.resolved[gd["label"]].get("cond") or {}
            ex = c.get("exists") or []
            if not (len(ex) == 2 and ex[0]["text"] == f"no {o}" and (ex[1].get("detail") or {}).get("input") == key):
                raise NoForm(gd["label"], f"an EXISTS clause in no absence form of the {o}")
            miss = act.refuses[gd["order"]]
            for a in g["answer"]:
                sh = self.resolved[a["label"]]["shapes"]
                objs = sh[1:]
                if self.resolved[a["label"]].get("cond") or not objs or {
                        (x.get("detail") or {}).get("field") for x in objs if x["shape"] == "field"
                        and (x.get("detail") or {}).get("record") == o} != set(r["fields"]):
                    raise NoForm(a["label"], f"an answer of a read of a {o} other than every field it carries")
                labels.append(f"{a['label']} (answer: the {o} found, every field it carries)")
            for f in g["frame"]:
                fr = self.resolved[f["label"]]
                fsh = fr["shapes"][0]["detail"]
                if fr.get("cond") or fsh.get("verb") != "write" or fsh.get("modal") != "MustNot":
                    raise NoForm(f["label"], f"a frame of a read of a {o} other than MUST NOT write")
                labels.append(f"{f['label']} (frame: the action writes nothing)")
            x = "r"
            look = prim("lists.find", lam(x, V(rec_t), prim("equality.equal", project(rec_t, lower_camel(
                self.lx.fields[key]), V(x)), V(lower_camel(key)))), project(self.read_t, r["records"], V("reads")))
            body = prim("optionals.match", look, left(inject(rej_t, lower_camel(miss))),
                        lam(o, V(rec_t), out(V(o), [])))
            labels.insert(0, f"{gd['label']} (guard, {miss}: the lookup by the {key} in the {o}s)")
        labels.append(f"answer: {act.answers[0]} ({act.name}'s signature block)")
        types = [self.rejection_type(act, act.refuses)] if act.refuses else []
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), self.input_type(i)) for i in act.inputs]
        result = {"either": {"left": V(rej_t) if act.refuses else "unit", "right": V(out_t)}}
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body, doc)
        return types + self.outcome_type(act) + [fn_def], labels, []

    def no_cache(self, c: dict) -> bool | None:
        """`a cached verification result EXISTS for ...` (Verification caching 1: an implementation MAY cache): the
        build keeps no cache, so the clause holds of no call, and `no cached ... EXISTS` of every call. True or False
        for such a clause, None for any other."""
        ex = c.get("exists") or []
        if ex and (ex[0].get("detail") or {}).get("cache") and (ex[0]["detail"].get("may") or ""):
            return ex[0]["text"].startswith("no ")
        return None

    def lower_seam_verdict(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """A read-only action by key answering bare members and one member carrying a reason (Actor Identity's
        Verify), each under a condition on values the host reads at the seam: the lookup by key, whose miss answers the
        member the absence rule names (Operation 15); then, on the found record, each rule's member in page order
        (Operation 16 to 19, 41), the found clause dropped (it holds there) and a clause on a cache the build does not
        keep read as it holds of every call or of none. Every combination of the seam values the rules read is
        answered by some rule (checked here), so the last rule stands as the branch left."""
        act = self.lx.actions[name]
        g = self.groups[name]
        arms = self.seam_verdict_arms(act)
        bare = [m for m, t in arms if not t]
        carry = next(((m, t) for m, t in arms if t), None)
        reasons = self.value_set(self.lx.listed(carry[1])) if carry else []
        if g["guard"] or g["stopped"] or g["bind"] or self.key not in act.inputs:
            raise NoForm(name, "a seam verdict with guards, binds, stopped rules or no key input")
        addressed = lower_camel(self.lx.record)
        env: dict = {"lets": {}, "inputs": act.inputs, "addressed": addressed}
        labels: list[str] = []
        miss, ordered, only_ifs = None, [], []

        def found_clause(x: dict) -> bool:
            ex = x.get("exists") or []
            return len(ex) == 2 and ex[0]["text"] in (f"an {self.lx.record}", f"a {self.lx.record}") \
                and (ex[1].get("detail") or {}).get("input") == self.key
        for a in g["answer"]:
            r = self.resolved[a["label"]]
            sh = r["shapes"]
            objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
            last = objs[-1] if objs else {}
            d = last.get("detail") or {}
            c = r.get("cond") or {}
            if last.get("shape") == "arms" and not c:
                if set(d.get("one of", [])) != {m for m, _ in arms}:
                    raise NoForm(a["label"], f"EXACTLY ONE OF {d.get('one of')}, the signature {[m for m, _ in arms]}")
                labels.append(f"{a['label']} (the answer type: exactly the arms {', '.join(m for m, _ in arms)})")
                continue
            if self.no_cache(c) is True and r.get("only if"):
                only_ifs.append((a["label"], d.get("member"), r["only if"]))
                continue
            if any(self.no_cache(x) is False for x in (c.get("and") or [c])):
                # `IF an attestation EXISTS ... AND a cached verification result EXISTS ...` (Verification caching 5,
                # since Final Critique 27): a conjunct that holds of no call makes the whole condition hold of none
                labels.append(f"{a['label']} (no call: the build keeps no verification result, which Verification "
                              "caching 1 lets it keep or not, so none EXISTS)")
                continue
            if last.get("shape") != "member" or not c:
                raise NoForm(a["label"], "an answer of a seam verdict in no form the lowering builds")
            mem = d["member"]
            if "exists" in c and c["exists"][0]["text"] == f"no {self.lx.record}" \
                    and (c["exists"][1].get("detail") or {}).get("input") == self.key and mem in bare:
                miss = (mem, a["label"])
                continue
            parts = c.get("and") or [c]
            if not any(found_clause(x) for x in parts):
                raise NoForm(a["label"], f"an answer of {name} whose condition names no found {self.lx.record}")
            kept, dropped = [], []
            for x in parts:
                if found_clause(x):
                    continue
                nc = self.no_cache(x)
                if nc is True:
                    dropped.append(x)
                    continue
                if nc is False:
                    raise NoForm(a["label"], "a clause on a cached result holding of no call, in an AND")
                kept.append(x)
            if mem not in bare and mem not in reasons:
                raise NoForm(a["label"], f"{mem!r} is no arm of {name} and no member of Term {carry and carry[1]}")
            ordered.append((mem, {"and": kept} if len(kept) > 1 else kept[0], a["label"], bool(dropped)))
        if not miss or not ordered:
            raise NoForm(name, "a seam verdict with no answer for a key no record carries, or no ordered answer")
        for lab, mem, oi in only_ifs:
            # `IF no cached ... THEN [Verify] MUST answer verified ONLY IF proof check EQUALS held` (Operation 32): every
            # rule answering the member carries that comparison
            src = [o for o in ordered if o[0] == mem]
            if not src or not all(any(self.same_cond(x, oi) or (x.get("cmp") == oi.get("cmp") and (
                    x.get("left") or {}).get("detail", {}).get("term") == (oi.get("left") or {}).get("detail", {}).get("term")
                    and (x.get("right") or {}).get("detail", {}).get("member") == (oi.get("right") or {}).get("detail", {}).get("member"))
                    for x in (o[1].get("and") or [o[1]])) for o in src):
                raise NoForm(lab, f"an ONLY IF on {mem} that a rule answering it does not carry")
            labels.append(f"{lab} (ONLY IF: {', '.join(o[2] for o in src)}, every rule answering {mem}, carries it; no "
                          "verification result is cached, so its IF holds of every call)")
        # every combination of the seam values the ordered rules compare is answered by one of them
        terms = sorted({x["left"]["detail"]["term"] for o in ordered for x in self.cmps(o[1])
                        if x["left"]["shape"] == "derived" and x["left"]["detail"].get("term") in self.seam_sets})

        def holds(c: dict, at: dict) -> bool:
            if "and" in c:
                return all(holds(x, at) for x in c["and"])
            if "or" in c:
                return any(holds(x, at) for x in c["or"])
            if c.get("cmp") == "Equals" and c["left"]["shape"] == "derived" and c["left"]["detail"].get("term") in at:
                return at[c["left"]["detail"]["term"]] == c["right"]["detail"]["member"]
            raise NoForm(name, f"a condition of {name} on no value read at the seam: {json.dumps(c)[:80]}")
        import itertools
        for combo in itertools.product(*[self.seam_sets[t] for t in terms]):
            at = dict(zip(terms, combo))
            if not any(holds(o[1], at) for o in ordered):
                raise NoForm(name, f"no rule of {name} answers where {at}")
        ans_t = f"{self.seam}.{camel(act.name)}Answer"
        out_t = f"{self.seam}.{camel(act.name)}Outcome"
        reason_t = f"{self.seam}.{camel(carry[1])}" if carry else None

        def out(mem: str) -> dict:
            v = inject(ans_t, lower_camel(mem)) if mem in bare else \
                inject(ans_t, lower_camel(carry[0]), inject(reason_t, lower_camel(mem)))
            return right(record(out_t, [("answer", v), ("writes", {"list": []})]))
        body = out(ordered[-1][0])
        for mem, c, lab, dr in reversed(ordered[:-1]):
            body = if_else(self.cond(c, lab, env), out(mem), body)
        for mem, c, lab, dr in ordered:
            what = mem if mem in bare else f"{carry[0]}({mem})"
            labels.append(f"{lab} (answer: {what} where it holds on the found {self.lx.record}, in page order"
                          + ("; its clause on a cached result holds of every call" if dr else "")
                          + ("; the last, standing where no earlier rule holds, every combination of "
                             + " and ".join(terms) + " answered" if lab == ordered[-1][2] else "") + ")")
        lookup = "lookup" + camel(self.lx.record)
        body = let([(lookup, self.lookup_by_key())] + list(env["lets"].items()),
                   prim("optionals.match", V(lookup), out(miss[0]), lam(addressed, V(self.rec_t), body)))
        labels.insert(0, f"{miss[1]} (answer: {miss[0]}, where the lookup by key finds none)")
        for e in g["effect"]:
            r = self.resolved[e["label"]]
            esh = next(x for x in r["shapes"] if x["shape"] == "effect")["detail"]
            if not esh.get("seam") or esh.get("modal") != "Must":
                raise NoForm(e["label"], f"an effect of {name} other than a read at the seam")
            labels.append(f"{e['label']} (seam: the host reads it in the proof check it injects, Term proof check)")
        for f in g["frame"]:
            r = self.resolved[f["label"]]
            fsh = r["shapes"][[x["shape"] for x in r["shapes"]].index("effect")]["detail"]
            if r.get("cond") or fsh.get("verb") != "write" or fsh.get("modal") != "MustNot":
                raise NoForm(f["label"], f"a frame of {name} other than MUST NOT write")
            labels.append(f"{f['label']} (frame: the action writes nothing)")
        labels.append(f"answer: {' | '.join(act.answers)} ({act.name}'s signature block)")
        types = ([type_def(reason_t, annotated({"union": [{"name": lower_camel(m), "type": "unit"} for m in reasons]},
                                               f"Term {carry[1]}"))] if carry else []) + \
            [type_def(ans_t, annotated({"union": [{"name": lower_camel(m), "type": V(reason_t) if t else "unit"}
                                                  for m, t in arms]}, f"What {act.name} answers: {' | '.join(act.answers)}"))]
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), S) for i in act.inputs]
        result = {"either": {"left": "unit", "right": V(out_t)}}
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body, doc)
        return types + self.outcome_type(act) + [fn_def], labels, []

    def lower_answer_of(self, x: str, act: R.Action) -> bool:
        """A member of the action's answer named in lower case (Due Date's `Member of: the read answer`, `Term value sets:
        read answer — found | none`, of [Read]), on a page whose key is one field no host allocates (unit `proof: generated
        checks for Due Date`)."""
        return not self.key and len(self.keys) == 1 and not self.seam_keys \
            and self.lx.members.get(x) == f"{act.name.lower()} answer" and act.name != act.name.lower()

    def own_none(self, act: R.Action) -> bool:
        """The second arm of `answers <record> | <member>` is a member of this action's answer: the lexicon gives a bare
        arm to the first action that names it (Assignment's `none`, Active For's and Read Assignment's both)."""
        x = act.answers[1]
        return self.lx.members.get(x) in (f"the {act.name} answer", f"{act.name} answer") \
            or (" " not in x and "(" not in x and (self.lx.members.get(x) or "").endswith(" answer")
                and (other := self.lx.actions.get(re.sub(r"^the | answer$", "", self.lx.members[x]))) is not None
                and x in other.answers)

    def lower_found(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """A read-only action answering, where a record carries the key the call carries, that record's named
        fields (`found(name, author) | none`) or the whole record (`event | none`), and a member carrying nothing
        where none does: the lookup by key, matched both ways. A further field the found rule's condition names
        (Event Log's `a landed event of the supplied stream carries the event id`) is matched on the found record,
        so a record of another value answers the member carrying nothing as an absent one does."""
        act = self.lx.actions[name]
        g = self.groups[name]
        if act.answers[0] == f"the {self.lx.record}" and len(act.answers) == 2 and not g["effect"]:
            return self.lower_found_guarded(name)
        whole = act.answers[0] == self.lx.record
        if any(self.effect_verb(e["label"]) == "erase" for e in g["effect"]):
            return self.lower_erase(name)
        if not whole and not re.match(r"^([a-z]+)\(([a-z ,]+)\)$", act.answers[0]):
            return self.lower_found_carrying(name)
        if (rk := self.read_kept_of(act, g)):
            return self.lower_read_kept(name, rk)
        if g["guard"] or g["effect"] or g["stopped"]:
            raise NoForm(name, "a read by key with guards, effects or stopped rules")
        if whole:
            found_m, flds = self.lx.record, None
        else:
            found_m, fl = re.match(r"^([a-z]+)\(([a-z ,]+)\)$", act.answers[0]).groups()
            flds = [f.strip() for f in fl.split(",")]
        none_m = act.answers[1] if len(act.answers) == 2 else None
        if whole and none_m and self.own_none(act) and self.key not in act.inputs and len(act.inputs) == 1:
            return self.lower_found_by_field(name)
        if none_m is None or not self.own_none(act) or self.key not in act.inputs:
            raise NoForm(name, "a read by key with no member for a key no record carries")
        labels: list[str] = []
        env: dict = {"lets": {}}
        got_found = got_none = False
        extra: dict | None = None  # field phrase -> value shape, the found rule's further conditions

        def where_of(d: dict) -> dict | None:
            w = d.get("where") or {}
            if d.get("predicate") != "exists" or d.get("record") != self.lx.record or self.key not in w \
                    or (w[self.key].get("detail") or {}).get("input") != self.key:
                return None
            return {f: v for f, v in w.items() if f != self.key}

        for a in g["answer"]:
            r = self.resolved[a["label"]]
            c, sh = r.get("cond") or {}, r["shapes"]
            objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
            d = ((c.get("pred") or {}).get("detail")) or {}
            w = where_of(d)
            last = objs[-1] if objs else {}
            # a field named bare whose name the resolver reads as a member of the record's fields (Actor Identity's
            # `proof`, Operation 49): the addressed record's field
            # in a list of fields (one member alone is the record or none, as Event Log's `answer the event`)
            objs = [{"shape": "field", "detail": {"record": self.lx.record, "field": o["detail"]["member"],
                                                  "which": "addressed"}}
                    if len(objs) > 1 and o["shape"] == "member" and o["detail"].get("member") in self.lx.fields
                    and o["detail"].get("of") == f"{self.lx.record} field" else o for o in objs]
            last = objs[-1] if objs else {}
            # the whole record named by every one of its fields (Permissions Operation 36, `answer the grant's grant
            # id, subject reference, ... AND revocation instant`) answers the record as its member does
            all_fields = bool(objs) and all(o["shape"] == "field" and (o.get("detail") or {}).get("which") == "addressed"
                                            for o in objs) \
                and {o["detail"]["field"] for o in objs} == set(self.lx.fields) - set(self.lx.field_of)
            if w is not None and not d.get("negated") and (
                    (whole and last.get("shape") == "member" and last["detail"].get("member") == found_m) or
                    (whole and all_fields) or
                    (not whole and not w and [o["detail"].get("field") for o in objs if o["shape"] == "field"] == flds)):
                if extra is not None and extra.keys() != w.keys():
                    raise NoForm(a["label"], "two found rules of a read by key naming different fields")
                extra = w
                got_found = True
                what = f"the {found_m}" if whole else f"the record's {', '.join(flds)}"
                labels.append(f"{a['label']} (answer: {found_m}, {what}"
                              + (f", where its {', '.join(w)} matches" if w else "") + ")")
            elif last.get("shape") == "member" and last["detail"].get("member") == none_m and (
                    ("exists" in c and self.absence(c, act, a["label"])) or
                    (w is not None and d.get("negated"))):
                if w and extra is not None and w.keys() != extra.keys():
                    raise NoForm(a["label"], "the none rule names other fields than the found rule")
                got_none = True
                inc = last["detail"].get("included")
                labels.append(f"{a['label']} (answer: {none_m}, where the lookup by key finds none"
                              + (" or a record whose " + ", ".join(w) + " does not match" if w else "")
                              + (f"; {', '.join(inc)} included, which the lookup admits to no record" if inc else "")
                              + ")")
            else:
                raise NoForm(a["label"], "an answer of a read by key in no form the lowering builds")
        if not (got_found and got_none):
            raise NoForm(name, f"a read by key that does not answer both {found_m} and {none_m}")
        for f in g["frame"]:
            r = self.resolved[f["label"]]
            fsh = r["shapes"][[x["shape"] for x in r["shapes"]].index("effect")]["detail"]
            if r.get("cond") or fsh.get("verb") != "write" or fsh.get("modal") != "MustNot":
                raise NoForm(f["label"], "a frame of a read by key other than MUST NOT write")
            labels.append(f"{f['label']} (frame: the action writes nothing)")
        ans_t = f"{self.seam}.{camel(act.name)}Answer"
        found_t = self.rec_t if whole else f"{self.seam}.{camel(act.name)}{camel(found_m)}"
        out_t = f"{self.seam}.{camel(act.name)}Outcome"
        addressed = lower_camel(self.lx.record)
        lookup = "lookup" + camel(self.lx.record)
        none_out = right(record(out_t, [("answer", inject(ans_t, lower_camel(none_m))), ("writes", {"list": []})]))
        found_v = V(addressed) if whole else record(found_t, [
            (lower_camel(self.lx.fields[f]), project(self.rec_t, lower_camel(self.lx.fields[f]), V(addressed)))
            for f in flds])
        found_out = right(record(out_t, [("answer", inject(ans_t, lower_camel(found_m), found_v)),
                                         ("writes", {"list": []})]))
        if extra:
            # the found record answers only where each further field matches (structural equality, Hydra's)
            conj = None
            for fp, vs in extra.items():
                if fp not in self.lx.fields:
                    raise NoForm(name, f"a further condition on {fp!r}, no field of the {self.lx.record}")
                eq = prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[fp]), V(addressed)),
                          self.value(vs, name, env))
                conj = eq if conj is None else prim("logic.and", conj, eq)
            found_out = if_else(conj, found_out, none_out)
        body = let([(lookup, self.lookup_by_key())],
                   prim("optionals.match", V(lookup), none_out, lam(addressed, V(self.rec_t), found_out)))
        labels.append(f"answer: {act.answers[0]} | {none_m} ({act.name}'s signature block)")
        types = ([] if whole else [type_def(found_t, annotated({"record": [
            {"name": lower_camel(self.lx.fields[f]), "type": S} for f in flds]}, f"Term {found_m}"))]) + [
            type_def(ans_t, annotated({"union": [{"name": lower_camel(found_m), "type": V(found_t)},
                                                 {"name": lower_camel(none_m), "type": "unit"}]},
                                      f"What {act.name} answers: {act.answers[0]} or {none_m}"))]
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), S) for i in act.inputs]
        result = {"either": {"left": "unit", "right": V(out_t)}}
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body, doc)
        return types + self.outcome_type(act) + [fn_def], labels, []

    def lower_found_guarded(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """A read-only action answering the record its key names, or a member carrying nothing where none does, after
        its guards (Deletion Record's Read Deletion Record: `answers the deletion record | none`, refuses invalid-request;
        Operation 12, 13, 14, the key's two parts each an input): the guards in refuses-line order, then the lookup by
        key, matched both ways."""
        act = self.lx.actions[name]
        g = self.groups[name]
        if g["stopped"] or g["bind"] or g["effect"] or not all(k in act.inputs for k in self.key_inputs.values()):
            raise NoForm(name, "a found read with stopped rules, binds or effects, or a key the call does not carry")
        none_m = act.answers[1]
        if not self.own_none(act):
            raise NoForm(name, f"{none_m!r} is no member of the action's answer")
        rej_t = f"{self.seam}.{camel(act.name)}Rejection"
        out_t = f"{self.seam}.{camel(act.name)}Outcome"
        ans_t = f"{self.seam}.{camel(act.name)}Answer"
        env: dict = {"lets": {}, "inputs": act.inputs}
        labels: list[str] = []
        steps, members = [], []
        for gd in sorted(g["guard"], key=lambda x: x["order"]):
            r = gd if gd.get("seam") else self.resolved[gd["label"]]
            if not r.get("cond"):
                raise NoForm(gd["label"], "a guard with no IF condition")
            m = act.refuses[gd["order"]]
            if m not in members:
                members.append(m)
            steps.append(("if", self.cond(r["cond"], gd["label"], env), m, gd["label"], gd["order"]))
            labels.append(f"{gd['label']} (guard, {m})")
        got_found = got_none = False
        for a in g["answer"]:
            r = self.resolved[a["label"]]
            sh = r["shapes"]
            objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
            od = (objs[0].get("detail") or {}) if len(objs) == 1 else {}
            if not r.get("cond") and objs and objs[0]["shape"] == "lookup" and od.get("record") == self.lx.record \
                    and sorted(od.get("key") or {}) == sorted(self.keys):
                got_found = True
                labels.append(f"{a['label']} (answer: the {self.lx.record} the lookup by the key finds)")
            elif r.get("cond") and self.key_exists(r["cond"]) is True and objs and objs[-1]["shape"] == "member" \
                    and objs[-1]["detail"].get("member") == none_m:
                got_none = True
                labels.append(f"{a['label']} (answer: {none_m}, where the lookup by the key finds none)")
            else:
                raise NoForm(a["label"], "an answer of a found read in no form the lowering builds")
        if not (got_found and got_none):
            raise NoForm(name, f"a found read that does not answer both the {self.lx.record} and {none_m}")
        for f in g["frame"]:
            r = self.resolved[f["label"]]
            fsh = r["shapes"][[x["shape"] for x in r["shapes"]].index("effect")]["detail"]
            if r.get("cond") or fsh.get("verb") != "write" or fsh.get("modal") != "MustNot":
                raise NoForm(f["label"], "a frame of a found read other than MUST NOT write")
            labels.append(f"{f['label']} (frame: the action writes nothing)")
        addressed, lookup = lower_camel(self.lx.record), "lookup" + camel(self.lx.record)
        none_out = right(record(out_t, [("answer", inject(ans_t, lower_camel(none_m))), ("writes", {"list": []})]))
        found_out = right(record(out_t, [("answer", inject(ans_t, lower_camel(self.lx.record), V(addressed))),
                                         ("writes", {"list": []})]))
        final = let([(lookup, self.lookup_by_key())],
                    prim("optionals.match", V(lookup), none_out, lam(addressed, V(self.rec_t), found_out)))
        body = self.chain(steps, final, env["lets"], rej_t)
        labels.append(f"answer: {act.answers[0]} | {none_m} ({act.name}'s signature block)")
        types = [self.rejection_type(act, members)] if members else []
        types.append(type_def(ans_t, annotated({"union": [{"name": lower_camel(self.lx.record), "type": V(self.rec_t)},
                                                          {"name": lower_camel(none_m), "type": "unit"}]},
                                               f"What {act.name} answers: {act.answers[0]} or {none_m}")))
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), self.input_type(i))
                                                                     for i in act.inputs]
        result = {"either": {"left": V(rej_t) if members else "unit", "right": V(out_t)}}
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body, doc)
        return types + self.outcome_type(act) + [fn_def], labels, []

    def lower_found_by_field(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """A read-only action answering the one record in a state that carries the input's value in a field, or a
        member carrying nothing where none does (Assignment's Active For: `answers assignment | none`, Operation 25,
        26); an invariant of the page keeps two records in the state from sharing the value (`Two active assignments
        MUST NOT share a task reference`, Invariant 1.1), so the one found is the one."""
        act = self.lx.actions[name]
        g = self.groups[name]
        if g["guard"] or g["effect"] or g["stopped"] or g["bind"]:
            raise NoForm(name, "a read by a field with guards, effects, binds or stopped rules")
        inp, none_m = act.inputs[0], act.answers[1]
        labels: list[str] = []
        found = none = None
        for a in g["answer"]:
            r = self.resolved[a["label"]]
            sh = r["shapes"]
            objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
            if r.get("cond") or len(objs) != 1:
                raise NoForm(a["label"], "an answer of a read by a field in no form the lowering builds")
            o, od = objs[0], objs[0].get("detail") or {}
            lk = od if o["shape"] == "lookup" else (od.get("where") or {}).get("none") \
                if o["shape"] == "member" and od.get("member") == none_m else None
            filt = (lk or {}).get("filter") or {}
            carry = (filt.get("carrying") or {}).get("detail") or {}
            if not lk or lk.get("record") != self.lx.record or set(filt) - {"state", "carrying"} \
                    or carry.get("input") != inp or not carry.get("field") or (o["shape"] == "lookup" and lk.get("quant")):
                raise NoForm(a["label"], "an answer of a read by a field in no form the lowering builds")
            key = (filt.get("state"), carry["field"])
            if (found or none) and key != (found or none)[1]:
                raise NoForm(a["label"], "the found and none answers name different lookups")
            inc = od.get("included")
            if o["shape"] == "lookup":
                found = (a["label"], key)
                labels.append(f"{a['label']} (answer: the {self.lx.record}, the one " + (f"{key[0]} " if key[0] else "")
                              + f"{self.lx.record} carrying the {inp} as its {key[1]})")
            else:
                none = (a["label"], key)
                labels.append(f"{a['label']} (answer: {none_m}, where no such {self.lx.record} carries it"
                              + (f"; {', '.join(inc)} included, which matches no record" if inc else "") + ")")
        if not (found and none):
            raise NoForm(name, f"a read by a field that does not answer both {self.lx.record} and {none_m}")
        st, f = found[1]
        inv = re.search(rf"^\s*(Invariant [\d.]+): Two {re.escape(st + ' ' if st else '')}{re.escape(self.lx.records)} MUST "
                        rf"NOT share an? {re.escape(f)}\.$", self.text, re.M)
        if not inv:
            raise NoForm(name, f"a read by the {f}, which no invariant keeps to one record")
        labels.insert(0, f"{inv.group(1)} (two {st + ' ' if st else ''}{self.lx.records} never share a {f}, so the one "
                         "found is the one)")
        for fr in g["frame"]:
            r = self.resolved[fr["label"]]
            fsh = r["shapes"][[x["shape"] for x in r["shapes"]].index("effect")]["detail"]
            if r.get("cond") or fsh.get("verb") != "write" or fsh.get("modal") != "MustNot":
                raise NoForm(fr["label"], "a frame of a read by a field other than MUST NOT write")
            labels.append(f"{fr['label']} (frame: the action writes nothing)")
        ans_t = f"{self.seam}.{camel(act.name)}Answer"
        out_t = f"{self.seam}.{camel(act.name)}Outcome"
        addressed = lower_camel(self.lx.record)
        lookup = "lookup" + camel(self.lx.record)
        none_out = right(record(out_t, [("answer", inject(ans_t, lower_camel(none_m))), ("writes", {"list": []})]))
        found_out = right(record(out_t, [("answer", inject(ans_t, lower_camel(self.lx.record), V(addressed))),
                                         ("writes", {"list": []})]))
        body = let([(lookup, self.field_find(f, V(lower_camel(inp)), st))],
                   prim("optionals.match", V(lookup), none_out, lam(addressed, V(self.rec_t), found_out)))
        labels.append(f"answer: {act.answers[0]} | {none_m} ({act.name}'s signature block)")
        types = [type_def(ans_t, annotated({"union": [{"name": lower_camel(self.lx.record), "type": V(self.rec_t)},
                                                      {"name": lower_camel(none_m), "type": "unit"}]},
                                           f"What {act.name} answers: {act.answers[0]} or {none_m}"))]
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t)), (lower_camel(inp), self.input_type(inp))]
        result = {"either": {"left": "unit", "right": V(out_t)}}
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body, doc)
        return types + self.outcome_type(act) + [fn_def], labels, []

    def effect_verb(self, label: str) -> str | None:
        sh = (self.resolved.get(label) or {}).get("shapes") or []
        return next((x["detail"].get("verb") for x in sh if x["shape"] == "effect"), None)

    def lower_erase(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """An action that, past its guards, erases EVERY version of the record its key names (Profile's Destroy:
        Profile 6, Execution Contract Database 5 and Undo 1) and answers a member carrying its key input, or a member
        carrying nothing and writes nothing where no record carries the key (Operation 21, 22, 24)."""
        act = self.lx.actions[name]
        g = self.groups[name]
        if g["stopped"] or g["bind"] or len(g["effect"]) != 1 or len(act.answers) != 2:
            raise NoForm(name, "an erase with stopped rules, binds, other effects, or not two answers")
        m = re.match(r"^([a-z]+)\(([a-z_ ,]+)\)$", act.answers[0])
        done_m, none_m = (m.group(1) if m else None), act.answers[1]
        if not (m and self.member_of(done_m, act) and self.member_of(none_m, act)):
            raise NoForm(name, "an erase whose answers are not both its own members")
        projs = [x.strip() for x in m.group(2).split(",")]
        ins = [i for p in projs for i in act.inputs if i.replace(" ", "_") == p]
        if len(ins) != len(projs) or not all(i in act.inputs for i in self.key_inputs.values()):
            raise NoForm(name, f"an erase answer carrying {projs}, not the call's own inputs, or no key input")
        env: dict = {"lets": {}, "inputs": act.inputs}
        labels: list[str] = []
        rej_t = f"{self.seam}.{camel(act.name)}Rejection"
        steps, members = [], []
        for gd in g["guard"]:
            r = gd if gd.get("seam") else self.resolved[gd["label"]]
            if not r.get("cond") or self.absence(r["cond"], act, gd["label"]):
                raise NoForm(gd["label"], "a guard of an erase other than a condition on the call's inputs")
            mm = act.refuses[gd["order"]]
            members += [mm] if mm not in members else []
            c = self.cond(r["cond"], gd["label"], env)
            if self.mentions(c, lower_camel(self.lx.record)):
                raise NoForm(gd["label"], "a guard of an erase reading the record")
            steps.append(("if", c, mm, gd["label"], gd["order"]))
            labels.append(f"{gd['label']} (guard, {mm})")
        steps.sort(key=lambda st: st[4])

        def key_pred(c: dict | None, negated: bool) -> bool:
            d = ((c or {}).get("pred") or {}).get("detail") or {}
            return d.get("predicate") == "exists" and bool(d.get("negated")) == negated \
                and d.get("record") == self.lx.record and self.is_key_where(d.get("where") or {})
        e = g["effect"][0]
        er = self.resolved[e["label"]]
        obj = er["shapes"][-1]
        if not (key_pred(er.get("cond"), False) and obj["shape"] == "lookup"
                and (obj.get("detail") or {}).get("versions") == "every"
                and (obj.get("detail") or {}).get("which") == "addressed"):
            raise NoForm(e["label"], "an erase of other than EVERY version of the record the key names")
        labels.append(f"{e['label']} (effect, erase: every version of the {self.lx.record} the lookup by key finds)")
        got = set()
        for a in g["answer"]:
            r = self.resolved[a["label"]]
            last = r["shapes"][-1]
            mem = (last.get("detail") or {}).get("member")
            carried = [(x.get("detail") or {}).get("input") for x in (last.get("detail") or {}).get("carries") or []]
            if mem == done_m and key_pred(r.get("cond"), False) and carried == ins:
                got.add(done_m)
                labels.append(f"{a['label']} (answer: {done_m}, carrying the {', '.join(ins)}, where it erases)")
            elif mem == none_m and key_pred(r.get("cond"), True) and not carried:
                got.add(none_m)
                labels.append(f"{a['label']} (answer: {none_m}, where the lookup by key finds none)")
            else:
                raise NoForm(a["label"], "an answer of an erase in no form the lowering builds")
        if got != {done_m, none_m}:
            raise NoForm(name, f"an erase that does not answer both {done_m} and {none_m}")
        for f in g["frame"]:
            r = self.resolved[f["label"]]
            if self.effect_verb(f["label"]) != "write" or not key_pred(r.get("cond"), True):
                raise NoForm(f["label"], "a frame of an erase other than writing nothing where none is found")
            labels.append(f"{f['label']} (frame: where the lookup by key finds none the call writes nothing)")
        ans_t = f"{self.seam}.{camel(act.name)}Answer"
        done_t = f"{self.seam}.{camel(act.name)}{camel(done_m)}"
        out_t = f"{self.seam}.{camel(act.name)}Outcome"
        addressed = lower_camel(self.lx.record)
        lookup = "lookup" + camel(self.lx.record)
        key_v = project(self.rec_t, lower_camel(self.lx.fields[self.key]), V(addressed)) if self.key else V(addressed)
        none_out = right(record(out_t, [("answer", inject(ans_t, lower_camel(none_m))), ("writes", {"list": []})]))
        done_out = right(record(out_t, [("answer", inject(ans_t, lower_camel(done_m), record(
            done_t, [(lower_camel(p), V(lower_camel(i))) for p, i in zip(projs, ins)]))),
            ("writes", {"list": [inject(self.write_t, "erase", key_v)]})]))
        final = let([(lookup, self.lookup_by_key())],
                    prim("optionals.match", V(lookup), none_out, lam(addressed, V(self.rec_t), done_out)))
        body = self.chain(steps, final, env["lets"], rej_t)
        labels.append(f"answer: {act.answers[0]} | {none_m} ({act.name}'s signature block)")
        types = [type_def(done_t, annotated({"record": [{"name": lower_camel(p), "type": S} for p in projs]},
                                            f"Term {done_m}")),
                 type_def(ans_t, annotated({"union": [{"name": lower_camel(done_m), "type": V(done_t)},
                                                      {"name": lower_camel(none_m), "type": "unit"}]},
                                           f"What {act.name} answers: {act.answers[0]} or {none_m}")),
                 self.rejection_type(act, members)]
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), S) for i in act.inputs]
        result = {"either": {"left": V(rej_t), "right": V(out_t)}}
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body, doc)
        return types + self.outcome_type(act) + [fn_def], labels, []

    def member_of(self, member: str, act: R.Action) -> bool:
        """The member is one of the action's answers: its `Member of:` names the action's answer, alone or among
        others (Profile's found: `the Read Profile answer and the Find By Email answer`)."""
        own = rf"(?:^|, | and )the {re.escape(act.name)} answer(?:,| and |$)"
        of = self.lx.members.get(member) or ""
        if of in (f"the {act.name} answer", f"{act.name} answer") or re.search(own, of) or self.lower_answer_of(member, act):
            return True
        # the member's own entry (the lexicon keeps one owner per member, so a shared one is read here)
        m = re.search(rf"^Member of:\s+(.*)\n(?:Role:.*\n)?Projection:\s+{re.escape(member)}$", self.text, re.M)
        if m and re.search(own, m.group(1).strip()):
            return True
        # Term value sets: `the <Action> answer — a | b`
        m = re.search(rf"\bthe {re.escape(act.name)} answer — ([^;]*?)(?:;|\.$|$)", self.lx.terms.get("value sets", ""))
        return bool(m and member in [x.strip().rstrip(".") for x in m.group(1).split("|")])

    def carried_phrase(self, proj: str) -> str | None:
        """A projection in a signature's answer (`user_name`) as the field or Term the page names it by."""
        f = next((ph for ph, p in self.lx.fields.items() if p == proj), None)
        if f:
            return f
        t = proj.replace("_", " ")
        return t if t in self.lx.terms else None

    def shown_value(self, sh: dict, rec: dict, label: str) -> tuple[dict, dict]:
        """One value an answer carries of the found record, with its type: a field (optional where the record may
        hold none), or a Term read off two fields (`Term display name: ... its user name where it carries one, and
        its email where it carries none`)."""
        d = sh.get("detail") or {}
        if sh["shape"] == "field" and d.get("field") in self.lx.fields:
            f = d["field"]
            t = LT.field_type(self.lx, f)
            return project(self.rec_t, lower_camel(self.lx.fields[f]), rec), t if self.is_required(f) else {"optional": t}
        m = re.search(r"\bits ([a-z ]+?) where it carries one, and its ([a-z ]+?) where it carries none\b",
                      self.lx.terms.get(d.get("term", ""), ""))
        if sh["shape"] == "derived" and m and m.group(1) in self.lx.fields and m.group(2) in self.lx.fields \
                and not self.is_required(m.group(1)) and self.is_required(m.group(2)):
            a, b = (lower_camel(self.lx.fields[x]) for x in m.groups())
            return prim("optionals.match", project(self.rec_t, a, rec), project(self.rec_t, b, rec),
                        lam("x", S, V("x"))), S
        raise NoForm(label, f"a carried value in no form the lowering reads: {sh.get('text')!r}")

    def lower_found_carrying(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """A read-only action answering, where one record carries the value the call gives in a field that names one
        record (the key, or a field an Identity rule names the action by and an invariant keeps unique), a member
        carrying values of that record, and a member carrying nothing where none does (Profile's Read Profile,
        `found(email, user_name, display_name, creation_instant) | none`, and Find By Email by the normalized email).
        A none rule whose condition also names the input malformed (`the email the call carries is no string`,
        Operation 19) answers none for such a call before any lookup."""
        act = self.lx.actions[name]
        g = self.groups[name]
        rec = re.escape(self.lx.record)
        recs = re.escape(self.lx.records)
        # `Identity 2: [Find By Email] MUST identify a profile by the profile's email`: the lookup this read makes
        ident = {}
        for e in g["effect"]:
            m = re.search(rf"^{re.escape(e['label'])}: \[{re.escape(name)}\] MUST identify an? {rec} by the {rec}'s "
                          r"([a-z ]+)\.$", self.text, re.M)
            if not m:
                raise NoForm(e["label"], "an effect of a read other than the Identity rule naming its lookup")
            ident[m.group(1)] = e["label"]
        if g["guard"] or g["stopped"] or g["bind"] or len(act.answers) != 2:
            raise NoForm(name, "a read with guards, binds or stopped rules, or not two answers")
        m = re.match(r"^([a-z]+)\(([a-z_ ,]+)\)$", act.answers[0])
        # a found that carries nothing (Idempotency Result Memo's Read Memo, `found | none`): the same read with no field to hand over, its arm a unit
        bare = not m and re.match(r"^[a-z]+$", act.answers[0]) is not None
        found_m, none_m = (m.group(1) if m else (act.answers[0] if bare else None)), act.answers[1]
        if not ((m or bare) and self.member_of(found_m, act) and (self.member_of(none_m, act) or (bare and self.own_none(act)))):
            raise NoForm(name, "a read whose answers are not both its own members")
        projs = [x.strip() for x in m.group(2).split(",")] if m else []
        phrases = [self.carried_phrase(p) for p in projs]
        if None in phrases:
            raise NoForm(name, f"an answer carrying {projs[phrases.index(None)]!r}, no field or Term of the page")

        def lookup_of(d: dict) -> tuple[str, dict] | None:
            w = d.get("where") or {}
            if d.get("predicate") != "exists" or d.get("record") != self.lx.record or len(w) != 1:
                return None
            f, v = next(iter(w.items()))
            by_key = f in self.keys and len(self.keys) == 1 and (v.get("detail") or {}).get("input") == self.key_inputs[f]
            named = f in ident and \
                re.search(rf"^\s*Invariant [\d.]+: Two (?:{recs}|{rec} records) MUST NOT share an? {re.escape(f)}\.$",
                          self.text, re.M)
            return (f, v) if by_key or named else None

        labels: list[str] = []
        env: dict = {"lets": {}, "inputs": act.inputs}
        found_by = none_by = None
        malformed = None
        before = None  # (Due Date Operation 15) a none rule on the call's inputs alone, tested before the lookup

        def as_pred(x: dict) -> dict:
            # `(no) due date EXISTS for the item reference` (Due Date Operation 13, 14): the lookup by the key of one
            # part, read as the absence form's predicate reads it (unit `proof: generated checks for Due Date`)
            if (neg := self.key_input_exists(x)) is None:
                return ((x.get("pred") or {}).get("detail")) or {}
            return {"predicate": "exists", "record": self.lx.record, "negated": neg,
                    "where": {self.keys[0]: x["exists"][1]}}
        for a in g["answer"]:
            r = self.resolved[a["label"]]
            c, sh = r.get("cond") or {}, r["shapes"]
            last = sh[-1]
            arms = c.get("or") or [c]
            preds = [as_pred(x) for x in arms]
            lk = [lookup_of(d) for d in preds]
            if last["shape"] == "member" and last["detail"].get("member") == found_m and len(arms) == 1 and lk[0] \
                    and not preds[0].get("negated"):
                carried = last["detail"].get("carries") or []
                if [R.held_field(R.Res(x["shape"], x.get("text"), x.get("detail") or {}), self.lx)
                        if x["shape"] == "field" else (x.get("detail") or {}).get("term") for x in carried] != phrases:
                    raise NoForm(a["label"], f"the found rule carries other values than {act.answers[0]}")
                found_by, carried_sh = lk[0], carried
                labels.append(f"{a['label']} (answer: {found_m}, carrying {', '.join(phrases)}, where the lookup by the "
                              f"{lk[0][0]} finds the {self.lx.record})")
            elif last["shape"] == "member" and last["detail"].get("member") == none_m and not last["detail"].get("carries") \
                    and before is None and len(arms) > 1 and not any(lk) and "exists" not in json.dumps(c) \
                    and not self.key and len(self.keys) == 1 and self.lower_answer_of(none_m, act):
                # `IF the item reference is malformed OR the item reference EQUALS blank OR the item reference EXCEEDS
                # the string cap THEN [Read] MUST answer none` (Due Date Operation 15, Execution Contract Query 5): a
                # condition on the call's inputs alone, tested before the lookup
                before = c
                labels.append(f"{a['label']} (answer: {none_m}, where the call's value is malformed, blank or over the "
                              "cap, before the lookup)")
            elif last["shape"] == "member" and last["detail"].get("member") == none_m and not last["detail"].get("carries"):
                for d, l in zip(preds, lk):
                    if l and d.get("negated"):
                        none_by = l
                    elif d.get("predicate") == "malformed" and (d.get("of") or {}).get("shape") == "input" \
                            and d["of"]["detail"].get("input") in act.inputs and malformed is None:
                        malformed = {"pred": {"shape": "predicate", "detail": d}}
                    else:
                        raise NoForm(a["label"], "a none rule in no form the lowering reads")
                labels.append(f"{a['label']} (answer: {none_m}, where the lookup finds none"
                              + (", or where the call's value is malformed, before the lookup" if malformed else "") + ")")
            else:
                raise NoForm(a["label"], "an answer of a read in no form the lowering builds")
        def said_plain(v: dict) -> dict:
            # the none rule's `, a blank, over-cap or malformed one included` is said of the same input: no record carries such a key (Idempotency Result Memo's Operation 14)
            return {**v, "detail": {k: x for k, x in (v.get("detail") or {}).items() if k != "included"}}
        if not (found_by and none_by) or self.key_of(said_plain(found_by[1])) != self.key_of(said_plain(none_by[1])) or found_by[0] != none_by[0]:
            raise NoForm(name, f"a read that does not answer {found_m} and {none_m} by one lookup")
        for f in g["frame"]:
            r = self.resolved[f["label"]]
            fsh = r["shapes"][[x["shape"] for x in r["shapes"]].index("effect")]["detail"]
            if r.get("cond") or fsh.get("verb") != "write" or fsh.get("modal") != "MustNot":
                raise NoForm(f["label"], "a frame of a read other than MUST NOT write")
            labels.append(f"{f['label']} (frame: the action writes nothing)")
        fld, v = found_by
        if ident and set(ident) != {fld}:
            raise NoForm(name, f"an Identity rule naming a lookup by {sorted(ident)}, not the read's {fld}")
        labels += [f"{lab} (the lookup by the {f}, which Invariant's `MUST NOT share` keeps to one)" for f, lab in ident.items()]
        ans_t = f"{self.seam}.{camel(act.name)}Answer"
        found_t = f"{self.seam}.{camel(act.name)}{camel(found_m)}"
        out_t = f"{self.seam}.{camel(act.name)}Outcome"
        addressed = lower_camel(self.lx.record)
        lookup = "lookup" + camel(self.lx.record)
        shown = [self.shown_value(x, V(addressed), name) for x in carried_sh]
        none_out = right(record(out_t, [("answer", inject(ans_t, lower_camel(none_m))), ("writes", {"list": []})]))
        found_out = right(record(out_t, [("answer", inject(ans_t, lower_camel(found_m)) if bare else inject(ans_t, lower_camel(found_m), record(found_t, [
            (lower_camel(p), sv) for p, (sv, _) in zip(projs, shown)]))), ("writes", {"list": []})]))
        r = "r"
        val = self.value(v, name, env)
        find = prim("lists.find", lam(r, V(self.rec_t), prim("equality.equal", project(
            self.rec_t, lower_camel(self.lx.fields[fld]), V(r)), val)), project(self.read_t, lower_camel(self.lx.records), V("reads")))
        body = let(list(env["lets"].items()) + [(lookup, find)],
                   prim("optionals.match", V(lookup), none_out, lam(addressed, V(self.rec_t), found_out)))
        if malformed:
            body = if_else(self.cond(malformed, name, {"lets": {}, "inputs": act.inputs}), none_out, body)
        if before:
            body = if_else(self.cond(before, name, {"lets": {}, "inputs": act.inputs}), none_out, body)
        labels.append(f"answer: {act.answers[0]} | {none_m} ({act.name}'s signature block)")
        types = ([] if bare else [type_def(found_t, annotated({"record": [{"name": lower_camel(p), "type": t}
                                                                          for p, (_, t) in zip(projs, shown)]}, f"Term {found_m}"))]) + [
                 type_def(ans_t, annotated({"union": [{"name": lower_camel(found_m), "type": "unit" if bare else V(found_t)},
                                                      {"name": lower_camel(none_m), "type": "unit"}]},
                                           f"What {act.name} answers: {act.answers[0]} or {none_m}"))]
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), S) for i in act.inputs]
        result = {"either": {"left": "unit", "right": V(out_t)}}
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body, doc)
        return types + self.outcome_type(act) + [fn_def], labels, []

    def listing_of(self, act: R.Action) -> dict | None:
        """The paged listing a page's Terms define (Deletion Record's List Destroyed: `Term matching deletion record:
        a deletion record of the destroyed pattern whose destruction instant falls in the window, only where the
        listing key EXCEEDS the continuation key in Term listing key's order where continuation key DOES NOT EQUAL
        blank`, `Term window: the half-open span from window start to window end, window start included and window end
        excluded`, `Term listing key: a deletion record's destruction instant paired with its destroyed id, compared
        first by instant, then by id ...`): its parts, or None."""
        rec = re.escape(self.lx.record)
        m = re.match(rf"an? {rec} of the ([a-z ]+?) whose ([a-z ]+?) falls in the window, only where the listing key "
                     rf"EXCEEDS the ([a-z ]+?) in Term listing key's order where \3 DOES NOT EQUAL blank\.",
                     self.lx.terms.get(f"matching {self.lx.record}", "")) \
            or re.match(rf"an? {rec} of the ([a-z ]+?) whose ([a-z ]+?) falls in the window and, where the ([a-z ]+?) "
                        rf"DOES NOT EQUAL blank, whose listing key EXCEEDS the \3 in Term listing key's order\.",
                        self.lx.terms.get(f"matching {self.lx.record}", ""))
        # (the second wording, Deletion Record's since Final Critique 9, 40813a08, says the same: unit `proof: generated
        # checks for Deletion Record`)
        w = re.match(r"the half-open span from ([a-z ]+?) to ([a-z ]+?), \1 included and \2 excluded\b",
                     self.lx.terms.get("window", ""))
        k = re.match(rf"an? {rec}'s ([a-z ]+?) paired with its ([a-z ]+?), compared first by instant, then by id in code "
                     r"point order\b", self.lx.terms.get("listing key", ""))
        if not (m and w and k):
            return None
        out = {"by": m.group(1), "when": m.group(2), "after": m.group(3), "start": w.group(1), "end": w.group(2),
               "key": [k.group(1), k.group(2)]}
        if not (out["by"] in self.lx.fields and out["by"] in act.inputs and out["when"] in self.lx.fields
                and out["start"] in act.inputs and out["end"] in act.inputs and out["after"] in act.inputs
                and all(f in self.lx.fields for f in out["key"])):
            return None
        return out

    def matching_conj(self, act: R.Action) -> list[dict] | None:
        """The conditions of `Term matching <record>` where the page's listing takes no page (Deletion Record's since
        c456cbed: `a deletion record of the destroyed pattern whose destruction instant falls in the window`, `Term
        window: the half-open span from window start to window end, window start included and window end excluded`): the
        record carries the call's value, and its instant stands in the half-open window; or None."""
        rec = re.escape(self.lx.record)
        m = re.match(rf"an? {rec} of the ([a-z ]+?) whose ([a-z ]+?) falls in the window(?:\.|$)",
                     self.lx.terms.get(f"matching {self.lx.record}", ""))
        w = re.match(r"the half-open span from ([a-z ]+?) to ([a-z ]+?), \1 included and \2 excluded\b",
                     self.lx.terms.get("window", ""))
        if not (m and w):
            return None
        by, when, start, end = m.group(1), m.group(2), w.group(1), w.group(2)
        if not (by in self.lx.fields and when in self.lx.fields and all(i in act.inputs for i in (by, start, end))):
            return None
        key = lambda x: app(project(self.rt_t, "instantKey", V("rt")), x)  # noqa: E731
        fld = lambda f: project(self.rec_t, lower_camel(self.lx.fields[f]), V("t"))  # noqa: E731
        return [prim("equality.equal", fld(by), V(lower_camel(by))),
                prim("logic.not", prim("ordering.lt", key(fld(when)), key(V(lower_camel(start))))),
                prim("ordering.lt", key(fld(when)), key(V(lower_camel(end))))]

    def blank_structured(self, inp: str) -> bool:
        """A structured input a paged listing reads after (Deletion Record's continuation key, `optional` on [List
        Destroyed]'s signature): its blank test is the runtime's, of the seam's type, not the string one (unit `proof:
        generated checks for Deletion Record`)."""
        return inp in self.structured and any((ls := self.listing_of(a)) and ls["after"] == inp
                                              for a in self.lx.actions.values())

    # Kept, with listing_of, blank_structured and the runtime's listingKeyAfter, though no page pages since c456cbed: the app's Deletion Record is built from 6644b23c, a page with pages; they leave with the build that moves that pin.
    def lower_listing(self, name: str, ls: dict) -> tuple[list[dict], list[str], list[dict]]:
        """A paged listing (Deletion Record's List Destroyed, Operation 15, 16, 21, 24): after the guards, the
        records carrying the call's value whose instant falls in the half-open window and whose listing key comes after
        the continuation key where the call gives one, ordered by the listing key, the first page size of them."""
        act = self.lx.actions[name]
        g = self.groups[name]
        if g["stopped"] or g["bind"]:
            raise NoForm(name, "a listing with stopped rules or binds")
        rej_t = f"{self.seam}.{camel(act.name)}Rejection"
        out_t = f"{self.seam}.{camel(act.name)}Outcome"
        env: dict = {"lets": {}, "inputs": act.inputs}
        labels: list[str] = []
        steps, members = [], []
        for gd in sorted(g["guard"], key=lambda x: x["order"]):
            r = gd if gd.get("seam") else self.resolved[gd["label"]]
            m = act.refuses[gd["order"]]
            if m not in members:
                members.append(m)
            steps.append(("if", self.cond(r["cond"], gd["label"], env), m, gd["label"], gd["order"]))
            labels.append(f"{gd['label']} (guard, {m})")
        # within one refusal the order is not observable: a guard comparing instants goes after those that refuse a
        # blank or malformed one, so no instant is read from a value a guard refuses
        steps.sort(key=lambda st: (st[4], '"instantKey"' in json.dumps(st[1])))
        admitted = None
        for a in g["answer"]:
            r = self.resolved[a["label"]]
            sh = r["shapes"]
            objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
            od = (objs[0].get("detail") or {}) if len(objs) == 1 else {}
            if not r.get("cond") and od.get("term") == f"matching {self.lx.record}" and od.get("earliest by") == "listing key" \
                    and od.get("up to") in self.bounds:
                admitted = (a["label"], od["up to"])
            else:
                raise NoForm(a["label"], "an answer of a listing in no form the lowering builds")
        if not admitted:
            raise NoForm(name, "a listing with no rule answering its matching records")
        order = None
        for e in g["effect"]:
            sh = self.resolved[e["label"]]["shapes"]
            objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
            od = (objs[0].get("detail") or {}) if len(objs) == 1 else {}
            if objs and objs[0]["shape"] == "order" and od.get("by") == ls["key"] and od.get("ascending"):
                order = e["label"]
            else:
                raise NoForm(e["label"], "an effect of a listing other than its order by the listing key")
        for f in g["frame"]:
            r = self.resolved[f["label"]]
            sh = r["shapes"]
            eff = sh[[x["shape"] for x in sh].index("effect")]["detail"]
            objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
            od = (objs[0].get("detail") or {}) if len(objs) == 1 else {}
            if eff.get("verb") == "write" and eff.get("modal") == "MustNot" and not objs:
                labels.append(f"{f['label']} (frame: the action writes nothing)")
            elif eff.get("verb") == "answer" and eff.get("modal") == "MustNot" and od.get("not") == f"matching {self.lx.record}":
                labels.append(f"{f['label']} (frame: the answer is the matching {self.lx.records} alone, by the filter)")
            else:
                raise NoForm(f["label"], "a frame of a listing the lowering does not place")
        key = project(self.rt_t, "instantKey", V("rt"))
        fld = lambda f, r: project(self.rec_t, lower_camel(self.lx.fields[f]), V(r))  # noqa: E731
        inst, ident = ls["key"]
        after = lower_camel(ls["after"])
        body = prim("logic.and", prim("equality.equal", fld(ls["by"], "t"), V(lower_camel(ls["by"]))),
                    prim("logic.and",
                         prim("logic.not", prim("ordering.lt", app(key, fld(ls["when"], "t")),
                                                app(key, V(lower_camel(ls["start"]))))),
                         prim("ordering.lt", app(key, fld(ls["when"], "t")), app(key, V(lower_camel(ls["end"]))))))
        # (ifElse, which reads only the arm it takes, so no listing key is compared with a key the call leaves out)
        blank = "isBlank" + camel(ls["after"]) if self.blank_structured(ls["after"]) else "isBlank"
        body = prim("logic.and", body, if_else(app(project(self.rt_t, blank, V("rt")), V(after)),
                                               {"literal": {"boolean": True}},
                                               app(project(self.rt_t, "listingKeyAfter", V("rt")), V(after),
                                                   fld(inst, "t"), fld(ident, "t"))))
        answered = prim("lists.filter", lam("t", V(self.rec_t), body),
                        project(self.read_t, lower_camel(self.lx.records), V("reads")))
        answered = prim("lists.sortBy", lam("o", V(self.rec_t), app(key, fld(inst, "o"))),
                        prim("lists.sortBy", lam("o", V(self.rec_t), fld(ident, "o")), answered))
        answered = prim("lists.take", project(self.rt_t, lower_camel(admitted[1]), V("rt")), answered)
        labels.insert(0, f"{admitted[0]} (answer: every matching {self.lx.record} by Term matching {self.lx.record}: of the "
                         f"{ls['by']}, its {ls['when']} in the half-open window, after the {ls['after']} where one is given; "
                         f"the first {admitted[1]} of them)")
        if order:
            labels.append(f"{order} (the order: {inst}, then {ident}, rising; instants as instants, ids by code point)")
        final = right(record(out_t, [("answer", answered), ("writes", {"list": []})]))
        body_t = self.chain(steps, final, env["lets"], rej_t)
        labels.append(f"answer: {act.answers[0]} ({act.name}'s signature block)")
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), self.input_type(i))
                                                                     for i in act.inputs]
        result = {"either": {"left": V(rej_t) if members else "unit", "right": V(out_t)}}
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body_t, doc)
        return ([self.rejection_type(act, members)] if members else []) + self.outcome_type(act) + [fn_def], labels, []

    # ---- a query: an action whose answer is records (`answers <records>`) ------------------------------------
    def lower_query(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """A read-only action answering records: the answer is the read's records each of whose admitting rules
        holds (MUST answer), none an excluding rule holds of (MUST NOT answer, checked disjoint by form), in the
        order the page names (Execution Contract Read 5). A default the call takes binds first; an answer of no
        records under a call-level condition splits the call."""
        act = self.lx.actions[name]
        g = self.groups[name]
        if (ls := self.listing_of(act)):
            return self.lower_listing(name, ls)
        if g["stopped"]:
            st = g["stopped"][0]
            raise NoForm(st["label"], f"resolve stopped: {st['phrase']!r}")
        # `[History For] MUST order the answer by assignment instant, earliest first`, and `... order two assignments
        # sharing an assignment instant by recording commit, earliest first` (Assignment Operation 28, 28a): the
        # page's own order, a field rising, its tie the order of the store's set read (by the commit that first wrote
        # each record, store.sdd Read 5; Execution Contract Order 1), which a stable sort keeps
        page_order, tie = None, None
        for e in g["effect"]:
            sh = self.resolved[e["label"]]["shapes"]
            i = [x["shape"] for x in sh].index("effect")
            objs = sh[i + 1:]
            od = (objs[0].get("detail") or {}) if objs else {}
            if sh[i]["detail"].get("verb") != "order" or len(objs) != 1 or objs[0]["shape"] != "order" \
                    or self.resolved[e["label"]].get("cond") or not od.get("ascending"):
                raise NoForm(name, "a query with effects (no form written yet)")
            if od.get("by") and all(f in self.lx.fields for f in od["by"]) and not page_order:
                # one field, or several, each breaking the last's ties (`... by addition instant, earliest first, and
                # two tasks sharing an addition instant by task id ascending`, Task Operation 85)
                page_order = (list(od["by"]), e["label"])
            elif od.get("by commit") and not tie:
                tie = (od["tie of"], e["label"])
            else:
                raise NoForm(e["label"], "an order rule of a query in no form the lowering reads")
        if tie and (not page_order or tie[0] != page_order[0][-1]):
            raise NoForm(tie[1], "a tie by commit on a field the query does not order by")
        labels: list[str] = []
        env: dict = {"lets": {}, "inputs": act.inputs, "elem": "t"}
        matching = self.matching_conj(act)
        out_t = f"{self.seam}.{camel(act.name)}Outcome"
        rej_t = f"{self.seam}.{camel(act.name)}Rejection"
        # guards, in refuses-line order, by the generic chain: a query refuses before it reads
        steps: list[tuple] = []
        members: list[str] = []
        for gd in sorted(g["guard"], key=lambda x: x["order"]):
            r = gd if gd.get("seam") else self.resolved[gd["label"]]
            if not r.get("cond"):
                raise NoForm(gd["label"], "a guard with no IF condition")
            m = act.refuses[gd["order"]]
            if m not in members:
                members.append(m)
            steps.append(("if", self.cond(r["cond"], gd["label"], env), m, gd["label"], gd["order"]))
            labels.append(f"{gd['label']} (guard, {m})")
        # within one refusal the order is not observable: a guard comparing instants goes after those that refuse a
        # blank or malformed one, so no instant is read from a value a guard refuses (as a paged listing's stand)
        steps.sort(key=lambda st: (st[4], '"instantKey"' in json.dumps(st[1])))
        lets: list[tuple[str, dict]] = []
        # binds: `IF the call omits the optional X THEN [A] MUST take the X as the Y`
        for b in g["bind"]:
            r = self.resolved[b["label"]]
            bd = next(x for x in r["shapes"] if x["shape"] == "binding")["detail"]
            c = (r.get("cond") or {}).get("pred", {}).get("detail", {})
            cb = r.get("cond") or {}
            if not ((c.get("predicate") == "omitted" and c["of"]["detail"].get("input") == bd["input"])
                    or (cb.get("cmp") == "Equals" and (cb["left"].get("detail") or {}).get("input") == bd["input"]
                        and (cb["right"].get("detail") or {}).get("constant") == "blank")):
                # `IF session duration EQUALS blank THEN [Issue] MUST apply the default session duration` (Session
                # Operation 6) reads as the omitted take does: an omitted input is blank (Earned vocabulary 22)
                raise NoForm(b["label"], "a take with no `the call omits` or `EQUALS blank` condition on its input")
            x = lower_camel(bd["input"])
            blank = "isBlankInt" if self.blank_int(bd["input"]) else "isBlank"
            env.setdefault("taken", set()).add(bd["input"])
            lets.append((x + "Taken", if_else(app(project(self.rt_t, blank, V("rt")), V(x)),
                                              project(self.rt_t, lower_camel(bd["default"]), V("rt")), V(x))))
            labels.append(f"{b['label']} (binding: an omitted {bd['input']} is blank, Earned vocabulary 22, and takes "
                          f"the {bd['default']})")
        # Term <instant>: `(now - the X)`, the call's one reading of now less the input as the call carries or takes
        for t_name, d in self.lx.terms.items():
            m = re.match(r"\(now - the ([a-z ]+)\)", d)
            if m and m.group(1) in act.inputs:
                x = lower_camel(m.group(1))
                v = V(x + "Taken") if m.group(1) in self.lx.defaults else V(x)
                env["lets"][lower_camel(t_name)] = app(project(self.rt_t, "instantMinus", V("rt")),
                                                       project(self.read_t, "now", V("reads")), v)
        admit: list[tuple[str, list[dict]]] = []   # (label, conjuncts) of each rule that admits a record
        exclude: list[tuple[str, list[dict]]] = []
        empty_if: list[tuple[str, dict]] = []      # an answer of no records under a call-level condition
        empty_by_form: list[str] = []
        covered: set[str] = set()
        vfield = self.value_list_field(act) if self.answer_kind(act)[0] == "value list" else None
        projected: set[str] = set()
        excl_states: list[tuple[str, list[str]]] = []
        outside: list[tuple[str, str, list[dict]]] = []   # (label, set, the set's conjuncts) of each `outside` frame
        for a in g["answer"] + g["frame"]:
            r = self.resolved[a["label"]]
            sh = r["shapes"]
            i = [x["shape"] for x in sh].index("effect")
            eff, objs = sh[i]["detail"], sh[i + 1:]
            lab = a["label"]
            if eff["verb"] == "write" and eff["modal"] == "MustNot" and not r.get("cond"):
                labels.append(f"{lab} (frame: the query writes nothing)")
                continue
            if eff["verb"] != "answer":
                raise NoForm(lab, f"a {eff['verb']} rule in a query")
            otext = " ".join(o.get("text", "") for o in objs).strip()
            if not r.get("cond") and eff["modal"] == "Must" and otext == f"EVERY {self.lx.record}" and len(objs) == 1 \
                    and objs[0]["shape"] == "member" and objs[0]["detail"].get("member") == self.lx.record:
                # `[Read] MUST answer EVERY attestation` (Actor Identity Operation 27): every record the database holds
                admit.append((lab, [{"literal": {"boolean": True}}]))
                continue
            if not r.get("cond") and eff["modal"] == "Must" and len(objs) > 1 and objs[0].get("text") == self.lx.record \
                    and all(o["shape"] == "member" and self.lx.members.get(o["detail"]["member"]) == self.lx.state
                            for o in objs[1:]):
                # `[A] MUST answer EVERY grant, active AND revoked` (Permissions Operation 26): every record standing
                # in one of the states named
                sts = [o["detail"]["member"] for o in objs[1:]]
                c = None
                for m in sts:
                    e = prim("equality.equal", project(self.rec_t, lower_camel(self.lx.state_proj), V("t")),
                             inject(self.state_t, m))
                    c = e if c is None else prim("logic.or", c, e)
                admit.append((lab, [c]))
                continue
            # a field named bare where its name is also a member of the record's fields (Actor Identity's `proof`,
            # which the resolver reads as a member `of attestation field`): the field
            fobjs = [{"shape": "field", "detail": {"record": self.lx.record, "field": o["detail"]["member"],
                                                   "which": "addressed"}}
                     if o["shape"] == "member" and o["detail"].get("member") in self.lx.fields
                     and o["detail"].get("of") == f"{self.lx.record} field" else o for o in objs]
            if not r.get("cond") and eff["modal"] == "Must" and fobjs \
                    and all(o["shape"] == "field" and (o.get("detail") or {}).get("record") == self.lx.record
                            and o["detail"].get("which") in ("a", "an", "addressed") for o in fobjs) \
                    and (fobjs[0].get("detail") or {}).get("which") in ("a", "an"):
                # `[A] MUST answer a grant's grant id, subject reference, ... AND revocation instant` (Permissions
                # Operation 27): each record answered with the fields named
                for o in fobjs:
                    covered.add(o["detail"]["field"])
                labels.append(f"{lab} (answer: each record whole)")
                continue
            if len(objs) == 1 and objs[0]["shape"] == "constant" and objs[0]["detail"].get("constant") == "empty" \
                    and not r.get("cond"):
                # `an empty sequence for a well-formed <input> matching nothing`: the filter answers none where no
                # record matches; the malformed input is the guards'
                empty_by_form.append(lab)
                continue
            if vfield and len(objs) == 1 and objs[0]["shape"] == "constant" and objs[0]["detail"].get("constant") == "empty" \
                    and r.get("cond") and eff["modal"] == "Must":
                # `IF a recipient reference is malformed THEN [Pending For] MUST answer an empty list` (Notification
                # Operation 33), `[Pending For] MUST read an over-length / a blank recipient reference as matching
                # nothing` (String 8, 9): the empty answer where a condition on the call holds, read as a guard's is
                empty_if.append((lab, self.cond(r["cond"], lab, env)))
                continue
            if vfield and eff["modal"] == "MustNot" and not r.get("cond") and len(objs) == 1 \
                    and objs[0]["shape"] == "field" and objs[0]["detail"].get("field") == vfield \
                    and objs[0]["detail"].get("states"):
                # `[Pending For] MUST NOT answer a terminal notification's notification id` (Notification Operation 20):
                # no record standing in those states is admitted, checked against the admitting rules below
                excl_states.append((lab, objs[0]["detail"]["states"]))
                continue
            cd = (r.get("cond") or {}).get("pred", {}).get("detail", {})
            if cd.get("predicate") == "answers":
                # `IF [A] answers a <record> THEN [A] MUST answer the <record>'s f1, f2 ... AND fn`
                for o in objs:
                    f = (o.get("detail") or {}).get("field") or (o.get("detail") or {}).get("input")
                    if f not in self.lx.fields:
                        raise NoForm(lab, f"an answered field {f!r} the record does not carry")
                    covered.add(f)
                labels.append(f"{lab} (answer: each record whole)")
                continue
            if otext == f"no {self.lx.records}":
                if cd.get("predicate") == "exists" and cd.get("negated") and len(cd.get("where") or {}) == 1:
                    empty_by_form.append(lab)  # `IF no <record> carries the <input>`: checked below, by form
                    continue
                conj = self.query_conj(r.get("cond"), lab, env)
                if any(self.mentions(c, "t") for c in conj):
                    raise NoForm(lab, "an answer of no records under a condition on a record")
                c = conj[0]
                for x in conj[1:]:
                    c = prim("logic.and", c, x)
                empty_if.append((lab, c))
                continue
            od = (objs[0].get("detail") or {}) if len(objs) == 1 else {}
            if not r.get("cond") and matching and eff["modal"] == "Must" \
                    and otext == f"EVERY matching {self.lx.record}" and od.get("term") == f"matching {self.lx.record}":
                # `[List Destroyed] MUST answer EVERY matching deletion record` (Deletion Record Operation 15), the action
                # answering `the matching deletion records`: each record Term matching deletion record names, whole
                admit.append((lab, matching))
                covered |= set(self.lx.fields) - set(self.lx.field_of)
                labels.append(f"{lab} (answer: each record whole)")
                continue
            if not r.get("cond") and matching and eff["modal"] == "MustNot" and od.get("not") == f"matching {self.lx.record}":
                # `... MUST NOT answer a deletion record that is not a matching deletion record` (Operation 24): checked
                # below, by form, as a frame outside a set is
                outside.append((lab, f"Term matching {self.lx.record}", matching))
                continue
            conj = self.query_conj(r.get("cond"), lab, env)
            obj = objs[0] if objs else {}
            if obj.get("shape") == "lookup" and eff["modal"] == "MustNot" and not r.get("cond") and len(objs) == 1 \
                    and "outside" in (obj["detail"].get("filter") or {}):
                # `[Read Active] MUST NOT answer a task outside the active set of the list id the call carries` (Task
                # Operation 94): a frame, every admitted record in the set, checked below by form
                f = dict(obj["detail"]["filter"])
                f["in"] = f.pop("outside")
                outside.append((lab, f["in"], self.lookup_conj({**obj["detail"], "filter": f}, lab, env)))
                continue
            if obj.get("shape") == "lookup" and vfield and obj["detail"].get("project") == vfield:
                # `[Pending For] MUST answer the notification id of EVERY pending notification carrying the recipient
                # reference` (Notification Operation 19): the records the lookup finds, each answered by the field
                projected.add(vfield)
                conj += self.lookup_conj({k: v for k, v in obj["detail"].items() if k not in ("project", "every")},
                                         lab, env)
            elif obj.get("shape") == "lookup":
                conj += self.lookup_conj(obj["detail"], lab, env)
                if obj["detail"].get("quant") == "every" and eff["modal"] == "Must" and not vfield \
                        and act.answers == [self.lx.records]:
                    # `[History For] MUST answer EVERY assignment carrying the task reference` (Assignment Operation
                    # 27), the action answering `assignments`: each record found, whole
                    covered |= set(self.lx.fields) - set(self.lx.field_of)
                    labels.append(f"{lab} (answer: each record whole)")
            elif otext != f"the {self.lx.record}" or not any(self.mentions(c, "t") for c in conj):
                raise NoForm(lab, f"an answered object {otext!r} the query does not read")
            (exclude if eff["modal"] == "MustNot" else admit).append((lab, conj))
        order = page_order
        if not admit:
            admit, exclude, order, covered = self.read_invariants(act, env, labels, exclude, covered)
        if vfield:
            if projected != {vfield}:
                raise NoForm(name, f"no rule answers the {vfield} of the records it admits")
        elif covered != set(self.lx.fields) - set(self.lx.field_of):
            # an optional field no admitted record holds (Task's removal instant: Operation 28 and 45 admit only a task
            # carrying none, so Operation 29 names it not): the answer is each record whole, the field always none
            left = sorted(set(self.lx.fields) - set(self.lx.field_of) - covered)
            nones = {f: self.term_key(prim("logic.not", prim("optionals.isGiven", project(
                self.rec_t, lower_camel(self.lx.fields[f]), V("t")))))
                for f in left if not self.is_required(f)}
            if not admit or len(nones) != len(left) or not all(
                    nk in {self.term_key(c) for c in aconj} for nk in nones.values() for _, aconj in admit):
                raise NoForm(name, f"the answer leaves out {left}")
            labels.append(f"answer: each {self.lx.record} whole; its {' and '.join(left)} always none, since "
                          f"{', '.join(a for a, _ in admit)} admit only a {self.lx.record} carrying none")
        if not admit:
            raise NoForm(name, "a query no rule admits a record to")
        for lab, sts in excl_states:
            # each admitting rule puts the record in a state outside those named, so none of theirs is admitted
            for alab, aconj in admit:
                ka = {self.term_key(x) for x in aconj}
                inside = [m for m, of in self.lx.members.items() if of == self.lx.state
                          and self.term_key(self.state_is(m)) in ka]
                if not inside or set(inside) & set(sts):
                    raise NoForm(lab, f"{alab} admits a record that may stand in {sts}")
            labels.append(f"{lab} (frame: no {' or '.join(sts)} {self.lx.record} is admitted; every admitting rule "
                          f"puts the record in another state, by form)")
        keys = [{self.term_key(c) for c in conj} for _, conj in admit]
        for lab, setname, sconj in outside:
            # each admitting rule holds every conjunct of the set, so no record outside it is admitted
            for (alab, _), ak in zip(admit, keys):
                if not all(self.term_key(c) in ak for c in sconj):
                    raise NoForm(lab, f"{alab} admits a {self.lx.record} that may stand outside the {setname}")
            labels.append(f"{lab} (frame: no {self.lx.record} outside the {setname} is admitted; every admitting rule "
                          f"holds the {setname}'s conditions, by form)")
        for lab, conj in exclude:
            for (alab, aconj), ak in zip(admit, keys):
                if not self.disjoint(conj, aconj):
                    raise NoForm(lab, f"its records are not disjoint by form from {alab}'s")
            labels.append(f"{lab} (frame: no record it names is admitted; disjoint from "
                          f"{', '.join(a for a, _ in admit)} by form)")
        for lab in empty_by_form:
            if not self.resolved[lab].get("cond"):
                labels.append(f"{lab} (answer: no {self.lx.records} where none matches, by form: the answer is the "
                              "records the admitting rules hold of, so none where they hold of none)")
                continue
            d = self.resolved[lab]["cond"]["pred"]["detail"]
            (fld, val), = d["where"].items()
            need = self.term_key(prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[fld]), V("t")),
                                      self.value(val, lab, env)))
            if not all(need in k for k in keys):
                raise NoForm(lab, f"a rule admits a record that does not carry the {fld}")
            labels.append(f"{lab} (answer: no {self.lx.records}, by form: every admitted record carries the {fld})")
        for lab, conj in admit:
            labels.append(f"{lab} (answer: admits the records it names)")
        t = "t"
        disj = None
        for _, conj in admit:
            c = conj[0]
            for x in conj[1:]:
                c = prim("logic.and", c, x)
            disj = c if disj is None else prim("logic.or", disj, c)
        answered = prim("lists.filter", lam(t, V(self.rec_t), disj),
                        project(self.read_t, lower_camel(self.lx.records), V("reads")))
        # Execution Contract Read 5: the order the page names, `in the order Execution Contract Read 5 gives
        # (<f1>, then <f2> ascending)`; sortBy is stable, so the last key sorts first
        sec = re.search(rf"^### {re.escape(name)}\n\n(.*?)\n", self.text, re.M)
        m = re.search(r"Read 5 gives \(([a-z ]+), then ([a-z ]+) ascending\)", sec.group(1) if sec else "")
        if order:
            fields_in_order = [order[0]] if isinstance(order[0], str) else order[0]  # read_invariants gives one field
            labels.append(f"{order[1]} (the order: {', then '.join(fields_in_order)}, rising)")
            if tie:
                labels.append(f"{tie[1]} (the tie: the read's own order, by the commit that first wrote each "
                              f"{self.lx.record}, store Read 5, which the stable sort keeps)")
        elif m and all(f in self.lx.fields for f in m.groups()):
            fields_in_order = list(m.groups())
        elif not m and (cf := self.creation_field()) and self.key:
            # Execution Contract Read 5: a read that names no order answers by each record's creation instant,
            # earliest first, then by id ascending; the creation instant is the field the creating action stamps
            fields_in_order = [cf, self.key]
            m = re.match(r"(.+)\|(.+)", f"{cf}|{self.key}")
        else:
            raise NoForm(name, "a query whose section names no order Read 5 reads")
        for f in reversed(fields_in_order):
            k = project(self.rec_t, lower_camel(self.lx.fields[f]), V("o"))
            if f.endswith(" instant"):
                k = app(project(self.rt_t, "instantKey", V("rt")), k)
            answered = prim("lists.sortBy", lam("o", V(self.rec_t), k), answered)
        if not order:
            labels.append(f"Execution Contract Read 5 (the order the page names: {m.group(1)}, then {m.group(2)})")
        if vfield:
            answered = prim("lists.map", lam("o", V(self.rec_t), project(self.rec_t, lower_camel(self.lx.fields[vfield]),
                                                                          V("o"))), answered)
        none_out = right(record(out_t, [("answer", {"list": []}), ("writes", {"list": []})]))
        body = right(record(out_t, [("answer", answered), ("writes", {"list": []})]))
        body = self.chain([], body, env["lets"], "")
        for lab, c in reversed(empty_if):
            body = if_else(c, none_out, body)
            labels.append(f"{lab} (answer: no {self.lx.records} where it holds)")
        body = let(lets, body)
        if steps:
            body = self.chain(steps, body, {}, rej_t)
        labels.append(f"answer: {act.answers[0]} ({act.name}'s signature block)")
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), self.input_type(i))
                                                                      for i in act.inputs]
        result = {"either": {"left": V(rej_t) if members else "unit", "right": V(out_t)}}
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, result, body, doc)
        return ([self.rejection_type(act, members)] if members else []) + self.outcome_type(act) + [fn_def], labels, []

    def lower_field_list(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """`answers items(item_id)`: a read-only action answering one field of every record of the group the call
        names, in the run's order (Ordering's Read Order). Its rules: `[A] MUST answer EVERY <record>'s <field>, first
        <run field> to last` (the field and the order), `an empty list for a <key> whose <group> holds no <record>` (by
        form: the filter answers none), `MUST NOT write`; the scope is the rule `IF an action given a <key> reads OR
        writes a <record> THEN the <record> MUST carry the action's <key>`, which every such action takes."""
        act = self.lx.actions[name]
        g = self.groups[name]
        if g["stopped"] or g["effect"] or g["guard"]:
            raise NoForm(name, "a field list with stops, effects or guards (no form written yet)")
        m = re.search(rf"^(\w[\w ]*? \d+): IF an action given an? ([a-z ]+) reads OR writes an? {re.escape(self.lx.record)} "
                      rf"THEN the {re.escape(self.lx.record)} MUST carry the action's \2\.$", self.text, re.M)
        if not (m and m.group(2) in act.inputs and m.group(2) in self.lx.fields):
            raise NoForm(name, "no scope rule names the key the action is given")
        scope_label, key = m.group(1), m.group(2)
        labels: list[str] = [f"{scope_label} (scope: the {self.lx.records} carrying the {key} the call carries)"]
        field = order = None
        for a in g["answer"] + g["frame"]:
            r = self.resolved[a["label"]]
            sh = r["shapes"]
            i = [x["shape"] for x in sh].index("effect")
            eff, objs = sh[i]["detail"], sh[i + 1:]
            lab = a["label"]
            if r.get("cond"):
                raise NoForm(lab, "a conditional rule in a field list")
            if eff["verb"] == "write" and eff["modal"] == "MustNot":
                labels.append(f"{lab} (frame: the read writes nothing)")
            elif eff["verb"] == "answer" and len(objs) == 1 and objs[0]["shape"] == "field" \
                    and objs[0]["detail"].get("which") == "every" and objs[0]["detail"].get("order"):
                field, order = objs[0]["detail"]["field"], objs[0]["detail"]["order"]
                labels.append(f"{lab} (answer: every {self.lx.record}'s {field}, by {order['field']}, {order['dir']})")
            elif eff["verb"] == "answer" and len(objs) == 1 and objs[0]["detail"].get("constant") == "empty" \
                    and objs[0]["detail"].get("unmatched") == key:
                labels.append(f"{lab} (answer: an empty list where no {self.lx.record} carries the {key}, by form: the "
                              "scope's filter answers none)")
            else:
                raise NoForm(lab, "a rule of a field list in no form the lowering reads")
        kind_field = next(f for f, p in self.lx.fields.items() if p == re.match(r"^[a-z]+\(([a-z_]+)\)$", act.answers[0]).group(1))
        if field != kind_field or order is None or order["dir"] != "rising":
            raise NoForm(name, f"no rule answers every {self.lx.record}'s {kind_field} in an order")
        t, o = "t", "o"
        scoped = prim("lists.filter", lam(t, V(self.rec_t), prim(
            "equality.equal", self.run_proj(key, V(t)), V(lower_camel(key)))),
            project(self.read_t, lower_camel(self.lx.records), V("reads")))
        ordered = prim("lists.sortBy", lam(o, V(self.rec_t), self.run_proj(order["field"], V(o))), scoped)
        answered = prim("lists.map", lam(t, V(self.rec_t), self.run_proj(field, V(t))), ordered)
        out_t = f"{self.seam}.{camel(act.name)}Outcome"
        body = right(record(out_t, [("answer", answered), ("writes", {"list": []})]))
        labels.append(f"answer: {act.answers[0]} ({act.name}'s signature block)")
        doc = f"{act.name} ({act.sig}): " + "; ".join(labels)
        params = [("rt", V(self.rt_t)), ("reads", V(self.read_t))] + [(lower_camel(i), self.input_type(i))
                                                                      for i in act.inputs]
        fn_def = term_def(f"{self.svc}.{lower_camel(act.sig)}", params, {"either": {"left": "unit", "right": V(out_t)}},
                          body, doc)
        return self.outcome_type(act) + [fn_def], labels, []

    def read_invariants(self, act: R.Action, env: dict, labels: list[str], exclude: list, covered: set):
        """A query whose own rules admit no record: the Invariants addressed to `a read that takes a <input>` the
        action takes (admitting), and to `a read` (an order `by <field>, rising`, and a record a read MUST NOT
        answer), as Event Log states Read's answer (Invariant 5.1, 5.2, 5.4). They stay property tests too."""
        admit, order = [], None
        for row in self.pretest["rows"]:
            lab = row["label"]
            if not lab.startswith("Invariant ") or not row.get("tree"):
                continue
            try:
                r = R.resolve_rule(R.parse_tree(row["tree"]), self.lx)
            except R.Stop:
                continue
            sh = r["shapes"]
            actor = sh[0]["text"] if sh and sh[0]["shape"] == "actor" else ""
            m = re.fullmatch(r"an? read(?: that takes an? (.+))?", actor)
            if not m or (m.group(1) and m.group(1) not in act.inputs) or r.get("cond"):
                continue
            i = [x["shape"] for x in sh].index("effect")
            eff, objs = sh[i]["detail"], sh[i + 1:]
            if eff.get("verb") != "answer" or len(objs) != 1 or objs[0]["shape"] != "lookup":
                continue
            d = objs[0]["detail"]
            if d.get("order"):
                if d["order"]["dir"] != "rising" or eff["modal"] != "Must":
                    raise NoForm(lab, "an order other than rising")
                order = (d["order"]["field"], lab)
                continue
            conj, why = [], []
            f = d.get("filter") or {}
            for q in f.get("qualifiers", []):
                # Term landed: an event a successful [Append] wrote; every record the read holds is one
                if not re.match(rf"an? {re.escape(self.lx.record)} a successful \[", self.lx.terms.get(q, "")):
                    raise NoForm(lab, f"a qualifier {q!r} the read's records do not all meet")
                why.append(f"every {self.lx.record} the read holds is {q} (Term {q})")
            for k_, neg in (("carrying", False), ("not carrying", True)):
                if k_ in f:
                    fld = f[k_]["field"]
                    c = prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[fld]), V("t")),
                             self.value(f[k_]["value"], lab, env))
                    conj.append(prim("logic.not", c) if neg else c)
            if f.get("matches"):
                inp = f["matches"]
                if inp not in self.structured:
                    raise NoForm(lab, f"a match against {inp!r}, no structured input")
                conj.append(app(project(self.rt_t, self.matcher(inp), V("rt")), V(lower_camel(inp)), V("t")))
            if set(f) - {"qualifiers", "carrying", "not carrying", "matches"} or not conj:
                raise NoForm(lab, f"an Invariant's lookup in no form the query reads: {json.dumps(d)[:80]}")
            if eff["modal"] == "MustNot":
                exclude.append((lab, conj))
            else:
                admit.append((lab, conj))
                labels.append(f"{lab} (an Invariant addressed to the read, read as its admitting rule"
                              + (f"; {', '.join(why)}" if why else "") + ")")
                covered |= set(self.lx.fields) - set(self.lx.field_of)   # the answer is each record whole
        return admit, exclude, order, covered

    def query_conj(self, c: dict | None, label: str, env: dict) -> list[dict]:
        """A query rule's condition as conjuncts over the call and the record `t` the rule names."""
        if not c:
            return []
        if "and" in c:
            return [x for y in c["and"] for x in self.query_conj(y, label, env)]
        if "pred" in c:
            d = c["pred"].get("detail") or {}
            if d.get("predicate") == "malformed":
                of = d["of"]["detail"]
                x = lower_camel(of["input"])
                piece = "isMalformed" + camel(of["input"]) if "malformed" in self.lx.terms.get(of["input"], "") \
                    else "isMalformed"
                t = app(project(self.rt_t, piece, V("rt")), V(x + "Taken") if of.get("defaulted") else V(x))
                return [prim("logic.not", t) if d.get("negated") else t]
            if d.get("predicate") == "present" and d.get("record") == self.lx.record \
                    and d.get("field") in self.lx.fields and not self.is_required(d["field"]):
                # `IF the task is removed THEN [Read] MUST NOT answer the task` (Task Operation 68): the record holds a
                # value in an optional field (Term removed)
                t = prim("optionals.isGiven", project(self.rec_t, lower_camel(self.lx.fields[d["field"]]), V("t")))
                return [prim("logic.not", t) if d.get("negated") else t]
            if d.get("predicate") == "exists" and not d.get("negated") and d.get("record") == self.lx.record:
                out = [self.state_is(d["state"])] if d.get("state") else []
                for fld, val in d["where"].items():
                    out.append(prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[fld]), V("t")),
                                    self.value(val, label, env)))
                return out
        if c.get("cmp") == "Equals" and c["left"]["shape"] == "field" \
                and (c["left"].get("detail") or {}).get("record") == self.lx.record \
                and (c["right"].get("detail") or {}).get("constant") == "blank":
            # `the task's removal instant EQUALS blank` (Task Operation 45): an optional field the record holds none of
            fld = c["left"]["detail"]["field"]
            if fld not in self.lx.fields or self.is_required(fld):
                raise NoForm(label, f"{fld!r} EQUALS blank: no optional field of the record")
            return [prim("logic.not", prim("optionals.isGiven",
                                           project(self.rec_t, lower_camel(self.lx.fields[fld]), V("t"))))]
        if "cmp" in c and c["cmp"] in ("Precedes", "NotPrecedes"):
            lt, rt_ = c["left"], c["right"]
            ld = lt.get("detail") or {}
            if lt["shape"] != "field" or ld.get("record") != self.lx.record:
                raise NoForm(label, "a PRECEDES whose left is no field of the record")
            if rt_["shape"] != "derived" or lower_camel(rt_["detail"].get("term", "")) not in env["lets"]:
                raise NoForm(label, "a PRECEDES whose right is no instant Term of the call")
            key = project(self.rt_t, "instantKey", V("rt"))
            ws = app(key, V(lower_camel(rt_["detail"]["term"])))
            cmp = prim("ordering.lt", app(key, V("c")), ws)
            if c["cmp"] == "NotPrecedes":
                cmp = prim("logic.not", cmp)
            fv = project(self.rec_t, lower_camel(self.lx.fields[ld["field"]]), V("t"))
            if self.is_required(ld["field"]):
                raise NoForm(label, "a PRECEDES on a required instant (no form written yet)")
            # an optional instant: a record that carries none is in neither PRECEDES nor DOES NOT PRECEDE
            out = [prim("optionals.match", fv, {"literal": {"boolean": False}}, lam("c", S, cmp))]
            if ld.get("state"):
                out.insert(0, self.state_is(ld["state"]))
            return out
        raise NoForm(label, f"a query condition the lowering does not read: {list(c)}")

    def lookup_conj(self, d: dict, label: str, env: dict) -> list[dict]:
        """`EVERY <state> <record> that carries the <input>`: conjuncts on `t`."""
        f = dict(d.get("filter") or {})
        if "in" in f:
            # `EVERY task in the active set of the list id the call carries` (Task Operation 28): a set the page's Term
            # defines over one key (Term active set: `of one list, the tasks that carry the list's list id, whose task
            # state EQUALS pending and that carry no removal instant`), read as the filter its clauses name
            defn = self.lx.terms.get(f["in"]) or ""
            key = re.search(r"\bthat carry the [a-z]+'s ([a-z ]+?)(?=,| and |$)", defn)
            st = re.search(r"\bwhose [a-z ]+? EQUALS ([a-z-]+)", defn)
            no = re.search(r"\bthat carry no ([a-z ]+?)(?=,| and |\.|$)", defn)
            if not key or key.group(1) not in self.lx.fields or (st and st.group(1) not in self.lx.members):
                raise NoForm(label, f"a set {f['in']!r} whose Term names no key field of the record")
            of = f.pop("in"), f.pop("of")
            f["carrying"] = of[1]
            if st:
                f["state"] = st.group(1)
            if no:
                f["absent"] = no.group(1)
        if set(f) - {"state", "carrying", "absent"} or d.get("quant") not in (None, "every"):
            raise NoForm(label, f"a lookup in no form the query reads: {json.dumps(d)[:80]}")
        out = [self.state_is(f["state"])] if f.get("state") else []
        if f.get("absent"):
            # `... AND carries no removal instant` (Task Operation 28): an optional field the record holds none of
            if f["absent"] not in self.lx.fields or self.is_required(f["absent"]):
                raise NoForm(label, f"carries no {f['absent']!r}: no optional field of the record")
            out.append(prim("logic.not", prim("optionals.isGiven",
                                              project(self.rec_t, lower_camel(self.lx.fields[f["absent"]]), V("t")))))
        if f.get("carrying"):
            v = f["carrying"]
            name = (v.get("detail") or {}).get("input")
            if name not in self.lx.fields and (v.get("detail") or {}).get("field") in self.lx.fields:
                name = v["detail"]["field"]  # an input named for its field's Projection (recipient_ref)
            if name not in self.lx.fields:
                raise NoForm(label, f"carrying {name!r}, no field of the record")
            out.append(prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[name]), V("t")),
                            self.value(v, label, env)))
        return out

    def state_is(self, member: str) -> dict:
        fld = next(f for f, p in self.lx.fields.items() if p == self.lx.state_proj)
        return prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[fld]), V("t")),
                    inject(self.state_t, member))

    def term_key(self, t: dict) -> str:
        return json.dumps(t, sort_keys=True)

    def disjoint(self, a: list[dict], b: list[dict]) -> bool:
        """Two conjunct lists no record meets together: one holds a conjunct the other negates; or the two put
        the record in two members of its state; or both test one optional field, false where it is none, with
        bodies one the negation of the other."""
        k = self.term_key
        neg = lambda x: k(prim("logic.not", x))
        ka, kb = {k(x) for x in a}, {k(x) for x in b}
        if any(neg(x) in kb for x in a) or any(neg(x) in ka for x in b):
            return True
        states = {k(self.state_is(m)): m for m, of in self.lx.members.items() if of == self.lx.state}
        sa, sb = {states[x] for x in ka if x in states}, {states[x] for x in kb if x in states}
        if sa and sb and sa.isdisjoint(sb):
            return True
        for x in a:
            for y in b:
                mx, my = self.opt_match(x), self.opt_match(y)
                if mx and my and k(mx[0]) == k(my[0]) and mx[1] == my[1] == {"literal": {"boolean": False}} \
                        and mx[2] == my[2] and (k(my[3]) == neg(mx[3]) or k(mx[3]) == neg(my[3])):
                    return True
        return False

    @staticmethod
    def opt_match(t: dict):
        """`optionals.match f none (\\c -> body)` as (f, none, c, body), or None."""
        try:
            f3 = t["application"]
            lam_ = f3["argument"]["lambda"]
            f2 = f3["function"]["application"]
            f1 = f2["function"]["application"]
            if f1["function"] != V("hydra.core.lib.optionals.match"):
                return None
            return f1["argument"], f2["argument"], lam_["parameter"], lam_["body"]
        except (KeyError, TypeError):
            return None

    # ---- sets: `EVERY <record> carrying the <input>` ---------------------------------------------------------
    def answer_member(self, label: str) -> str | None:
        sh = self.resolved[label]["shapes"]
        objs = sh[[s["shape"] for s in sh].index("effect") + 1:]
        if len(objs) == 1 and objs[0]["shape"] == "member":
            return (objs[0].get("detail") or {}).get("member")
        return None

    def every_set(self, g: dict, env: dict):
        """A take out over `EVERY <record> carrying the <input>, <every state member>`: the records of the read
        whose field of that name equals the input, bound once as `taken<Record>s`."""
        found = None
        for e in g["effect"]:
            r = self.resolved[e["label"]]
            sh = r["shapes"]
            i = [s["shape"] for s in sh].index("effect")
            objs = sh[i + 1:]
            if sh[i]["detail"]["verb"] != "take out" or not objs or objs[0]["shape"] != "lookup":
                continue
            d = objs[0].get("detail") or {}
            carry = (d.get("filter") or {}).get("carrying") or {}
            if d.get("quant") != "every" or carry.get("shape") != "input":
                continue
            inp = carry["detail"]["input"]
            mems = {o["detail"]["member"] for o in objs[1:] if o["shape"] == "member"}
            states = {m for m, of in self.lx.members.items() if of == self.lx.state}
            # `, removed AND not removed` (Task Operation 50): a Term named both ways, so no record is left by it
            quals = {(o["detail"]["term"], o["detail"]["negated"]) for o in objs[1:] if o["shape"] == "qualifier"}
            if inp not in self.lx.fields or mems != states or r.get("cond") or found \
                    or any((t, not n) not in quals for t, n in quals):
                raise NoForm(e["label"], "a take out over a set in no form the lowering reads")
            name = "taken" + camel(self.lx.records)
            t = "r"
            env["lets"][name] = prim("lists.filter", lam(t, V(self.rec_t), prim(
                "equality.equal", project(self.rec_t, lower_camel(self.lx.fields[inp]), V(t)), V(lower_camel(inp)))),
                project(self.read_t, lower_camel(self.lx.records), V("reads")))
            found = (inp, inp, name, e["label"])
        return found

    def is_set_exists(self, c, every, negated: bool) -> bool:
        """`(no) <record> carries the <input>`: the set of the take out is (not) empty."""
        d = ((c or {}).get("pred") or {}).get("detail") or {}
        w = d.get("where") or {}
        return (d.get("predicate") == "exists" and bool(d.get("negated")) == negated and d.get("record") == self.lx.record
                and list(w) == [every[0]] and (w[every[0]].get("detail") or {}).get("input") == every[1])

    # ---- what the guards passed decide (a conjunct whose negation an earlier guard refused is true) --------
    @staticmethod
    def key_of(c: dict) -> str:
        def strip(x):
            if isinstance(x, dict):
                return {k: strip(v) for k, v in x.items() if k != "text"}
            if isinstance(x, list):
                return [strip(v) for v in x]
            return x
        return json.dumps(strip(c), sort_keys=True)

    def leaves(self, c: dict, label: str) -> list[tuple[str, bool, dict]]:
        """A condition as its conjuncts, each (key of its positive form, polarity, the positive form)."""
        if "and" in c:
            return [x for y in c["and"] for x in self.leaves(y, label)]
        if "cmp" in c:
            if c["cmp"].startswith("Not"):
                pos = {**c, "cmp": c["cmp"][3:]}
                return [(self.key_of(pos), False, pos)]
            return [(self.key_of(c), True, c)]
        if "pred" in c:
            d = c["pred"].get("detail") or {}
            pos = {"pred": {**c["pred"], "detail": {**d, "negated": False}}}
            return [(self.key_of(pos), not d.get("negated"), pos)]
        if "exists" in c and c["exists"] and self.class_term((c["exists"][0].get("detail") or {}).get("term")):
            # `(no) effective-active credential EXISTS for the pair`: the text says its polarity, which key_of drops
            return [(self.key_of(c), not c["exists"][0]["text"].startswith("no "), c)]
        if "exists" in c and (fe := self.field_exists(c)):
            # `(no) active assignment EXISTS for the task reference`: keyed by the record, the state, the field and the
            # value, its polarity from the text or the quantifier, which key_of keeps apart
            lk, f, val, st, neg = fe
            pos = {"exists": [{"shape": "lookup", "detail": {"record": self.lx.record, "filter": lk["detail"].get("filter")}},
                              {"field": f, "value": {"shape": val["shape"], "detail": val.get("detail")}}]}
            plk = {**lk, "text": re.sub(r"^no ", "a ", lk.get("text", "")), "detail": {**lk["detail"], "quant": None}}
            return [(self.key_of(pos), not neg, {"exists": [plk, val]})]
        if "exists" in c and (ke := self.key_exists(c)) is not None:
            # `(no) deletion record EXISTS for <the key's parts>`: keyed by the key's parts, its polarity from the text
            pos = {"exists": [{"shape": "record", "detail": {"record": self.lx.record}}, c["exists"][1]]}
            return [(self.key_of(pos), not ke, pos)]
        raise NoForm(label, f"a condition the guard reasoning does not read: {list(c)}")

    def state_key(self, member: str) -> str:
        fld = next(f for f, p in self.lx.fields.items() if p == self.lx.state_proj)
        return self.key_of({"cmp": "Equals",
                            "left": {"shape": "field", "detail": {"record": self.lx.record, "field": fld, "which": "addressed"}},
                            "right": {"shape": "member", "detail": {"member": member, "of": fld}}})

    def guard_facts(self, passed: list[tuple[dict, str]], action: str) -> tuple[dict, dict]:
        """Unit propagation over the guards an admitted call passed: each says not all its conjuncts hold, so
        where every conjunct but one is known to hold, that one does not. The state field's members are
        exclusive and exhaustive (Term <record> state), so one member known leaves the others false, and all
        but one known false leaves that one true."""
        # a guard `IF A OR B THEN <refusal>` passed says neither holds: one clause for each disjunct
        clauses = [(self.leaves(x, lab), lab) for c, lab in passed for x in (c["or"] if "or" in c else [c])]
        states = [m for m, of in self.lx.members.items() if of == self.lx.state]
        facts: dict[str, bool] = {}
        by: dict[str, str] = {}
        changed = True
        while changed:
            changed = False
            for cl, lab in clauses:
                if any(k in facts and facts[k] != pol for k, pol, _ in cl):
                    continue
                unknown = [(k, pol) for k, pol, _ in cl if k not in facts]
                if len(unknown) == 1:
                    k, pol = unknown[0]
                    facts[k], by[k] = not pol, lab
                    changed = True
            known = {m: facts.get(self.state_key(m)) for m in states}
            true = [m for m, v in known.items() if v is True]
            false = [m for m, v in known.items() if v is False]
            if true:
                for m in states:
                    if known[m] is None:
                        facts[self.state_key(m)], by[self.state_key(m)] = False, by[self.state_key(true[0])]
                        changed = True
            elif len(false) == len(states) - 1 and len(states) > 1:
                (m,) = [m for m in states if known[m] is None]
                facts[self.state_key(m)] = True
                by[self.state_key(m)] = ", ".join(by[self.state_key(x)] for x in false)
                changed = True
        return facts, by

    def simplify(self, c: dict, facts: dict, by: dict, label: str, env: dict) -> tuple[dict, list[str]]:
        """A condition with the conjuncts the guards passed decide taken out; it holds of the same admitted
        calls as the rule's own condition. A conjunct the guards make false is a rule no admitted call meets."""
        keep, decided = [], []
        for k, pol, d in self.leaves(c, label):
            if k in facts:
                if facts[k] != pol:
                    raise NoForm(label, f"a conjunct {by[k]} makes false for every admitted call")
                if by[k] not in decided:
                    decided.append(by[k])
                continue
            t = self.cond(d, label, env)
            keep.append(t if pol else prim("logic.not", t))
        if not keep:
            raise NoForm(label, "a conditional answer every admitted call meets")
        t = keep[0]
        for x in keep[1:]:
            t = prim("logic.and", t, x)
        return t, decided

    def no_guard_holds(self, c: dict, guards: list[dict], label: str) -> str:
        """`IF <input> is empty THEN [A] MUST NOT answer <member>`: each guard answering the member fails of an empty
        value, by form: an empty value is given (GRACE-lang Term blank names empty apart from absent), it is a
        sequence of bytes where the input's Term admits empty bytes, and it exceeds no bound no less than 0."""
        d = ((c.get("pred") or {}).get("detail")) or {}
        if d.get("predicate") != "empty" or (d.get("of") or {}).get("shape") != "input":
            raise NoForm(label, "a MUST NOT answer under a condition other than an input being empty")
        inp = d["of"]["detail"]["input"]
        why = []

        def fails(x: dict) -> str:
            if "or" in x:
                return " and ".join(fails(y) for y in x["or"])
            p = ((x.get("pred") or {}).get("detail")) or {}
            on = ((p.get("of") or {}).get("detail") or {}).get("input")
            if p.get("predicate") == "omitted" and on == inp:
                return "empty is not omitted"
            if p.get("predicate") == "malformed" and on == inp and self.input_type(inp) == BIN \
                    and "empty or not" in self.lx.terms.get(inp, ""):
                return f"empty bytes are bytes (Term {inp})"
            if x.get("cmp") == "Exceeds" and (x["left"].get("detail") or {}).get("input") == inp:
                b = (x["right"].get("detail") or {}).get("bound", "")
                if "no less than 0" in self.lx.terms.get(b, ""):
                    return f"a length of 0 exceeds no {b} (Term {b}: no less than 0)"
            raise NoForm(label, f"a guard the lowering cannot show fails of an empty {inp}: {json.dumps(x)[:80]}")
        for gr in guards:
            why.append(f"{gr['label']}, {fails(gr['cond'])}")
        if not why:
            raise NoForm(label, "a MUST NOT answer of a member no guard answers")
        return "; ".join(why)

    def counts_bytes(self, t) -> bool:
        """A guard that counts an input's bytes: within one refusal it follows the guards that find the input
        omitted or malformed, so no count is taken of a value that is not bytes (the order is not observable)."""
        return '"byteLength"' in json.dumps(t)

    @staticmethod
    def mentions(t, var: str) -> bool:
        return f'{{"variable": "{var}"}}' in json.dumps(t)

    def chain(self, steps: list[tuple], final: dict, lets: dict, rej_t: str) -> dict:
        """The guards in order, each let placed just before the first step that reads it (lets come in
        dependency order, inner first), so no value is computed that an earlier guard would refuse."""
        placed: set[str] = set()

        def needs(t) -> list[tuple[str, dict]]:
            out: list[str] = []

            def add(n):
                if n in placed or n in out:
                    return
                for m in lets:
                    if m != n and self.mentions(lets[n], m):
                        add(m)
                out.append(n)
            for n in lets:
                if self.mentions(t, n):
                    add(n)
            placed.update(out)
            return [(n, lets[n]) for n in out]

        def build(i: int) -> dict:
            if i == len(steps):
                return let(needs(final), final)
            st = steps[i]
            if st[0] == "if":
                _, c, m, _, _ = st
                pre = needs(c)
                return let(pre, if_else(c, left(self.rejection(rej_t, m, {"addressed": lower_camel(self.lx.record)}
                                                               if self.carried_state(m) else None)), build(i + 1)))
            _, var, m, _, _ = st
            pre = needs(V(var))
            return let(pre, prim("optionals.match", V(var), left(inject(rej_t, lower_camel(m))),
                                 lam(lower_camel(self.lx.record), V(self.rec_t), build(i + 1))))
        return build(0)

    def carried_type(self, f: str) -> dict:
        """The type of a field a record carries: given or absent where the field is optional (`State 17, 18`)."""
        ty = LT.field_type(self.lx, f)
        return ty if self.is_required(f) else {"optional": ty}

    def derives_from(self) -> list[tuple[str, str, str]]:
        """(Term, field, input) of each derivation a rule asks of an input beside the call's own register
        (`the verifier derived from the presented material`, Credential Operation 89)."""
        out = set()
        for r in self.resolved.values():
            for x in r.get("shapes", []):
                d = x.get("detail") or {}
                if x["shape"] == "derived" and d.get("from"):
                    out.add((d["function"], d["field"], d["from"]))
        return sorted(out)

    def given_of(self, act: R.Action, value: dict) -> dict:
        """An optional field's value from the call: given, or none where the value is an optional input the call omits
        (an input left blank, Execution Contract Input 8): `record a credential name the call carries` (Credential
        Operation 91) for the signature's `optional credential_name`."""
        if isinstance(value, dict) and set(value) == {"variable"} and value["variable"] in {lower_camel(i) for i in act.optional}:
            return if_else(app(project(self.rt_t, "isBlank", V("rt")), value), {"optional": None}, {"optional": value})
        return {"optional": value}

    def is_required(self, phrase: str) -> bool:
        return phrase in self.required() or self.lx.fields[phrase] == "state"

    def required(self) -> set[str]:
        from lower_types import required_fields
        return required_fields(R.above_status(self.page.read_text(encoding="utf-8")), self.lx.record)

    def default_arm(self, c: dict, objs: list[dict], act: R.Action) -> tuple | None:
        """`IF <field> EQUALS blank AND the <bound> (DOES NOT) EQUAL(S) unbounded THEN ... record <the default Term> / no
        <field>` (Credential Operation 13, 71): (field, ("default", (label, bound)) or "none") where the condition is
        exactly the field's input blank and the bound's unboundedness."""
        if c.get("cmp") == "Equals" and (c["right"].get("detail") or {}).get("constant") == "blank" \
                and c["left"]["shape"] == "input" and len(objs) == 1 and objs[0]["shape"] == "constant":
            # `IF expiry instant EQUALS blank THEN an admitted register MUST record the default expiry as the expiry
            # instant` (Credential Operation 13, 62), the default a setting per value: a guard refuses the call where none is declared
            f, od = c["left"]["detail"].get("field"), objs[0].get("detail") or {}
            bnd = self.now_plus(od.get("bound"))
            if bnd and self.per_value(bnd) and R.held_field(R.Res("constant", "", od), self.lx) == f:
                return f, "default", bnd
            return None
        parts = c.get("and") or []
        blank = [x for x in parts if x.get("cmp") == "Equals" and (x["right"].get("detail") or {}).get("constant") == "blank"
                 and x["left"]["shape"] == "input"]
        unb = [x for x in parts if x.get("cmp") in ("Equals", "NotEquals")
               and (x["right"].get("detail") or {}).get("constant") == "unbounded"]
        if len(parts) != 2 or len(blank) != 1 or len(unb) != 1 or len(objs) != 1:
            return None
        f = blank[0]["left"]["detail"].get("field")
        bnd = (unb[0]["left"].get("detail") or {}).get("bound")
        o, od = objs[0], objs[0].get("detail") or {}
        if unb[0]["cmp"] == "NotEquals" and o["shape"] == "constant" and self.now_plus(od.get("bound")) == bnd \
                and R.held_field(R.Res(o["shape"], "", od), self.lx) == f:
            return f, "default", bnd
        if unb[0]["cmp"] == "Equals" and o["shape"] == "field" and od.get("absent") and od.get("field") == f:
            return f, "none", None
        return None

    def asked_arm(self, c: dict, objs: list[dict]) -> tuple | None:
        """`IF <field> EQUALS <Term> THEN ... record no <field>` (Credential Operation 85, 86), the Term the value a call
        carries as the input to ask for none: (field, Term) where the effect records the field absent, else None."""
        if c.get("cmp") != "Equals" or (c["right"].get("detail") or {}).get("constant") != "asked value" \
                or c["left"]["shape"] != "input" or len(objs) != 1:
            return None
        f, od = c["right"]["detail"]["field"], objs[0].get("detail") or {}
        if (c["left"].get("detail") or {}).get("field") == f and objs[0]["shape"] == "field" and od.get("absent") \
                and od.get("field") == f:
            return f, c["right"]["detail"]["term"]
        return None

    def asked_terms(self, f: str | None) -> list[str]:
        """The Terms of the page naming a value a call carries as the input of field f to ask for something, which a
        supplied value of f excludes (Credential's Term supplied expiry instant: not blank and not no expiry)."""
        return [t for t, d in self.lx.terms.items() if f and (m := R.ASKED.match(d)) and m.group(1) == f
                and re.search(rf"\bDOES NOT EQUAL {re.escape(t)}\b", self.lx.terms.get(f"supplied {f}", ""))]

    def asked_eq(self, x: dict, term: str) -> dict:
        """The input x carries the Term's value: the runtime's spelling of it (rt.<term>, a runtime piece)."""
        return prim("equality.equal", x, project(self.rt_t, lower_camel(term), V("rt")))

    def field_arms(self, verb: str, objs: list[dict], label: str, env: dict) -> list[tuple] | None:
        """The optional fields an effect under a condition sets, each with its value (BLANK for none): `give the
        profile the trimmed user name`; `record the profile with no user name`; `clear the profile's user name`."""
        if verb in ("give", "replace") and len(objs) == 2 and objs[0]["shape"] == "field" \
                and not self.is_required(objs[0]["detail"]["field"]):
            return [(objs[0]["detail"]["field"], self.value(objs[1], label, env))]
        if verb == "record" and objs and objs[0]["shape"] == "lookup" and (objs[0].get("detail") or {}).get("new") \
                and len(objs) > 1 and all(o["shape"] == "field" and (o.get("detail") or {}).get("absent")
                                          and not self.is_required(o["detail"]["field"]) for o in objs[1:]):
            return [(o["detail"]["field"], BLANK) for o in objs[1:]]
        if verb == "clear" and len(objs) == 1 and objs[0]["shape"] == "field" \
                and not self.is_required(objs[0]["detail"]["field"]):
            return [(objs[0]["detail"]["field"], BLANK)]
        if verb == "record" and len(objs) == 1 and objs[0]["shape"] == "derived" and (objs[0].get("detail") or {}).get("by") == "derive" \
                and not self.is_required(objs[0]["detail"]["field"]):
            # `IF the credential type names a derivation function THEN an admitted register MUST record the verifier
            # derived from the credential material as the verifier` (Credential Operation 11, State 17, 18): a field given where the type names the function, and
            # none where it names none
            return [(objs[0]["detail"]["field"], self.value(objs[0], label, env))]
        if verb == "record" and len(objs) == 1 and objs[0]["shape"] in ("field", "input") and not env.get("addressed") \
                and objs[0]["detail"].get("field") in self.lx.fields and not self.is_required(objs[0]["detail"]["field"]):
            # `IF invitee reference DOES NOT EQUAL blank THEN an admitted initiate MUST record invitee reference`
            # (Invitation Operation 10): the optional field of the new record, from the input of its name
            return [(objs[0]["detail"]["field"], self.value(objs[0], label, env))]
        return None

    def excludes(self, a: dict, b: dict, label: str) -> bool:
        """Two conditions, each a conjunction, that no call meets both of: a conjunct of one is the other's negated, or
        they hold a value blank and the same value equal to a field the atom never gives a blank value (Profile
        Operation 12 against 13: the trimmed user name blank and equal to the held user name, which Operation 7 and
        11 give only where it is not blank)."""
        lits = self.leaves(a, label) + self.leaves(b, label)
        pol: dict[str, bool] = {}
        for k, p, _ in lits:
            if k in pol and pol[k] != p:
                return True
            pol[k] = p
        blank_of = {self.key_of(pos["left"]) for _, p, pos in lits if p and pos.get("cmp") == "Equals"
                    and (pos["right"].get("detail") or {}).get("constant") == "blank"}
        for _, p, pos in lits:
            if not (p and pos.get("cmp") == "Equals"):
                continue
            for x, y in ((pos["left"], pos["right"]), (pos["right"], pos["left"])):
                if y["shape"] == "field" and self.key_of(x) in blank_of and self.never_blank(y["detail"]["field"]):
                    return True
        return False

    def never_blank(self, fld: str) -> bool:
        """Every rule that gives the field a value does so only where that value is not blank."""
        gives = []
        for r in self.resolved.values():
            sh = r.get("shapes") or []
            ks = [x["shape"] for x in sh]
            if "effect" not in ks:
                continue
            i = ks.index("effect")
            if sh[i]["detail"].get("verb") in ("give", "replace") and len(sh) == i + 3 and sh[i + 1]["shape"] == "field" \
                    and sh[i + 1]["detail"].get("field") == fld:
                gives.append((r, sh[i + 2]))
        if not gives:
            return False
        for r, v in gives:
            if v["shape"] == "constant":
                return False
            want = self.key_of({"cmp": "Equals", "left": v, "right": {"shape": "constant", "detail": {"constant": "blank"}}})
            try:
                if not any(k == want and not p for k, p, _ in self.leaves(r.get("cond") or {"and": []}, r["label"])):
                    return False
            except NoForm:
                return False
        return True

    def is_negation_of(self, c: dict, split, env, label) -> bool:
        return self.same_term(self.cond(c, label, env), prim("logic.not", split[0]))

    @staticmethod
    def same_term(a: dict, b: dict) -> bool:
        return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)

    def module(self, names: list[str]) -> tuple[list[dict], dict]:
        types = self.runtime_types()
        n_rt = len(types)
        terms: list[dict] = []
        report: dict = {"lowered": {}, "stopped": {}}
        for n in names:
            try:
                d, labels, _ = self.lower_action(n)
                types += [x for x in d if "type" in x]
                terms += [x for x in d if "term" in x]
                report["lowered"][n] = labels
            except NoForm as e:
                report["stopped"][n] = {"label": e.label, "why": e.what}
        # a read answering in the order of an instant field (Permissions' Read, by grant instant: Execution Contract
        # Read 5) compares instants by rt.instantKey; a page with no other instant comparison declared none, and its
        # printed read named a runtime piece the runtime did not carry (unit `proof: generated checks for Permissions`)
        if '"fieldName": "instantKey"' in json.dumps(terms) and '"instantKey"' not in json.dumps(types[:n_rt]):
            self.instant_order = True
            types = self.runtime_types() + types[n_rt:]

        if self.date_range:
            terms.insert(0, self.date_range_def())

        def mod(name, deps, defs):
            return {"name": name,
                    "metadata": {"description": f"Generated from library/atoms/{self.page.name} by tools/grace/lower_actions.py",
                                 "comments": [], "seeAlso": [], "provisions": []},
                    "dependencies": [{"module": d} for d in deps], "definitions": defs}
        return [mod(self.seam, [self.ns], types), mod(self.svc, [self.ns, self.seam], terms)], report


def main(argv: list[str]) -> int:
    page, out = Path(argv[1]), Path(argv[2])
    p = subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(page)],
                       capture_output=True, text=True, check=True)
    lw = Lowering(page, json.loads(p.stdout))
    names = argv[3:] or list(lw.lx.actions)
    mods, report = lw.module(names)
    for m in mods:
        f = out / "grace" / f"{m['name'].split('.')[-1]}.json"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps(m, indent=2) + "\n", encoding="utf-8")
        print(f)
    for n, labels in report["lowered"].items():
        print(f"lowered {n}: {len(labels)} parts")
    for n, s in report["stopped"].items():
        print(f"stopped {n} at {s['label']}: {s['why']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
