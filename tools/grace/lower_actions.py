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
        self.bounds = [b.strip() for b in re.split(r",", re.sub(r"\(.*?\)", "", self.lx.terms.get("bounds", "")))
                       if b.strip() and b.strip() != "empty."]
        self.bounds = [b.rstrip(".").strip() for b in self.bounds]
        # the key: one field `<record> id` the host allocates (Task, List, Event Log), or a key of several parts each
        # an input of its name (Ordering's entry: list id and item id, Identity 2), which no host allocates
        self.key = next((f for f, p in self.lx.fields.items() if f == f"{self.lx.record} id"), None)
        self.keys = [self.key] if self.key else list(self.lx.keys)
        if not self.keys or any(k not in self.lx.fields for k in self.keys):
            raise NoForm(self.lx.record, f"no key field of the {self.lx.record} the lowering reads")
        # the values the app supplies at the seam (a Term `the <field> the app supplies at the seam`), by Read field
        self.supplied = {t: m.group(1) for t, d in self.lx.terms.items()
                         if (m := re.match(r"the ([a-z ]+?) the app supplies at the seam\b", d)) and m.group(1) in self.lx.fields}
        self.pretest = pretest
        self.run = self.read_run()
        # a structured input: one whose Term names its own entry and then the ranges it is made of (`Term query:
        # ... — a [Query]: a sequence number range, a wall-time range, ...`), no field of the record and no text
        # (Task's `— a [New Description]` names its entry and is text); the atom holds it opaque (the seam's <Name>
        # type) and the runtime reads it
        self.structured = {i: m.group(1) for a in self.lx.actions.values() for i in a.inputs
                           if i not in self.lx.fields and (m := re.search(
                               r"— an? \[([A-Z][A-Za-z ]*)\]: an? [a-z -]+ range\b", self.lx.terms.get(i, "")))}
        # an owner's rows, one per <noun> (lower_types.per_rows): (owner, noun) -> fields; their type, Read list, Write tag
        self.rows = {k: {"fields": fs, "type": f"{self.ns}.{camel(k[0])}{camel(k[1])}",
                         "tag": lower_camel(f"{k[0]} {k[1]}"), "records": lower_camel(f"{k[0]} {k[1]}") + "s"}
                     for k, fs in LT.per_rows(self.lx).items()}

    # ---- the shared pieces every action takes (Execution Contract's layer, built once) ----------------
    def runtime_types(self) -> list[dict]:
        rt = [("isBlank", fn(S, B), "GRACE-lang Term blank: absent, empty, or White_Space only"),
              ("isMalformed", fn(S, B), "Execution Contract Input 1: not well-formed text for its kind"),
              ("normalize", fn(S, S), f"the {self.lx.terms.get('description', 'description')[:0]}description policy "
                                     "(Term description): trim, then normal form C")]
        rt += [(lower_camel(b), I32, f"Term {b}") for b in self.bounds]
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
            rt.append((lower_camel(inp) + "Matches", fn(q, fn(V(self.rec_t), B)),
                       f"Term {inp}: whether {'an' if self.lx.record[0] in 'aeiou' else 'a'} {self.lx.record} matches "
                       f"the {inp} (each range holds both its ends, "
                       "Execution Contract Query 2)"))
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
        if any(self.input_type(i) == I32 for a in self.lx.actions.values() for i in a.inputs):
            # a whole-number input (Ordering's place): Execution Contract Input 1 by its declared type
            rt.append(("isMalformedInt", fn(I32, B), "Execution Contract Input 1, by the input's declared type: not a "
                                                     "whole number"))
        if any(re.match(r"\(now - the [a-z ]+\)", d) for d in self.lx.terms.values()):
            rt += [("instantKey", fn(S, S), "an instant as a key whose text order is time order (Execution Contract "
                                           "Logic confinement 10; PRECEDES)"),
                   ("instantMinus", fn(S, fn(S, S)), "an instant less a duration, the declared arithmetic (now - d)")]
        read = [("now", S, "Term now: the deployment's clock reading at the call, injected (Logic confinement 11)")]
        read += [("allocated" + camel(self.key), S, f"Identity 2: the {self.key} the host allocates at the seam")] \
            if self.key else []
        read += [(lower_camel(self.lx.records), {"list": V(self.rec_t)},
                 "the records the call addresses, read inside the transaction (Database 1, 2; Read 1)")]
        read += [(lower_camel(t), LT.field_type(self.lx, f), f"Term {t}: the {f} the app supplies at the seam")
                 for t, f in sorted(self.supplied.items())]
        read += [(r["records"], {"list": V(r["type"])}, f"the {k[0]} rows the call addresses, one per {k[1]}, read "
                  "inside the transaction (Database 1, 2; Read 1)") for k, r in sorted(self.rows.items())]

        def rec(name, fields, doc):
            return type_def(name, annotated({"record": [
                {"name": n, "type": annotated(t, d)} for n, t, d in fields]}, doc))
        write = type_def(self.write_t, annotated({"union": [
            {"name": "record", "type": V(self.rec_t)},
            {"name": "append", "type": V(f"{self.seam}.Event")},
            {"name": "takeOut", "type": S if self.key else V(self.rec_t)}] + [
            {"name": r["tag"], "type": V(r["type"])} for _, r in sorted(self.rows.items())]},
            "A write the runtime applies inside the call's transaction: a record stands as given, one journal "
            "record is appended through the atom's journal need, or the record with this key is taken out" +
            ("" if self.key else f" (a key of several parts, {' and '.join(self.keys)}: the record taken out, "
                                 "whose key the store reads from it)")))
        event = rec(f"{self.seam}.Event", [("action", S, "the action whose admitted call this is"),
                                          (lower_camel(self.lx.record), V(self.rec_t), "the record as the call leaves it")],
                    f"What the journal need is handed for one admitted call; the {self.lx.record} events record itself is "
                    "opaque (Shared vocabulary), so the journal's offer gives it its form")
        opaque = [type_def(f"{self.seam}.{camel(nm)}", annotated({"record": []},
                  f"Term {inp}: a [{nm}], opaque to the atom; its shape and its tests are the runtime's"))
                  for inp, nm in sorted(self.structured.items())]
        return opaque + [rec(self.rt_t, rt, "The shared runtime pieces, written once per target (lowering-task.md)"),
                rec(self.read_t, read, "What the transaction read and the host injected for one call"),
                event, write]

    def input_type(self, inp: str) -> dict:
        """An input's type: a field's declared type where it is bytes or an integer (lower_types.field_type), else
        text, as every input of Task's and List's."""
        if inp in self.structured:
            return V(f"{self.seam}.{camel(self.structured[inp])}")
        t = LT.field_type(self.lx, inp) if inp in self.lx.fields else S
        if inp not in self.lx.fields and (m := re.search(r"— an? \[([A-Z][A-Za-z ]*)\]\.?$", self.lx.terms.get(inp, ""))) \
                and m.group(1).lower() in self.lx.fields:
            # an input named for its job whose Term names a field's entry (Ordering's `Term destination: ... — a
            # [Place]`): the field's type
            t = LT.field_type(self.lx, m.group(1).lower())
        return t if t in (BIN, I32) else S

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

    def rejection_type(self, act: R.Action, members: list[str]) -> dict:
        return type_def(f"{self.seam}.{camel(act.name)}Rejection", annotated(
            {"union": [{"name": lower_camel(m), "type": "unit"} for m in members]},
            f"The refusals {act.name}'s guards answer, in its refuses line's order"))

    # ---- the run: a field whose values run from the first to the last with none missing -------------------------
    def read_run(self) -> dict | None:
        """`For each <x>, the atom MUST hold ONE <group record>, the <field>s running from the first <field> to the
        last with none missing` (Ordering 1): the <field> of the records one <group record> holds (Identity: the group
        record by its key) runs from the value Term first <field> gives (`the place 1`) up by one, none missing. Every
        write that changes which records a group holds, or the field of one of them, renumbers the group so the run
        holds, keeping the others' relative order (Ordering's Invariant 2.1, 2.2): one form, read once."""
        m = re.search(r"^(\w[\w ]*? \d+): For each \w+, the atom MUST hold ONE (\w+), the (\w+)s running from the first "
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
        if k == "input":
            return V(lower_camel(d["input"]))
        if k == "derived" and d.get("by") == "normalize":
            inner = self.value(d["of"], label, env)
            n = "normalized" + camel(d["of"]["detail"]["input"])
            env.setdefault("lets", {})[n] = app(project(self.rt_t, "normalize", V("rt")), inner)
            return V(n)
        if k == "constant" and d.get("constant") == "injected now":
            return project(self.read_t, "now", V("reads"))
        if k == "constant" and d.get("constant") == "allocated" and d.get("field") == self.key:
            # GRACE-lang Term effect verbs, give: a value the host allocates (the page's Identity rule allocating it)
            return project(self.read_t, "allocated" + camel(self.key), V("reads"))
        if k == "constant" and d.get("constant") == "supplied" and d.get("term") in self.supplied:
            # Execution Contract Logic confinement 3: the host injects the value the app supplies at the seam
            return project(self.read_t, lower_camel(d["term"]), V("reads"))
        if k == "field" and d.get("per") and "of" in d:
            return self.row_value(d, label, env)
        if k == "constant" and d.get("bound") in self.bounds:
            return project(self.rt_t, lower_camel(d["bound"]), V("rt"))
        if k == "derived" and d.get("term") and self.run and not d.get("by"):
            return self.run_value(d["term"], label, env)
        if k == "field" and d.get("which") == "addressed" and env.get("addressed"):
            return project(self.rec_t, lower_camel(self.lx.fields[d["field"]]), V(env["addressed"]))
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
            if c["cmp"].startswith("Not"):
                return prim("logic.not", self.cond({**c, "cmp": c["cmp"][3:]}, label, env))
            lt, rt = c["left"], c["right"]
            if lt["shape"] == "inputs" and (lt.get("detail") or {}).get("any"):
                # `IF a string input EXCEEDS the string cap` (Permissions String 6): the comparison holds of any one of
                # the action's string inputs, each compared on its own
                ins = [i for i in lt["detail"]["inputs"] if i in env.get("inputs", lt["detail"]["inputs"])]
                if not ins:
                    raise NoForm(label, "a string input: the action takes none of the rule's inputs")
                return self.cond({"or": [{**c, "left": {"shape": "input", "detail": {"input": i}}} for i in ins]},
                                 label, {**env, "inputs": env.get("inputs", ins)})
            if c["cmp"] == "Equals" and (rt.get("detail") or {}).get("constant") == "blank":
                return app(project(self.rt_t, "isBlank", V("rt")), self.value(lt, label, env))
            if c["cmp"] == "Equals" and rt["shape"] == "member" and self.lx.members.get((rt.get("detail") or {}).get("member")) == self.lx.state:
                return prim("equality.equal", self.value(lt, label, env), inject(self.state_t, rt["detail"]["member"]))
            if c["cmp"] == "Exceeds" and (rt.get("detail") or {}).get("bound"):
                ld = lt.get("detail") or {}
                if lt["shape"] == "input" and self.input_type(ld.get("input", "")) == BIN:
                    return prim("ordering.gt", app(project(self.rt_t, "byteLength", V("rt")), self.value(lt, label, env)),
                                self.value(rt, label, env))
                return prim("ordering.gt", prim("strings.length", self.value(lt, label, env)),
                            self.value(rt, label, env))
            if c["cmp"] == "In" and rt["shape"] == "derived" and (rt.get("detail") or {}).get("range") and self.run:
                # `IS IN the whole numbers from the first place to the last`: both ends inside
                rg, v = rt["detail"]["range"], self.value(lt, label, env)
                return prim("logic.and", prim("ordering.gte", v, self.run_value(rg["from"], label, env)),
                            prim("ordering.lte", v, self.run_value(rg["to"], label, env)))
            if c["cmp"] == "Equals" and rt["shape"] in ("field", "derived", "input") \
                    and lt["shape"] in ("field", "derived", "input"):
                return prim("equality.equal", self.value(lt, label, env), self.value(rt, label, env))
            raise NoForm(label, f"no comparison form for {c['cmp']} against {json.dumps(rt.get('detail'))[:60]}")
        if "pred" in c:
            return self.pred(c["pred"], label, env)
        raise NoForm(label, f"no condition form for {list(c)}")

    def pred(self, p: dict, label: str, env: dict) -> dict:
        d = p.get("detail") or {}
        if d.get("predicate") in ("malformed", "omitted"):
            of = d["of"]
            od = of.get("detail") or {}
            if od.get("constant") == "supplied" and d["predicate"] == "malformed":
                piece = "isMalformed" + camel(od["term"])
                if "malformed" not in self.lx.terms.get(od["term"], ""):
                    raise NoForm(label, f"Term {od['term']} does not say what makes it malformed")
            elif of["shape"] == "input" and od.get("input") in self.structured and d["predicate"] == "malformed":
                piece = "isMalformed" + camel(od["input"])
                if "malformed" not in self.lx.terms.get(od["input"], ""):
                    raise NoForm(label, f"Term {od['input']} does not say what makes it malformed")
            elif of["shape"] == "input" and self.input_type(od.get("input", "")) == BIN:
                piece = "isMalformedBytes" if d["predicate"] == "malformed" else "isOmittedBytes"
            elif of["shape"] == "input" and self.input_type(od.get("input", "")) == I32 and d["predicate"] == "malformed":
                piece = "isMalformedInt"
            elif d["predicate"] == "malformed":
                piece = "isMalformed"
            else:
                raise NoForm(label, f"`omitted` of {of.get('text')!r}, an input of no type the lowering tests")
            return app(project(self.rt_t, piece, V("rt")), self.value(of, label, env))
        if d.get("predicate") == "matches":
            found = self.match_lookup(d, label, env)
            t = prim("optionals.isGiven", V(found))
            # `no active grant matches the pair` (Permissions Operation 1): the lookup quantified none negates
            none = ((d.get("left") or {}).get("detail") or {}).get("quant") == "none"
            return prim("logic.not", t) if d.get("negated") != none else t
        if d.get("predicate") == "term":
            return self.term_pred(d, label, env)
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
        raise NoForm("?", f"no field for {base!r}")

    def term_set(self, term: str, of: dict, label: str) -> dict:
        """Term <set>: `of one <x>, the <records> that carry the <x>'s <field> and whose <field> EQUALS <member>`."""
        text = self.lx.terms.get(term, "")
        m = re.match(r"of one (\w[\w ]*?), the \w+ that carry the \1's ([\w ]+?) and whose ([\w ]+?) EQUALS (\w+)", text)
        if not m:
            raise NoForm(label, f"Term {term} is in no set form the lowering reads: {text[:80]!r}")
        _, carry, whose, member = m.groups()
        if carry not in self.lx.fields or whose not in self.lx.fields or member not in self.lx.members:
            raise NoForm(label, f"Term {term} names a field or member the lexicon lacks")
        t = "r"
        cond = prim("logic.and",
                    prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[carry]), V(t)), of),
                    prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[whose]), V(t)),
                         inject(self.state_t, member)))
        return prim("lists.filter", lam(t, V(self.rec_t), cond),
                    project(self.read_t, lower_camel(self.lx.records), V("reads")))

    def term_matches(self, a: dict, b: dict, label: str) -> dict:
        """Term matches: `the normalized form of the one EQUALS the normalized form of the other`."""
        text = self.lx.terms.get("matches", "")
        if "the normalized form of the one EQUALS the normalized form of the other" not in text:
            raise NoForm(label, "Term matches is in no form the lowering reads")
        norm = project(self.rt_t, "normalize", V("rt"))
        return prim("equality.equal", app(norm, a), app(norm, b))

    # ---- one action ------------------------------------------------------------------------------------
    def absence(self, c: dict, act: R.Action, label: str) -> str | None:
        """`no <record> EXISTS for the <key>`: the lookup by key (GRACE-lang's absence form, Fix 1). Answers the
        name the found record is bound to, the addressed record of every later phrase."""
        if "exists" not in c:
            return None
        rec, key = (c["exists"] + [None, None])[:2]
        kd = (key or {}).get("detail") or {}
        if not self.key and rec and rec["text"].startswith("no ") and kd.get("input") in self.keys \
                and (kd.get("in") or {}).get("field") in self.keys and {kd["input"], kd["in"]["field"]} == set(self.keys) \
                and all(k in act.inputs for k in self.keys):
            return lower_camel(self.lx.record)  # `the item in the sequence`: one key part, the other the sequence's
        if not (rec and key and rec["text"].startswith("no ") and (key.get("detail") or {}).get("input") == self.key
                and self.key in act.inputs):
            raise NoForm(label, f"an EXISTS clause in no absence form: {json.dumps(c)[:100]}")
        return lower_camel(self.lx.record)

    def lookup_by_key(self) -> dict:
        t = "r"
        eqs = [prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[k]), V(t)), V(lower_camel(k)))
               for k in self.keys]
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
            (where[k].get("detail") or {}).get("input") == k for k in self.keys)

    def answer_kind(self, act: R.Action) -> tuple[str, dict]:
        a = act.answers[0] if act.answers else None
        if a == self.key:
            return "key", S
        if self.run and a in self.lx.fields.values() and a != self.lx.state_proj:
            # `answers place`: a field of the record the call leaves (Ordering's Place Item and Move Item)
            ph = next(f for f, p in self.lx.fields.items() if p == a)
            return "field", LT.field_type(self.lx, ph)
        if a == self.lx.record and len(act.answers) == 2 \
                and self.lx.members.get(act.answers[1]) in (f"the {act.name} answer", f"{act.name} answer"):
            # `answers event | none`: the whole record, or a member carrying nothing (Event Log's Read Event)
            return "found", V(f"{self.seam}.{camel(act.name)}Answer")
        if a == self.lx.record:
            return "record", V(self.rec_t)
        if a == self.lx.records or a == f"every {self.lx.record}":
            # `answers grants`, or `answers every grant` (Permissions' Read)
            return "records", {"list": V(self.rec_t)}
        if a and self.lx.members.get(a) == f"{act.name} answer" or a == "ok":
            return "member", S
        if len(act.answers) > 1 and all(" " not in x and "(" not in x for x in act.answers) \
                and len({self.lx.members.get(x) for x in act.answers}) == 1 \
                and (self.lx.members.get(a) or "").endswith(f"{act.name} outcome"):
            # `answers permitted | denied` (Permissions' Permitted): members of the action's outcome, carrying nothing
            return "verdict", S
        m = re.match(r"^([a-z]+)\(([a-z_ ,]+)\)$", a or "")
        if m and len(act.answers) == 1 and self.lx.members.get(m.group(1)) == f"{act.name} answer" and self.run \
                and "," not in m.group(2) and m.group(2) in self.lx.fields.values():
            # `answers items(item_id)`: one field of each record the read admits, a list (Ordering's Read Order)
            ph = next(f for f, p in self.lx.fields.items() if p == m.group(2))
            return "field list", {"list": LT.field_type(self.lx, ph)}
        if m and len(act.answers) == 1 and self.lx.members.get(m.group(1)) == f"the {act.name} answer":
            # `answers appended(event_id, sequence_number)`: one member carrying fields of the record the call leaves
            return "carrying", V(f"{self.seam}.{camel(act.name)}Answer")
        if m and self.lx.members.get(m.group(1)) == f"the {act.name} answer":
            # `answers found(name, author) | none`: the record's named fields, or a member carrying nothing
            return "found", V(f"{self.seam}.{camel(act.name)}Answer")
        raise NoForm(act.name, f"an admitted answer of {a!r}, which the lowering does not build yet")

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
        return [type_def(car_t, annotated({"record": [{"name": lower_camel(self.lx.fields[f]), "type": LT.field_type(self.lx, f)}
                                                       for f in flds]}, f"Term {mem}")),
                type_def(ans_t, annotated({"union": [{"name": lower_camel(mem), "type": V(car_t)}]},
                                          f"What {act.name} answers: {act.answers[0]}"))]

    def lower_action(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        act = self.lx.actions[name]
        g = self.groups[name]
        if self.answer_kind(act)[0] == "records":
            return self.lower_query(name)
        if self.answer_kind(act)[0] == "found":
            return self.lower_found(name)
        if self.answer_kind(act)[0] == "field list":
            return self.lower_field_list(name)
        if self.answer_kind(act)[0] == "verdict":
            return self.lower_verdict(name)
        labels: list[str] = []
        for s in g["stopped"]:
            # a seam rule, `[A] MUST NOT take <input> from the business caller`, holds by the signature:
            # checked here at build time, and the function takes no such input
            m = re.search(rf"^{re.escape(s['label'])}: \[{re.escape(name)}\] MUST NOT take (?:a |an |the )?(.+?) "
                          r"from the business caller\.$", self.text, re.M)
            if m and m.group(1) not in act.inputs:
                labels.append(f"{s['label']} (seam: the signature takes no {m.group(1)})")
                continue
            raise NoForm(s["label"], f"resolve stopped: {s['phrase']!r}")
        env: dict = {"lets": {}, "inputs": act.inputs}
        rej_t = f"{self.seam}.{camel(act.name)}Rejection"
        out_t = f"{self.seam}.{camel(act.name)}Outcome"
        addressed = lower_camel(self.lx.record)
        kind, _ = self.answer_kind(act)

        # guards, in refuses-line order; an absence guard binds the addressed record
        steps: list[tuple] = []
        members: list[str] = []
        passed: list[tuple[dict, str]] = []  # the conditions every admitted call has been found not to meet
        bound = False
        for gd in g["guard"]:
            r = gd if gd.get("seam") else self.resolved[gd["label"]]
            if not r.get("cond"):
                raise NoForm(gd["label"], "a guard with no IF condition")
            m = act.refuses[gd["order"]]
            if m not in members:
                members.append(m)
            b = self.absence(r["cond"], act, gd["label"])
            if b:
                if bound:
                    raise NoForm(gd["label"], "a second absence guard")
                env["lets"]["lookup" + camel(self.lx.record)] = self.lookup_by_key()
                env["addressed"] = b
                steps.append(("bind", "lookup" + camel(self.lx.record), m, gd["label"], gd["order"]))
                bound = True
                labels.append(f"{gd['label']} (guard, {m}: the lookup by key)")
                continue
            c = self.cond(r["cond"], gd["label"], env)
            if not bound and self.mentions(c, addressed):
                raise NoForm(gd["label"], "a guard reads the addressed record before any guard looks it up")
            steps.append(("if", c, m, gd["label"], gd["order"]))
            passed.append((r["cond"], gd["label"]))
            labels.append(f"{gd['label']} (guard, {m})")
        # Within one refusal the guards answer the same member and write nothing, so their order is not
        # observable: a guard on the input as the call carries it goes before one on a value derived from it,
        # so no derived value (the normalized form) is computed from an input a guard refuses.
        lets0 = set(env["lets"]) - {"lookup" + camel(self.lx.record)}
        steps.sort(key=lambda st: (st[4], st[0] == "if" and any(self.mentions(st[1], n) for n in lets0),
                                   st[0] == "if" and self.counts_bytes(st[1])))
        facts, facts_by = self.guard_facts(passed, act.name)
        every = self.every_set(g, env)  # (field phrase, input, let name, label) of a take out over a set, or None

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
                        and d.get("predicate") == "exists" and d.get("negated") and d.get("record") == self.lx.record \
                        and self.is_key_where(d.get("where") or {}):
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
        for f in frames:
            fr = self.resolved[f["label"]]
            fsh_i = [s["shape"] for s in fr["shapes"]].index("effect")
            fsh, fobjs = fr["shapes"][fsh_i], fr["shapes"][fsh_i + 1:]
            verb = fsh["detail"]["verb"]
            if verb == "write" and not fr.get("cond"):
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
            if kind == "carrying" and len(objs) == 1 and objs[0]["shape"] == "field" \
                    and objs[0]["detail"]["field"] in self.carried(act)[1]:
                answered.add(objs[0]["detail"]["field"])
                labels.append(f"{a['label']} (answer: the {objs[0]['detail']['field']} of the record the call leaves)")
                continue
            if kind == "key" and len(objs) == 1 and objs[0]["shape"] == "field" \
                    and objs[0]["detail"]["field"] == self.key:
                labels.append(f"{a['label']} (answer: the {self.key} of the record the call leaves)")
                continue
            if kind == "field" and len(objs) == 1 and objs[0]["shape"] == "field" \
                    and objs[0]["detail"]["field"] == self.answer_field(act) and objs[0]["detail"].get("which") == "addressed":
                labels.append(f"{a['label']} (answer: the {objs[0]['detail']['field']} of the {self.lx.record} the call "
                              f"{'leaves' if objs[0]['detail'].get('new') else 'addresses or records'})")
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
            elif r.get("cond") and not per_set and not (split and self.is_negation_of(r["cond"], split, env, e["label"])):
                raise NoForm(e["label"], "an effect under a condition other than the split's other branch")
            lab = e["label"]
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
            elif verb in ("stamp", "give", "replace") and objs and objs[0]["shape"] == "field" and len(objs) == 2:
                fields[objs[0]["detail"]["field"]] = (self.value(objs[1], lab, env), lab)
            elif verb == "stand" and objs and objs[-1]["shape"] == "member":
                m = objs[-1]["detail"]["member"]
                fld = next(f for f, p in self.lx.fields.items() if p == self.lx.state_proj)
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
                labels.append(f"{lab} (effect, append: one per {self.lx.record} taken out; its IF holds exactly "
                              "when one is)")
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
            elif verb == "take out" and every and lab == every[3]:
                labels.append(f"{lab} (effect, take out: every {self.lx.record} carrying the {every[1]}, every state)")
                continue
            elif verb == "take out" and len(objs) == 1 and objs[0]["shape"] == "derived" and bound \
                    and (objs[0]["detail"] or {}).get("term") == self.lx.record:
                take_out.add("*")  # `take out the <record>`: the addressed record, whatever it holds
            elif verb == "take out" and len(objs) == 1 and objs[0]["shape"] == "lookup" and bound \
                    and (objs[0]["detail"] or {}).get("addressed") and (objs[0]["detail"] or {}).get("by") == self.keys:
                take_out.add("*")  # `take out the item's entry`: the addressed record, found by every key part
            elif verb == "take out" and len(objs) == 1 and objs[0]["shape"] == "lookup" and bound:
                st = ((objs[0]["detail"] or {}).get("filter") or {}).get("state")
                if st not in self.lx.members:
                    raise NoForm(lab, "a take out of records in no state the lexicon names")
                take_out.add(st)
            else:
                raise NoForm(lab, f"no effect form for {verb} {json.dumps([o['shape'] for o in objs])}")
            labels.append(f"{lab} (effect, {verb})")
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
        state_members = [m for m, of in self.lx.members.items() if of == self.lx.state]
        if creates or (fields and not bound):
            if not creates:
                raise NoForm(name, "effects on a record no rule records and no guard looks up")
            if self.key:
                fields.setdefault(self.key, (project(self.read_t, "allocated" + camel(self.key), V("reads")), "Identity 2"))
            rec_name = "new" + camel(self.lx.record)
            rec_fields = []
            for phrase, proj in self.lx.fields.items():
                if phrase in fields:
                    t = fields[phrase][0]
                    rec_fields.append((lower_camel(proj), t if self.is_required(phrase) else {"optional": t}))
                elif phrase in self.lx.field_of:
                    continue  # a field of another owner's row (lower_types.per_rows), no field of the record
                elif phrase in act.inputs:
                    # Execution Contract Input 4: an admitted call sets the field from the input of its name
                    rec_fields.append((lower_camel(proj), V(lower_camel(phrase)) if self.is_required(phrase)
                                       else {"optional": V(lower_camel(phrase))}))
                    labels.append(f"Execution Contract Input 4 ({phrase}: the input of its name)")
                elif self.is_required(phrase):
                    raise NoForm(name, f"no effect gives the required field {phrase!r}")
                else:
                    rec_fields.append((lower_camel(proj), {"optional": None}))
            lets_after.append((rec_name, record(self.rec_t, rec_fields)))
        elif fields:
            rec_name = "changed" + camel(self.lx.record)
            rec_fields = []
            for phrase, proj in self.lx.fields.items():
                if phrase in fields:
                    t = fields[phrase][0]
                    rec_fields.append((lower_camel(proj), BLANK if t is BLANK
                                       else t if self.is_required(phrase) else {"optional": t}))
                else:
                    rec_fields.append((lower_camel(proj), project(self.rec_t, lower_camel(proj), V(addressed))))
            lets_after.append((rec_name, record(self.rec_t, rec_fields)))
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
            writes_term = prim("lists.concat", prim("lists.map", lam(x, V(self.rec_t), {"list": per}), V(every[2])))
            if self.run:
                # each group a taken record stood in closes over the records the call leaves in it
                closed = prim("lists.concat", prim("lists.map", lam(x, V(self.rec_t), self.run_writes(
                    self.run_members(self.run_proj(self.run["key"], V(x)), {"list": V(every[2])}), "closed")), V(every[2])))
                writes_term = prim("lists.concat2", writes_term, closed)
                labels.append(f"{self.run['label']} (the run: each {self.run['group']} a taken {self.lx.record} stood in "
                              "closes, the others keep their order)")
            writes = []

        if kind == "key":
            if not creates:
                raise NoForm(name, "an answer of the key for no recorded record")
            ans = project(self.rec_t, lower_camel(self.lx.fields[self.key]), V(rec_name))
        elif kind == "carrying":
            if not creates:
                raise NoForm(name, "an answer carrying fields of no recorded record")
            mem, flds = self.carried(act)
            ans = inject(f"{self.seam}.{camel(act.name)}Answer", lower_camel(mem), record(
                f"{self.seam}.{camel(act.name)}{camel(mem)}",
                [(lower_camel(self.lx.fields[f]), project(self.rec_t, lower_camel(self.lx.fields[f]), V(rec_name)))
                 for f in flds]))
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
        if run_extra:
            wt = prim("lists.concat2", wt, run_extra)
        admitted = let(lets_after, right(record(out_t, [("answer", ans), ("writes", wt)])))
        labels.append(f"answer: {act.answers[0]} ({act.name}'s signature block)")

        final = admitted
        if split:
            c, sans, slabel, form = split
            bw = []
            if journal and journal_all:
                if not bound:
                    raise NoForm(journal, "a journal append in a split's branch with no addressed record")
                bw.append(inject(self.write_t, "append", record(f"{self.seam}.Event", [
                    ("action", {"literal": {"string": act.name}}), (addressed, V(addressed))])))
            for fl, verb in branch_frames:
                if verb == "write" and bw:
                    raise NoForm(fl, f"the frame says {slabel}'s branch writes nothing, and {journal} appends in it")
                labels.append(f"{fl} (frame: {slabel}'s branch writes " +
                              ("nothing)" if not bw else f"no record, only {journal}'s journal record)"))
            matched = right(record(out_t, [("answer", sans), ("writes", {"list": bw})]))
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

    # ---- a read of one record by its key: `answers found(<fields>) | none` -------------------------------------
    def lower_verdict(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """A read-only action answering one of its outcome's members, carrying nothing (`answers permitted | denied`,
        Permissions' Permitted): the answers under an IF condition first, in page order (String 7: denied for a pair
        over the cap); then the match over a Term (`an active grant matches the pair`): the member a rule answers ONLY
        IF a record matches (Operation 17) where one does, and the member a rule answers for a Term no record matches
        (Operation 18) where none does. The arms rule (Operation 16) is the answer's type."""
        act = self.lx.actions[name]
        g = self.groups[name]
        if g["guard"] or g["effect"] or g["stopped"]:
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

    def lower_found(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """A read-only action answering, where a record carries the key the call carries, that record's named
        fields (`found(name, author) | none`) or the whole record (`event | none`), and a member carrying nothing
        where none does: the lookup by key, matched both ways. A further field the found rule's condition names
        (Event Log's `a landed event of the supplied stream carries the event id`) is matched on the found record,
        so a record of another value answers the member carrying nothing as an absent one does."""
        act = self.lx.actions[name]
        g = self.groups[name]
        if g["guard"] or g["effect"] or g["stopped"]:
            raise NoForm(name, "a read by key with guards, effects or stopped rules")
        whole = act.answers[0] == self.lx.record
        if whole:
            found_m, flds = self.lx.record, None
        else:
            found_m, fl = re.match(r"^([a-z]+)\(([a-z ,]+)\)$", act.answers[0]).groups()
            flds = [f.strip() for f in fl.split(",")]
        none_m = act.answers[1] if len(act.answers) == 2 else None
        if none_m is None or self.lx.members.get(none_m) not in (f"the {act.name} answer", f"{act.name} answer") \
                or self.key not in act.inputs:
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

    # ---- a query: an action whose answer is records (`answers <records>`) ------------------------------------
    def lower_query(self, name: str) -> tuple[list[dict], list[str], list[dict]]:
        """A read-only action answering records: the answer is the read's records each of whose admitting rules
        holds (MUST answer), none an excluding rule holds of (MUST NOT answer, checked disjoint by form), in the
        order the page names (Execution Contract Read 5). A default the call takes binds first; an answer of no
        records under a call-level condition splits the call."""
        act = self.lx.actions[name]
        g = self.groups[name]
        if g["stopped"]:
            st = g["stopped"][0]
            raise NoForm(st["label"], f"resolve stopped: {st['phrase']!r}")
        if g["effect"]:
            raise NoForm(name, "a query with effects (no form written yet)")
        labels: list[str] = []
        env: dict = {"lets": {}, "elem": "t"}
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
        lets: list[tuple[str, dict]] = []
        # binds: `IF the call omits the optional X THEN [A] MUST take the X as the Y`
        for b in g["bind"]:
            r = self.resolved[b["label"]]
            bd = next(x for x in r["shapes"] if x["shape"] == "binding")["detail"]
            c = (r.get("cond") or {}).get("pred", {}).get("detail", {})
            if c.get("predicate") != "omitted" or c["of"]["detail"].get("input") != bd["input"]:
                raise NoForm(b["label"], "a take with no `the call omits` condition on its input")
            x = lower_camel(bd["input"])
            lets.append((x + "Taken", if_else(app(project(self.rt_t, "isBlank", V("rt")), V(x)),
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
            if not r.get("cond") and eff["modal"] == "Must" and objs \
                    and all(o["shape"] == "field" and (o.get("detail") or {}).get("record") == self.lx.record
                            and o["detail"].get("which") in ("a", "addressed") for o in objs) \
                    and (objs[0].get("detail") or {}).get("which") == "a":
                # `[A] MUST answer a grant's grant id, subject reference, ... AND revocation instant` (Permissions
                # Operation 27): each record answered with the fields named
                for o in objs:
                    covered.add(o["detail"]["field"])
                labels.append(f"{lab} (answer: each record whole)")
                continue
            if len(objs) == 1 and objs[0]["shape"] == "constant" and objs[0]["detail"].get("constant") == "empty" \
                    and not r.get("cond"):
                # `an empty sequence for a well-formed <input> matching nothing`: the filter answers none where no
                # record matches; the malformed input is the guards'
                empty_by_form.append(lab)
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
            conj = self.query_conj(r.get("cond"), lab, env)
            obj = objs[0] if objs else {}
            if obj.get("shape") == "lookup":
                conj += self.lookup_conj(obj["detail"], lab, env)
            elif otext != f"the {self.lx.record}" or not any(self.mentions(c, "t") for c in conj):
                raise NoForm(lab, f"an answered object {otext!r} the query does not read")
            (exclude if eff["modal"] == "MustNot" else admit).append((lab, conj))
        order = None
        if not admit:
            admit, exclude, order, covered = self.read_invariants(act, env, labels, exclude, covered)
        if covered != set(self.lx.fields) - set(self.lx.field_of):
            raise NoForm(name, f"the answer leaves out {sorted(set(self.lx.fields) - set(self.lx.field_of) - covered)}")
        if not admit:
            raise NoForm(name, "a query no rule admits a record to")
        keys = [{self.term_key(c) for c in conj} for _, conj in admit]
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
            fields_in_order = [order[0]]
            labels.append(f"{order[1]} (the order: {order[0]}, rising)")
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
                conj.append(app(project(self.rt_t, lower_camel(inp) + "Matches", V("rt")), V(lower_camel(inp)), V("t")))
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
            if d.get("predicate") == "exists" and not d.get("negated") and d.get("record") == self.lx.record:
                out = [self.state_is(d["state"])] if d.get("state") else []
                for fld, val in d["where"].items():
                    out.append(prim("equality.equal", project(self.rec_t, lower_camel(self.lx.fields[fld]), V("t")),
                                    self.value(val, label, env)))
                return out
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
        f = d.get("filter") or {}
        if set(f) - {"state", "carrying"} or d.get("quant") not in (None, "every"):
            raise NoForm(label, f"a lookup in no form the query reads: {json.dumps(d)[:80]}")
        out = [self.state_is(f["state"])] if f.get("state") else []
        if f.get("carrying"):
            v = f["carrying"]
            name = (v.get("detail") or {}).get("input")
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
            if inp not in self.lx.fields or mems != states or r.get("cond") or found:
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
                return let(pre, if_else(c, left(inject(rej_t, lower_camel(m))), build(i + 1)))
            _, var, m, _, _ = st
            pre = needs(V(var))
            return let(pre, prim("optionals.match", V(var), left(inject(rej_t, lower_camel(m))),
                                 lam(lower_camel(self.lx.record), V(self.rec_t), build(i + 1))))
        return build(0)

    def is_required(self, phrase: str) -> bool:
        return phrase in self.required() or self.lx.fields[phrase] == "state"

    def required(self) -> set[str]:
        from lower_types import required_fields
        return required_fields(R.above_status(self.page.read_text(encoding="utf-8")), self.lx.record)

    def is_negation_of(self, c: dict, split, env, label) -> bool:
        return self.same_term(self.cond(c, label, env), prim("logic.not", split[0]))

    @staticmethod
    def same_term(a: dict, b: dict) -> bool:
        return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)

    def module(self, names: list[str]) -> tuple[list[dict], dict]:
        types = self.runtime_types()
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
