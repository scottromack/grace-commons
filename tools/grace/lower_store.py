#!/usr/bin/env python3
"""Lower an atom's table and the read plan of each of its actions, from the atom, for the store contract (unit
`build: the store contract, two stores and the runner, Task on XTDB`, step 4; assets/design/database-layer.md).

    python3 tools/grace/lower_store.py library/atoms/task.idd demos/todo/task/gen/task_store.ts [Action ...]

Named actions plan those only, as lower_actions.py lowers those only (an atom built over sittings).

The table is the atom's record as lower_types.py lowers it (Execution Contract, Data layer contract): one table per
record type, one column per field and no other, the key field as the table's key. An owner's rows kept one per <noun>
(lower_types.per_rows: Event Log's next sequence number, one for each stream) are another table, keyed by the <noun>'s
field and named in `tables` by the tag the generated Write gives a row of it; a read of the Read's list of those rows
names that table. A field's kind is read from its
lowered type: text, an optional text (absent until its transition, so the column is nullable), or a member of a
union (the status column).

A read plan is read off the terms lower_actions.py lowers, never written: every `lists.find` or `lists.filter` whose
list is the records the transaction read (`read.<records>`) is one read the action makes of the database. Its
predicate is split at `logic.and` into conjuncts and at `logic.or` into arms; a conjunct `<field of the record>
EQUALS <value>` is a condition the store's read takes, where the value is an input of the call, a member of a union,
or a field of a record another read of the same call found (the read it depends on). A value the app supplies at the seam (`read.<supplied>`)
is a fourth, and a runtime piece the generated code applies to an input (`rt.normalizeEmail(email)`, bound by a
let: Profile's normalized email) a fifth, which the runner computes with the atom's runtime. Every other conjunct (a
normalized match, a window) is decided by the generated code over what the read answers, which is at least every
record that code can admit. A read whose arm carries no such condition, or whose value is none of the three, stops
the lowering: it would read the whole table, which only a rule answering EVERY record asks (Actor Identity's
Operation 27, whose filter lowers to the literal true: a set read with no condition).

A plan also lists, under `seam`, the values the app supplies at the seam that its action takes and no read's
condition names (Actor Identity's registry answer, credential and proof checks, revocation instant): the runner
hands them to the generated code by those names (runner.ts, Deps.seam).

A read whose one condition is the key field is a key read (`find` on the key): the store answers the record or
none, and the commit checks it is still that version, or still absent. Every other read is a set read: the store
answers every record matching, and the commit checks the set is still the set read (Execution Contract Database 2).

Writes the generated module as TypeScript: it is data, so it is printed here and not through Hydra. Never edited.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import lower_types as LT  # noqa: E402
from lower_actions import Lowering, NoForm  # noqa: E402


def snake(name: str) -> str:
    return "".join("_" + c.lower() if c.isupper() else c for c in name)


def unannotate(t):
    while isinstance(t, dict) and "annotated" in t:
        t = t["annotated"]["body"]
    return t


# ---- the table ---------------------------------------------------------------------------------------------
def columns(rec: dict, defs: dict, key: str) -> list[dict]:
    cols = []
    for f in rec["record"]:
        t = unannotate(f["type"])
        if t == {"literal": "string"}:
            kind = {"kind": "text"}
        elif isinstance(t, dict) and "optional" in t and unannotate(t["optional"]) == {"literal": "string"}:
            kind = {"kind": "optional"}
        elif t == {"literal": {"integer": "int32"}}:
            kind = {"kind": "int"}
        elif t == {"literal": "binary"}:
            kind = {"kind": "bytes"}
        elif isinstance(t, dict) and "list" in t and "variable" in unannotate(t["list"]) \
                and "record" in defs.get(unannotate(t["list"])["variable"], {}) \
                and all(unannotate(x["type"]) == {"literal": "string"} for x in defs[unannotate(t["list"])["variable"]]["record"]):
            # a list of records of text fields (Deletion Record's key values, each a key word and its value): one
            # column holding the list as its JSON text, the pairs in the call's order (store.ts, kind `pairs`)
            kind = {"kind": "pairs"}
        elif isinstance(t, dict) and "variable" in t and "union" in defs.get(t["variable"], {}):
            members = [m["name"] for m in defs[t["variable"]]["union"]]
            if any(m["type"] != "unit" for m in defs[t["variable"]]["union"]):
                raise NoForm(f["name"], "a union member carrying a value, which no column holds yet")
            kind = {"kind": "member", "members": members}
        else:
            raise NoForm(f["name"], f"a field of a type no column holds yet: {json.dumps(t)[:80]}")
        cols.append({"field": f["name"], "column": "_id" if f["name"] == key else snake(f["name"]), **kind})
    return cols


def table(page: Path, lw: Lowering) -> dict:
    mod = LT.lower(page)
    defs = {d["type"]["name"]: unannotate(d["type"]["body"]["body"]) for d in mod["definitions"] if "type" in d}
    # a key of several parts (Ordering's entry: list id and item id) is a list of fields; no column is `_id`, and
    # the store keeps the parts' key text there (store.ts keyOf)
    key = LT.lower_camel(lw.lx.fields[lw.key]) if lw.key else [LT.lower_camel(lw.lx.fields[k]) for k in lw.keys]
    cols = columns(defs[lw.rec_t], defs, key if isinstance(key, str) else None)
    records = LT.lower_camel(lw.lx.records)
    # the fields of the generated Read (lower_actions.py, runtime_types): what the runner hands each call
    read = {"now": "now", **({"allocated": "allocated" + LT.camel(lw.key)} if lw.key else {}), "records": records}
    if not lw.key and len(lw.keys) == 1 and lw.keys[0] in lw.seam_keys:
        # a key the seam computes (Invitation's token digest of the token it allocates): the runner hands the call the
        # digest beside the token (allocatedMore), both the host's for the call
        read = {"now": "now", "allocated": "allocated" + LT.camel(lw.keys[0]), "records": records}
    if lw.allocated_more:
        # a field the host allocates beside the key (Session's session id, Operation 62): each its own fresh value
        read["allocatedMore"] = ["allocated" + LT.camel(f) for f in lw.allocated_more]
    return {"name": snake(records), "record": lw.lx.record, "key": key, "columns": cols, "read": read}


def row_tables(page: Path, lw: Lowering) -> dict:
    """The tables of an owner's rows, one per <noun>, by the generated Write's tag for a row of each."""
    mod = LT.lower(page)
    defs = {d["type"]["name"]: unannotate(d["type"]["body"]["body"]) for d in mod["definitions"] if "type" in d}
    out = {}
    for (owner, noun), r in sorted(lw.rows.items()):
        key = LT.lower_camel(lw.lx.fields[noun])
        out[r["tag"]] = {"name": snake(r["records"]), "record": f"{owner} {noun}", "key": key,
                         "columns": columns(defs[r["type"]], defs, key), "read": {"records": r["records"]}}
    for o, r in sorted(lw.others.items()):
        # a record of its own beside the main one (Actor Identity's actor), keyed by its key field
        key = LT.lower_camel(lw.lx.fields[r["key"]])
        out[r["tag"]] = {"name": snake(r["records"]), "record": o, "key": key,
                         "columns": columns(defs[r["type"]], defs, key), "read": {"records": r["records"]}}
    return out


# ---- the read plans ------------------------------------------------------------------------------------------
def unapp(t: dict) -> tuple[dict, list[dict]]:
    """An application spine: the function and its arguments, in order."""
    args = []
    t = unannotate(t)
    while isinstance(t, dict) and "application" in t:
        args.insert(0, t["application"]["argument"])
        t = unannotate(t["application"]["function"])
    return t, args


def prim_name(f: dict) -> str | None:
    v = f.get("variable", "") if isinstance(f, dict) else ""
    return v[len("hydra.core.lib."):] if v.startswith("hydra.core.lib.") else None


class Plans:
    def __init__(self, lw: Lowering, tbl: dict, others: dict | None = None):
        self.lw, self.tbl = lw, tbl
        self.records = LT.lower_camel(lw.lx.records)
        self.fields = {c["field"] for c in tbl["columns"]}
        # a Read list of another table's rows -> (that table's tag, its row type)
        self.others = {lw.rows[k]["records"]: (lw.rows[k]["tag"], lw.rows[k]["type"]) for k in lw.rows
                       if lw.rows[k]["tag"] in (others or {})}
        self.others.update({r["records"]: (r["tag"], r["type"]) for r in lw.others.values() if r["tag"] in (others or {})})

    def list_of(self, t: dict) -> str | None:
        """The Read list a term reads (`read.<records>`), the atom's records or another table's rows."""
        f, args = unapp(t)
        if "project" in f and f["project"]["typeName"] == self.lw.read_t and args == [{"variable": "reads"}] \
                and (f["project"]["fieldName"] == self.records or f["project"]["fieldName"] in self.others):
            return f["project"]["fieldName"]
        return None

    def is_read_records(self, t: dict) -> bool:
        return self.list_of(t) is not None

    def plan(self, term: dict) -> dict:
        sig = term["signature"]["parameters"]
        inputs = [p["name"] for p in sig if p["name"] not in ("rt", "reads")]
        self.inputs, self.reads, self.bound = set(inputs), [], {}
        self.lets: dict[str, dict] = {}
        self.walk(term["body"], {})
        out = {"inputs": inputs, "reads": self.reads}
        # the values the app supplies at the seam that the action takes (Actor Identity's registry answer and checks):
        # the runner hands them in by these names (runner.ts, Deps.seam); plans() drops those a condition names
        seam = self.seam_fields(term["body"])
        if seam:
            out["seam"] = seam
        return out

    def seam_fields(self, body) -> list[str]:
        lw = self.lw
        names = {LT.lower_camel(t) for t in lw.supplied} | {LT.lower_camel(t) for t in lw.seam_sets} \
            | set(lw.seam_names.values())
        # the deployment's functions the host runs at the seam (Credential): the derived value, and the check function
        names |= {LT.lower_camel(f"derived {f}") if k == "derive" else LT.lower_camel(t)
                  for t, (k, f) in getattr(lw, "seam_fns", {}).items()}
        # whether a check function is declared for the call's credential type, and a derivation of an input the call
        # asks for only where a renewal test says so (Credential Operation 4, 95, 89)
        names |= {LT.lower_camel(f"{t} named") for t, (k, f) in getattr(lw, "seam_fns", {}).items() if k == "check"}
        names |= {LT.lower_camel(f"derived {f} from {inp}") for _, f, inp in lw.derives_from()}
        found: set[str] = set()

        def scan(x):
            if isinstance(x, dict):
                pr = x.get("project")
                if isinstance(pr, dict) and pr.get("typeName") == lw.read_t and pr.get("fieldName") in names:
                    found.add(pr["fieldName"])
                for v in x.values():
                    scan(v)
            elif isinstance(x, list):
                for v in x:
                    scan(v)
        scan(body)
        return sorted(found)

    def walk(self, t, scope: dict):
        """scope: a variable bound to the record a read found -> that read's name."""
        t = unannotate(t)
        if not isinstance(t, dict):
            return
        if "let" in t:
            for b in t["let"]["bindings"]:
                self.lets[b["name"]] = b["term"]
                r = self.read_of(b["term"], scope)
                if r:
                    self.bound[b["name"]] = r
            for b in t["let"]["bindings"]:
                self.walk(b["term"], scope)
            return self.walk(t["let"]["body"], scope)
        f, args = unapp(t)
        name = prim_name(f)
        if name in ("lists.find", "lists.filter") and len(args) == 2 and self.is_read_records(args[1]):
            self.read_of(t, scope)
            return self.walk(unannotate(args[0]).get("lambda", {}).get("body"), scope)
        if name == "lists.map" and len(args) == 2:
            src = self.bound.get(unannotate(args[1]).get("variable"))
            lam = unannotate(args[0]).get("lambda")
            self.walk(args[1], scope)
            if lam and src:
                return self.walk(lam["body"], {**scope, lam["parameter"]: src})
            return self.walk(args[0], scope)
        if name == "optionals.match" and len(args) == 3:
            m = unannotate(args[0])
            src = self.bound.get(m.get("variable")) or self.read_of(m, scope)
            lam = unannotate(args[2]).get("lambda")
            self.walk(args[0], scope)
            self.walk(args[1], scope)
            if lam:
                inner = dict(scope)
                if src:
                    inner[lam["parameter"]] = src
                return self.walk(lam["body"], inner)
            return self.walk(args[2], scope)
        if args:
            self.walk(f, scope)
            for a in args:
                self.walk(a, scope)
            return
        for k in ("lambda",):
            if k in t:
                return self.walk(t[k]["body"], scope)
        if "either" in t:
            return self.walk(next(iter(t["either"].values())), scope)
        if "record" in t:
            for fl in t["record"]["fields"]:
                self.walk(fl["term"], scope)
        if "list" in t:
            for x in t["list"]:
                self.walk(x, scope)

    def read_of(self, t: dict, scope: dict) -> str | None:
        """The read a `find`/`filter` over the records makes; registered once, its name answered."""
        f, args = unapp(t)
        if prim_name(f) not in ("lists.find", "lists.filter") or len(args) != 2 or not self.is_read_records(args[1]):
            return None
        lam = unannotate(args[0])["lambda"]
        p = lam["parameter"]
        lst = self.list_of(args[1])
        other = self.others.get(lst)
        self.row_t = other[1] if other else self.lw.rec_t
        key = self.others_key[other[0]] if other else self.tbl["key"]
        body = unannotate(lam["body"])
        if body == {"literal": {"boolean": True}} and prim_name(f) == "lists.filter":
            # `[Read] MUST answer EVERY attestation` (Actor Identity Operation 27, lower_actions.py): the rule asks for
            # the whole table, a set read with no condition (store.ts readSet with no Eq answers every record)
            arms = [[]]
        else:
            arms = [self.conjuncts(a, p, scope) for a in self.arms(lam["body"])]
            for arm in arms:
                if not arm:
                    raise NoForm(self.where, "a read of the records with no condition the store can take (a whole table)")
        out = []
        for arm in arms:
            arm = sorted(arm, key=lambda c: (c["field"], json.dumps(c["from"], sort_keys=True)))
            keys = key if isinstance(key, list) else [key]
            kind = "key" if sorted(c["field"] for c in arm) == sorted(keys) and prim_name(f) == "lists.find" else "set"
            read = {"kind": kind, "where": arm, **({"table": other[0]} if other else {})}
            deps = sorted({c["from"]["read"] for c in arm if "read" in c["from"]})
            if deps:
                read["after"] = deps
                each = [d for d in deps if next(r for r in self.reads if r["name"] == d)["kind"] == "set"]
                if len(each) > 1:
                    raise NoForm(self.where, "a read made for each record of two set reads")
                if each:
                    # inside `lists.map` over a set read's records (Ordering's Remove Item Everywhere closing each
                    # list a taken entry stood in): one set read for each record that read found
                    read["each"] = each[0]
            for r in self.reads:
                if {k: v for k, v in r.items() if k != "name"} == read:
                    out.append(r["name"])
                    break
            else:
                read = {"name": f"r{len(self.reads) + 1}", **read}
                self.reads.append(read)
                out.append(read["name"])
        return out[0] if len(out) == 1 else None

    def arms(self, t: dict) -> list[dict]:
        f, args = unapp(t)
        if prim_name(f) == "logic.or" and len(args) == 2:
            return self.arms(args[0]) + self.arms(args[1])
        return [t]

    def conjuncts(self, t: dict, p: str, scope: dict) -> list[dict]:
        f, args = unapp(t)
        n = prim_name(f)
        if n == "logic.and" and len(args) == 2:
            return self.conjuncts(args[0], p, scope) + self.conjuncts(args[1], p, scope)
        if n == "equality.equal" and len(args) == 2:
            for a, b in ((args[0], args[1]), (args[1], args[0])):
                fld = self.field_of(a, p)
                v = self.value_of(b, scope)
                if fld and v:
                    return [{"field": fld, "from": v}]
        return []  # a conjunct the generated code decides over what the read answers

    def field_of(self, t: dict, var: str) -> str | None:
        f, args = unapp(t)
        if "project" in f and f["project"]["typeName"] == getattr(self, "row_t", self.lw.rec_t) \
                and args == [{"variable": var}]:
            return f["project"]["fieldName"]
        return None

    def value_of(self, t: dict, scope: dict) -> dict | None:
        t = unannotate(t)
        if t.get("variable") in self.inputs:
            return {"input": t["variable"]}
        if t.get("variable") in self.lets:
            # a let the generated code binds to a runtime piece of an input (`normalizedEmail = rt.normalizeEmail(email)`,
            # Profile Operation 5, 18): the runner computes the same value with the atom's runtime
            f, args = unapp(unannotate(self.lets[t["variable"]]))
            a = [unannotate(x) for x in args]
            if "project" in f and f["project"]["typeName"] == self.lw.rt_t and len(a) == 2 \
                    and a[0] == {"variable": "rt"} and a[1].get("variable") in self.inputs:
                return {"rt": f["project"]["fieldName"], "input": a[1]["variable"]}
        if "inject" in t and t["inject"]["typeName"] == self.lw.state_t and t["inject"]["field"]["term"] == "unit":
            return {"member": t["inject"]["field"]["name"]}
        f, args = unapp(t)
        if "project" in f and f["project"]["typeName"] == self.lw.rec_t and len(args) == 1:
            v = unannotate(args[0]).get("variable")
            if v in scope:
                return {"read": scope[v], "field": f["project"]["fieldName"]}
        if "project" in f and f["project"]["typeName"] == self.lw.read_t and args == [{"variable": "reads"}] \
                and f["project"]["fieldName"] in {LT.lower_camel(t) for t in self.lw.supplied}:
            return {"seam": f["project"]["fieldName"]}  # a value the app supplies at the seam
        return None


def plans(lw: Lowering, tbl: dict, others: dict | None = None, names: list[str] | None = None) -> dict:
    mods, report = lw.module(names or list(lw.lx.actions))
    if report["stopped"]:
        raise NoForm(next(iter(report["stopped"])), "an action the lowering stopped on has no read plan")
    svc = next(m for m in mods if m["name"] == lw.svc)
    pl = Plans(lw, tbl, others)
    pl.others_key = {tag: t["key"] for tag, t in (others or {}).items()}
    out = {}
    for d in svc["definitions"]:
        name = d["term"]["name"].split(".")[-1]
        pl.where = name
        out[name] = pl.plan(d["term"])
    # a seam value some read's condition already names reaches the runner by that name (Event Log's supplied stream)
    taken = {c["from"]["seam"] for p in out.values() for r in p["reads"] for c in r["where"] if "seam" in c["from"]}
    for p in out.values():
        if "seam" in p:
            p["seam"] = [f for f in p["seam"] if f not in taken]
            if not p["seam"]:
                del p["seam"]
    return out


def emit(page: Path, tbl: dict, pls: dict, others: dict | None = None) -> str:
    j = lambda x: json.dumps(x, ensure_ascii=False)
    lines = ["// Note: this is an automatically generated file. Do not edit.",
             f"// Generated from library/atoms/{page.name} by tools/grace/lower_store.py: the atom's table (Execution",
             "// Contract, Data layer contract) and the read plan of each action, read off the lowered actions' terms.",
             "",
             'import type { Table, Plan } from "../../store/store.js";',
             "",
             f"export const table: Table & {{ read: {{ now: string; {'allocated: string; ' if 'allocated' in tbl['read'] else ''}"
             f"{'allocatedMore: string[]; ' if 'allocatedMore' in tbl['read'] else ''}records: string }} }} = {j(tbl)};",
             "",
             "export const plans: Record<string, Plan> = {"]
    for n, p in pls.items():
        lines.append(f"  {n}: {j(p)},")
    lines.append("};")
    if others:
        lines += ["", "// the atom's other tables, by the tag the generated Write gives a row of each (runner.ts, Atom.tables)",
                  f"export const tables: Record<string, Table & {{ read: {{ records: string }} }}> = {j(others)};"]
    return "\n".join(lines) + "\n"


def main(argv: list[str]) -> int:
    page, out, names = Path(argv[1]), Path(argv[2]), argv[3:]
    p = subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(page)],
                       capture_output=True, text=True, check=True)
    lw = Lowering(page, json.loads(p.stdout))
    try:
        tbl = table(page, lw)
        others = row_tables(page, lw)
        pls = plans(lw, tbl, others, names)
    except NoForm as e:
        print(f"stopped at {e.label}: {e.what}", file=sys.stderr)
        return 1
    out.write_text(emit(page, tbl, pls, others), encoding="utf-8")
    for n, pl in pls.items():
        print(f"{n}: " + "; ".join(f"{r['name']} {r['kind']} " + ", ".join(
            f"{c['field']}={list(c['from'].values())[0] if len(c['from']) == 1 else c['from']['rt'] + '(' + c['from']['input'] + ')' if 'rt' in c['from'] else c['from']['read'] + '.' + c['from']['field']}"
            for c in r["where"]) for r in pl["reads"]) if pl["reads"] else f"{n}: no read")
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
