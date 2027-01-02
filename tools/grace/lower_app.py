#!/usr/bin/env python3
"""Lower an app page's actions to their flows, as data (unit `build: the to-do app's actions, a first slice`, step 3).

    python3 tools/grace/lower_app.py library/apps/shared-todo/index.md demos/todo/app/gen/shared_todo_flow.ts [--built a,b,...]
    python3 tools/grace/lower_app.py library/apps/shared-todo/index.md --connector demos/todo/app/gen/shared_todo_connector.ts
    python3 tools/grace/lower_app.py library/apps/shared-todo/index.md --journals demos/todo/app/gen/shared_todo_journals.ts

`--owed` prints the calls the bonds owe after a call as data (owed_calls below): the on end calls, the follow-up calls
and the referential integrity checks of the keys a follow-up call takes, from the atoms' need and offer lines. The function
that makes them is one printed module, `grace.<slug>_owing`: `--step` prints it to gen/shared_todo_owing.ts and
`--step-rocq` to Rocq (owed_rows_module).
`--connector` prints the connector's tools from the page's Connector table instead (connector_tools below).
`--journals` prints the stream the page names for each journal need (journal_streams below): Event Log's streams.

Reads what tools/grace/resolve.py hands the build for an app page (run_app: the Actions table's rows, each row's atom
calls in the row's order; the gate rules; the checks; the answers) and prints one flow per action whose row calls only
built atoms (`--built`, the atoms with a generated demo under demos/todo/): its calls in order, whether it is called with
a session (the Actions section's sentence `Every action but <actions> is called with a session`, App answer 1), its gate
(the need line's entry for the action, bonds.md Term per-action field, or on a page that names its gates in rules the
App permission rule: the standing its scope names and the input the scope is formed of, or ungated), its confirm and
refuse-where checks, the call whose answer is the action's (App answer 3), its inputs (the Actions table's Inputs
column, in the order the call carries them) and, for a read, its join (which records, none outside them, their order and
what each carries: the forms `answer every`, `none outside`, `order` and `carry`; or one field of the record a
call answers and none where it answers none: the forms `answer a field` and `answer none where`). Nothing of Todo is written here.

It prints data, as lower_store.py does: the flow interpreter (demos/todo/app/app.ts) runs it through store/runner.ts's
runApp. What a row says only in prose, a call's arguments, is not here: the interpreter holds it, AI-built, each piece
counted in demos/todo/CORNERS.md; so is the evaluation of a read's join, whose choices (the records, the standing, the
order, the fields and Terms carried) come from here. An action left out is printed with the atoms it waits for.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent


def atoms_of(call: str) -> str:
    return re.match(r"^(.+?)'s? ", call).group(1)


def from_bonds(R, lx, name: str, text: str, read: dict) -> dict:
    """What a read's rules leave unsaid, from the bonds and the read's row (unit `app: Shared Todo's reads come from the
    bonds`, 2026-12-23): a read of one record answers the bonded atoms' own reads, joined on the key, in the atoms' own
    orders, and the app names only the fields its screen shows, in the row's `the answer carries` clause.
    - The read's records: the first call of the row whose atom answers its records and takes the read's key input, the
      key from the call and an optional input from the page's Term `the <input> the app passes to <Atom>'s <Action>`;
      joined on their key with the Read Order of the instance a Bond instance pairs on that key, whose sequence key a Bond
      instance pairs on the read's key; in that Read Order's order, each record with its place in it.
    - A read of one field: the one call, of the caller, its found arm's field the row names, or none where it answers none.
    - Over the records the read's rules answer: the fields of the record's own read, the Term shown name of a field the row
      names (`its <field> with the <field>'s shown name`), and the row's `the count of the <state> <records>`."""
    a = lx.actions[name]
    if any(R.writes_records(lx, c) for c in a.calls):
        return read
    row = a.row if isinstance(a.row, str) else ""
    label = f"the {name} row"
    bonds = re.findall(r"^Bond instance \d+: (.+?)'s? key offer of (.+?) MUST serve (.+?)'s key need (?:of \S+ )?that pairs "
                       r"(\w+)", text, re.M)

    def inputs_of(atom: str, act: str, given: dict) -> dict:
        out = dict(given)
        for p in lx.atoms[atom].actions[act].inputs:
            if p in out:
                continue
            t = next((t for t, d in lx.terms.items() if d.startswith(f"the {p} the app passes to {R.possessive(atom)} {act}")), None)
            if t is None:
                raise SystemExit(f"stop: {name}: {R.possessive(atom)} {act} takes {p}, which no Term of the page passes")
            out[p] = {"term": t, "definition": lx.terms[t]}
        return out

    keys = [i["name"] for i in a.inputs or []]
    # the records a grant names, where no rule of the read says them (unit `tooling: the tools read Permissions' Read of
    # a filter, and its designs land`, 2026-12-25, assets/design/shape/read.md, *Tools*): Shared Todo's read my lists,
    # whose App check 6 resolve.py no longer reads, since Permissions' Read answers the grants a filter matches and not
    # every grant. The row's `<Atom>'s <Action> of each <key> that an <state> <record> of the caller on a scope
    # `<standing>` names` reads the keys from the one read of a filter the row calls on the record's atom, the filter
    # naming the caller as the subject and the state (the atom's Term filter names both fields); the key is the scope with
    # the standing's suffix taken off (Term list scope); the records are those the key's call answers in the arm the row's
    # `the answer carries each <record> <Action> answers <arm>` names, and none outside them
    if "every" not in read:
        for c in a.calls:
            m = re.search(rf"{re.escape(R.possessive(c.atom))} {re.escape(c.action)} of each ([a-z ]+?) that an? "
                          r"([a-z-]+) ([a-z]+) of the caller on a scope `([^`]+)` names", row)
            if not m:
                continue
            key, state, grec, standing = m.groups()
            rec, act = lx.atoms[c.atom], lx.atoms[c.atom].actions[c.action]
            g = R.app_record(lx, grec)
            if key not in rec.fields or act.inputs != [key] or not g:
                raise SystemExit(f"stop: {name}: {R.possessive(c.atom)} {c.action} of each {key}: {key!r} is not the one "
                                 f"input of the call, or {grec!r} is no record of the app's atoms")
            ga, galx = g
            gread = [x for x in a.calls if x.atom == ga and galx.actions[x.action].inputs == ["filter"]]
            named = re.match(r"the selection .+? naming (.+?), any combination", galx.terms.get("filter", ""))
            fields = re.split(r", | and ", named.group(1)) if named else []
            subj = [f for f in galx.fields if "subject" in f]
            scope = [f for f in galx.fields if "scope" in f]
            if len(gread) != 1 or len(subj) != 1 or len(scope) != 1 or subj[0] not in fields or galx.state not in fields:
                raise SystemExit(f"stop: {name}: the row calls no one read of a filter of {ga} whose Term filter names "
                                 f"the subject and the {galx.state} ({[x.action for x in gread]}, {fields})")
            if galx.members.get(state) != galx.state or standing not in lx.scopes:
                raise SystemExit(f"stop: {name}: {state!r} is no {galx.state} of {ga}'s {grec}, or no Term of the page "
                                 f"writes the bytes of the scope {standing!r}")
            arm = re.search(rf"the answer carries each {rec.record} {re.escape(c.action)} answers ([a-z-]+)", row)
            if not arm or arm.group(1) not in [x.split("(")[0] for x in act.answers]:
                raise SystemExit(f"stop: {name}: the row names no arm of {R.possessive(c.atom)} {c.action} its answer "
                                 "carries")
            read["every"] = {"rule": label, "record": rec.record, "atom": c.atom, "where": [
                {"key": key, "projection": rec.fields[key],
                 "named by": {"atom": ga, "read": gread[0].action,
                              "filter": {subj[0]: "the caller", galx.state: state},
                              "record": grec,
                              "state": {"field": galx.state, "projection": galx.state_proj, "member": state},
                              "subject": {"field": subj[0], "projection": galx.fields[subj[0]], "is": "the caller"},
                              "scope": {"field": scope[0], "projection": galx.fields[scope[0]], "standing": standing,
                                        "bytes": lx.scopes[standing]}}},
                {"call": {"atom": c.atom, "action": c.action}, "of": key, "projection": rec.fields[key],
                 "answers": {"arm": arm.group(1)}}]}
            read.setdefault("none outside", {"rule": label, "of": label})
            # the order, where no rule of the read says it (unit `app: the designs' moves ruled yes`, 2026-12-25,
            # assets/design/shape/read.md C1): the row's `in the <Term>`, a Term of the page naming an order, as
            # read my lists' `in the caller's order of lists`
            if "order" not in read:
                o = next((t for t in re.findall(r"\bin the ([a-z' ]+? order of [a-z ]+?)(?=[,;( ]|$)", row)
                          if t in lx.terms), None)
                if o:
                    read["order"] = {"rule": label, "term": o}
            break
    if not read and len(keys) == 1:
        key = keys[0]
        src = next((c for c in a.calls if lx.atoms[c.atom].actions[c.action].answers == [lx.atoms[c.atom].records]
                    and key in lx.atoms[c.atom].actions[c.action].inputs), None)
        if src is None:
            return read
        rec = lx.atoms[src.atom]
        source = {"call": {"atom": src.atom, "action": src.action},
                  "inputs": inputs_of(src.atom, src.action, {key: {"from": "the call"}})}
        inst = next((x for o, k, x, p in bonds if o == src.atom and k == rec.key and p == "entries"
                     and any(x2 == x and k2 == key and p2 == "sequences" for _, k2, x2, p2 in bonds)), None)
        order = next((n for n, act in lx.atoms[inst].actions.items() if act.answers[:1] and act.answers[0].startswith("items(")),
                     None) if inst else None
        if order is None:
            return read
        seq = {"call": {"atom": inst, "action": order},
               "inputs": {lx.atoms[inst].actions[order].inputs[0]: {"from": "the call", "value": key}}}
        k = {"field": rec.key, "projection": rec.fields[rec.key]}
        read["every"] = {"rule": label, "record": rec.record, "atom": src.atom,
                         "where": [{"source": source}, {"key": rec.key, "projection": k["projection"], "in answer of": seq}]}
        read["none outside"] = {"rule": label, "of": label}
        read["order"] = {"rule": label, "answer of": seq, **k}
        if "place" in lx.atoms[inst].fields:
            read["carries"] = {"rule": label, "items": [{"field of the call": "place", "in": seq, "by": rec.key,
                                                         "projection": k["projection"]}]}
    elif not read and not keys and len(a.calls) == 1:
        c = a.calls[0]
        alx = lx.atoms[c.atom]
        act = alx.actions[c.action]
        f = next((f for f in alx.fields if f"the answer carries the {f} " in row), None)
        found = [x for x in act.answers if f and x.split("(")[0] != "none" and alx.fields[f] in x]
        if f is None or len(found) != 1 or "none" not in act.answers or act.inputs != ["actor id"]:
            return read
        call = {"call": {"atom": c.atom, "action": c.action}, "inputs": {"actor id": {"from": "the caller"}}}
        read["field"] = {"rule": label, **call, "arm": found[0].split("(")[0], "record": alx.record, "field": f,
                         "projection": alx.fields[f]}
        read["none where"] = {"rule": label, **call, "answers": {"arm": "none"}}
    elif "every" in read and "carries" not in read:
        rec = lx.atoms[read["every"]["atom"]]
        own = next((c for c in a.calls if c.atom == read["every"]["atom"]), None)
        if own is None:
            return read
        arm = next((x for x in lx.atoms[own.atom].actions[own.action].answers if x.startswith("found(")), "")
        items = [{"field": rec.key, "projection": rec.fields[rec.key]}]
        items += [{"field": f, "projection": p} for f, p in rec.fields.items()
                  if f != rec.key and p in arm[len("found("):-1].split(", ")]
        for f in [i["field"] for i in items]:
            if f"its {f} with the {f}'s shown name" in row:
                items.append({"term": "shown name", "of field": f, "projection": rec.fields[f],
                              "calls": R.term_calls(lx, "shown name"),
                              # where the field's record is an agent, its own name and its keeper's shown name beside it,
                              # each an item of its own (Term shown name)
                              **({"agent parts": True} if f"its {f} with the {f}'s shown name and, where the {f} is an agent, its "
                                 "own name and its keeper's shown name, each as an item of its own" in row else {})})
        # the mark `author` where the caller is its author (Term author of the list): an active grant of the caller on the
        # scope `author` of the record's key, read from the grants the row's Read already answers
        if "the mark `author` where the caller is its author" in row and "author" in lx.scopes:
            items.append({"mark": "author", "standing": "author", "bytes": lx.scopes["author"], "of field": rec.key,
                          "of projection": rec.fields[rec.key], "projection": "author_mark"})
        if (m := re.search(r"the count of the ([a-z]+) ([a-z]+)\b", row)):
            state, recs = m.groups()
            cnt = next((c for c in a.calls if lx.atoms[c.atom].records == recs
                        and lx.atoms[c.atom].actions[c.action].answers == [recs]), None)
            calx = lx.atoms[cnt.atom] if cnt else None
            if calx and calx.members.get(state) == calx.state:
                kin = next(i for i in calx.actions[cnt.action].inputs if i == rec.key)
                items.append({"count of": calx.record, "state": state, "state field": calx.state_proj,
                              "in": {"call": {"atom": cnt.atom, "action": cnt.action},
                                     "inputs": inputs_of(cnt.atom, cnt.action, {kin: {"from": "the record", "record": rec.record,
                                                                                      "field": rec.key}})},
                              "projection": f"{state}_{calx.record}_count"})
        read["carries"] = {"rule": label, "items": items}
    return read


def camel(p: str) -> str:
    return re.sub(r"[_ -](.)", lambda m: m.group(1).upper(), p)


def served_needs(page: Path) -> tuple[dict, object, list]:
    """The needs the page's offers serve, as derive_bonds.py pairs them: each (need, offer, the bond line that pairs
    them where the page writes one), an exact need by its one offer and an ambiguous one by the offer its bond instance
    names (Bonds Bond 7). owed_calls and the step's key checks (key_check, row_key_checks) read them from here alone.
    Answers the derivation, the page's lexicon and the pairs."""
    sys.path.insert(0, str(HERE))
    import derive_bonds as D
    import resolve as R
    derived = D.derive(page)
    compared = D.compare(derived, page)
    lx = R.build_app_lexicon(page)
    picked: dict[int, tuple[list, str]] = {}
    for r in compared["rows"]:
        if r["need"] is not None and r["sort"] != "missed":
            pb = r["page"]
            picked[id(r["need"])] = ([o for o in r["need"]["offers"] if o["instance"] == pb["offer atom"]
                                      and (pb["offer key"] is None or o["fields"].get("key") == pb["offer key"])],
                                     pb["source"])
    served = []   # (need, offer, the bond line that pairs them where the page writes one)
    for n in derived["needs"]:
        if n["sort"] == "exact":
            served += [(n, o, "") for o in n["offers"]]
        elif n["sort"] == "ambiguous" and id(n) in picked:
            served += [(n, o, picked[id(n)][1]) for o in picked[id(n)][0]]
    return derived, lx, served


def need_bond(n: dict, rule: str, inst: str) -> str:
    """The bond that owes a call: the need line, the rule of Bonds, and the bond instance that pairs it, if any."""
    import derive_bonds as D
    return f"{D.describe(n['line'], n['atom'])}, Bonds {rule}" + (f", {inst}" if inst else "")


def key_check(lx, n: dict, o: dict, inst: str) -> dict | str:
    """The referential integrity check a key need the offer serves owes for one foreign key value (Bonds Key 22): the
    offering atom's existence check, the one read its key offer names under calls (Key 26, Term existence check), and,
    where that read takes a filter, the field of the offering atom's records the filter names the key by. What the
    offer does not say is answered as a line of `left` (a str)."""
    import derive_bonds as D
    key = o["fields"].get("key")
    read = sorted(o["fields"].get("calls") or [])
    if not read:
        return f"{D.possessive(o['instance'])} key offer of {key} names no existence check"
    ins = lx.atoms[o["instance"]].actions[read[0]].inputs
    k = {"atom": o["instance"], "action": read[0], "bond": need_bond(n, "Key 22", inst)}
    if ins == ["filter"]:
        k["filter"] = camel(lx.atoms[o["instance"]].fields[key])
    elif ins != [key]:
        return f"{D.possessive(o['instance'])} {read[0]} takes {', '.join(ins)}, not the {key}"
    return k


def owed_calls(page: Path) -> tuple[dict, dict, list[str]]:
    """The calls the bonds owe after a call (Bonds Term owed call), from the atoms' need and offer lines and the page's
    bond instances, as derive_bonds.py pairs them, and nothing else of the page but the Actions table's values of
    Follow-up 8 (unit `build: Shared Todo's owed calls are printed from the bond lines`, step 1 of the join's design).
    - ends: for each `<instance> <action>` an offer names under ends, where the deleted parent keys are (the action's
      input of the offer's key, or its answer where it answers the keys) and the on end calls of each need the offer
      serves that names an on end action, in the order the page lists the atom instances (Key 3, Bond 28).
    - follows: for each `<instance> <action>` a follow-up offer names under after, the answer it names under answering,
      the fields of that answer by place, and each need's runs call: the referential integrity checks of the keys it
      takes (Key 22, through the `calls` read of the offer that serves the runs atom's key need on that key), and the
      values the runs action takes beside them, as each app action's row names them (Follow-up 8).
    What the bond lines do not say is a line of `left`, and is not printed."""
    sys.path.insert(0, str(HERE))
    import derive_bonds as D
    derived, lx, served = served_needs(page)
    order = [n for n, _ in derived["atoms"]]
    left: list[str] = []

    def bond(n: dict, rule: str, inst: str) -> str:
        return need_bond(n, rule, inst)

    ends: dict[str, dict] = {}
    for n, o, inst in served:
        if n["line"]["kind"] != "key" or not o["fields"].get("ends") or not n["line"]["fields"].get("on end"):
            continue
        key = o["fields"]["key"]
        for act in sorted(o["fields"]["ends"]):
            a = lx.atoms[o["instance"]].actions.get(act)
            if a is None:
                left.append(f"{D.possessive(o['instance'])} offer names {act} under ends, an action its page has not")
                continue
            if key in a.inputs:
                where = {"input": a.inputs.index(key)}
            elif a.answers == [f"{key}s"]:
                where = {"answer": True}
            else:
                left.append(f"{D.possessive(o['instance'])} {act} ends {key}s, and neither takes one nor answers them")
                continue
            e = ends.setdefault(f"{o['instance']} {act}", {"key": where, "instance": o["instance"], "action": act, "calls": []})
            for on_end in sorted(n["line"]["fields"]["on end"]):
                e["calls"].append({"atom": n["atom"], "action": on_end, "bond": bond(n, "Key 3", inst)})
    for e in ends.values():
        e["calls"].sort(key=lambda c: order.index(c["atom"]))

    import kitchen_sink
    deployed = kitchen_sink.deployment_actions(page, lx)     # the page's deployment actions, read as kitchen_sink.py does
    follows: dict[str, list] = {}
    for n, o, inst in served:
        if n["line"]["kind"] != "follow-up":
            continue
        f, nf = o["fields"], n["line"]["fields"]
        runs = sorted(nf["runs"])[0]
        takes = list(nf.get("takes") or [])
        r_inputs = lx.atoms[n["atom"]].actions[runs].inputs
        for after in sorted(f["after"]):
            answers = lx.atoms[o["instance"]].actions[after].answers
            arm = next((x for x in answers if x.split("(")[0] in f["answering"]), None)
            if arm is None or "(" not in arm:
                left.append(f"{D.possessive(o['instance'])} {after} answers no {', '.join(sorted(f['answering']))} that "
                            "carries values")
                continue
            fields = [camel(x.strip()) for x in arm[arm.index("(") + 1:-1].split(",")]
            checks = []
            for place, word in enumerate(takes):
                for n2, o2, inst2 in served:
                    if (n2["atom"] != n["atom"] or n2["line"]["kind"] != "key"
                            or n2["line"]["fields"].get("key") != word):
                        continue
                    got = key_check(lx, n2, o2, inst2)
                    if isinstance(got, str):
                        left.append(got)
                        continue
                    k = {"atom": got["atom"], "action": got["action"], "place": place, "bond": got["bond"]}
                    if "filter" in got:
                        k["filter"] = got["filter"]
                    if k not in checks:
                        checks.append(k)
            rest = r_inputs[len(takes):]
            supplied = {}
            for name, act in [*lx.actions.items(), *deployed]:
                if not any(c.atom == o["instance"] and c.action == after for c in act.calls):
                    continue
                row = act.row if isinstance(act.row, str) else ""
                if getattr(act, "deployment", False):
                    # a deployment action's rule (Bonds Term deployment action) names the values of `the follow-up call
                    # that <Action> owes` in its own words, the rule standing for its row (Follow-up 8)
                    said = row if re.search(rf"\bthe follow-up call that {after} owes\b", row) else ""
                else:
                    said = " ".join(re.findall(rf"{re.escape(D.possessive(n['atom']))} {runs} follow(?:s|ing)\b([^;()]*)",
                                               row))
                vals = []
                for inp in rest:
                    # `ref` read as `reference` too (`the issued by reference`, an input `issued by ref`)
                    words = r"[ _]".join(map(re.escape, inp.split())) + (r"(?:erence)?" if inp.endswith(" ref") else "")
                    m = re.search(rf"`([^`]*)` as (?:its|the) {words}\b", said)
                    if m:
                        vals.append(m.group(1))
                    elif re.search(rf"\bno {words}\b", said):
                        vals.append(None)
                    else:
                        left.append(f"the {name} row names no value of {D.possessive(n['atom'])} {runs}'s {inp} "
                                    "(Bonds Follow-up 8)")
                        break
                else:
                    supplied[name] = vals
            follows.setdefault(f"{o['instance']} {after}", []).append(
                {"answering": camel(arm.split("(")[0]), "takes": fields[:len(takes)], "checks": checks,
                 "instance": o["instance"], "after": after,
                 "atom": n["atom"], "action": runs, "supplied": supplied, "bond": bond(n, "Follow-up 1", inst)})
    for fs in follows.values():
        fs.sort(key=lambda c: order.index(c["atom"]))
    return ends, follows, left


def refuse_seen_owing(name: str, moves: list, ends: dict, follows: dict) -> None:
    """Stop at a call whose refusal the action reads as its answer (`see`: answersRefusal true) and that a bond line has owe a
    call (unit `proof: every call a bond owes is made once, and no other`, step 3). The runner owes a call after an answer and
    never after a refusal read as one, so Follow-up 1 and Key 3 would be broken by that call with no word said. The stop names the
    action and the bond line."""
    import resolve as R
    for mv in moves:
        if mv.get("kind") != "call" or not mv.get("see"):
            continue
        key = f"{mv['atom']} {mv['action']}"
        lines = [f"{c['atom']}'s {c['action']} after it, {c['bond']}" for c in ends.get(key, {}).get("calls", [])] \
            + [f"{f['atom']}'s {f['action']} after it, {f['bond']}" for f in follows.get(key, [])]
        if lines:
            raise SystemExit(f"stop: {name}: {R.possessive(mv['atom'])} {mv['action']} is made reading its refusal as its answer "
                             f"(App answer 1), and a bond line has it owe a call: {'; '.join(lines)}")


def print_owed(page: Path, out: Path) -> int:
    ends, follows, left = owed_calls(page)
    rel = str(page.relative_to(ROOT) if page.is_absolute() else page)
    src = (f"// Generated from {rel} and the need and offer lines of its atoms by tools/grace/lower_app.py --owed; never "
           "edited.\n// The calls the bonds owe after a call (Bonds Term owed call): the on end calls (Key 3), the "
           "follow-up calls (Follow-up 1)\n// and the referential integrity checks of the keys a follow-up call takes "
           "(Key 22), as data, each naming the bond it keeps. The function that makes them is gen/shared_todo_owing.ts, "
           "printed by --step.\n"
           f"/** Each action an offer names under ends: where its deleted parent keys are, and the on end calls owed. */\n"
           f"export const ends = {json.dumps(ends, indent=1)} as const;\n"
           f"/** Each action a follow-up offer names under after: the follow-up calls owed where it answers what the offer"
           f" names. */\nexport const follows = {json.dumps(follows, indent=1)} as const;\n"
           f"/** What the bond lines do not say, and is not printed. */\nexport const left = {json.dumps(left)} as const;\n")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(src, encoding="utf-8")
    print(f"{out}: {sum(len(e['calls']) for e in ends.values())} on end calls of {len(ends)} ending actions, "
          f"{sum(len(f) for f in follows.values())} follow-up calls of {len(follows)} followed actions, "
          f"{sum(len(c['checks']) for f in follows.values() for c in f)} checks; {len(left)} left")
    for k, e in ends.items():
        print(f"  {k} ends: " + ", ".join(f"{c['atom']} {c['action']}" for c in e["calls"]))
    for k, fs in follows.items():
        for f in fs:
            print(f"  {k} {f['answering']}: " + ", ".join(f"{c['atom']} {c['action']}" for c in f["checks"])
                  + f"; {f['atom']} {f['action']} (rows naming its values: {len(f['supplied'])})")
    for x in left:
        print(f"  left: {x}")
    return 0


# ---------------------------------------------------------------------------------------------------------------------
# `--step`: one pure function per app action (the council's assets/design/shape/join.md, design item 1; unit `build:
# Shared Todo's steps are printed from its rows`), written as a Hydra module in lower_actions.py's form and printed by
# Hydra's TypeScript coder, as an atom's actions are. The function takes the call's inputs, its session, the values the host
# draws at the seam (`injected`: a link token, a key token, each by its own name, opaque to the step) and the answers
# of the calls made so far, and answers what comes next: a call, a refusal or the action's answer. A value an atom's call
# takes or answers is opaque to the app (the seam's Value), read through the shared runtime pieces, written once per
# target as an atom's runtime is. What a form cannot print is a line of `left`, with the rule or the page line it
# stops at, and the action is not printed: app.ts runs it as before.

class Unprinted(Exception):
    pass


def draws_of(text: str) -> list[str]:
    """The values the host draws at the seam, each by its own name (unit `build: the join prints a value the host
    draws`; App permission 13, 29, 44): the page's rules `The host MUST draw EVERY link token ...`, `The host MUST supply
    EVERY token material of an invitation ...` and `The host MUST draw EVERY key token ...`, a drawn value being the
    token the rule names (`token material of an invitation` is the invitation token, Invitation Identity 2). A step
    reads one as the value `injected` holds under that name; it is opaque to the step."""
    names: list[str] = []
    for m in re.finditer(r"^App permission \d+: The host MUST (?:draw|supply) EVERY (?:([a-z]+ token)\b|token material "
                         r"of an ([a-z]+)\b)", text, re.M):
        n = m.group(1) or f"{m.group(2)} token"
        if n not in names:
            names.append(n)
    return names


def step_lexicon(page: Path) -> dict:
    """What every action's step reads of the page, once."""
    sys.path.insert(0, str(HERE))
    import resolve as R
    import derive_bonds as D
    text = page.read_text(encoding="utf-8")
    lx = R.build_app_lexicon(page)
    lx.draws = draws_of(text)
    rules = dict(re.findall(r"^((?:App (?:permission|check|answer)|Bond instance) \d+): (.*)$", text, re.M))
    m = re.search(r"^Term human actions: (.+?): the actions that are a person's alone", text, re.M)
    humans = set(R.name_list(m.group(1).replace(",", " ,").split(), lx.actions) or []) if m else None
    agents = set(lx.actions) - humans if m else None      # every action but the human actions, who I act for among them
    ri = bool(re.search(r"no referential integrity check but those of App check 1, Bonds Key 21, Key 24", text))
    insts = re.findall(r"^Bond instance \d+: (.+?)'s? key offer of (.+?) MUST serve (.+?)'s key need (?:of \S+ )?that "
                       r"pairs (.+?) \(", text, re.M)
    inst_labels = {m.group(2, 3, 4): m.group(1) for m in re.finditer(
        r"^(Bond instance \d+): (.+?)'s? key offer of (.+?) MUST serve (.+?)'s key need (?:of \S+ )?that pairs", text, re.M)}
    needs = {}   # an atom instance's key needs: records -> the key word of its need line
    for inst, alx in lx.atoms.items():
        for k, recs in re.findall(r"^Term need key: key ([a-z ]+); pairs ([a-z ]+)[;.]", alx.text, re.M):
            needs.setdefault(inst, {})[recs] = k
    res = json.loads(subprocess.run([sys.executable, str(HERE / "resolve.py"), str(page), "--json"], capture_output=True,
                                    text=True, check=True).stdout)["rules"]
    _, follows, _ = owed_calls(page)
    _, _, served = served_needs(page)
    return {"R": R, "D": D, "text": text, "lx": lx, "rules": rules, "agents": agents, "humans": humans, "ri": ri, "insts": insts,
            "inst_labels": inst_labels,
            "follows": follows, "served": served,
            "needs": needs, "verdicts": {r["label"]: r.get("verdict") for r in res},
            "forms": {r["label"]: r.get("form") for r in res}}


BRANCH_ARM = re.compile(r"(?:an? |the )?([a-z][a-z-]*)")
BRANCH_LIST = re.compile(r"(an? [a-z]+ of one or more [a-z]+(?: [a-z]+)?)")


def branch_word(words: str, denied: bool) -> str | None:
    """What a row's `where <call> answers <words>,` says, as resolve.py keeps it in the call's `when`: the arm (`an
    assignment`: assignment), the arm denied (`not permitted`), or a list holding one (`holds a tally of one or more
    reaction names`); None for words that are none of these."""
    if m := re.fullmatch(r"an? [a-z]+ of the ([a-z ]+? (?:ai|human))", words):      # a field of the answer (App check 74)
        return f"of the {m.group(1)}"
    if m := BRANCH_LIST.fullmatch(words):
        w = f"holds {m.group(1)}"
    elif m := BRANCH_ARM.fullmatch(words):
        w = m.group(1)
    else:
        return None
    return f"not {w}" if denied else w


def branch_test(lx, name: str, call: dict, word: str) -> object:
    """The arm a call is made under: `where it answers <word>,` read against the signature of the call it names, never
    against the word's own look. An arm of the call's answers stands as it is (a refusal it lists is read apart), the arm
    denied is ("not", arm), a list that holds one is ("holds one",) and must be what the call answers (`a tally of one or
    more reaction names`: Count answers `tallies(reaction_name, tally)`; `a list of one or more grants`: Read answers `the
    matching grants`), by the names it counts. A word that is no arm and no such list fails the
    print, naming the row and the word."""
    act = lx.atoms[call["atom"]].actions[call["action"]]
    arms = [re.match(r"[a-z][a-z-]*", x).group(0) for x in act.answers]
    if m_ := re.fullmatch(r"of the actor type (ai|human)", word):      # a field of the actor the call answers (App check 74)
        if (call["atom"], call["action"]) != ("Actor Identity", "Read Actor") or act.answers != ["actor"] \
                or "actor type" not in lx.atoms[call["atom"]].fields:
            raise Unprinted(f"the {name} row: `where it answers an actor of the actor type {m_.group(1)},`: "
                            f"{call['atom']}'s {call['action']} answers no actor type")
        return ("actor type", m_.group(1))
    denied = word.startswith("not ")
    w = word[4:] if denied else word
    if w.startswith("holds "):
        m = BRANCH_LIST.fullmatch(w[6:])
        one = act.answers[0] if len(act.answers) == 1 else ""
        names = m.group(1).split(" of one or more ")[1].replace(" ", "_")
        if denied or not ("(" in one or one.startswith("the matching")) or names.rstrip("s") not in one:
            raise Unprinted(f"the {name} row: `where {call['action']} answers {w[6:]},`: {call['atom']}'s {call['action']} "
                            f"answers {' | '.join(act.answers)}, not that list")
        return ("holds one",)
    if w in arms:
        return ("not", w) if denied else w
    if w in act.refuses and not denied:
        return w
    raise Unprinted(f"the {name} row: `where {call['action']} answers {w},`: `{w}` is no arm of {call['atom']}'s "
                    f"{call['action']} answers ({' | '.join(act.answers)})")


def call_words(row: str, at: int, atom: str, action: str, R, calls=()) -> str:
    """A call's own words in its row: from after `<Atom>'s <Action>` to the next `;` outside a parenthesis or the next
    call the row names, with every parenthesis taken out."""
    end = min([c.at for c in calls if c.at > at] or [len(row)])
    rest = row[at + len(f"{R.possessive(atom)} {action}"):end]
    out, depth = [], 0
    for ch in rest:
        if ch == ";" and depth == 0:
            break
        depth += (ch == "(") - (ch == ")")
        if depth == 0 and ch != ")":
            out.append(ch)
    return re.sub(r"\s+", " ", "".join(out)).rstrip()


ONE_AT_MOST = r"\bwhere {action} answers an? ([a-z ]+?), one at most by [^,;]+?, (?:(?:the )?([A-Z][A-Za-z ]*?)'s? ([A-Z][A-Za-z ]+?) of\b)"


def one_at_most(row: str, action: str):
    """The row's `where <Action> answers a <noun>, one at most by <the rule or setting that caps it>, <Atom>'s <Action>
    of ...` (the form `when` on an answer's contents; clear reaction): the call made only where the list the earlier
    call answers holds an element, and that list holding one at most. The match, or None."""
    return re.search(ONE_AT_MOST.format(action=re.escape(action)), row)


NONE_WHERE = (r"\bthe answer carries (?P<items>.+?)(?:, and none of [^,;]+)?, or none where (?P<action>[A-Z][A-Za-z ]*?) "
              r"answers none\b")


def none_where(row: str):
    """The row's `the answer carries <items>, or none where <Action> answers none` (read my email, who am I, who I act
    for): the action answers what the items name from the found answer of the row's one call of <Action>, and none where
    that call answers none. The match, or None."""
    return re.search(NONE_WHERE, row)


def none_where_moves(sl: dict, name: str, m, row_moves: list[dict]) -> list[dict]:
    """The answer of the form `answer none where` with its items (none_where): none where the call answers none (its
    arm `none`), else the items, each named by its words (`the caller's actor id`: actorId) and read from the found
    answer: `the <field> <Action> answers found`, the found arm's field; `the <who>'s shown name (Term shown name)`, of
    a non-blank actor id the display name Read Profile answers (Term shown name), where the call is Profile's Read
    Profile of that <who> (the row's `of the <...who>`) and <who> is no agent (an agent's shown name reads its keeper,
    which no form here prints); `the caller's actor id`, the caller. One item is the answer itself; more are a record
    of them, in the row's order."""
    lx, act = sl["lx"], m.group("action")
    calls = [mv for mv in row_moves if mv["kind"] == "call" and mv["action"] == act]
    if len(calls) != 1:
        raise Unprinted(f"the {name} row: `or none where {act} answers none` names {len(calls)} calls of {act}")
    k = calls[0]
    arms = [x.split("(")[0] for x in lx.atoms[k["atom"]].actions[act].answers]
    if "found" not in arms or "none" not in arms:
        raise Unprinted(f"the {name} row: {act} answers no found and none arms")
    row = lx.actions[name].row
    of = re.search(rf"\b{re.escape(act)} of the ([a-z' ]+?)(?: \(|[;,]|$)", row)
    found = ("value", ("answer", k["place"]))
    items = []
    for w in re.split(r", | and ", m.group("items")):
        w = w.strip()
        if w == "the caller's actor id":
            items.append(("actorId", ("caller",)))
        elif f := re.fullmatch(rf"the ([a-z ]+) {re.escape(act)} answers found", w):
            items.append((camel(f.group(1)), ("field", camel(f.group(1)), found)))
        elif f := re.fullmatch(r"the ([a-z' ]+?)'s shown name \(Term shown name\)", w):
            who = f.group(1)
            if (k["atom"], act) != ("Profile", "Read Profile") or not of or not of.group(1).endswith(who):
                raise Unprinted(f"the {name} row: the {who}'s shown name, of no Read Profile of the {who}")
            if name in (sl["agents"] or []) and who == "caller":
                raise Unprinted(f"the {name} row: the caller's shown name, of a caller who may be an agent")
            items.append(("shownName", ("field", "displayName", found)))
        else:
            raise Unprinted(f"the {name} row: `{w}`: an item of the answer no form reads")
    value = items[0][1] if len(items) == 1 else ("record", items)
    rule = f"the {name} row, Term shown name" if any(n == "shownName" for n, _ in items) else f"the {name} row"
    return [{"kind": "answer if", "if": ("tag is", k["place"], "none"), "value": ("arm", "none"), "rule": rule},
            {"kind": "answer", "value": value, "rule": rule}]


def field_words(noun: str) -> str:
    """The pattern of the field a row's words name by `noun` in an arm's fields: its words with underscores, with or
    without the `_ref` the page gives a reference (`the principal`), and `reference` as `ref` (`the allocator reference`,
    Capability's `allocator_ref`)."""
    n = noun.replace(" ", "_")
    alts = [re.escape(n)] + ([re.escape(n[:-len("reference")] + "ref")] if n.endswith("_reference") else [])
    return rf"(?:{'|'.join(alts)})(?:_ref)?"


def value_of(words: str, name: str, inputs: list[str], prior: list[dict], R, lx=None, branch=None) -> tuple | None:
    """A value the row's words name: the caller, the call's session, an input the call carries, a code-quoted value,
    or what an earlier call of the row answers (`the task Add answers`). `branch` is the call the asking call stands
    under and the arm it answered (`where it answers an assignment, Permissions' Permitted of its assignee`): `its
    <field>` is a field of the record that arm carries."""
    w = words.strip()
    if branch is not None and (m := re.fullmatch(r"its ([a-z ]+)", w)) and lx is not None:
        c, arm = branch
        alx = lx.atoms[c["atom"]]
        hits = [f for f in alx.fields if f == m.group(1) or f.startswith(m.group(1) + " ")]
        if arm == alx.record and len(hits) == 1:
            return ("field", camel(alx.fields[hits[0]]), ("value", ("answer", c["place"])))
    if w == "the caller":
        return ("caller",)
    if w == "the call's session":
        return ("session",)
    if lx is not None and (m := re.fullmatch(r"the (caller's [a-z ]+)", w)) and (tm := re.match(
            r"of a call that carries an? ([a-z ]+), the caller's actor id, a colon \(U\+003A\), then the \1[.,;]", lx.terms.get(m.group(1), ""))) \
            and tm.group(1) in inputs:
        # `the caller's request key` (Term caller's request key): the caller's actor id, a colon, then the key the call carries
        return ("join", [("caller",), ("text", ":"), ("input", tm.group(1))])
    if lx is not None and w == "the request digest" and re.match(
            r"of a call that carries an? [a-z ]+, the host's digest of the action, the caller and every input the call carries but the ",
            lx.terms.get("request digest", "")):
        # `the request digest` (Term request digest): the host's, worked out at the seam of the call, no value it draws
        return ("injected", "request digest")
    if (m := re.fullmatch(r"`([^`]*)`", w)):
        return ("text", m.group(1))
    if (m := re.fullmatch(r"the ([a-z ]+?)(?: the call (?:carries|names))?", w)) and m.group(1) in inputs:
        return ("input", m.group(1))
    if (m := re.fullmatch(r"the ([a-z ]+? email) of the ([a-z]+) ([A-Z][A-Za-z ]+?) answers", w)) and lx is not None and (
            tm := re.search(r"passes ([A-Z][A-Za-z ]*?)'s [A-Z][A-Za-z ]+? as the (?:[a-z]+'s )?([a-z ]+?)(?:, |:|;| for )",
                            lx.terms.get(m.group(1), ""))):
        # `the invited email of the invitation Read answers` (accept and sign up, Term invited email: the normalized email an
        # invite call carries, which invite passes Invitation's Initiate as the invitation's invitee reference): that field
        # of the one record the earlier read of the atom answers, the optional field's own value
        hit = [c for c in prior if c.get("kind", "call") == "call" and c["atom"] == tm.group(1) and c["action"] == m.group(3)
               and lx.atoms[c["atom"]].record == m.group(2)]
        alx = lx.atoms[tm.group(1)] if tm.group(1) in lx.atoms else None
        if len(hit) == 1 and alx is not None and tm.group(2) in alx.fields:
            return ("value", ("field", camel(alx.fields[tm.group(2)]), ("only", ("answer", hit[0]["place"]))))
    if (m := re.fullmatch(r"the [a-z ]+? (?:(.+?)'s? )?([A-Z][A-Za-z ]+?) answers", w)):
        hit = [c for c in prior if c["action"] == m.group(2) and (m.group(1) is None or c["atom"] == m.group(1))]
        if hit and lx is not None and name in lx.actions and one_at_most(lx.actions[name].row, m.group(2)):
            # `the reaction name Look Up answers`, where the row says Look Up answers one at most (clear reaction:
            # `one at most by Reaction's person cap of 1`): the one element of the list it answers
            return ("only", ("answer", hit[-1]["place"]))
        if hit:
            # `the credential id Verify answers`: the field the words name of the arm the call answers that carries it
            # (verified(credential_id, principal_ref)); an answer that is no record is the value itself (Mint Actor Id)
            noun = re.match(r"the ([a-z ]+?) (?:(?:.+?)'s? )?[A-Z]", w).group(1).replace(" ", "_")
            c = hit[-1]
            arms = [x for x in lx.atoms[c["atom"]].actions[c["action"]].answers if "(" in x] if lx is not None else []
            fs = [f.strip() for x in arms for f in x[x.index("(") + 1:-1].split(",")
                  if re.fullmatch(field_words(noun.replace("_", " ")), f.strip())]
            if len(set(fs)) == 1:
                return ("field", camel(fs[0]), ("value", ("answer", c["place"])))
            return ("answer", hit[-1]["place"])
    if (m := re.fullmatch(r"the ([a-z ]+?) of an? ([a-z ]+?)", w)) and m.group(2) in inputs and lx is not None:
        # a part of an input the page's Term reads in parts (Term bearer key: `reading as the actor id what precedes the
        # last full stop and as the key token what follows it`, the full stop `(U+002E)`): the text before, or after,
        # the input's last such character, blank where it holds none
        t = lx.terms.get(m.group(2), "")
        ch = re.search(r"\(U\+([0-9A-F]{4,6})\)", t)
        side = re.search(rf"\bas the {re.escape(m.group(1))} what (precedes the last|follows it)\b", t)
        last = re.search(r"\bwhat precedes the last\b", t)
        if ch and side and last:
            return ("before last" if side.group(1).startswith("precedes") else "after last", chr(int(ch.group(1), 16)),
                    ("input", m.group(2)))
    if w == "the setter" and lx is not None and "its setter" in lx.terms.get("task's reaction", ""):
        # Term task's reaction: the subject, of those the row's Look Up was made for, whose Look Up answered a reaction
        # name; a task holds one at most, so the first
        lk = next((q for q in reversed(prior) if q.get("kind", "call") == "call" and q.get("each")
                   and q["each"].get("rule", "").endswith("Term task's reaction") and q["args"][:1]
                   and q["args"][0][0] == "item field"), None)
        if lk is not None:
            return ("setter", ("answer", lk["each"]["over"]), ("answer", lk["place"]), lk["args"][0][1])
    if (m := re.fullmatch(r"the ([a-z][a-z' ]*?)", w)) and lx is not None and name in lx.actions:
        # a Term an earlier call of the row finds (who I act for: `Permissions' Read of a filter ..., which finds the
        # agent's keeper (Term agent's keeper)`), the Term `the <field> of the <record> of ...` (`the subject of the
        # grant of Permissions' grant set on the scope `keeper` of the agent`): that field of the one record the call
        # answers, the Term naming one (`the grant`)
        x = m.group(1)
        for c in reversed(prior):
            if c.get("kind", "call") != "call" or not re.search(
                    rf"{re.escape(R.possessive(c['atom']))} {re.escape(c['action'])} of [^;]*?, which finds the "
                    rf"{re.escape(x)} \([^)]*Term {re.escape(x)}\)", lx.actions[name].row):
                continue
            alx = lx.atoms[c["atom"]]
            t = re.match(rf"the ([a-z ]+?) of the {re.escape(alx.record)} of ", lx.terms.get(x, ""))
            hits = [f for f in alx.fields if t and (f == t.group(1) or f.startswith(t.group(1) + " "))]
            if len(hits) == 1:
                return ("field", camel(alx.fields[hits[0]]), ("only", ("answer", c["place"])))
    if (m := re.fullmatch(r"the ([a-z]+(?:-[a-z]+)* (?:link )?life)", w)) and lx is not None and (
            tm := re.match(r"(\d+) seconds\b", lx.terms.get(m.group(1), ""))):
        return ("whole seconds", int(tm.group(1)))      # Term sign-up link life, Term reset link life: a lifespan in whole seconds
    if (m := re.fullmatch(r"([A-Z][A-Za-z ]*)'s no expiry", w)) and lx is not None and "no expiry" in lx.atoms.get(
            m.group(1), type("", (), {"terms": {}})()).terms:
        return ("no expiry",)       # Credential Term no expiry: the value a Register or Rotate carries to ask for none
    if (lm := re.fullmatch(r"the link material(?: of the ([a-z]+ token))?", w)) and lx is not None and (tm := re.match(
            r"a link token, a line feed \(U\+([0-9A-F]{4,6})\), then the normalized email the call carries",
            lx.terms.get("link material", ""))) and "email" in inputs:
        # Term link material: the link token, a line feed, then the normalized email the call carries; the link token an
        # input of the call (finish sign up), or, where no input is one, the token the host draws (`injected`)
        tok = lm.group(1) or "link token"
        if tok == "link token" and "link token" in inputs:
            return ("join", [("input", "link token"), ("text", chr(int(tm.group(1), 16))), ("normalized email", ("input", "email"))])
        if tok in getattr(lx, "draws", []) and tok not in inputs:
            return ("join", [("injected", tok), ("text", chr(int(tm.group(1), 16))), ("normalized email", ("input", "email"))])
    if (m := re.fullmatch(r"the ([a-z]+ token)", w)) and lx is not None and m.group(1) in getattr(lx, "draws", []) \
            and m.group(1) not in inputs:
        return ("injected", m.group(1))     # the value the host draws at the seam, by the draw's own name
    if (m := re.fullmatch(r"the ([a-z ]+? email)", w)) and lx is not None and "email" in inputs and re.match(
            r"the normalized email an? [a-z ]+? call carries\b", lx.terms.get(m.group(1), "")):
        return ("normalized email", ("input", "email"))     # Term invited email: the normalized email the call carries
    if w == "the owner" and lx is not None:
        # Profile's Term owner (`the actor id of the person the profile belongs to`): the actor id of the profile the row's
        # Find By Email answered, in the arm that carries one (found(actor_id, ...))
        for c in reversed(prior):
            if c.get("kind", "call") != "call" or "owner" not in lx.atoms[c["atom"]].terms:
                continue
            arms = [x for x in lx.atoms[c["atom"]].actions[c["action"]].answers if "(" in x]
            fs = [f.strip() for x in arms for f in x[x.index("(") + 1:-1].split(",") if f.strip() == "actor_id"]
            if len(fs) == 1:
                return ("field", "actorId", ("value", ("answer", c["place"])))
    if (m := re.fullmatch(r"that ([a-z ]+? id)", w)) and lx is not None:
        # `that actor id` (request sign up: Notification's Create of that actor id, after Allocate of the actor id Mint Actor Id
        # answers): the id the row's one call that answers one made
        made = [q for q in prior if q.get("kind", "call") == "call"
                and lx.atoms[q["atom"]].actions[q["action"]].answers == [m.group(1)]]
        if len(made) == 1:
            return ("answer", made[0]["place"])
    if (m := re.fullmatch(r"the new ([a-z ]+)", w)) and lx is not None and m.group(1) not in inputs:
        # `the new agent` (make agent): the actor id the row's call that mints one answered, no other call of the row
        # answering one (Actor Identity's Mint Actor Id answers `actor id`)
        mint = [q for q in prior if q.get("kind", "call") == "call"
                and lx.atoms[q["atom"]].actions[q["action"]].answers == ["actor id"]]
        if len(mint) == 1:
            return ("answer", mint[0]["place"])
        made = [q for q in prior if q.get("kind", "call") == "call"
                and lx.atoms[q["atom"]].actions[q["action"]].answers == [f"{m.group(1)} id"]]
        if len(made) == 1:       # `the new list`: the list id the row's one call that makes a list answered
            return ("answer", made[0]["place"])
    if (m := re.fullmatch(r"its ([a-z ]+)", w)) and lx is not None and (
            tm := re.match(r"of an agent, its actor id, `([^`]+)`, then the agent domain:", lx.terms.get(m.group(1), ""))):
        # `its agent email` (Term agent email: `of an agent, its actor id, `@`, then the agent domain`): the actor id an
        # earlier call of the row answered, the text the Term gives, and the page's Term agent domain
        dom = re.match(r"`([^`]+)`", lx.terms.get("agent domain", ""))
        c = next((q for q in reversed(prior) if q.get("kind", "call") == "call"
                  and lx.atoms[q["atom"]].actions[q["action"]].answers == ["actor id"]), None)
        if dom and c:
            return ("join", [("answer", c["place"]), ("text", tm.group(1)), ("text", dom.group(1))])
    if (m := re.fullmatch(r"the ([a-z ]+?) it answers", w)) and prior and prior[-1].get("kind", "call") == "call":
        # `the actor id it answers` (sign in: Credential's Verify of the actor id Profile's Find By Email answers): the one
        # field of the arm the call before answered that the words name, which that call's refusal ahead of this one has
        # made certain it holds
        c = prior[-1]
        arms = [x for x in lx.atoms[c["atom"]].actions[c["action"]].answers if "(" in x]
        hits = [f.strip() for x in arms for f in x[x.index("(") + 1:-1].split(",")
                if re.fullmatch(rf"{re.escape(m.group(1).replace(' ', '_'))}(?:_ref)?", f.strip())]
        if len(hits) == 1:
            return ("field", camel(hits[0]), ("value", ("answer", c["place"])))
    if (m := re.fullmatch(r"the ([a-z ]+?)", w)) and lx is not None:
        # a field of the arm an earlier call answers (`the accepting identity` of Accept's accepted(accepting_identity_ref,
        # offered_scope)): the one field of the latest such call whose name starts with the words
        for c in reversed(prior):
            arms = [x for x in lx.atoms[c["atom"]].actions[c["action"]].answers if "(" in x]
            hits = [f.strip() for x in arms for f in x[x.index("(") + 1:-1].split(",")
                    if re.fullmatch(rf"{re.escape(m.group(1).replace(' ', '_'))}(?:_ref)?", f.strip())]
            if len(hits) == 1:
                return ("field", camel(hits[0]), ("value", ("answer", c["place"])))
    return None


def seam_of(sl: dict, name: str, call, prior: list[dict], app_inputs: list[str]) -> list | None:
    """What the row says the host supplies at the seam for the call (`Calendar Time's Open of the time zone and the week
    start, the host supplying the caller as the new place's place id at the seam`, set my place): the value its words
    name, as the id the host allocates for the call (the atom's `allocated<Key>`, lower_actions.py's read field). None
    where the row names none."""
    R, lx = sl["R"], sl["lx"]
    words = call_words(lx.actions[name].row, call.at, call.atom, call.action, R, lx.actions[name].calls)
    m = re.search(r"\bthe host supplying (.+?) as the [a-z ]+?'s ([a-z ]+?) at the seam\b", words)
    alx = lx.atoms[call.atom]
    if (tmm := re.search(r"\bthe host supplying (.+?) as the token material at the seam\b", words)) and not m:
        # `the host supplying the link material as the token material at the seam` (request sign up, request reset): the
        # token material the atom's Term token material says the deployment supplies for one admitted <action>, which its
        # Identity assigns, unchanged, as the <token> it answers (Capability Identity 17); the call's seam holds it as
        # `allocated<Token>`, and the host's own digest of it beside (app.ts, CALL_SEAM)
        tm = re.search(r"^Term token material: [^\n]*?supplies at the seam for one (?:admitted )?\[?([A-Za-z ]+?)\]? call\b", alx.text, re.M) \
            or re.search(r"^Term token material: [^\n]*?supplies at the seam for one admitted ([a-z ]+?)\.", alx.text, re.M)
        im = re.search(r"\bassign the token material the seam supplies as the ([a-z ]+?)(?:,|\.)", alx.text)
        v = value_of(tmm.group(1), name, app_inputs, prior, R, lx)
        if tm and im and tm.group(1).lower() == call.action.lower() and v is not None:
            f = camel(im.group(1))
            return [("allocated" + f[:1].upper() + f[1:], v)]
        raise Unprinted(f"the {name} row: `{tmm.group(0)}`: no value the row's words name, or {call.atom} takes no token material "
                        f"for its {call.action}")
    if not m:
        # the token the host draws for the call (App permission 29): the atom's Term token material says the deployment
        # supplies it at the seam for one admitted <action>, and its Identity says the atom assigns it, unchanged, as the
        # <token> (Invitation Identity 2); the call's seam holds that draw, as `allocated<Token>`
        tm = re.search(r"^Term token material: [^\n]*?supplies at the seam for one admitted ([a-z ]+?)\.", alx.text, re.M)
        im = re.search(r"\bassign the token material the seam supplies as the ([a-z ]+?),", alx.text)
        if tm and im and tm.group(1) == call.action.lower() and im.group(1) in getattr(lx, "draws", []):
            f = camel(im.group(1))
            return [("allocated" + f[:1].upper() + f[1:], ("injected", im.group(1)))]
        return None
    v = value_of(m.group(1), name, app_inputs, prior, R, lx)
    if v is None or m.group(2) != alx.key or alx.key not in alx.fields:
        raise Unprinted(f"the {name} row: `{m.group(0)}`: no value the row's words name, or no id {call.atom} allocates")
    f = camel(alx.fields[alx.key])
    return [("allocated" + f[:1].upper() + f[1:], v)]


def scope_value(sl: dict, w: str, app_inputs: list[str]) -> tuple | None:
    """`the scope `member` of the list` (Term list scope), `the scope `keeper` of the caller` (`<actor id>:keeper`): the
    scope by the page's form of its bytes (`<list id>:member`), or None."""
    sm = re.fullmatch(r"the scope `([a-z-]+)` of the ([a-z ]+)", w)
    if not sm:
        return None
    ph = dict((st, ph) for ph, st in re.findall(r"`<([a-z ]+)>:([a-z-]+)`", sl["text"])).get(sm.group(1))
    if ph and ph.startswith(sm.group(2)) and ph in app_inputs:
        return ("join", [("input", ph), ("text", f":{sm.group(1)}")])
    if ph and sm.group(2).startswith("new ") and ph.startswith(sm.group(2)[4:]) and f"new {ph}" in app_inputs:
        return ("join", [("input", f"new {ph}"), ("text", f":{sm.group(1)}")])    # `the new list`: the input `new list id`
    if ph == "actor id" and sm.group(2) == "caller":
        return ("join", [("caller",), ("text", f":{sm.group(1)}")])
    if ph == "actor id" and sm.group(2) in app_inputs:
        return ("join", [("input", sm.group(2)), ("text", f":{sm.group(1)}")])
    return None


def swap(e, a, b):
    """The value e with every a in it b."""
    if e == a:
        return b
    if isinstance(e, tuple):
        return tuple(swap(x, a, b) for x in e)
    if isinstance(e, list):
        return [swap(x, a, b) for x in e]
    return e


def termed_input(item: str, free: list[str], alx, lx) -> str | None:
    """The one input still unfilled that a Term says the item's value is, where the item's words are not in the inputs'
    order (App permission 49's `of the actor id and the key token of a bearer key and `agent key``): the input whose own
    Term on the atom's page begins with the item's noun (Credential's Term principal reference: `the actor id naming
    whose credential this is`), or the input whose last word the page's Term of the noun says it is (Term key token: `the
    material of the agent key's credential`, Credential's presented material). None where no one input is."""
    m = re.fullmatch(r"the ([a-z ]+?)(?: of an? [a-z ]+)?", item.strip())
    if not m:
        return None
    noun, hits = m.group(1), []
    for i in free:
        own = alx.terms.get(i) or alx.terms.get(re.sub(r" ref$", " reference", i)) or ""
        if re.match(rf"the {re.escape(noun)} naming\b", own) \
                or re.search(rf"\bthe {re.escape(i.split()[-1])} of\b", lx.terms.get(noun, "")):
            hits.append(i)
    return hits[0] if len(hits) == 1 else None


def call_args(sl: dict, name: str, call, prior: list[dict], app_inputs: list[str], each: dict | None = None,
              found: dict | None = None) -> list:
    """A call's arguments, read from the row's words (the form `a call's arguments read from the row's words`), one for
    each input of the atom's action, in its order:
    - `<value> as [the|its] <input>`, the input named in full or by its first words (`the caller as assignee`);
    - `the <input> `<value>``, a code-quoted value (`the reason `signed out``);
    - `with the <input> the call carries` and `its <input> the <input of the call> the call names`;
    - an input a Bond instance pairs on a key the call carries (Bonds Bond 7): the instance's need line names the
      key's word or, for an opaque key, the records whose identity the input is (Ordering's sequence key);
    - `of <value>, <value> and <value>`, in order, the inputs still unfilled;
    - an input of the atom's action named as an input the call carries.
    One the words do not give is Unprinted, with the call and the input."""
    R, lx = sl["R"], sl["lx"]
    row = lx.actions[name].row
    alx = lx.atoms[call.atom]
    ins = alx.actions[call.action].inputs
    calls = lx.actions[name].calls
    words = call_words(row, call.at, call.atom, call.action, R, calls)
    after = next((c2 for c2 in calls if c2.at > call.at), None)
    if words.strip() == "and" and after is not None and re.match(
            r" of each [a-z ]+? it answers(?:,|;|$|,? and$)",
            nw := call_words(row, after.at, after.atom, after.action, R, calls)):
        # `Task's Read Task and Assignment's Active For of each task id it answers`: the `of each` of the call after
        # this one, said of both
        words = nw
    if row[:call.at].rstrip().endswith("where"):     # `where Reaction's Count of the task id answers a tally of ...,`: the call's branch
        words = re.sub(r" (?:does not answer|answers) (?:an? [a-z]+ of one or more [a-z]+(?: [a-z]+)?|(?:an? |the )?[a-z][a-z-]*),?$",
                       "", words)
    # the branch the next call stands under (`Assignment's Active For of the task id, and, where it answers an assignment,`)
    words = re.sub(r",? (?:and|but),? where (?:it|[A-Z][A-Za-z ]*?) (?:does not answer|answers) [^,;]*,?$", "", words)
    # the words that join this call to the next one the row names (`of the list id, Task's Read Task and ...`)
    words = re.sub(r"(?:,(?: and| then)?|,? (?:and|then))$", "", words)
    words = re.sub(r",? or,? where none is [a-z-]+$", "", words)      # said of the call after this one (finish reset)
    if (am := re.search(r"( of the list id the offered scope names), as in accept, at the bottom\b", words)) and "accept" in lx.actions:
        # `as in accept` (accept and sign up): the words of accept's own Place Item, the accepting identity as the sequence key
        # being the one this row's Accept takes as its accepting identity
        src = re.search(r"list Ordering's Place Item of (the list id the offered scope names, the scope with its \d+-code-point suffix "
                        r"`[^`]*` taken off \(Term scope length\)), the accepting identity as the sequence key", lx.actions["accept"].row)
        ident = re.search(r", ((?:the )?[a-z ]+? (?:[A-Z][A-Za-z ]*? answers|the call carries)|the caller) as accepting identity", row)
        if not src or not ident:
            raise Unprinted(f"the {name} row: `as in accept`: accept's Place Item, or this row's accepting identity, is not in the form")
        words = words.replace(am.group(0), f" of {src.group(1)}, {ident.group(1)} as the sequence key, at the bottom")
    got: dict[str, tuple] = {}

    def input_named(ws: str) -> str | None:
        ws = ws.replace("_", " ").strip()
        exact = [i for i in ins if i == ws]
        if exact:
            return exact[0]
        if ws == "expiry instant" and "expires at" in ins and "expiry instant" in alx.terms:
            return "expires at"       # Credential Term expiry instant: the instant a credential's window closes
        if ws.endswith(" reference") and ws[:-len("reference")] + "ref" in ins:
            return ws[:-len("reference")] + "ref"     # `allocator reference` of Capability's Allocate: its `allocator ref`
        pre = [i for i in ins if i.startswith(ws + " ")]
        return pre[0] if len(pre) == 1 else None

    if (m := re.match(r" of an? ([a-z]+) naming the ([a-z ]+?)(?=,|$)", words)) and len(ins) == 1 and ins[0] == m.group(1) \
            and m.group(2) in app_inputs and m.group(2) in alx.fields:
        # `of a filter naming the invitation id`: the atom's Term filter naming one field, the value the call carries
        got[ins[0]] = ("filter", [(camel(alx.fields[m.group(2)]), ("input", m.group(2)))])
        words = words[m.end():]
    if (m := re.match(r" of an? ([a-z]+) naming (.+? as the [a-z ]+?)(?=, (?:which|then)\b|,? and$|,? then$|$)", words)) \
            and ins == [m.group(1)] and (ft := alx.terms.get(m.group(1))):
        # `of a filter naming the caller as the subject reference and active as the status` (Permissions Term filter):
        # the atom's Term filter, each field it names given the value the row's words name: the caller, an input, the
        # scope of the page's form (`the scope `member` of the list`, Term list scope; `the scope `keeper` of the
        # caller`, `<actor id>:keeper`), or one of the values the field's Term lists (`active`, Term status)
        nf = re.search(r"naming (.+?)(?:, any combination|, OR any|\s—|;|$)", ft)
        named = [x.strip() for x in re.split(r", and |, | and ", nf.group(1))] if nf else []
        forms = dict((st, ph) for ph, st in re.findall(r"`<([a-z ]+)>:([a-z-]+)`", sl["text"]))
        pairs = []
        for part in re.split(r", and |, | and ", m.group(2)):
            pm = re.fullmatch(r"(.+?) as the ([a-z ]+)", part.strip())
            if not pm or pm.group(2) not in named or pm.group(2) not in alx.fields:
                raise Unprinted(f"the {name} row: {R.possessive(call.atom)} {call.action} `{part.strip()}`: no field "
                                f"{R.possessive(call.atom)} Term {m.group(1)} names")
            w, fld = pm.group(1).strip(), pm.group(2)
            v = value_of(w, name, app_inputs, prior, R, lx)
            if v is None:
                v = scope_value(sl, w, app_inputs)
            if v is None and re.fullmatch(r"[a-z-]+", w) and re.match(
                    rf"\s*{re.escape(w)}\s*\||.*\|\s*{re.escape(w)}\s*—", alx.listed(fld.split()[-1])):
                # one of the values the field's Term lists, as the filter holds it: its text (a filter's values are
                # text, Permissions Term filter; the runtime's grantFilterMatches reads `status` as the arm's name)
                v = ("text", w)
            if v is None:
                raise Unprinted(f"the {name} row: {R.possessive(call.atom)} {call.action} `{part.strip()}`: no value the "
                                "row's words name")
            pairs.append((camel(alx.fields[fld]), v))
        got[ins[0]] = ("filter", pairs)
        words = words[m.end():]
    if (m := re.match(rf" of the (?:([a-z-]+) )?{re.escape(alx.record)}((?: (?:of|on) the [^,;]+?)+?)(, where one stands\b|(?=[,;]|$))",
                      words)) and ins == [alx.key] and found is not None:
        # `Permissions' Revoke of the active grant of the agent on the scope `member` of the list, where one stands`
        # (remove agent): the record an earlier read of the atom answered that carries the values the words name, each
        # a value the read's filter named (`active`, the agent, the scope), found by those fields; the call of its key,
        # made where one is found
        read = next((q for q in reversed(prior) if q.get("kind", "call") == "call" and q["atom"] == call.atom
                     and q["args"][:1] and q["args"][0][0] == "filter"), None)
        named = [("arm", m.group(1))] if m.group(1) else []
        for w in re.findall(r" (?:of|on) (the scope `[a-z-]+` of the [a-z ]+?|the [a-z ]+?)(?= (?:of|on) the |$)",
                            m.group(2)):
            named.append(value_of(w, name, app_inputs, prior, R, lx) or scope_value(sl, w, app_inputs))
        # each value named, matched to the read's filter pair of it (a listed value, `active`, the filter holds as
        # text and the record as its arm), the record tested by that field
        pairs = tuple(next(((pv[0], v) for pv in (read["args"][0][1] if read else [])
                            if pv[1] == v or (v[0] == "arm" and pv[1] == ("text", v[1]))), None) for v in named)
        if read is None or None in named or None in pairs or alx.key not in alx.fields:
            raise Unprinted(f"the {name} row: {R.possessive(call.atom)} {call.action} `{m.group(0).strip()}`: no "
                            f"earlier read of {call.atom}'s {alx.records} whose filter names each value the words name")
        value = ("found", ("answer", read["place"]), pairs)
        if m.group(3):      # the call is made only where one stands (the words say so); else the one the gate gives is there
            found.update(value=value)
        got[alx.key] = ("field", camel(alx.fields[alx.key]), value)
        words = words[m.end():]
    if (m := (re.match(rf" of (the [a-z ]+?)'s? {re.escape(alx.records)}(?: of type `([^`]+)`)?(?=,|;|$)", words)
              or re.match(rf" of the {re.escape(alx.records)} of type `([^`]+)` of (the [a-z ]+? [A-Z][A-Za-z ]*? answers)(?=,|;|$)",
                          words))) and ins == ["filter"] and (ft := alx.terms.get("filter")):
        # the credentials of one owner of one type, the owner by `the agent's` or `the allocator reference Redeem answers`
        if " answers" in (m.group(2) or ""):
            m = type("M", (), {"group": lambda self, i, mm=m: {0: mm.group(0), 1: mm.group(2), 2: mm.group(1)}[i],
                               "end": lambda self, mm=m: mm.end()})()
        # `of the agent's credentials of type `agent key``: the atom's Term filter, by the fields it names: the
        # one owner's field it names a reference (`principal reference`), and the field of the record's type
        named = [x.strip() for x in re.split(r", OR |, ", re.search(r"naming (.+?)(?:, OR any|\s—|$)", ft).group(1))
                 if x.strip() in alx.fields]
        refs = [f for f in named if f.endswith(" reference")]
        typ = [f for f in named if f.endswith(" type")]
        who = value_of(m.group(1), name, app_inputs, prior, R, lx)
        if len(refs) != 1 or who is None or (m.group(2) and len(typ) != 1):
            raise Unprinted(f"the {name} row: `{m.group(0).strip()}`: no field of {R.possessive(call.atom)} Term filter "
                            "names whose they are, or of which type")
        got["filter"] = ("filter", [(camel(alx.fields[refs[0]]), who)]
                         + ([(camel(alx.fields[typ[0]]), ("text", m.group(2)))] if m.group(2) else []))
        words = words[m.end():]
    if (m := re.match(r" of each ([a-z ]+?) of an? ([a-z]+)(?:, (active or revoked|active|revoked),)? on (the scope `[a-z-]+` of the "
                      r"[a-z ]+?) and the ([a-z ]+?)(?=,|;|$)", words)) and len(ins) == 2:
        # `Reaction's Look Up of each subject of a grant, active or revoked, on the scope `member` of the list and the task
        # id` (move to list: Term task's reaction): the call once for each record the earlier read of that atom's records
        # answered, whose filter names that scope, the field the words name (its first input) and the value the call
        # carries (its second). `active or revoked` is no status in the read's filter
        over = next((q for q in reversed(prior) if q.get("kind", "call") == "call" and not q.get("each")
                     and lx.atoms[q["atom"]].record == m.group(2) and q["args"][:1] and q["args"][0][0] == "filter"), None)
        oalx = lx.atoms[over["atom"]] if over else None
        hits = [f for f in (oalx.fields if oalx else []) if f == m.group(1) or f.startswith(m.group(1) + " ")]
        want = scope_value(sl, m.group(4), app_inputs)
        pairs = dict(over["args"][0][1]) if over else {}
        if each is None or over is None or len(hits) != 1 or want is None or want not in pairs.values() \
                or (m.group(3) == "active or revoked" and "status" in pairs) or m.group(5) not in app_inputs:
            raise Unprinted(f"the {name} row: {R.possessive(call.atom)} {call.action} `{m.group(0).strip()}`: no earlier "
                            f"read of {over['atom'] if over else m.group(2)}'s records whose filter names that scope"
                            " and no such status, or no field of them, or no input it carries")
        each.update(over=over["place"], test=None, rule=f"the {name} row, Term task's reaction")
        got[ins[0]], got[ins[1]] = ("item field", camel(oalx.fields[hits[0]])), ("input", m.group(5))
        words = words[m.end():]
    if (m := re.match(r" of each ([a-z ]+?) it answers(?=,|;|$)", words)):
        # `Assignment's Active For of each task id it answers` (remove agent): the call once for each item the latest
        # earlier call answers that is no call made for each, its answer the items of one field (task Ordering's Read
        # Order, `items(item_id)`), the item the action's one input
        over = next((q for q in reversed(prior) if q.get("kind", "call") == "call" and not q.get("each")), None)
        ans = lx.atoms[over["atom"]].actions[over["action"]].answers if over else []
        if over is not None and each is not None and len(ins) == 1 and len(ans) == 1 \
                and (mrec := re.fullmatch(r"the matching ([a-z ]+)", ans[0])) and mrec.group(1) == lx.atoms[over["atom"]].records:
            # `Profile's Read Profile of each subject it answers` (read invitations: Term person on the list): the call once
            # for each record the earlier read of a filter answered, by the one field of the records the words name
            # (`subject`: the subject reference). A subject is made once where the atom keeps no two active records of
            # one (Permissions Identity 7: no two active grants of one subject over one action scope) and the read's
            # filter names that scope and the active status, so the answer holds each subject once
            oalx = lx.atoms[over["atom"]]
            hits = [f for f in oalx.fields if f == m.group(1) or f.startswith(m.group(1) + " ")]
            pairs = dict(over["args"][0][1]) if over["args"] and over["args"][0][0] == "filter" else {}
            once = len(hits) == 1 and re.search(rf"^Identity \d+: An? {re.escape(hits[0])} MUST NOT hold two active ",
                                                oalx.text, re.M)
            if len(hits) != 1 or not once or "actionScope" not in pairs or pairs.get("status") != ("text", "active"):
                raise Unprinted(f"the {name} row: {R.possessive(call.atom)} {call.action} `{m.group(0).strip()}`: no field "
                                f"of {R.possessive(over['atom'])} {over['action']} answer the words name, or its filter names "
                                f"no scope and the active status, or {over['atom']} keeps two active records of one "
                                f"{m.group(1)}")
            each.update(over=[over["place"]], test=None, rule=f"the {name} row, Term person on the list")
            got[ins[0]] = ("item field", camel(oalx.fields[hits[0]]))
            words = words[m.end():]
        elif each is None or over is None or len(ans) != 1 or not re.fullmatch(r"items\([a-z_]+\)", ans[0]) \
                or len(ins) != 1:
            raise Unprinted(f"the {name} row: {R.possessive(call.atom)} {call.action} `{m.group(0).strip()}`: no call "
                            "before it answering the items of one field, or more inputs than the item fills")
        else:
            each.update(over=[over["place"]], test=None, rule=f"the {name} row")
            got[ins[0]] = ("item",)
            words = words[m.end():]
    if (m := re.match(rf" of each (active )?{re.escape(alx.record)} whose (.+?)(?=;|$)", words)) and alx.key in ins:
        # `Assignment's Recall of each active assignment whose assignee is the agent and whose task Task's Read Task
        # answered with the list id the call carries and no Completion Instant` (remove agent): the call once for each
        # record an earlier call made for each answered, `active` where that call's page says it answers the active
        # record (Assignment Operation 25: `[Active For] MUST answer the active assignment`), in its arm of the record;
        # each `whose` a test of it: a field the value the words name, or the answer another call made for each of the
        # same items answered for the same item, carrying what the words name
        src = next((q for q in reversed(prior) if q.get("kind", "call") == "call" and q.get("each")
                    and q["atom"] == call.atom and len(q["each"]["over"]) == 1 and q["args"] == [("item",)]
                    and alx.record in lx.atoms[q["atom"]].actions[q["action"]].answers
                    and (not m.group(1) or re.search(rf"^\S+ \d+: \[{re.escape(q['action'])}\] MUST answer the active "
                                                     rf"{re.escape(alx.record)}\b", alx.text, re.M))), None)
        if each is None or src is None:
            raise Unprinted(f"the {name} row: {R.possessive(call.atom)} {call.action} `of each "
                            f"{m.group(1) or ''}{alx.record}`: no earlier call made for each that answers the "
                            f"{m.group(1) or ''}{alx.record}")
        mine, paired = ("item",), None
        tests = [("tag", mine, alx.record)]
        for part in re.split(r" and whose ", m.group(2)):
            fm = [f for f in alx.fields if part.startswith(f + " ") or part.startswith(f.split()[0] + " ")]
            f = max(fm, key=len) if fm else None
            if f and (v := re.fullmatch(rf"(?:{re.escape(f)}|{re.escape(f.split()[0])}) is (the [a-z ]+)", part)):
                val = value_of(v.group(1), name, app_inputs, prior, R, lx)
                if val is None:
                    raise Unprinted(f"the {name} row: `whose {part}`: no value the row's words name")
                tests.append(("same", ("field", camel(alx.fields[f]), ("value", mine)), val))
                continue
            pm = f and re.fullmatch(rf"{re.escape(f.split()[0])} (?:the )?([A-Z][A-Za-z ]*?)'s? ([A-Z][A-Za-z ]+?) answered"
                                    rf"(?: with the ([a-z ]+?) the call carries and| carrying) no ([A-Z][A-Za-z ]+)", part)
            q = pm and next((q for q in reversed(prior) if q.get("each") and q["each"]["over"] == src["each"]["over"]
                             and (q["atom"], q["action"]) == pm.group(1, 2) and q["args"] == [("item",)]), None)
            if not q:
                raise Unprinted(f"the {name} row: `whose {part}`: no test of the {alx.record} the words name, or no "
                                "call made for each of the same items they read")
            # the two calls take the same item, so the answer for the same item is the record the field references
            tlx = lx.atoms[q["atom"]]
            paired = q
            theirs = ("part", 1)
            if pm.group(3):
                if pm.group(3) not in tlx.fields or pm.group(3) not in app_inputs:
                    raise Unprinted(f"the {name} row: `whose {part}`: no field {pm.group(3)} of {q['atom']}'s records")
                tests.append(("same", ("field", camel(tlx.fields[pm.group(3)]), theirs), ("input", pm.group(3))))
            none = pm.group(4).lower()
            if none not in tlx.fields:
                raise Unprinted(f"the {name} row: `whose {part}`: no field {none} of {q['atom']}'s records")
            tests.append(("blank", ("field", camel(tlx.fields[none]), theirs)))
        if paired:
            tests = [swap(t, mine, ("part", 0)) for t in tests]
            mine = ("part", 0)
        each.update(over=[src["place"]] + ([paired["place"]] if paired else []), test=("and", tests),
                    rule=f"the {name} row, {call.atom} Term {alx.record}" if not m.group(1) else
                    f"the {name} row, {call.atom}'s {src['action']}")
        got[alx.key] = ("field", camel(alx.fields[alx.key]), ("value", mine))
        words = words[m.end():]
    if (m := re.match(r" of the ([a-z-]+) one(?= with\b|,|;|$)", words)) and found is not None and alx.key in ins:
        # `Credential's Rotate of the effective-active one with the new password` (finish reset): the record an earlier read
        # of the atom answered that the atom's Term `<adjective> <record>` holds of, by the field the Term reads (`a
        # credential whose status EQUALS active that reads live`: its effective status), the call made where one stands
        t = alx.terms.get(f"{m.group(1)} {alx.record}", "")
        tm = re.fullmatch(rf"an? {re.escape(alx.record)} whose ([a-z ]+?) EQUALS ([a-z-]+)( that reads live)?", t)
        f = tm and (f"effective {tm.group(1)}" if tm.group(3) else tm.group(1))
        read = next((q for q in reversed(prior) if q.get("kind", "call") == "call" and q["atom"] == call.atom
                     and not q.get("each") and q["args"][:1] and q["args"][0][0] == "filter"), None)
        if not tm or f not in alx.fields or read is None:
            raise Unprinted(f"the {name} row: {R.possessive(call.atom)} {call.action} `{m.group(0).strip()}`: no Term "
                            f"{m.group(1)} {alx.record} of one field, or no earlier read of {call.atom}'s {alx.records}")
        value = ("found", ("answer", read["place"]), ((camel(alx.fields[f]), ("arm", tm.group(2))),))
        found.update(value=value)
        got[alx.key] = ("field", camel(alx.fields[alx.key]), value)
        words = " of " + words[m.end():].removeprefix(" with ")
    if (m := re.match(r" of each ([a-z-]+) one(?=,|;|$)", words)):
        # `Revoke of each effective-active one`: the call once for each record the call before it answered that the
        # atom's Term `<adjective> <record>` holds of (`a credential whose status EQUALS active that reads live`, read
        # as the field the atom's read answers for it, Term effective status), the record's key its key input
        t = alx.terms.get(f"{m.group(1)} {alx.record}", "")
        tm = re.fullmatch(rf"an? {re.escape(alx.record)} whose ([a-z ]+?) EQUALS ([a-z-]+)( that reads live)?", t)
        over = prior[-1] if prior else None
        f = tm and (f"effective {tm.group(1)}" if tm.group(3) else tm.group(1))
        if each is None or not tm or f not in alx.fields or alx.key not in ins or over is None \
                or (over["atom"], over["action"]) == (call.atom, call.action):
            raise Unprinted(f"the {name} row: {R.possessive(call.atom)} {call.action} `{m.group(0).strip()}`: no Term "
                            f"{m.group(1)} {alx.record} of one field, or no call before it answering the records")
        each.update(over=over["place"], field=camel(alx.fields[f]), arm=tm.group(2),
                    rule=f"{call.atom} Term {m.group(1)} {alx.record}")
        got[alx.key] = ("item field", camel(alx.fields[alx.key]))
        words = words[m.end():]
    bonded = {}      # an input a Bond instance pairs on a key (Bonds Bond 7), by the key it carries
    for offer, key, inst, recs in sl["insts"]:
        word = sl["needs"].get(inst, {}).get(recs) if inst == call.atom else None
        if word is not None:
            inp = input_named(word) if word != "opaque" else alx.identities.get(recs[:-1] if recs.endswith("s") else recs)
            if inp in ins:
                bonded[inp] = key
    if (m := re.search(r"of the ([a-z ]+?) the ([a-z ]+?) names, the [a-z ]+? with its \d+-code-point suffix `([^`]+)` "
                       r"taken off", words)):
        # `of the list id the offered scope names, the scope with its 7-code-point suffix `:member` taken off` (Term
        # scope length): the field of an earlier call's answer, its suffix taken off
        v = value_of(f"the {m.group(2)}", name, app_inputs, prior, R, lx)
        inp = m.group(1) if m.group(1) in ins else next((i for i, k in bonded.items() if k == m.group(1)), None)
        if v is None or inp is None:
            raise Unprinted(f"the {name} row: `{m.group(0)}`: no field of an earlier answer, or no input it fills")
        got[inp] = ("drop suffix", m.group(3), v)
        words = words[:m.start()] + words[m.end():]

    # what the host supplies at the seam is seam_of's (`the host supplying the link material as the token material at the seam`)
    words = re.sub(r",? and the host supplying .+? at the seam\b|,? the host supplying .+? at the seam\b", "", words)
    as_hit: list[str] = []      # the `<value> as <input>` clauses read above, which the positional values below leave out
    for m in re.finditer(r"(the caller|the call's session|the scope `[a-z-]+` of the [a-z ]+?(?= (?:\(|as )|,|$)|`[^`]*`|[A-Z][A-Za-z]*'s no expiry|the [a-z' -]+?(?: [A-Z][A-Za-z ]*? answers)?) as (?:the |its )?([a-z_ ]+?)(?=,|$| and )",
                         words):
        inp = input_named(m.group(2))
        v = value_of(m.group(1), name, app_inputs, prior, R, lx) or scope_value(sl, m.group(1), app_inputs)
        if inp is None or v is None:
            raise Unprinted(f"the {name} row: `{m.group(0)}`: no input of {R.possessive(call.atom)} {call.action} "
                            f"({', '.join(ins)}) or no value it names")
        got[inp] = v
        as_hit.append(m.group(0))
    for m in re.finditer(r"\bthe ([a-z ]+?) `([^`]*)`", words):
        if (inp := input_named(m.group(1))) and inp not in got:
            got[inp] = ("text", m.group(2))
    for m in re.finditer(r"(?:^|, | and )no ([a-z ]+?)(?=,| and |;|$| \()", words):
        # `no max redemptions` (request sign up): an input of the call the row says it passes none of, left blank
        if (inp := input_named(m.group(1))) and inp not in got and inp not in app_inputs:
            # an input the atom's Term string input names is text: the call that leaves one out carries the empty text, the
            # atom's own bound on a string input holding of it (Credential's credential name, String 7)
            got[inp] = ("text", "") if re.search(rf"Term string input:[^\n]*\b{re.escape(inp)}\b", alx.text or "") else ("nothing",)
    for m in re.finditer(r"\bwith the ([a-z ]+?) the call carries\b", words):
        if (inp := input_named(m.group(1))) and m.group(1) in app_inputs:
            got[inp] = ("input", m.group(1))
    for m in re.finditer(r"\bits ([a-z ]+?) the ([a-z ]+?) the call (?:names|carries)\b", words):
        if (inp := input_named(m.group(1))) and m.group(2) in app_inputs:
            got[inp] = ("input", m.group(2))
    if (m := re.match(r" of the ([a-z ]+?) and of the ([a-z ]+?)(?=,|;|$)", words)) and each is not None \
            and m.group(1) in app_inputs and m.group(2) in app_inputs and len([i for i in ins if i not in got]) == 1:
        # `list Ordering's Place Item of the list id and of the new list id, the caller as the sequence key` (move to list:
        # Term list touch): the call once for each of the two values the words name, the one input the words leave
        each.update(over=[], values=[("input", m.group(1)), ("input", m.group(2))], test=None, rule=f"the {name} row")
        got[[i for i in ins if i not in got][0]] = ("item",)
        words = words[m.end():]
    defaulted = set()    # an input a bond line fills by the key the call carries, which the row's own words may name otherwise
    for inp, key in bonded.items():
        if key in app_inputs and inp not in got:
            got[inp] = ("input", key)
            defaulted.add(inp)
    if (m := re.match(r" of `([a-z-]+)` on (the new [a-z ]+?) to (the caller|the [a-z ]+?(?:'s [a-z]+)?)(?= and\b|,|;|$| where\b)",
                      words)) and len(ins) == 2 and ins[1].endswith("scope"):
        # `Permissions' Grant of `author` on the new list to the caller` (Term list scope, `<list id>:author`): the scope of
        # the standing on the list the row made, given to the one named
        of, who = value_of(m.group(2), name, app_inputs, prior, R, lx), value_of(m.group(3), name, app_inputs, prior, R, lx)
        if of is None or who is None:
            raise Unprinted(f"the {name} row: `{m.group(0).strip()}`: no value the row's words name")
        got[ins[1]], got[ins[0]] = ("join", [of, ("text", f":{m.group(1)}")]), who
        words = words[m.end():]
    if (m := re.match(r" of the scope `([a-z-]+)` of the ([a-z ]+?) to (the [a-z ]+?)(?=,|$)", words)):
        # `of the scope `member` of the list to the agent` (a grant): the scope, by the page's form of its bytes (Term
        # list scope), to the input of a scope, and the one it is given to, to the other
        forms = dict((st, ph) for ph, st in re.findall(r"`<([a-z ]+)>:([a-z-]+)`", sl["text"]))
        ph, who = forms.get(m.group(1)), value_of(m.group(3), name, app_inputs, prior, R, lx)
        sc = [i for i in ins if i.endswith("scope") and i not in got]
        rest = [i for i in ins if not i.endswith("scope") and i not in got]
        of = ("input", ph) if ph in app_inputs and ph.startswith(m.group(2)) else (
            value_of(f"the {m.group(2)}", name, app_inputs, prior, R, lx) if ph == "actor id" and m.group(2).startswith("new ")
            else None)
        if not ph or of is None or who is None or len(sc) != 1 or len(rest) != 1:
            raise Unprinted(f"the {name} row: `{m.group(0).strip()}`: no scope of the page's form, or no input it fills")
        got[sc[0]] = ("join", [of, ("text", f":{m.group(1)}")])
        got[rest[0]] = who
        words = words[m.end():]
    if (m := re.search(r",? with an? ([a-z]+) of ([a-z ]+?)(?=,|;|$)", words)) and m.group(1) in ins \
            and m.group(1) not in got and m.group(2) in lx.terms:
        # `Task's Read of the list id with a window of one week` (the row's read App check 1 confirms, since the unit
        # `app: the designs' moves that need no ruling`): the input named, a duration the page's Term gives in seconds
        # (Term one week: `the window the app passes to Task's Read, 604800 seconds`)
        secs = re.match(r"[^;(]*?, (\d+) seconds\b", lx.terms[m.group(2)])
        if not secs:
            raise Unprinted(f"the {name} row: `{m.group(0).strip(' ,')}`: Term {m.group(2)} gives no seconds")
        got[m.group(1)] = ("seconds", int(secs.group(1)))
        words = words[:m.start()] + words[m.end():]
    if (m := re.match(r" of (the caller|the [a-z ]+?|its [a-z ]+?) on (the scope `[a-z-]+` of the [a-z ]+?)(?=,| and\b|;|$)", words)) \
            and len(ins) == 2 and ins[1].endswith("scope") and ins[0] not in got and ins[1] not in got:
        # `Permissions' Permitted of the new assignee on the scope `member` of the list` (Term list scope): the value the
        # words name, and the scope by the page's form of its bytes
        br = None
        if getattr(call, "when", None) and isinstance(call.when[0], int):
            rc = calls[call.when[0]]
            br = next(((q, call.when[1]) for q in reversed(prior) if q.get("kind", "call") == "call"
                       and (q["atom"], q["action"]) == (rc.atom, rc.action)), None)
        who, sc = value_of(m.group(1), name, app_inputs, prior, R, lx, br), scope_value(sl, m.group(2), app_inputs)
        if who is None or sc is None:
            raise Unprinted(f"the {name} row: {R.possessive(call.atom)} {call.action} `{m.group(0).strip()}`: no value "
                            "the row's words name, or no scope of the page's form")
        got[ins[0]], got[ins[1]] = who, sc
        words = words[m.end():]
    either: dict[str, tuple] = {}
    for em in re.finditer(r"(the [a-z ]+? [A-Z][A-Za-z ]*? answers) or, where it answers ([a-z-]+), (the [a-z ]+? [A-Z][A-Za-z ]*? answers)", words):
        # `the actor id Find By Email answers or, where it answers none, the actor id Mint Actor Id answers` (invite: Notification's
        # Create): the second value on the path where its call was made (the call the words say it is made for), else the first
        first, second = (value_of(em.group(1), name, app_inputs, prior, R, lx), value_of(em.group(3), name, app_inputs, prior, R, lx))
        made = next((x for x in prior if second is not None and second[0] == "answer" and x.get("place") == second[1]), None)
        if first is None or made is None or made.get("when") is None:
            raise Unprinted(f"the {name} row: `{em.group(0)}`: no value the row's words name, or the second is of a call "
                            "the row does not make where it answers that")
        either[em.group(0)] = ("when made", ("answer", second[1]), second, first)
        words = words.replace(em.group(0), f"the either {len(either)}")
    def positional(src: str, dedupe: bool = True) -> None:
        if (m := re.match(r" of (.+?)(?=, (?:(?:the [a-z ]+?|`[^`]*`) as |with |which |its (?=(?:(?!\band\b)[a-z ])+? the [a-z ]+? the call "
                          r"(?:names|carries)\b)|at |so )|, the [a-z ]+? `|$)",
                          src)):
            # an item that is an `as` clause (`of the caller as the place id`) is read above
            items = [x for x in re.split(r", and |, | and | with (?=the )", m.group(1)) if x and " as " not in x]
            for j, it in enumerate(items):
                if (nm := re.fullmatch(r"no ([a-z ]+)", it.strip())) and (ni := input_named(nm.group(1))) in got \
                        and got[ni] in (("nothing",), ("text", "")):
                    continue     # `no credential name`, read above: the input the call passes none of
                v = value_of(it, name, app_inputs, prior, R, lx)
                if v is None and (em := re.fullmatch(r"the either (\d+)", it.strip())):
                    v = list(either.values())[int(em.group(1)) - 1]
                if v is None and (tail := next((re.search(r" of an? [a-z ]+$", x) for x in items[j + 1:j + 2]), None)):
                    # `the actor id and the key token of a bearer key`: the `of` of the next item said of both
                    v = value_of(it + tail.group(0), name, app_inputs, prior, R, lx)
                if v is None:
                    raise Unprinted(f"the {name} row: {R.possessive(call.atom)} {call.action} of `{it.strip()}`: no value "
                                    "the row's words name")
                if dedupe and v in got.values():       # a value a bond line or an `as` already gives its input: said again
                    continue
                free = [i for i in ins if i not in got]
                if not free:     # `task Ordering's Place Item of the new list id and the task id`: the value the row names, not the key
                    free = [i for i in ins if i in defaulted]
                if not free:
                    raise Unprinted(f"the {name} row: {R.possessive(call.atom)} {call.action} of `{m.group(1).strip()}`: "
                                    f"more values than its inputs ({', '.join(ins)})")
                got[inp := termed_input(it, free, alx, lx) or free[0]] = v
                defaulted.discard(inp)
    snap = (dict(got), set(defaulted))
    plain = words
    if as_hit:
        # the values the `as` clauses give leave the list of the values that follow in order (`of `password`, the actor id
        # it answers as the presented id and the password`, Credential's Verify: the type, then the material)
        for h in as_hit:
            plain = plain.replace(h, "", 1)
        plain = re.sub(r",(?:\s*,)+", ", ", plain)
        plain = re.sub(r",\s+and\b", " and", plain)
        plain = re.sub(r"\s+and\s*$", "", plain)
    try:
        positional(words)
        again = bool(as_hit) and bool([i for i in ins if i not in got and i not in app_inputs])
    except Unprinted:
        if not as_hit:
            raise
        again = True
    if again:      # the words with the `as` clauses taken out, where the words as they stand leave an input unfilled
        got.clear()
        got.update(snap[0])
        defaulted.clear()
        defaulted.update(snap[1])
        positional(plain, dedupe=False)   # the `as` clauses are out of the text: one value may fill two inputs (a password's person is its presented id)
    for i in ins:
        if i not in got and i in app_inputs:
            got[i] = ("input", i)
    for i in ins:      # an optional input of the atom's action the row's words leave out is passed none (Actor Identity's Mint
        if i not in got and i in alx.actions[call.action].optional:       # Actor Id of an actor type: omitted, a human)
            got[i] = ("nothing",)
    if (miss := [i for i in ins if i not in got]):
        raise Unprinted(f"the {name} row: {R.possessive(call.atom)} {call.action} takes {', '.join(miss)}, which "
                        "the row's words do not give")
    return [got[i] for i in ins]


def malformed_refusal(sl: dict, atom: str, action: str, inp: str) -> str:
    """App answer 9 and App answer 10: the refusal an atom's rule gives a malformed input of a call the row names
    (`IF ... the <input> is malformed THEN [<Action>] MUST answer <refusal>`), invalid-request where none does, or
    None where the rule answers no refusal of the action but a read's answer (`MUST answer no tasks`)."""
    alx = sl["lx"].atoms[atom]
    t = alx.text
    m = re.search(rf"^\S+ \d+: IF (?:[^\n]*? AND )?the {re.escape(inp)} (?:of the call )?is malformed"
                  rf"(?: OR [^\n]*?)? THEN \[{re.escape(action)}\] MUST answer ([a-z-]+)", t, re.M)
    if m and m.group(1) in alx.actions[action].refuses:
        return m.group(1)
    if m:
        # a read's answer, no refusal: `IF the list id is malformed THEN [Read Active] MUST answer no tasks` (Task
        # Operation 97, Execution Contract Query 5) answers an empty answer, and App answer 9 reads a rule that answers
        # a refusal for the input; so does `IF the item reference is malformed OR ... THEN [Look Up] MUST answer an
        # empty list` (Reaction Operation 27)
        return None
    k = re.search(rf"^\S+ \d+: IF [^\n]*?the {re.escape(inp)} (?:of the call )?is malformed THEN an? ([a-z ]+? action) "
                  rf"MUST answer ([a-z-]+)", t, re.M)
    if k:
        # a rule for a kind of action (`a writing action MUST answer invalid-item-reference`, Reaction Operation 24):
        # read for each action the atom's Term of the kind names (Reaction Term writing action: `[React] | [Withdraw]
        # — ...`), after the action's own rule above; the page, not this tool, says which actions the kind names
        term = alx.terms.get(k.group(1), "")
        names = re.findall(r"\[([A-Z][A-Za-z ]*?)\]", term.split(" — ")[0])
        if not names:
            raise Unprinted(f"{atom}'s rule of a malformed {inp} names {k.group(1)}s, and no Term of {atom}'s page says "
                            "which actions are of that kind: App answer 9 is not read for it")
        if action in names:
            if k.group(2) not in alx.actions[action].refuses:
                raise Unprinted(f"{atom}'s rule of a malformed {inp} answers {k.group(2)}, which {action} does not "
                                "answer")
            return k.group(2)
    # a rule on the input alone that answers a refusal for it (App answer 9): `IF the time zone IS NOT IN the zone
    # names THEN a zone action MUST answer unknown-time-zone` (Calendar Time Operation 1): a malformed input is in no
    # set a page names; the action's own rule, then a kind of action the atom's Term names, as above
    for n in re.finditer(rf"^\S+ \d+: IF the {re.escape(inp)} (?:of the call )?IS NOT IN the [a-z ]+ THEN "
                         rf"(?:\[([A-Z][A-Za-z ]*?)\]|an? ([a-z ]+? action)) MUST answer ([a-z-]+)\.$", t, re.M):
        names = [n.group(1)] if n.group(1) else re.findall(r"\[([A-Z][A-Za-z ]*?)\]",
                                                            alx.terms.get(n.group(2), "").split(" — ")[0])
        if action in names and n.group(3) in alx.actions[action].refuses:
            return n.group(3)
    return "invalid-request"


def atom_input_type(atom: str, action: str, inp: str, lx) -> tuple[bool, bool]:
    """Whether an atom's input is a whole number, and whether a blank one is not malformed, as lower_actions.py reads
    them for the atom's own guard (Ordering's destination: `a whole number of either sign`, `A blank destination is not
    malformed`)."""
    import lower_actions as LA
    from types import SimpleNamespace
    alx = lx.atoms[atom]
    me = SimpleNamespace(lx=alx, structured={}, pairs=None, seam="", text=alx.text)
    whole = LA.Lowering.input_type(me, inp) == LA.I32
    me.input_type = lambda i: LA.Lowering.input_type(me, i)
    return whole, whole and LA.Lowering.blank_not_malformed(me, inp)


def need_gates(lx, name: str) -> list[dict]:
    """The gates the need line names for the action, in the line's order (bonds.md Term per-action field): each the
    standing and the input its scope is formed of (`<new list id>:author`: the input `new list id`; `<caller>`: the
    caller, Term caller), labeled by the need line."""
    return [{"rule": "Term need permission", "standing": g["standing"], "noun": g["of"], "on": g["of"]}
            for g in (lx.gates or {}).get(name, []) if "of" in g]


def second_gates(sl: dict, name: str) -> list[dict]:
    """The gates beside the action's first, in the page's order: where the need line names each action's scopes, its
    entries after the first (move to list's `<new list id>:author`, add agent's `<agent>:keeper`); on a page that names
    its gates in rules, the ones a rule `The app MUST gate <actions> on the scope `<standing>` of the <noun> the call
    carries` puts on the action: the scope's bytes are the page's (`<list id>:author`, Term list scope;
    `<actor id>:keeper`, Term scope length), and the input is the one naming the noun (`the list`: the list id; `the
    agent`, an actor id by Term agent)."""
    R, lx = sl["R"], sl["lx"]
    if lx.gates is not None:
        return need_gates(lx, name)[1:]
    forms = dict((st, ph) for ph, st in re.findall(r"`<([a-z ]+)>:([a-z-]+)`", sl["text"]))
    out = []
    for lab, t in sl["rules"].items():
        m = re.match(r"The app MUST gate (.+?) on the scope `([a-z-]+)` of the (?:new )?([a-z ]+?) the call carries\b", t)
        if not m or name not in (R.name_list(m.group(1).replace(",", " ,").split(), lx.actions) or []):
            continue
        standing, noun = m.group(2), m.group(3)
        ph = forms.get(standing)
        new = "new " if f"of the new {noun} " in t else ""
        on = f"{new}{ph}" if ph and ph.startswith(noun) else (noun if ph and lx.terms.get(noun, "").startswith(f"an {ph}")
                                                              else None)
        if on is None:
            raise Unprinted(f"{lab}: no scope `{standing}` of the {noun} the page writes")
        out.append({"rule": lab, "standing": standing, "noun": noun, "on": on})
    return out


def need_input(alx, ins: list[str], n: dict, o: dict) -> list[str]:
    """The inputs of a needing atom's action that its key need names, as the atom's own page ties an input to the key:
    the input named the key (Task's Add, `list id`), or, for a need keyed on a kind, named the kind (Ordering's `item
    id`, Reaction's `item reference`), or, for an opaque key, the input that is the paired record's identity
    (Ordering's `sequence key`, as call_args reads Bond instance 6 and 8); or the input whose own Term opens with the
    key, or with the key of the offer that serves the need (Task Term completer, `the actor id of the party`;
    Assignment Term task reference, `the task id naming`). An input whose Term names no key (Reaction Term person
    reference; a `revoked by` reference, `the opaque reference`) and a filter are named by no key need."""
    key, okey = n["line"]["fields"].get("key"), o["fields"].get("key")
    pairs = sorted(n["line"]["fields"].get("pairs") or [])
    ids = {alx.identities.get(r[:-1] if r.endswith("s") else r) for r in pairs} if key == "opaque" else set()
    out = []
    for i in ins:
        own = alx.terms.get(i) or alx.terms.get(re.sub(r" ref$", " reference", i)) or ""
        if i == key or i in ids or (key != okey and i.startswith(f"{key} ")) \
                or any(re.match(rf"the {re.escape(w)}\b", own) for w in {key, okey} if w and w != "opaque"):
            out.append(i)
    return out


def row_key_checks(sl: dict, name: str, row_moves: list[dict]) -> tuple[list[dict], dict]:
    """The referential integrity checks the row's calls owe (Bonds Key 21, Key 22, Key 24), put among the row's moves:
    for each call of the row, each foreign key value it takes at an input a key need names (need_input), the need served
    by an offer of the page (served_needs), checked by the read the offer names under calls (key_check), `not-known`
    where it finds no record (Key 24): the read's `none`, or its own not-known passed through. One check for one value
    in one action (Term referential integrity check), and none where the row already makes it: App check 1's read
    answering the task id, Bonds Key 33's confirm of the child's id, the same read of the same value among the row's
    calls, or the check the follow-up call owes of what it takes (gen/shared_todo_owed.ts). A value the call of the app
    action carries (its inputs, the caller) is checked ahead of the row's first call, so ahead of its first write and
    after the refusals of a malformed input, where Execution Contract Refusal 3 and Term refusal order put a referential
    integrity check's not-known; a value an earlier call of the row answers is checked ahead of the first call that
    takes it, where that answer holds it (the Actions section: `in the action's one transaction before the write`).
    Answers the moves and the map from each old place to its new one."""
    lx = sl["lx"]
    j = lambda v: json.dumps(v)
    by_place = {m["place"]: m for m in row_moves if m["kind"] in ("call", "followed")}
    made_reads = {(m["atom"], m["action"], j(m["args"])) for m in row_moves if m["kind"] == "call"}
    made = set()           # (offering atom, value) the row checks already
    for m in row_moves:
        if m["kind"] == "refuse" and m["rule"].startswith(("App check 1", "Bonds Key 33")):
            c, at = m["if"], by_place[m["if"][1]]
            if c[0] in ("no record", "no record carrying"):
                made.add((at["atom"], j(c[3])))
            elif c[0] == "record lacks":
                made.add((at["atom"], j(at["args"][0])))
        if m["kind"] == "followed":
            before = by_place[m["after"]]
            f = next(f for f in sl["follows"][f"{before['atom']} {before['action']}"]
                     if (f["atom"], f["action"]) == (m["atom"], m["action"]))
            for k in f["checks"]:
                made.add((k["atom"], j(("field", f["takes"][k["place"]], ("value", ("answer", m["after"]))))))

    def per_item(v):       # a value that is the item of a call made for each (a value the same for each is one check)
        if isinstance(v, tuple) and v and v[0] in ("item", "item field", "part"):
            return True
        return isinstance(v, (tuple, list)) and any(per_item(x) for x in v if isinstance(x, (tuple, list)))

    def answers_in(v):
        if isinstance(v, tuple) and v and v[0] in ("answer", "item field"):
            return True
        return isinstance(v, (tuple, list)) and any(answers_in(x) for x in v if isinstance(x, (tuple, list)))

    def only_of(v):
        if isinstance(v, tuple) and v and v[0] == "only" and isinstance(v[1], tuple) and v[1][0] == "answer":
            return v[1][1]
        return next((q for x in (v if isinstance(v, (tuple, list)) else ()) if isinstance(x, (tuple, list))
                     for q in [only_of(x)] if q is not None), None)

    head, before, done, fresh = [], {}, set(), 0
    for m, pass_ in [(m, 0) for m in row_moves] + [(m, 1) for m in row_moves]:
        if m["kind"] != "call":
            continue
        ins = lx.atoms[m["atom"]].actions[m["action"]].inputs
        malx = lx.atoms[m["atom"]]
        pairs_ = list(zip(ins, m["args"])) if pass_ == 0 else []
        for i, v in zip(ins, m["args"]):      # a filter names a record's field by value (the second pass, after every input's
            # check): the field a key need names, a key, where the call's words say Key 24 of it
            if pass_ and i == "filter" and m.get("key filter") and isinstance(v, tuple) and v and v[0] == "filter":
                pairs_ += [(f, fv) for cf, fv in v[1] for f in malx.fields if camel(malx.fields[f]) == cf]
        if m.get("each") and m["each"].get("held"):
            # a call made for each item of a list worked out from earlier answers (list_read): the keys it takes are those of
            # records those answers hold, kept whole by the atoms that hold them (Bonds Key 24)
            continue
        for i, v in pairs_:
            for n, o, inst in sl["served"]:
                if n["atom"] != m["atom"] or n["line"]["kind"] != "key" or i not in need_input(malx, [i], n, o):
                    continue
                if m.get("each") and per_item(v) and not (m["each"].get("values") and v == ("item",)):
                    # a key the call takes for each item: checked where the row makes the check's read of the same
                    # item ahead of it, for each of the same items (remove agent: Task's Read Task of each task id
                    # Read Order answers, ahead of Assignment's Active For of each; Read Task's own not-known passed
                    # through, Bonds Key 24)
                    k = key_check(lx, n, o, inst)
                    if not isinstance(k, str) and "filter" not in k and any(
                            q is not m and q["kind"] == "call" and q.get("each") and q["each"]["over"] == m["each"]["over"]
                            and (q["atom"], q["action"]) == (k["atom"], k["action"]) and q["args"] == [v]
                            and row_moves.index(q) < row_moves.index(m) and "not-known" in
                            lx.atoms[k["atom"]].actions[k["action"]].refuses for q in row_moves):
                        continue
                    # a key taken for each record the offering atom's own read answered: the record is there (Key 24)
                    ov = m["each"]["over"]
                    if not isinstance(k, str) and isinstance(ov, list) and len(ov) == 1 \
                            and by_place.get(ov[0], {}).get("atom") == k["atom"] and v[0] == "item field":
                        continue
                    # a key taken for each record of an atom whose own need of the same offer pairs those records on it
                    # (Permissions' key need on the actor id, pairs grants: a grant's subject reference is an actor id Key 24
                    # keeps whole), the field of the records the call takes
                    om = by_place.get(ov[0]) if isinstance(ov, list) and len(ov) == 1 else None
                    oal = lx.atoms[om["atom"]] if om else None
                    if om and v[0] == "item field" and any(
                            n2["atom"] == om["atom"] and n2["line"]["kind"] == "key" and o2["instance"] == o["instance"]
                            and n2["line"]["fields"].get("key") == n["line"]["fields"].get("key")
                            and oal.records in (n2["line"]["fields"].get("pairs") or ())
                            and any(camel(oal.fields[f]) == v[1] for f in need_input(oal, list(oal.fields), n2, o2))
                            for n2, o2, _ in sl["served"]):
                        continue
                    raise Unprinted(f"the {name} row: {sl['R'].possessive(m['atom'])} {m['action']} takes a key at "
                                    f"its {i} for each record, which no form checks")
                # a call made for each of the values the row names (`Place Item of the list id and of the new list id`): the
                # key of each value, as of a call of its own
                vals = m["each"]["values"] if m.get("each") and m["each"].get("values") and v == ("item",) else [v]
                for v in vals:
                    k = key_check(lx, n, o, inst)
                    if isinstance(k, str):
                        raise Unprinted(f"the {name} row: {k}")
                    # Bond 25: a key check stands after every earlier call of the row that changes whether a record of the
                    # offering atom carries the key. This one stands ahead of the row's first call (the value is the call's
                    # own), so an earlier call of the row that ends such a record, an action the offer names under ends,
                    # has no form that prints it: the build stops, naming the row, until a page needs it
                    if not answers_in(v):
                        ended = [q for q in row_moves[:row_moves.index(m)] if q["kind"] == "call" and q["atom"] == o["instance"]
                                 and q["action"] in (o["fields"].get("ends") or ())]
                        if ended:
                            raise Unprinted(f"the {name} row: {sl['R'].possessive(m['atom'])} {m['action']} takes a key at its "
                                            f"{i}, and {sl['R'].possessive(ended[0]['atom'])} {ended[0]['action']}, an earlier call of "
                                            f"the row, ends a record of {o['instance']}: Bond 25 stands the key check after that call, "
                                            f"and no form prints it there")
                    arg = ("filter", [(k["filter"], v)]) if "filter" in k else v
                    if (k["atom"], j(v)) in made or (k["atom"], k["action"], j([arg])) in made_reads \
                            or (k["atom"], k["action"], j(v)) in done:
                        continue
                    done.add((k["atom"], k["action"], j(v)))
                    ra = lx.atoms[k["atom"]].actions[k["action"]]
                    tag = ("new", fresh)
                    fresh += 1
                    q = only_of(v)
                    # made where the call it serves is: a value an earlier answer holds is checked only on the branch
                    # that makes the call (`where it answers an assignment, Permissions' Permitted of its assignee`)
                    cw = (q, ("holds one",)) if q is not None else (m.get("when") if answers_in(v) else None)
                    mv = {"kind": "call", "place": tag, "atom": k["atom"], "action": k["action"], "args": [arg],
                          "see": False, "each": None, "when": cw, "rule": k["bond"]}
                    got = [mv]
                    why = f"Bonds Key 24, Execution Contract Refusal 3 ({k['bond']})"
                    if "none" in ra.answers:
                        got.append({"kind": "refuse", "code": "not-known", "if": ("tag is", tag, "none"), "rule": why})
                    elif "filter" in k:
                        got.append({"kind": "refuse", "code": "not-known", "if": ("no record", tag, k["filter"], v),
                                    "rule": why})
                    elif "not-known" not in ra.refuses:
                        raise Unprinted(f"the {name} row: {sl['R'].possessive(k['atom'])} {k['action']} answers no none and "
                                        "refuses no not-known where no record carries the value (Bonds Key 24)")
                    if answers_in(v):
                        before.setdefault(id(m), []).extend(got)
                    else:
                        head += got
    out = head + [x for m in row_moves for x in [*before.get(id(m), []), m]]
    remap, at = {}, 0
    for m in out:
        if m["kind"] in ("call", "followed"):
            remap[m["place"]] = at
            at += 1

    def re_p(e):
        if isinstance(e, tuple) and e and e[0] == "answer":
            return ("answer", remap[e[1]])
        if isinstance(e, tuple):
            return tuple(re_p(x) if isinstance(x, (tuple, list)) else x for x in e)
        if isinstance(e, list):
            return [re_p(x) for x in e]
        return e
    for m in out:
        if m["kind"] == "let":
            m["value"] = re_p(m["value"])
            continue
        if m["kind"] in ("refuse", "answer if"):
            m["if"] = (m["if"][0], remap[m["if"][1]]) + tuple(re_p(x) for x in m["if"][2:])
            if m["kind"] == "answer if":
                m["value"] = re_p(m["value"])
            if m.get("carry"):
                m["carry"] = re_p(m["carry"])
            continue
        m["place"] = remap[m["place"]]
        if m["kind"] == "followed":
            m["after"] = remap[m["after"]]
        elif m.get("when") and m["when"][0] is not None:
            m["when"] = (remap[m["when"][0]], m["when"][1])
        if m.get("each"):
            o = m["each"]["over"]
            m["each"]["over"] = [remap[x] for x in o] if isinstance(o, list) else remap[o]
            if m["each"].get("test"):
                m["each"]["test"] = re_p(m["each"]["test"])
            if m["each"].get("list") is not None:
                m["each"]["list"] = re_p(m["each"]["list"])
        if m.get("if found"):
            m["if found"] = re_p(m["if found"])
        if m.get("if none"):
            m["if none"] = re_p(m["if none"])
        m["args"] = [re_p(x) for x in m["args"]]
    return out, remap


_CALL_ANSWERS = r"[A-Z][A-Za-z ]*?'s [A-Z][A-Za-z ]+? answers [a-z-]+"


def answer_refusals(sl: dict, name: str) -> tuple[list[dict], dict]:
    """The rules of the form `IF <Atom>'s <Action> answers <arm> [OR <Atom>'s <Action> answers <arm>] THEN <actions> MUST
    answer <code> carrying <material-mismatch | the failure <Atom>'s <Action> answers, unchanged>` (App answer 2, App
    answer 7, App answer 11), read from their words for every action they name: the refusal follows each call of the row
    that the condition names, where it answers the arm. And the rules of the form `IF <the same conditions> THEN <actions>
    MUST commit nothing | MUST call no <Atom> action` (App answer 13, 14, 20, 25): a refusal commits nothing and calls no
    atom after it (Execution Contract Refusal; the follow-up calls a refused call owes are not made), so each is held by
    the refusal of the same conditions, and none is held where no refusal of those conditions is. The first answers the
    rules it prints, the second the rules it holds by them."""
    refs, held = [], {}
    here = lambda t: bool(re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", t))
    longer = [n for n in sl["lx"].actions if n != name and name in n]
    for lab, t in sl["rules"].items():
        if (fm := re.match(r"IF the (?P<field>[a-z ]+?) (?P<atom>[A-Z][A-Za-z ]*?)'s (?P<action>[A-Z][A-Za-z ]+?) answers DOES NOT "
                           r"EQUAL `(?P<value>[^`]+)` THEN (?P<acts>.+?) MUST answer (?P<code>[a-z-]+) carrying `(?P<carry>[a-z-]+)`"
                           r"(?: \(|\.|$)", t)):
            # App answer 36, 37: the field of what a call answers, tested against a value the rule names (a link of the
            # other kind): the refusal after that call, carrying the arm the rule names
            acts = fm["acts"]
            for n in longer:
                acts = acts.replace(n, "")
            if here(acts):
                refs.append({"rule": lab, "field": fm["field"], "atom": fm["atom"], "action": fm["action"], "value": fm["value"],
                             "code": fm["code"], "carry": fm["carry"]})
            continue
        if (hm := re.fullmatch(r"A (?P<one>[a-z ]+?) answering (?P<code>[a-z-]+)(?: and a (?P<two>[a-z ]+?) answering (?P=code))? "
                               r"MUST commit nothing\.", t)):
            # App answer 20: the actions that answer a code commit nothing; held by the refusal that answers that code
            if here(hm["one"]) or (hm["two"] and here(hm["two"])):
                held[lab] = f"answering {hm['code']}"
            continue
        m = re.match(rf"IF (?P<conds>{_CALL_ANSWERS}(?: OR {_CALL_ANSWERS})*) THEN (?P<acts>.+?) MUST "
                     r"(?:answer (?P<code>[a-z-]+) carrying (?P<carry>material-mismatch|the (?:[a-z]+ )?failure (?P<from>[A-Z][A-Za-z ]*?'s "
                     r"[A-Z][A-Za-z ]+?) answers, unchanged)(?:, after the refusal a malformed input of the call answers)?"
                     r"|(?P<none>commit nothing|call no [A-Z][a-z]+ action)"
                     r"|answer (?P<bare>[a-z-]+) ahead of every later call the row names)(?: \(|\.|$)", t)
        acts = m["acts"] if m else ""
        for n in longer:
            acts = acts.replace(n, "")
        if not m or not here(acts):
            continue
        conds = [re.fullmatch(r"([A-Z][A-Za-z ]*?)'s ([A-Z][A-Za-z ]+?) answers ([a-z-]+)", c).groups()
                 for c in m["conds"].split(" OR ")]
        if m["bare"]:      # the arm itself, as a refusal that carries nothing (Idempotency Result Memo's mismatch)
            refs.append({"rule": lab, "conds": conds, "code": m["bare"], "carry": None, "from": None, "text": m["conds"]})
        elif m["none"]:
            held[lab] = m["conds"]
        else:
            if m["from"] and m["from"] not in [f"{a}'s {b}" for a, b, _ in conds]:
                raise Unprinted(f"{lab}: it carries what {m['from']} answers, which its conditions do not name")
            refs.append({"rule": lab, "conds": conds, "code": m["code"], "carry": m["carry"], "from": m["from"],
                         "text": m["conds"]})
    texts = {r["text"] for r in refs if "text" in r} | {f"answering {r['code']}" for r in refs}
    for lab, c in held.items():
        if c not in texts:
            raise Unprinted(f"{lab}: it holds {name} to commit nothing or call no atom where {c}, and no rule of the "
                            "page answers a refusal there")
    return refs, held


def repeat_answers(sl: dict, name: str) -> list[dict]:
    """The rule of the form `IF <Atom>'s <Action> answers <arm> THEN <actions> MUST answer the <field> <Action> answers ahead
    of every later call the row names` (a call made again after its answer was lost: Idempotency Result Memo Composition
    note 1), read from its words for every action it names."""
    out = []
    longer = [n for n in sl["lx"].actions if n != name and name in n]
    for lab, t in sl["rules"].items():
        m = re.match(r"IF ([A-Z][A-Za-z ]*?)'s ([A-Z][A-Za-z ]+?) answers ([a-z-]+) THEN (.+?) MUST answer the ([a-z ]+?) \2 answers "
                     r"ahead of every later call the row names(?: \(|\.|$)", t)
        acts = m.group(4) if m else ""
        for n in longer:
            acts = acts.replace(n, "")
        if m and re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", acts):
            atom, action, arm, _, field = m.groups()
            if f"{arm}({field.replace(' ', '_')})" not in [x.replace(" ", "") for x in sl["lx"].atoms[atom].actions[action].answers]:
                raise Unprinted(f"{lab}: {atom}'s {action} answers no `{arm}` that carries a {field} alone")
            out.append({"rule": lab, "atom": atom, "action": action, "arm": arm, "field": field})
    return out


def input_refusals(sl: dict, name: str, app_inputs: list[str]) -> list[dict]:
    """The rules of the form `IF <test> [OR <test>]... THEN <actions> MUST answer <code> ahead of every call the row names`
    (App answer 8, 22, 27, 30, 31), read from their words for every action they name: a refusal on the call's inputs
    alone, after the refusal a malformed input answers and ahead of every call of the row. A test is
    `<value> EQUALS blank | EQUALS <value> | IS NOT IN Profile's valid emails | EXCEEDS Profile's email cap`, or `the
    password minimum EXCEEDS the length of <value>`. A value is an input the call carries (`the new list id the call
    carries`), `the normalized email` or `the trimmed user name` the call carries (Profile's Terms of them), `the domain
    of <value>`, `the agent domain` (the page's Term) or `the password the call sets` (the input the page's Term password
    minimum names for the action). The two numbers are the pages' own: the email cap (Profile Term email cap), the password
    minimum (Term password minimum)."""
    lx = sl["lx"]
    out = []
    here = lambda t: bool(re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", t))
    longer = [n for n in lx.actions if n != name and name in n]

    def number(text: str, pat: str, what: str) -> int:
        m = re.search(pat, text, re.M)
        if not m:
            raise Unprinted(f"{what}: no number the page's Term gives")
        return int(m.group(1))

    def value(w: str, lab: str):
        w = w.strip()
        if (m := re.fullmatch(r"the (normalized email|trimmed user name) the call carries", w)):
            base = "email" if m.group(1) == "normalized email" else "user name"
            if base not in app_inputs:
                raise Unprinted(f"{lab}: the {name} row has no input {base}")
            return ("normalized email" if base == "email" else "trimmed", ("input", base))
        if (m := re.fullmatch(r"the domain of (.+)", w)):
            return ("domain", value(m.group(1), lab))
        if w == "the agent domain":
            t = re.search(r"^Term agent domain: `([^`]+)`", sl["text"], re.M)
            if not t:
                raise Unprinted(f"{lab}: the page has no Term agent domain")
            return ("text", t.group(1))
        if (m := re.fullmatch(r"the password the call sets", w)):
            t = re.search(r"^Term password minimum: [^\n]*?the password a call sets being (.+?)(?:, in Unicode|;|\.)", sl["text"], re.M)
            for seg in re.split(r" and the input ", t.group(1).removeprefix("the input ")) if t else []:
                inp, _, rest = seg.partition(" of ")
                for n in longer:
                    rest = rest.replace(n, "")
                if here(rest) and inp in app_inputs:
                    return ("input", inp)
            raise Unprinted(f"{lab}: Term password minimum names no input the {name} call sets")
        if (m := re.fullmatch(r"the ([a-z ]+?) the call carries", w)) and m.group(1) in app_inputs:
            return ("input", m.group(1))
        raise Unprinted(f"{lab}: no value the words `{w}` name")

    for lab, t in sl["rules"].items():
        m = re.match(r"IF (?P<tests>.+?) THEN (?P<acts>.+?) MUST answer (?P<code>[a-z-]+) ahead of every call the row names"
                     r"(?: \(|\.|$)", t)
        acts = m["acts"] if m else ""
        for n in longer:
            acts = acts.replace(n, "")
        if not m or not here(acts):
            continue
        tests = []
        for c in m["tests"].split(" OR "):
            if (mm := re.fullmatch(r"the password minimum EXCEEDS the length of (.+)", c)):
                v = value(mm.group(1), lab)
                n = number(sl["text"], r"^Term password minimum: [^\n]*?; (\d+) code points", "Term password minimum")
                tests.append(("shorter than", v, n))
            elif (mm := re.fullmatch(r"(.+?) EQUALS blank", c)):
                tests.append(("is blank", value(mm.group(1), lab)))
            elif (mm := re.fullmatch(r"(.+?) IS NOT IN Profile's valid emails", c)):
                tests.append(("not in valid emails", value(mm.group(1), lab)))
            elif (mm := re.fullmatch(r"(.+?) EXCEEDS Profile's email cap", c)):
                n = number(lx.atoms["Profile"].text, r"^Term email cap: [^\n]*?; (\d+) where a deployment declares none",
                           "Profile Term email cap")
                tests.append(("longer than", value(mm.group(1), lab), n))
            elif (mm := re.fullmatch(r"(.+?) EQUALS (the [a-z ]+? the call carries)", c)):
                tests.append(("same", value(mm.group(1), lab), value(mm.group(2), lab)))
            elif (mm := re.fullmatch(r"(.+?) EQUALS (the agent domain)", c)):
                tests.append(("same", value(mm.group(1), lab), value(mm.group(2), lab)))
            else:
                raise Unprinted(f"{lab}: no form for the test `{c}`")
        out.append({"rule": lab, "code": m["code"], "test": tests[0] if len(tests) == 1 else ("or", tests)})
    return out


def terms_of_calls(sl: dict) -> dict:
    """The page's Terms that are a set of calls (join.md's design item 3): `<Atom>'s <Action> of each <noun> <Atom>'s
    <Action> answers for the person's actor id alone, carrying no credential type filter, in the action's one
    transaction`, by the Term's name."""
    return {t: m for t, d in sl["lx"].terms.items() if (m := re.match(
        r"(?P<b>[A-Z][A-Za-z ]*)'s (?P<bb>[A-Z][A-Za-z ]+?) of each (?P<noun>[a-z ]+?) (?P<a>[A-Z][A-Za-z ]*)'s "
        r"(?P<aa>[A-Z][A-Za-z ]+?) answers for the person's actor id alone, carrying no [a-z ]+ filter\b", d))}


def term_calls(sl: dict, name: str, term: str, who: str, prior: list[dict], app_inputs: list[str]) -> list[dict]:
    """A Term of calls the row says (`then ending a person's sessions, the person being the caller`): the read of the
    Term's atom of the person's records, by the one field of the atom's Term filter that names a person, and the call
    of the Term's other atom made for each record the read answered, by its key, in the row's place, after the call it
    follows in the row. Both are app calls (the Term says so), and the bonds owe their own after them."""
    R, lx = sl["R"], sl["lx"]
    t = terms_of_calls(sl)[term]
    alx = lx.atoms[t["a"]]
    person = value_of(who, name, app_inputs, prior, R, lx)
    nm = re.search(r"naming (.+?)(?:, OR any|\s—|$)", alx.terms.get("filter", ""))
    refs = [f.strip() for f in re.split(r", OR |, ", nm.group(1)) if f.strip().endswith(" reference")] if nm else []
    if person is None or len(refs) != 1 or t["aa"] not in alx.actions or t["bb"] not in lx.atoms[t["b"]].actions \
            or lx.atoms[t["b"]].actions[t["bb"]].inputs != [alx.key]:
        raise Unprinted(f"the {name} row: Term {term}: no person the words name, no field of {t['a']}'s Term filter that "
                        "names one, or no call of the other atom of one key")
    read = {"kind": "call", "place": len(prior), "atom": t["a"], "action": t["aa"], "see": False, "each": None,
            "when": None, "seam": None, "rule": f"the {name} row, Term {term}",
            "args": [("filter", [(camel(alx.fields[refs[0]]), person)])]}
    prior.append(read)
    each = {"kind": "call", "place": len(prior), "atom": t["b"], "action": t["bb"], "see": False, "when": None,
            "seam": None, "rule": f"the {name} row, Term {term}", "args": [("item field", camel(alx.fields[alx.key]))],
            "each": {"over": [read["place"]], "test": None, "rule": f"Term {term}"}}
    prior.append(each)
    return [read, each]


def call_guards(sl: dict, name: str) -> list[dict]:
    """The rules of the form `IF Actor Identity's Read Actor of the caller answers an actor of the actor type <t> THEN
    <action> MUST call <Atom>'s <Action> of `<standing>` AND ... on the new list to <who>` (App check 74): the calls the
    row says `where the caller is an agent` (that condition is this rule's own, the row citing it), made where the row's
    own Read Actor answered an actor of that type. Read from the rule's words for every action it names."""
    out = []
    for lab, t in sl["rules"].items():
        m = re.match(rf"IF Actor Identity's Read Actor of the caller answers an actor of the actor type (?P<ty>[a-z]+) "
                     rf"THEN {re.escape(name)} MUST call (?P<calls>.+?)(?:, so |\.| \()", t)
        if m:
            calls = re.findall(r"([A-Z][a-z]+)' ([A-Z][A-Za-z ]+?) of `([a-z-]+)`", m["calls"])
            if not calls:
                continue
            out.append({"rule": lab, "ty": m["ty"], "arm": ("actor type", m["ty"]), "calls": calls,
                        "to": re.search(r"on the new list to (the [a-z ]+?(?:'s [a-z]+)?)$", m["calls"].strip())})
    return out


def permitted_denials(sl: dict, name: str) -> list[dict]:
    """The rules of the form `<action> MUST answer `denied` where Permissions' Permitted of <who> on the scope `<s>` of the
    <record> the call carries [, asked in the action's one transaction,] <does not answer | answers> permitted`: a refusal
    on the answer of the row's own Permitted call of that scope (App check 22, App check 81). Read from the rule's words
    for every action it names."""
    out = []
    for lab, t in sl["rules"].items():
        m = re.match(rf"{re.escape(name)} MUST answer `denied` where Permissions' Permitted of (?P<who>[^`]+?) on the scope "
                     r"`(?P<scope>[a-z-]+)` of the (?P<of>[a-z ]+?) the call carries(?:, asked in the action's one "
                     r"transaction,)? (?P<verb>does not answer|answers) permitted\b", t)
        if m:
            out.append({"rule": lab, "who": m["who"], "scope": m["scope"], "of": m["of"],
                        "tag": "tag is not" if m["verb"] == "does not answer" else "tag is"})
    return out


def call_keeps(sl: dict, name: str) -> list[dict]:
    """The rules of the form `<action> MUST call <Atom>'s <Action> of the <input> [the call carries] where <the condition>
    AND Permissions' Permitted of <who> on the scope `<s>` of the <noun> does not answer permitted` (App check 42, App
    check 73): a call the row makes only where its condition holds and a Permitted of <who> answers no permitted. The row
    carries the rule in its own moves (the branches `where it answers an assignment`, `where Count answers a tally ...`,
    `where Permitted does not answer permitted`), and step_moves checks them against what it made: a move that breaks one
    stops the print. Read from the rule's words for every action it names."""
    out = []
    for lab, t in sl["rules"].items():
        m = re.match(rf"{re.escape(name)} MUST call (?P<atom>[A-Z][A-Za-z ]*?)'s? (?P<call>[A-Z][A-Za-z ]*?) of the "
                     r"(?P<inp>[a-z ]+?)(?: the call carries)? where (?P<cond>.+?) AND Permissions' Permitted of "
                     r"(?P<who>.+?) on the scope `(?P<scope>[a-z-]+)` of the (?P<noun>[a-z ]+?) does not answer permitted\.$", t)
        if m:
            out.append({"rule": lab, **m.groupdict()})
    return out


def keeper_grants(sl: dict, name: str) -> list[dict]:
    """The rules of the form `IF Actor Identity's Read Actor of the caller answers an actor of the actor type ai
    THEN <action> MUST call Permissions' Grant of `<s>` AND Permissions' Grant of `<t>` on the new list to the agent's
    keeper, so ...` (App check 74): two Grants the row makes where its Read of the keeper's scope answers one or more grants.
    step_moves checks them against what the row made, and a move that breaks one stops the print."""
    out = []
    for lab, t in sl["rules"].items():
        m = re.match(rf"IF Actor Identity's Read Actor of the caller answers an actor of the actor type ai THEN "
                     rf"{re.escape(name)} MUST call Permissions' Grant of `(?P<s1>[a-z-]+)` AND Permissions' Grant of "
                     r"`(?P<s2>[a-z-]+)` on the new list to the agent's keeper, so\b", t)
        if m:
            out.append({"rule": lab, **m.groupdict()})
    return out


def draw_rules(sl: dict, name: str) -> dict[str, str]:
    """The rules that name the action and say what a drawn value is or where it goes (unit `build: the join prints a
    value the host draws`), each by the form of its words: the rule's label -> its form. A rule that opens `The host
    MUST` is the host's own, its seam, its draws and its mail transport (join.md, item 5: the host keeps them), and no
    step holds it. The others bind the action's answer or what the host hands the transport once it commits; the
    print checks each against the moves it made (draw_checks), and an action it does not fit stays on app.ts."""
    out = {}
    for lab, t in sl["rules"].items():
        if not re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", t):
            continue
        if t.startswith("The host MUST "):
            out[lab] = "host"
        elif re.search(r"MUST answer, for a call the action admits, the same answer whether or not [A-Z][A-Za-z ]*'s "
                       r"[A-Z][A-Za-z ]* answers [a-z-]+ \(Execution Contract Read 4\)\.$", t):
            out[lab] = "same answer"
        elif re.search(r"MUST NOT answer the caller with the link the action issues or the link token\.$", t):
            out[lab] = "no link answered"
        elif re.search(r"MUST hand the link the action issues and the normalized email the link is for to the mail "
                       r"transport alone, at the seam, once the action commits\.$", t):
            out[lab] = "mail"
        elif re.search(r"MUST answer the bearer key whose key token the action registers\.$", t):
            out[lab] = "bearer key"
        elif re.search(r"^An action of the app but [a-z ]+ MUST NOT answer a bearer key or a key token\.$", t):
            out[lab] = "no key answered"
    return out


def draw_checks(sl: dict, name: str, forms: dict[str, str], moves: list[dict]) -> None:
    """Each draw rule of the action against the moves printed (raising Unprinted where the print does not hold it)."""
    ans = next((m for m in moves if m["kind"] == "answer"), None)

    def reads(e, what=None):
        if isinstance(e, tuple) and e and e[0] == "injected":
            return what is None or e[1] == what
        return any(reads(x, what) for x in e if isinstance(x, (tuple, list))) if isinstance(e, (tuple, list)) else False
    for lab, form in forms.items():
        if form == "same answer" and not (ans and ans["value"][0] == "arm" and not any(
                m["kind"] == "answer if" for m in moves)):
            raise Unprinted(f"{lab}: the {name} row's answer is not one arm for every branch")
        if form == "no link answered" and ans and reads(ans["value"]):
            raise Unprinted(f"{lab}: the {name} row answers a value the host drew")
        if form == "no key answered" and ans and reads(ans["value"], "key token"):
            raise Unprinted(f"{lab}: the {name} row answers a key token")
        if form == "mail" and not any(m["kind"] == "call" and (m["atom"], m["action"]) == ("Notification", "Create")
                                      for m in moves):
            raise Unprinted(f"{lab}: the {name} row makes no Notification Create call for the host to mail")
        if form == "bearer key" and not (ans and reads(ans["value"], "key token") and any(
                m["kind"] == "call" and (m["atom"], m["action"]) == ("Credential", "Register") and reads(m["args"], "key token")
                for m in moves)):
            raise Unprinted(f"{lab}: the {name} row answers no bearer key of the key token it registers")


def read_join(sl: dict, name: str):
    """A read's answer that joins two reads (unit `build: the join prints a read whose answer joins two reads`), read
    from the words of the row, the rule and the Terms, never from an action's name:
    - the row's `the answer carries each <Term> of the list with its <field> and its <field>, in the order <Atom>'s
      <Action> gives`: the records of that call's answer (the Term's `an <record> that <Atom>'s <Action> answers`), each
      carrying the fields named, in the order the call gives;
    - the Term's `whose <field> is <state>`: the records whose field is in that state (`whose effective status is
      pending`: the answer's effective status, Invitation Operation 42);
    - the Term's `whose <field> is no <what> that <Atom>'s <Action> answers for a <Term>` with the rule that says it
      (`<action> MUST NOT answer a <Term> whose <field Term> is the <what> <Atom>'s <Action> answers for a <Term>`,
      App check 62): the records whose field is not a value that call answers, the call made once for each member of
      the Term; a call that answers none gives no value and leaves nothing out.
    The match as a dict, or None where the row says no such answer; Unprinted where it says one and a word is not read."""
    lx = sl["lx"]
    row = lx.actions[name].row
    m = re.search(r"\bthe answer carries each (?P<term>[a-z ]+?) of the list \(Term (?P=term)\) with its (?P<f1>[a-z ]+?) and its "
                  r"(?P<f2>[a-z ]+?), in the order (?P<atom>[A-Z][A-Za-z ]*?)'s (?P<act>[A-Z][A-Za-z ]+?) gives\b", row)
    if not m:
        return None
    term, td = m.group("term"), lx.terms.get(m.group("term"))
    if td is None:
        raise Unprinted(f"the {name} row: Term {term}: the page has no such Term")
    hd = re.match(r"of a list, an? (?P<rec>[a-z]+) that (?P<atom>[A-Z][A-Za-z ]*?)'s (?P<act>[A-Z][A-Za-z ]+?) answers for a "
                  r"[a-z]+ naming ", td)
    sm = re.search(r", whose (?P<fld>[a-z ]+?) is (?P<st>[a-z-]+), ", td)
    im = re.search(r"\bwhose (?P<ifld>[a-z ]+?) is no (?P<what>[a-z ]+?) that (?P<patom>[A-Z][A-Za-z ]*?)'s "
                   r"(?P<pact>[A-Z][A-Za-z ]+?) answers for an? (?P<who>[a-z ]+?) \(Term (?P<iterm>[a-z ]+?)\)", td)
    if not (hd and sm and im):
        raise Unprinted(f"the {name} row: Term {term}: no word of its definition reads as `an <record> that <Atom>'s "
                        "<Action> answers for a <filter> naming ..., whose <field> is <state>, ... and whose <field> is no "
                        "<value> that <Atom>'s <Action> answers for a <Term>`")
    td_ = {**hd.groupdict(), **sm.groupdict(), **im.groupdict()}
    tm = type("M", (), {"group": staticmethod(lambda k: td_[k])})
    if (tm.group("atom"), tm.group("act")) != (m.group("atom"), m.group("act")):
        raise Unprinted(f"the {name} row: the answer's order is {m.group('atom')}'s {m.group('act')}, and Term {term} "
                        f"names {tm.group('atom')}'s {tm.group('act')}")
    alx = lx.atoms[tm.group("atom")]
    if alx.record != tm.group("rec") or tm.group("fld") not in alx.terms or not re.search(
            rf"(?:\[{re.escape(tm.group('act'))}\]|An admitted {re.escape(tm.group('act').lower())}) MUST answer the "
            rf"{re.escape(tm.group('fld'))} PER matching {tm.group('rec')}",
            alx.text) or tm.group("st") not in alx.members:
        raise Unprinted(f"the {name} row: Term {term}: `whose {tm.group('fld')} is {tm.group('st')}`: {tm.group('atom')}'s "
                        f"{tm.group('act')} answers no {tm.group('fld')} per {tm.group('rec')}, or no {tm.group('st')} state")
    # the field the invited-email Term names (`which invite passes ... as the invitation's invitee reference`)
    it = lx.terms.get(tm.group("iterm"), "")
    fm = re.search(rf"as the {tm.group('rec')}'s ([a-z ]+?)(?:,|;| for | and )", it)
    if not fm or fm.group(1) != tm.group("ifld") or tm.group("ifld") not in alx.fields:
        raise Unprinted(f"the {name} row: Term {tm.group('iterm')}: it names no `{tm.group('rec')}'s {tm.group('ifld')}` "
                        f"as the value Term {term} compares")
    pa = lx.atoms[tm.group("patom")]
    if tm.group("pact") not in pa.actions or not any(a.startswith("found(") and re.search(rf"\b{tm.group('what').replace(' ', '_')}\b", a)
                                                    for a in pa.actions[tm.group("pact")].answers):
        raise Unprinted(f"the {name} row: {tm.group('patom')}'s {tm.group('pact')} answers no found {tm.group('what')}")
    for f in (m.group("f1"), m.group("f2")):
        if f != tm.group("iterm") and f not in alx.fields:
            raise Unprinted(f"the {name} row: `with its {f}`: no field of {tm.group('atom')}'s {tm.group('rec')}, and "
                            f"no Term {term} names it")
    # the rule that says the second test (App check 62)
    rule = next(((lab, rm) for lab, t in sl["rules"].items() if (rm := re.match(
        rf"{re.escape(name)} MUST NOT answer an? {re.escape(term)} whose {re.escape(tm.group('iterm'))} is the "
        rf"{re.escape(tm.group('what'))} {re.escape(tm.group('patom'))}'s {re.escape(tm.group('pact'))} answers for an? "
        rf"{re.escape(tm.group('who'))}\b", t))), None)
    if rule is None:
        raise Unprinted(f"the {name} row: Term {term} leaves out an {tm.group('rec')} whose {tm.group('ifld')} a "
                        f"{tm.group('who')} holds, and no rule of the page says `{name} MUST NOT answer a {term} whose "
                        f"{tm.group('iterm')} is the {tm.group('what')} {tm.group('patom')}'s {tm.group('pact')} answers for a "
                        f"{tm.group('who')}`")
    return {"rule": rule[0], "term": term, "call": (tm.group("atom"), tm.group("act")), "status field": tm.group("fld"),
            "status": tm.group("st"), "field": tm.group("ifld"), "fields": [(m.group("f1"), None), (m.group("f2"), None)],
            "value call": (tm.group("patom"), tm.group("pact")), "value": tm.group("what"), "who": tm.group("who"),
            "iterm": tm.group("iterm")}


def read_join_answer(sl: dict, name: str, rj: dict, moves: list[dict]) -> dict:
    """The answer move of read_join's form: the items of the one call of the records' read that pass each test the
    Term and the rule say, each as a record of the fields the row names, in the order the call answers them."""
    lx = sl["lx"]
    alx = lx.atoms[rj["call"][0]]
    calls = [m for m in moves if m["kind"] == "call" and (m["atom"], m["action"]) == rj["call"] and not m.get("each")]
    vals = [m for m in moves if m["kind"] == "call" and (m["atom"], m["action"]) == rj["value call"] and m.get("each")]
    if len(calls) != 1 or len(vals) != 1:
        raise Unprinted(f"the {name} row: the answer's records are of {rj['call'][0]}'s {rj['call'][1]}, and its test of "
                        f"{rj['value call'][0]}'s {rj['value call'][1]} made for each {rj['who']}: the row makes "
                        f"{len(calls)} of the first and {len(vals)} of the second made for each")
    if rj["who"] not in lx.terms:
        raise Unprinted(f"{rj['rule']}: the page has no Term {rj['who']}")
    fields = []
    for f, _ in rj["fields"]:
        if f == rj["iterm"]:
            fields.append((camel(f), ("value", ("item field", camel(alx.fields[rj["field"]])))))
        else:
            fields.append((camel(alx.fields[f]), ("item field", camel(alx.fields[f]))))
    tests = [("tag", ("item field", camel(rj["status field"])), rj["status"]),
             ("none among", ("value", ("item field", camel(alx.fields[rj["field"]]))), vals[0]["place"], rj["value"])]
    return {"kind": "answer", "value": ("carry each", calls[0]["place"], tests, fields),
            "rule": f"the {name} row, {rj['rule']}, Term {rj['term']}"}


def read_join_checked(name: str, rj: dict, moves: list[dict]) -> None:
    """App check 62 read as a check of the moves (as the checks of the calls a rule names are): the answer's records
    pass the test the rule says, the one the Term's `whose <field> is no <value> that <call> answers` says, over the
    answers of that call; a print that answers a record without it stops, naming the rule."""
    ans = next((m for m in moves if m["kind"] == "answer"), None)
    v = ans["value"] if ans else None
    ok = isinstance(v, tuple) and v[0] == "carry each" and any(
        t[0] == "none among" and t[3] == rj["value"] and any(
            m["kind"] == "call" and m["place"] == t[2] and (m["atom"], m["action"]) == rj["value call"] and m.get("each")
            for m in moves) for t in v[2])
    if not ok:
        raise Unprinted(f"{rj['rule']}: the {name} step answers a {rj['term']} without leaving out one whose "
                        f"{rj['iterm']} is the {rj['value']} {rj['value call'][0]}'s {rj['value call'][1]} answers for a "
                        f"{rj['who']}")


# ---------------------------------------------------------------------------------------------------------------------
# A read whose answer is made of many calls' answers (unit `build: the join prints a read that calls for each record it
# answers`): a list worked out from earlier answers is a value like any other, and two things take one: the calls made
# for each record of it, and the answer. Six forms make every such list (assets/rewrite.md, the unit's step 3):
#   F1 beside      each item with the answer the call made for the same item gave, by position (`beside`)
#   F2 for a key   the answer of the call that was made for that key (`for key`)
#   F3 each once   the values that are not blank, the first of equals kept (`once`)
#   F4 pairs       each of one list with each of another, the first list's order first (`pairs`)
#   F5 placed      each item of a sequence with its number in it, from 1 (`placed`)
#   F6 keep, map   the items a test holds, each as a record (`keep list`, `map list`: today's `carry each`)
# A list worked out is bound once by a `let` move, and every use names it (`var`).

LIST_ROW = r"\bthe answer carries the tasks (?P<atom>[A-Z][A-Za-z ]*?)'s (?P<act>[A-Z][A-Za-z ]+?) answered, each with\b"

# each phrase of the row the form reads, in the order the row says them: what it makes of it is in list_read
LIST_PHRASES = [
    ("read of the list", "List's Read List (Bonds Key 21, Key 24)"),
    ("the sequence", "task Ordering's Read Order"),
    ("the tasks", "Task's Read with a window of one week (Term one week)"),
    ("assignments of each task", "Assignment's Active For and History For of each task Task's Read answers"),
    ("grants of the list", "Permissions' Read of a filter naming the scope `member` of the list as the action scope"),
    ("profiles of each actor id", "Profile's Read Profile of each non-blank actor id the answers of Task's Read and of "
     "Assignment's Active For and History For carry, of each person on the list Permissions' Read answers (Term person on "
     "the list) and of the list's author"),
    ("keeper of each actor", "Permissions' Read of a filter naming the scope `keeper` of each of those actor ids as the "
     "action scope, which finds the keeper of each that is an agent, and Profile's Read Profile of each keeper it finds"),
    ("due day", "Due Date's Read of its task id"),
    ("reaction", "Reaction's Count of its task id and, where Count answers a tally of one or more reaction names, "
     "Reaction's Look Up of each subject of a grant, active or revoked, Permissions' Read answers on the scope `member` of "
     "the list and the task id (Term task's reaction)"),
    ("setter", "Profile's Read Profile of each setter it finds, a person no longer on the list included, Permissions' Read "
     "of a filter naming the scope `keeper` of each setter as the action scope, which finds the keeper of each that is an "
     "agent, and Profile's Read Profile of each keeper it finds"),
    ("marks", "Calendar Time's Read of the caller as the place id, then Calendar Time's Day of the caller's place's place "
     "id and the due day (Term caller's place)"),
]
# what the answer carries, each by the words the row says it in
LIST_ANSWER = [
    ("tasks, assignment, history, place", "each with its active assignment, its history and its place in the sequence task "
     "Ordering's Read Order gives"),
    ("numbering", "the done tasks past the week and the removed tasks counted in that sequence's numbering"),
    ("order", "in the order task Ordering's Read Order gives, and no entry Task's Read did not answer and no task "
     "Ordering's Read Order did not give"),
    ("shown names", "each non-blank actor id it carries (each assignee, each completer) comes with its shown name, and a "
     "task Task's Read answered with a blank completer (a pending task) carries no completer's shown name"),
    ("due day", "the due day Due Date's Read of its task id answers, or none"),
    ("reaction", "its emoji where it has one, the reaction name of the task's reaction, its setter and its setter's shown "
     "name"),
    ("marks", "the mark overdue where the task is overdue and the mark due today where the task is due today"),
    ("persons", "the persons on the list, each with its shown name and, where it is an agent, its own name and its "
     "keeper's shown name, each as an item of its own, in the order Permissions' Read answers their active grants"),
    ("author", "the list's author List's Read List answers with its shown name and, where it is an agent, its own name and "
     "its keeper's shown name, each as an item of its own"),
]
# the name an answer holds a value under, where the row's words give a word and not the name (the screen and the tests
# read these names)
LIST_NAMES = {"active assignment": "assignment", "history": "history", "place": "place", "due day": "dueDay",
              "emoji": "reaction", "overdue": "overdue", "due today": "dueToday", "persons on the list": "persons",
              "tasks": "tasks", "author": "author", "completer's shown name": "completedByShownName",
              "assignee's shown name": "assigneeShownName", "shown name": "shownName", "actor id": "actorId",
              "reaction name": "reactionName", "setter": "setter", "setter's shown name": "setterShownName",
              "author's shown name": "authorShownName", "agent's own name": "agentName",
              "agent's keeper's shown name": "keeperShownName", "author's own name": "authorAgentName",
              "author's keeper's shown name": "authorKeeperShownName"}


def list_read(sl: dict, name: str):
    """The moves of a read whose answer is made of the answers of calls made for each record (the row's `the answer carries
    the tasks <Atom>'s <Action> answered, each with ...`), read from the words of the row, the Terms and the atoms; None
    where the row says no such answer; Unprinted naming the phrase where a word of the form is not there. Answers
    (row moves, the answer's value, the answer's rule), the places of the calls counted from the row's first call."""
    lx, R = sl["lx"], sl["R"]
    a = lx.actions[name]
    row = a.row
    m = re.search(LIST_ROW, row)
    if not m:
        return None
    at = 0
    for what, phrase in LIST_PHRASES:
        i = row.find(phrase, at)
        if i < 0:
            raise Unprinted(f"the {name} row: no `{phrase}` (the {what}) where the form reads it, after the words before it")
        at = i
    for what, phrase in LIST_ANSWER:
        if phrase not in row:
            raise Unprinted(f"the {name} row: no `{phrase}` (the {what} of the answer)")
    for term in ("shown name", "task's reaction", "person on the list", "overdue", "due today", "caller's place", "now",
                 "author of the list", "one week", "agent's keeper", "agent"):
        if term not in lx.terms:
            raise Unprinted(f"the {name} row: the page has no Term {term}")
    if not re.search(r"Term task's reaction", row) or "it carries no invitation" not in row:
        raise Unprinted(f"the {name} row: no `it carries no invitation` or no Term task's reaction")
    secs = re.match(r"[^;(]*?, (\d+) seconds\b", lx.terms["one week"])
    if not secs:
        raise Unprinted(f"the {name} row: Term one week gives no seconds")
    tk = lx.atoms[m.group("atom")]
    if (m.group("atom"), m.group("act")) != ("Task", "Read") or tk.record != "task":
        raise Unprinted(f"the {name} row: the answer's tasks are {m.group('atom')}'s {m.group('act')}, which no form reads")
    ids = lambda atom: camel(lx.atoms[atom].fields[{"Task": "task id", "Assignment": "task reference"}[atom]])
    fields = lambda atom: [camel(f) for f in lx.atoms[atom].fields.values()]
    asg = lx.atoms["Assignment"]
    prm = lx.atoms["Permissions"]
    subject = camel(prm.fields["subject reference"])
    scope_f = camel(prm.fields["action scope"])
    status_f = camel(prm.fields["status"])
    assignee = camel(asg.fields["assignee reference"])
    day = lx.atoms["Calendar Time"]
    day_start, day_end = camel(day.fields["day start"]), camel(day.fields["day end"])
    due_day = camel(lx.atoms["Due Date"].fields["due day"])
    author_f = camel(lx.atoms["List"].fields["author"])
    completer = camel(tk.fields["completer"])
    state = camel(tk.fields["task state"])
    task_id = camel(tk.fields["task id"])
    prof = lx.atoms["Profile"]
    read_profile = lx.atoms["Profile"].actions["Read Profile"].answers[0]
    if "display_name" not in read_profile:
        raise Unprinted(f"the {name} row: Profile's Read Profile answers no display name (Term shown name)")
    display = camel("display_name")
    ctr = [0]

    def fresh(b):
        ctr[0] += 1
        return f"{b}{ctr[0]}"

    A = lambda n: ("answer", n)
    var = lambda n: ("var", n)
    fld = lambda f, e: ("field", f, e)
    moves: list[dict] = []
    place = [0]

    def call(atom, action, args, each=None, rule=""):
        mv = {"kind": "call", "place": place[0], "atom": atom, "action": action, "args": args, "see": False,
              "each": ({"over": [], "list": each, "held": True} if each is not None else None), "key filter": False,
              "when": None, "seam": None, "rule": f"the {name} row" + rule}
        place[0] += 1
        moves.append(mv)
        return mv

    def let(n, v):
        moves.append({"kind": "let", "name": n, "value": v, "rule": f"the {name} row"})
        return ("list var", n)

    def cinput(atom, action):
        ins = lx.atoms[atom].actions[action].inputs
        out = []
        for i in ins:
            if i in ("list id", "sequence key"):
                out.append(("input", "list id"))
            elif i == "window":
                out.append(("seconds", int(secs.group(1))))
            else:
                raise Unprinted(f"the {name} row: {R.possessive(atom)} {action} takes `{i}`, which the row's words do not give")
        return out

    # the sequence's places, the tasks and the grants: calls made once
    rl = call("List", "Read List", cinput("List", "Read List"), rule=", Bonds Key 21, Key 24")
    if "none" not in lx.atoms["List"].actions["Read List"].answers:
        raise Unprinted(f"the {name} row: List's Read List answers no none (Bonds Key 24)")
    moves.append({"kind": "refuse", "code": "not-known", "if": ("tag is", rl["place"], "none"),
                  "rule": "Bonds Key 24, Execution Contract Refusal 3 (the row's own Read List, Bonds Key 21)"})
    seq = call("task Ordering", "Read Order", cinput("task Ordering", "Read Order"))
    tsk = call("Task", "Read", cinput("Task", "Read"))
    tasks = let("tasks", ("items", A(tsk["place"])))
    task_ids = let("taskIds", ("map list", "t", tasks, fld(task_id, var("t"))))
    act = call("Assignment", "Active For", [("item",)], each=task_ids)
    his = call("Assignment", "History For", [("item",)], each=task_ids)
    scope = ("join", [("input", "list id"), ("text", ":member")])
    grants_call = call("Permissions", "Read", [("filter", [(scope_f, scope)])])
    grants = ("items", A(grants_call["place"]))
    active_g = ("keep list", "g", grants, ("tagged", fld(status_f, var("g")), "active"))
    people = let("people", ("map list", "g", active_g, fld(subject, var("g"))))
    all_subjects = let("subjects", ("once", [("map list", "g", grants, fld(subject, var("g")))]))
    # each actor id the answers carry, once (F3): the completers, the assignees of the active assignments and of the
    # histories, the persons on the list and the list's author
    actors = let("actors", ("once", [
        ("map list", "t", tasks, ("value", fld(completer, var("t")))),
        ("map list", "x", ("items", A(act["place"])), fld(assignee, ("value", var("x")))),
        ("bind", "h", ("items", A(his["place"])), ("map list", "x", ("items", var("h")), fld(assignee, var("x")))),
        people, ("list", [fld(author_f, ("value", A(rl["place"])))])]))
    pro1 = call("Profile", "Read Profile", [("item",)], each=actors)
    kg1 = call("Permissions", "Read", [("filter", [(scope_f, ("join", [("item",), ("text", ":keeper")]))])], each=actors)
    keepers1 = let("keepers", ("once", [("bind", "k", ("items", A(kg1["place"])),
                                        ("list", [fld(subject, ("only", var("k")))]))]))
    pro2 = call("Profile", "Read Profile", [("item",)], each=keepers1)
    due = call("Due Date", "Read", [("item",)], each=task_ids)
    cnt = call("Reaction", "Count", [("item",)], each=task_ids)
    counted = let("counted", ("map list", "r", ("keep list", "r", ("beside", task_ids, A(cnt["place"])),
                                                ("nonempty", fld("p1", var("r")))), fld("p0", var("r"))))
    asked = let("asked", ("pairs", counted, all_subjects))
    lku = call("Reaction", "Look Up", [fld("p1", ("item",)), fld("p0", ("item",))], each=asked)
    held = let("held", ("keep list", "r", ("beside", asked, A(lku["place"])), ("nonempty", fld("p1", var("r")))))
    setters = let("setters", ("once", [("map list", "h", held, fld("p1", fld("p0", var("h"))))]))
    pro3 = call("Profile", "Read Profile", [("item",)], each=setters)
    kg2 = call("Permissions", "Read", [("filter", [(scope_f, ("join", [("item",), ("text", ":keeper")]))])], each=setters)
    keepers2 = let("setterKeepers", ("once", [("bind", "k", ("items", A(kg2["place"])),
                                              ("list", [fld(subject, ("only", var("k")))]))]))
    pro4 = call("Profile", "Read Profile", [("item",)], each=keepers2)
    call("Calendar Time", "Read", [("caller",)])
    dated = let("dated", ("keep list", "r", ("beside", tasks, A(due["place"])),
                          ("all", [("tagged", fld("p1", var("r")), "found"),
                                   ("tagged", fld(state, fld("p0", var("r"))), "pending")])))
    dayc = call("Calendar Time", "Day", [("caller",), fld(due_day, ("value", fld("p1", ("item",))))], each=dated)
    day_ids = let("datedIds", ("map list", "r", dated, fld(task_id, fld("p0", var("r")))))

    def shown_fn(fname, keys, prof_p, kg_p, kkeys, kprof_p):
        """Term shown name, one function of an actor id over the three answers that tell it: the profile, the keeper's
        grant, the keeper's profile; `a former member` where Read Profile finds none (Term shown name)."""
        plain = lambda ks, p, x: ("if", ("tagged", ("for key", ks, A(p), x), "found"),
                                  fld(display, ("value", ("for key", ks, A(p), x))), ("text", "a former member"))
        keeper = fld(subject, ("only", ("for key", keys, A(kg_p), var("a"))))
        body = ("if", ("is blank", var("a")), ("nothing",),
                ("if", ("is absent", keeper), plain(keys, prof_p, var("a")),
                 ("join", [plain(keys, prof_p, var("a")), ("text", ", for "), plain(kkeys, kprof_p, keeper)])))
        moves.append({"kind": "let", "name": fname, "value": ("fn", "a", body), "rule": f"the {name} row, Term shown name"})
        # the agent's parts for the render (Term shown name): its own name and its keeper's shown name, each an item of its own
        keeper_of = lambda x: fld(subject, ("only", ("for key", keys, A(kg_p), x)))
        out = lambda x: ("apply", fname, x)
        out.parts = lambda x: (("not", ("is absent", keeper_of(x))),
                               [(LIST_NAMES["agent's own name"], plain(keys, prof_p, x)),
                                (LIST_NAMES["agent's keeper's shown name"], plain(kkeys, kprof_p, keeper_of(x)))])
        return out

    shown1 = shown_fn("shown", actors, pro1["place"], kg1["place"], keepers1, pro2["place"])
    shown2 = shown_fn("setterShown", setters, pro3["place"], kg2["place"], keepers2, pro4["place"])
    blank = ("blank",)
    named = lambda x: ("record", [(camel(f), fld(camel(f), x)) for f in lx.atoms["Assignment"].fields.values()]
                       + [(LIST_NAMES["assignee's shown name"], shown1(fld(assignee, x)))])
    nowv = ("injected", "now")

    def row_of(idv, n):
        tv = var("task")
        active = ("for key", task_ids, A(act["place"]), idv)
        history = ("for key", task_ids, A(his["place"]), idv)
        duev = ("for key", task_ids, A(due["place"]), idv)
        dayv = ("for key", day_ids, A(dayc["place"]), idv)
        h1 = ("only", ("keep list", "h", held, ("same", fld("p0", fld("p0", var("h"))), idv)))
        by = ("value", fld(completer, tv))
        body = ("record+",
                [(f, fld(f, tv)) for f in fields("Task")] + [
                    (LIST_NAMES["place"], n),
                    (LIST_NAMES["active assignment"], ("if", ("tagged", active, "assignment"), named(("value", active)), blank)),
                    (LIST_NAMES["history"], ("list of", ("map list", "x", ("items", history), named(var("x"))))),
                    (LIST_NAMES["due day"], ("if", ("tagged", duev, "found"), fld(due_day, ("value", duev)), blank)),
                    (LIST_NAMES["emoji"], ("if", ("is absent", h1), blank, ("record", [
                        (LIST_NAMES["reaction name"], ("only", fld("p1", h1))),
                        (LIST_NAMES["setter"], fld("p1", fld("p0", h1))),
                        (LIST_NAMES["setter's shown name"], ("apply", "setterShown", fld("p1", fld("p0", h1))))])))],
                [(("not", ("is blank", by)), [(LIST_NAMES["completer's shown name"], shown1(by))]),
                 (("not", ("is absent", dayv)), [
                     (LIST_NAMES["overdue"], ("truth", ("not", ("precedes", nowv, fld(day_end, dayv))))),
                     (LIST_NAMES["due today"], ("truth", ("all", [("not", ("precedes", nowv, fld(day_start, dayv))),
                                                                 ("precedes", nowv, fld(day_end, dayv))])))])])
        return ("let in", [("task", ("for key", task_ids, tasks, idv))], body)

    placed = ("placed", ("items", A(seq["place"])))
    answered = ("keep list", "r", placed, ("holds", task_ids, fld("p0", var("r"))))
    tasks_out = ("list of", ("map list", "r", answered, row_of(fld("p0", var("r")), fld("p1", var("r")))))
    parts1 = shown1.parts         # the parts of the first shown name function (the one over the persons and the author)
    pcond, pitems = parts1(var("p"))
    persons = ("list of", ("map list", "p", ("once", [people]), ("record+", [
        (LIST_NAMES["actor id"], var("p")), (LIST_NAMES["shown name"], shown1(var("p")))], [(pcond, pitems)])))
    author = fld(author_f, ("value", A(rl["place"])))
    acond, aitems = parts1(author)
    aitems = [(LIST_NAMES["author's own name"], aitems[0][1]), (LIST_NAMES["author's keeper's shown name"], aitems[1][1])]
    answer = ("record+", [(LIST_NAMES["tasks"], tasks_out), (LIST_NAMES["persons on the list"], persons),
                          (LIST_NAMES["author"], author), (LIST_NAMES["author's shown name"], shown1(author))],
              [(acond, aitems)])
    return moves, answer, f"the {name} row"


def list_read_checked(name: str, moves: list[dict]) -> None:
    """What the row says of the calls and the answer of a read that calls for each record it answers (list_read), read as a
    check of the moves: a print that makes a call for a record its source did not answer, makes a Look Up where Count
    answers none, leaves a task out of its order or renumbers a place, or leaves a keeper unread, stops, naming it."""
    lets = {m["name"]: m["value"] for m in moves if m["kind"] == "let"}
    calls = [m for m in moves if m["kind"] == "call"]
    at = lambda atom, action: [m for m in calls if (m["atom"], m["action"]) == (atom, action)]
    bad = lambda why: Unprinted(f"the {name} row: {why}")
    tr = at("Task", "Read")
    ro = at("task Ordering", "Read Order")
    if len(tr) != 1 or len(ro) != 1:
        raise bad(f"{len(tr)} calls of Task's Read and {len(ro)} of task Ordering's Read Order, and one of each is the row's")
    if lets.get("tasks") != ("items", ("answer", tr[0]["place"])) or not (
            isinstance(lets.get("taskIds"), tuple) and lets["taskIds"][:3] == ("map list", "t", ("list var", "tasks"))):
        raise bad("a task the calls are made for is not one Task's Read answered")
    for atom, action in (("Assignment", "Active For"), ("Assignment", "History For"), ("Due Date", "Read"),
                         ("Reaction", "Count")):
        got = at(atom, action)
        if len(got) != 1 or not got[0]["each"] or got[0]["each"].get("list") != ("list var", "taskIds"):
            raise bad(f"{atom}'s {action} is not made for each task Task's Read answered, and for no other")
    cnt, lku = at("Reaction", "Count")[0], at("Reaction", "Look Up")
    cv = lets.get("counted")
    if len(lku) != 1 or not lku[0]["each"] or lku[0]["each"].get("list") != ("list var", "asked") or not (
            lets.get("asked", ("",))[:2] == ("pairs", ("list var", "counted")) and isinstance(cv, tuple) and cv[0] == "map list"
            and cv[2][0] == "keep list" and cv[2][2] == ("beside", ("list var", "taskIds"), ("answer", cnt["place"]))
            and cv[2][3][0] == "nonempty"):
        raise bad("Reaction's Look Up is made where Reaction's Count of the task answers no reaction name")
    ans = next((m for m in moves if m["kind"] == "answer"), None)
    tasks_out = ans["value"][1][0][1][1] if ans and ans["value"][0] in ("record", "record+") and ans["value"][1][0][1][0] == "list of" else None
    ok = (isinstance(tasks_out, tuple) and tasks_out[0] == "map list" and isinstance(tasks_out[2], tuple)
          and tasks_out[2][0] == "keep list" and tasks_out[2][2] == ("placed", ("items", ("answer", ro[0]["place"])))
          and tasks_out[2][3][:2] == ("holds", ("list var", "taskIds")))
    if not ok:
        raise bad("the answer's tasks are not each task Task's Read answered, in the order task Ordering's Read Order gives, "
                  "each with its own number in that sequence (a task left out of its order, or a place renumbered)")
    for who, src, ids in (("each actor id", "actors", "actors"), ("each setter", "setters", "setters")):
        reads = [m for m in at("Permissions", "Read") if m["each"] and m["each"].get("list") == ("list var", src)]
        profs = [m for m in at("Profile", "Read Profile") if m["each"] and m["each"].get("list") == ("list var", src)]
        keeps = [m for m in at("Profile", "Read Profile") if m["each"] and m["each"].get("list") in (
            ("list var", "keepers"), ("list var", "setterKeepers"))]
        if len(reads) != 1 or len(profs) != 1 or not keeps:
            raise bad(f"the keeper of {who} is not read (Permissions' Read of the scope `keeper` of each, then Profile's Read "
                      "Profile of each keeper it finds)")


def map_places(e, f):
    """A value of the moves with each place an `answer` names put through f."""
    if isinstance(e, tuple) and e and e[0] == "answer":
        return ("answer", f(e[1]))
    if isinstance(e, tuple):
        return tuple(map_places(x, f) if isinstance(x, (tuple, list)) else x for x in e)
    if isinstance(e, list):
        return [map_places(x, f) for x in e]
    return e


def step_moves(sl: dict, name: str, flow: dict) -> list[dict]:
    """An action's moves in the order the page states (Term refusal order): Session's Validate of the call's session
    (App answer 34, App answer 1), the agent's denial (App check 43, Term human actions), the gate (App permission 1,
    App permission 2, App answer 33), a malformed input (App answer 9, App answer 10), the row's calls with their
    arguments and branches, the read App check 1 confirms among them followed by its referential integrity check (Bonds
    Key 24 by the Actions section), and the answer (App answer 3, or the row's `the action answers ...`)."""
    R, lx, rules = sl["R"], sl["lx"], sl["rules"]
    # a rule that names the action and that no form here prints keeps the action on app.ts
    # (App check 5, App answer 4 and App answer 15 are gone from Shared Todo's page since the unit `app: the designs'
    # moves that need no ruling`: Task's Read Active answers no done task, and a row names its own answer)
    printed = {"App answer 1", "App answer 12", "App answer 34", "App answer 9", "App answer 10", "App answer 32",
               "App answer 33", "App answer 35", "App check 43", "App check 83", "App check 52", "App check 1", "App answer 3",
               "App answer 16"}
    longer = [n for n in lx.actions if n != name and name in n]
    rj = read_join(sl, name)
    lr = list_read(sl, name)
    drawn = draw_rules(sl, name)
    gates = second_gates(sl, name)
    denials = permitted_denials(sl, name)
    ans_refs, ans_held = answer_refusals(sl, name)
    repeats = repeat_answers(sl, name)
    app_in = [i["name"] for i in flow["inputs"]]
    inrefs = input_refusals(sl, name, app_in)
    guards = call_guards(sl, name)
    keeps = call_keeps(sl, name)
    keepers = keeper_grants(sl, name)
    for lab, t in rules.items():
        if lab in {k["rule"] for k in keeps} or lab in {k["rule"] for k in keepers} or (rj and lab == rj["rule"]):
            continue
        if lab in printed or lab in drawn or lab in {g["rule"] for g in gates} or lab in {d["rule"] for d in denials} \
                or lab in {r["rule"] for r in ans_refs} or lab in ans_held or lab in {r["rule"] for r in repeats} \
                or lab in {r["rule"] for r in inrefs} or lab in {g_["rule"] for g_ in guards} or lab.startswith("Bond instance") \
                or (sl["verdicts"].get(lab) == "resolved" and sl["forms"].get(lab) in ("gate", "ungated")):
            continue
        for n in longer:        # `sign in` is not named where `sign in with a provider` is
            t = t.replace(n, "")
        if re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", t):
            if sl["verdicts"].get(lab) == "not lowered here" and "at the seam" not in t:
                continue        # a deployment's bound, checked at start (host.ts), and no step of the action
            raise Unprinted(f"{lab} names {name}, and no form of the step prints it")
    said = {k["when"]["answers"] for k in flow["calls"] if k.get("when")}
    for m in ([] if lr else re.finditer(r"\bwhere (?:it answers ([^,;]+),|none is ([^,;(][^,;]*), (?!no further call;))", lx.actions[name].row)):
        if m.group(2) and re.search(rf"\bof the {re.escape(m.group(2))} one\b", lx.actions[name].row):
            continue        # `Rotate of the effective-active one ..., or, where none is effective-active, Register` (read below)
        if m.group(1) is None or branch_word(m.group(1), False) is None:
            raise Unprinted(f"the {name} row: `{m.group(0)}`: a branch on an answer's contents (the form `when` on "
                            "contents)")
    nw = none_where(lx.actions[name].row)
    for m in ([] if lr else re.finditer(r"\bwhere ([A-Z][A-Za-z ]*?) (does not answer|answers) ([^,;]+),", lx.actions[name].row)):
        if one_at_most(lx.actions[name].row, m.group(1)) or (nw and m.start() == nw.start("action") - len("where ")):
            continue
        # `where Look Up answers a reaction name, one at most ...` (clear reaction) and `or none where Read Profile
        # answers none` (who am I) are read below; any other is a branch the resolver reads (`where Permitted does not
        # answer permitted,`, `where Destroy answers destroyed,`), or a branch on a value inside an answer, which no form
        # reads
        if branch_word(m.group(3), m.group(2) == "does not answer") not in said:
            raise Unprinted(f"the {name} row: `{m.group(0)}`: a branch on an answer's contents (the form `when` on contents)")
    # a branch on a named call's refusal (`Calendar Time's Change ...; where it answers not-known, ... Calendar Time's
    # Open of ...`, set my place): that call is made seeing its refusal (its answer, not the action's), the call the
    # branch names is made where it refused so, and every other refusal it answers is the action's, passed through
    # unchanged (Execution Contract Partial failure 1)
    seen: dict[int, set] = {}
    for k in flow["calls"]:
        w = k.get("when")
        c = flow["calls"][w["call"]] if w else None
        if c and w["answers"] in lx.atoms[c["atom"]].actions[c["action"]].refuses:
            seen.setdefault(w["call"], set()).add(w["answers"])
    if flow.get("read") and not lr and not (nw and flow["read"].get("field")):
        raise Unprinted(f"the {name} row is a read: its join prints as assets/design/shape/read.md designs it")
    a = lx.actions[name]
    app_inputs = [i["name"] for i in flow["inputs"]]
    optional = {i["name"] for i in flow["inputs"] if i["optional"]}
    moves: list[dict] = []
    place = 0

    def call(atom, action, args, see=False, when=None, rule=""):
        nonlocal place
        mv = {"kind": "call", "place": place, "atom": atom, "action": action, "args": args, "see": see,
              "when": when, "rule": rule}
        place += 1
        moves.append(mv)
        return mv

    if flow["session"]:
        moves.append({"kind": "no session", "rule": "App answer 34"})
        v = call("Session", "Validate", [("session",)], see=True, rule="App answer 1")
        moves.append({"kind": "refuse", "code": "invalid", "carry": ("value", ("answer", v["place"])),
                      "if": ("tag is not", v["place"], "valid"), "rule": "App answer 1, App answer 12"})
        if sl["humans"] is None:
            raise Unprinted("Term human actions: the page has no such Term")
        if name in sl["humans"] or name == "who I act for":
            # App check 43 (a human action, called by an actor of the actor type ai) and App check 83 (who I act for,
            # called by an actor of the actor type human): the actor type is read by Actor Identity's Read Actor of the caller
            ai = name in sl["humans"]
            rule = "App check 43" if ai else "App check 83"
            if f"Actor Identity's Read Actor of the caller answers an actor of the actor type {'ai' if ai else 'human'}" \
                    not in sl["rules"].get(rule, ""):
                raise Unprinted(f"{rule}: no rule says Read Actor of the caller and the actor type it refuses")
            p = call("Actor Identity", "Read Actor", [("caller",)], rule=rule)
            moves.append({"kind": "refuse", "code": "denied", "if": ("field is", p["place"], "actorType", "ai" if ai else "human"),
                          "rule": rule})
    elif any(c.atom == "Session" and c.action == "Validate" for c in a.calls):
        raise Unprinted(f"the {name} row calls Session's Validate itself")
    if flow["gate"]:
        g = flow["gate"]
        scope = lx.scopes.get(g["standing"])
        if lx.gates is None and scope != f"<{g['on']}>:{g['standing']}":
            raise Unprinted(f"{g['rule']}: Term list scope gives no scope `{g['standing']}` of the {g['on']}")
        of = ("caller",) if g["on"] == "caller" else ("input", g["on"])
        p = call("Permissions", "Permitted", [("caller",), ("join", [of, ("text", f":{g['standing']}")])],
                 rule=g["rule"])
        moves.append({"kind": "refuse", "code": "denied", "if": ("tag is not", p["place"], "permitted"),
                      "rule": f"{g['rule']}, App answer 33"})
    for g in gates:       # a second gate, in the page's order (Term need permission; Term refusal order)
        if g["on"] not in app_inputs:
            raise Unprinted(f"{g['rule']}: no input of the {name} row names the {g['noun']}")
        p = call("Permissions", "Permitted", [("caller",), ("join", [("input", g["on"]), ("text", f":{g['standing']}")])],
                 rule=g["rule"])
        moves.append({"kind": "refuse", "code": "denied", "if": ("tag is not", p["place"], "permitted"),
                      "rule": f"{g['rule']}, App answer 33"})
    # the row's calls and their arguments, read before the refusals that come ahead of them, which name their inputs
    row_moves, prior, flow_place = [], [], []    # flow_place: each of the flow's calls, its place among the row's
    if lr:        # a read that calls for each record it answers: the calls the form reads (list_read), no row's loop
        row_moves = lr[0]
        prior = [x for x in row_moves if x["kind"] == "call"]
    for fi, (k, c) in enumerate([] if lr else zip(flow["calls"], a.calls)):
        if (c.atom, c.action) != (k["atom"], k["action"]):
            raise Unprinted(f"the {name} row: the flow's calls and the row's differ at {c.atom} {c.action}")
        words = call_words(a.row, c.at, c.atom, c.action, R, a.calls)
        raw, depth = a.row[c.at:], 0      # the call's words with their parentheses, to the next `;` outside one
        for j, ch in enumerate(raw):
            depth += (ch == "(") - (ch == ")")
            if ch == ";" and depth == 0:
                raw = raw[:j]
                break
        if re.match(r" follow(?:s|ing)(?: it)?\b", words):
            # a call the row marks as following the call before (`Permissions' Grant follows it`): the bonds owe it
            # (Bonds Follow-up 1, Follow-up 3), the driver makes it and its answer takes this place, where the call
            # before answered what the follow-up offer names
            before = prior[-1] if prior else None
            f = next((f for f in sl["follows"].get(f"{before['atom']} {before['action']}", []) if before
                      and (f["atom"], f["action"]) == (c.atom, c.action)), None)
            if f is None:
                raise Unprinted(f"the {name} row: {R.possessive(c.atom)} {c.action} follows a call no follow-up offer "
                                "names (gen/shared_todo_owed.ts)")
            mv = {"kind": "followed", "place": len(prior), "after": before["place"], "arm": f["answering"],
                  "atom": c.atom, "action": c.action, "args": [], "rule": f["bond"]}
        else:
            each, found = {}, {}
            args = call_args(sl, name, c, prior, app_inputs, each, found)
            # the Bond instance that pairs an argument on its key, the call carrying the offer's key as the value of
            # the need it serves (Bond instance 10: the task id as Reaction's item reference)
            paired = sorted({sl["inst_labels"][(offer, key, inst)] for offer, key, inst, _ in sl["insts"]
                             if inst == c.atom and (offer, key, inst) in sl["inst_labels"]
                             and ("input", key) in args}, key=lambda l: int(l.split()[-1]))
            when = (flow_place[k["when"]["call"]], branch_test(lx, name, flow["calls"][k["when"]["call"]],
                                                                 k["when"]["answers"])) if k.get("when") else None
            wl = [call_words(a.row, x.at, x.atom, x.action, R, a.calls) for x in a.calls]
            said = lambda t_: bool(re.search(r"\bwhere the caller is an agent\b", t_))
            trailing = lambda t_: bool(re.search(r"where the caller is an agent(?: and where [A-Z][A-Za-z ]*? answers [^,;]+)?,\s*$", t_))
            if guards and when is None and ((said(wl[fi]) and not trailing(wl[fi])) or (fi and trailing(wl[fi - 1]))
                                            or (re.search(r"\band\s*$", wl[fi]) and fi + 1 < len(wl) and said(wl[fi + 1])
                                                and not trailing(wl[fi + 1]))):
                gp = next((q for q in prior if q["kind"] == "call" and (q["atom"], q["action"]) == ("Actor Identity", "Read Actor")
                           and q["args"] == [("caller",)]), None)
                if gp is None:
                    raise Unprinted(f"{guards[0]['rule']}: the {name} row makes no Read Actor of the caller ahead of "
                                    f"`where the caller is an agent`")
                when = (gp["place"], guards[0]["arm"])
            if when and k.get("when") and k["when"]["call"] in seen and when[1] in seen[k["when"]["call"]]:
                when = (when[0], ("refusal", when[1]))
            for q in reversed(prior):
                if when is None and q["kind"] == "call" and (o := one_at_most(a.row, q["action"])) \
                        and (o.group(2) or c.atom) == c.atom and o.group(3) == c.action:
                    when = (q["place"], ("holds one",))
                    break
            if gm := re.search(r"(?:^|; )where the call carries an? ([a-z ]+), $", re.sub(r" +", " ", a.row[:c.at].lstrip("| "))):
                # `where the call carries a request key, <call>`: made only where that input is there and not blank
                if gm.group(1) not in optional or when is not None:
                    raise Unprinted(f"the {name} row: `where the call carries a {gm.group(1)},`: no optional input of the "
                                    "row, or a call that stands under another branch too")
                when = (None, ("carries", gm.group(1)))
            mv = {"kind": "call", "place": len(prior), "atom": c.atom, "action": c.action, "args": args,
                  "see": fi in seen, "each": each or None,
                  "key filter": bool(re.search(r"\bKey 24\b", raw)),     # `(Bonds Key 21, Key 24)` said of the call's filter
                  "when": when, "seam": seam_of(sl, name, c, prior, app_inputs),
                  **({"if found": found["value"]} if found else {}),
                  **({"if none": next((q["if found"] for q in reversed(prior) if q.get("if found")), None)}
                     if fi and re.search(r"\bwhere none is [a-z-]+,\s*$", call_words(
                         a.row, a.calls[fi - 1].at, a.calls[fi - 1].atom, a.calls[fi - 1].action, R, a.calls)) else {}),
                  "rule": f"the {name} row" + "".join(f", {l}" for l in paired)}
        row_moves.append(mv)
        prior.append(mv)
        for tm in re.finditer(r"\bthen (" + "|".join(re.escape(t) for t in terms_of_calls(sl)) + r"), the person being "
                              r"(the caller|the [a-z ]+? [A-Z][A-Za-z ]*? answers)",
                              a.row[c.at:(a.calls[fi + 1].at if fi + 1 < len(a.calls) else len(a.row))]) \
                if terms_of_calls(sl) else []:
            row_moves.extend(term_calls(sl, name, tm.group(1), tm.group(2), prior, app_inputs))
        if fi in seen:
            row_moves.append({"kind": "refuse", "pass": True, "if": ("refused but", mv["place"], sorted(seen[fi])),
                              "rule": f"the {name} row, Execution Contract Partial failure 1"})
        if re.search(r"\bBonds Key 33\b", raw) and mv["kind"] == "call":
            # the row's call that makes Bonds Key 33's confirm: of the record it answers whose offered key is the child
            # id the call carries, that it carries the key value the call carries (the field whose Term names the key),
            # or not-known (Key 34)
            alx = lx.atoms[c.atom]
            child = next((i for i in app_inputs if i in alx.fields and re.search(
                rf"^Term offer key: key {re.escape(i)};", alx.text, re.M)), None)
            keyf = next(((f, i) for f in alx.fields for i in app_inputs if i != child
                         and (f == i or alx.terms.get(f, "").startswith(f"the {i} naming"))), None)
            if child is None or keyf is None:
                raise Unprinted(f"the {name} row: {R.possessive(c.atom)} {c.action} makes Bonds Key 33's confirm, and "
                                f"no field of {c.atom}'s records names a key the call carries")
            if alx.actions[c.action].answers[:1] == [alx.records] or "matching" in " ".join(alx.actions[c.action].answers):
                # the call is the offering atom's read: the confirm is of the records it answers
                row_moves.append({"kind": "refuse", "code": "not-known", "rule": "Bonds Key 33, Key 34",
                                  "if": ("no record carrying", mv["place"], alx.fields[child], ("input", child),
                                         alx.fields[keyf[0]], ("input", keyf[1]))})
            else:
                # the confirm ahead of the call, by the read the offer of the child's key names (`calls Read Task`,
                # Bonds Key 22), with no step between it and the call (Key 33)
                m = re.search(rf"^Term offer key: key {re.escape(child)};[^\n]*?\bcalls ([A-Z][A-Za-z ]+?)\.", alx.text, re.M)
                if not m or alx.actions[m.group(1)].inputs != [child]:
                    raise Unprinted(f"the {name} row: Bonds Key 33's confirm of {c.atom}'s {child}: its offer names no "
                                    f"read of the {child} alone")
                row_moves.pop()
                prior.pop()
                conf = {"kind": "call", "place": len(prior), "atom": c.atom, "action": m.group(1),
                        "args": [("input", child)], "see": False, "when": None, "rule": "Bonds Key 33, Key 22"}
                row_moves.append(conf)
                prior.append(conf)
                row_moves.append({"kind": "refuse", "code": "not-known", "rule": "Bonds Key 33, Key 34",
                                  "if": ("record lacks", conf["place"], alx.fields[keyf[0]], ("input", keyf[1]))})
                mv["place"] = len(prior)
                row_moves.append(mv)
                prior.append(mv)
        flow_place.append(mv["place"])
    for i, inp in enumerate(app_inputs):     # App answer 9, App answer 10, in the Inputs column's order
        # the first call the row names that takes the input, and of those the first one of whose rules answers a
        # refusal for it (App answer 9: `an input of an atom call the row names one of whose rules answers a refusal
        # for that input`); a read that answers nothing for it (Task's Read Active, Operation 97) is passed over
        takes = [m for m in row_moves if m["kind"] == "call" and ("input", inp) in m["args"]]
        first, code = (takes[0] if takes else None), "invalid-request"
        for m in takes:
            atom_inp = lx.atoms[m["atom"]].actions[m["action"]].inputs[m["args"].index(("input", inp))]
            c = malformed_refusal(sl, m["atom"], m["action"], atom_inp)
            if c is None:
                continue
            first, code = m, c
            break
        if first:
            atom_inp = lx.atoms[first["atom"]].actions[first["action"]].inputs[first["args"].index(("input", inp))]
        whole, blank_ok = False, False
        if first:     # the atom's own reading of its input's type (lower_actions.py's input_type)
            whole, blank_ok = atom_input_type(first["atom"], first["action"], atom_inp, lx)
        moves.append({"kind": "refuse", "code": code, "if": ("malformed", inp, inp in optional or blank_ok, whole),
                      "rule": "App answer 9" if code != "invalid-request" else "App answer 10"})
    for r_ in inrefs:      # a refusal on the call's inputs alone, after a malformed input's and ahead of every call
        moves.append({"kind": "refuse", "code": r_["code"], "if": ("test", r_["test"]), "rule": r_["rule"]})
    for k in flow["checks"]:
        if k["rule"] == "App check 1" and k["form"] == "confirm" and k.get("per action"):
            # `the read of Task the action's row names answers the task id` (Shared Todo since the unit `app: the
            # designs' moves that need no ruling`): the read is the row's own call, Task's Read with the window its
            # words give or Task's Read Active, printed in the row's place with its arguments; the not-known of Bonds
            # Key 24 (the Actions section) follows it, ahead of the row's next call, where it answers no record
            # carrying the task id the call carries
            if not sl["ri"]:
                raise Unprinted("App check 1: the Actions section names no referential integrity check of it")
            atom, action = k["call"]["atom"], k["per action"][name]["action"]
            key = k["answers"].get("record carrying")
            at = next((j for j, mv in enumerate(row_moves) if mv["kind"] == "call"
                       and (mv["atom"], mv["action"]) == (atom, action)), None)
            if at is None or key not in app_inputs or key not in lx.atoms[atom].fields:
                raise Unprinted(f"App check 1: the {name} row's {R.possessive(atom)} {action}, or the {key} it answers, "
                                "is not read here")
            row_moves.insert(at + 1, {"kind": "refuse", "code": "not-known", "rule": "App check 1, Bonds Key 24 (the "
                                      "Actions section)", "if": ("no record", row_moves[at]["place"],
                                                                 lx.atoms[atom].fields[key], ("input", key))})
        else:
            raise Unprinted(f"{k['rule']}: the check's form ({k['form']}) is not printed")
    for g_ in guards:       # the calls the rule names are in the row, each made where the Read Actor answered the actor type
        gp = next((q for q in row_moves if q["kind"] == "call" and (q["atom"], q["action"]) == ("Actor Identity", "Read Actor")
                   and q["args"] == [("caller",)]), None)
        def under(q):       # made where the Read Actor answered the actor type, or where a read made only so answered a list holding one
            w_ = q["when"]
            rd = next((x for x in row_moves if x["kind"] == "call" and w_ and x["place"] == w_[0]), None)
            return bool(gp and w_ and (w_ == (gp["place"], g_["arm"]) or (
                w_[1] == ("holds one",) and rd is not None and rd["when"] == (gp["place"], g_["arm"]))))
        for atom, action, standing in g_["calls"]:
            if not any(q["kind"] == "call" and q["atom"] == atom and q["action"] == action and under(q)
                       and q["args"][1:] and q["args"][1][0] == "join" and q["args"][1][1][-1] == ("text", f":{standing}")
                       for q in row_moves):
                raise Unprinted(f"{g_['rule']}: the {name} row makes no call of {atom}'s {action} of `{standing}` where "
                                f"the Read Actor of the caller answered an actor of the actor type {g_['ty']}")
    def only_reads(v):
        if isinstance(v, tuple) and v and v[0] == "only" and isinstance(v[1], tuple) and v[1][0] == "answer":
            return {v[1][1]}
        return set().union(*[only_reads(x) for x in v if isinstance(x, (tuple, list))]) if isinstance(v, (tuple, list)) else set()
    for mv in row_moves:       # the one record a read answered, taken where the row says nothing of the read answering none
        if mv["kind"] != "call":
            continue
        for p in only_reads(mv["args"]):
            at = next(q for q in row_moves if q["kind"] == "call" and q["place"] == p)
            # `Invitation's Accept of the invitation token, ..., which answers its own refusal, `not-known` ..., where no
            # invitation still open carries the token`: a call after the read, before this one, answers not-known for a
            # token no invitation carries, so the read answers one by the time this call is made
            nr = re.search(r"([A-Z][A-Za-z ]*?)'s ([A-Z][A-Za-z ]+?) of [^;]*?which answers its own refusal, `not-known`[^;]*?, where no "
                           rf"{re.escape(lx.atoms[at['atom']].record)} still open carries\b", lx.actions[name].row)
            if nr and any(q["kind"] == "call" and (q["atom"], q["action"]) == (nr.group(1), nr.group(2)) and p < q["place"] < mv["place"]
                          and "not-known" in lx.atoms[q["atom"]].actions[q["action"]].refuses for q in row_moves):
                continue
            if mv.get("when") != (p, ("holds one",)) and not mv.get("if found") and not nw:
                raise Unprinted(f"the {name} row: {mv['atom']}'s {mv['action']} takes the one record {at['atom']}'s "
                                f"{at['action']} answers, and the row says nothing of what it does where that read answers none")
    for k_ in keeps:      # a call made only where its condition holds and a Permitted of <who> answers no permitted
        why = f"{k_['rule']}: the {name} row"
        hits = [mv for mv in row_moves if mv["kind"] == "call" and (mv["atom"], mv["action"]) == (k_["atom"], k_["call"])]
        if len(hits) != 1:
            raise Unprinted(f"{why} makes {len(hits)} calls of {R.possessive(k_['atom'])} {k_['call']}")
        mv = hits[0]
        w = mv.get("when")
        p_ = next((q for q in row_moves if q["kind"] == "call" and w and q["place"] == w[0]), None)
        sc = scope_value(sl, f"the scope `{k_['scope']}` of the {k_['noun']}", app_inputs)
        if w is None or w[1] != ("not", "permitted") or p_ is None or (p_["atom"], p_["action"]) != ("Permissions", "Permitted") \
                or sc is None or p_["args"][1:] != [sc] or k_["inp"] not in app_inputs or mv["args"] != [("input", k_["inp"])]:
            raise Unprinted(f"{why} does not make {R.possessive(k_['atom'])} {k_['call']} of the {k_['inp']} only where a "
                            f"Permitted of {k_['who']} on the scope `{k_['scope']}` of the {k_['noun']} does not answer permitted")
        bw = p_.get("when")       # the condition: the branch the Permitted itself stands under
        src = next((q for q in row_moves if q["kind"] == "call" and bw and q["place"] == bw[0]), None)
        if k_["who"] == "the task's active assignee" and k_["cond"] == "the task has an active assignee":
            ok = src is not None and (src["atom"], src["action"]) == ("Assignment", "Active For") and bw[1] == "assignment" \
                and src["args"] == [("input", k_["inp"])] and p_["args"][0][:1] == ("field",) \
                and p_["args"][0][2] == ("value", ("answer", src["place"]))
        elif k_["who"] == "the setter of the task's reaction" and k_["cond"].endswith("has a task's reaction"):
            sa = p_["args"][0]
            ok = src is not None and (src["atom"], src["action"]) == ("Reaction", "Count") and bw[1] == ("holds one",) \
                and src["args"] == [("input", k_["inp"])] and sa[0] == "setter" and any(
                    q["kind"] == "call" and (q["atom"], q["action"]) == ("Reaction", "Look Up") and ("answer", q["place"]) == sa[2]
                    and q["args"][1:] == [("input", k_["inp"])] for q in row_moves)
        else:
            raise Unprinted(f"{why}: no form reads `{k_['cond']}` with {k_['who']}")
        if not ok:
            raise Unprinted(f"{why} makes {R.possessive(k_['atom'])} {k_['call']} where {k_['cond']} is not the branch the "
                            f"Permitted of {k_['who']} stands under")
        mv["rule"] += f", {k_['rule']}"      # the call that keeps the rule names it (ghost.py reads the labels a step names)
    for k_ in keepers:    # two Grants to the agent's keeper, made where a Read of the keeper's scope answers one or more grants
        why = f"{k_['rule']}: the {name} row"
        made = next((q for q in row_moves if q["kind"] == "call" and (q["atom"], q["action"]) == ("List", "Make List")), None)
        who = next((q for q in row_moves if q["kind"] == "call" and (q["atom"], q["action"]) == ("Actor Identity", "Read Actor")
                    and q["args"] == [("caller",)]), None)
        read = next((q for q in row_moves if q["kind"] == "call" and (q["atom"], q["action"]) == ("Permissions", "Read")
                     and who is not None and q.get("when") == (who["place"], ("actor type", "ai"))
                     and q["args"] == [("filter", [("actionScope", ("join", [("caller",), ("text", ":keeper")]))])]), None)
        if made is None or read is None:
            raise Unprinted(f"{why} makes no Actor Identity's Read Actor of the caller, and a Permissions' Read of the scope "
                            f"`keeper` of the caller where it answers an actor of the actor type ai")
        grants = [q for q in row_moves if q["kind"] == "call" and (q["atom"], q["action"]) == ("Permissions", "Grant")
                  and q.get("when") == (read["place"], ("holds one",))]
        want = [[("field", "subjectRef", ("only", ("answer", read["place"]))), ("join", [("answer", made["place"]), ("text", f":{sc}")])]
                for sc in (k_["s1"], k_["s2"])]
        if [g["args"] for g in grants] != want:
            raise Unprinted(f"{why} does not make Permissions' Grant of `{k_['s1']}` and of `{k_['s2']}` on the new list to the "
                            f"agent's keeper, and no other Grant, where its Read of the keeper's scope answers one or more grants")
        for g in grants:
            g["rule"] += f", {k_['rule']}"      # the call that keeps the rule names it (ghost.py reads the labels a step names)
    for d in denials:     # a refusal on the answer of the row's own Permitted call of that scope (the form's words)
        at = next((j for j, mv in enumerate(row_moves) if mv["kind"] == "call" and (mv["atom"], mv["action"]) ==
                   ("Permissions", "Permitted") and mv["args"][1:] and mv["args"][1][0] == "join"
                   and mv["args"][1][1][-1] == ("text", f":{d['scope']}")), None)
        who = ("caller",) if d["who"] == "the caller" else ("input", d["who"].removeprefix("the "))
        if at is None or row_moves[at]["args"][0] != who or ("input", d["of"] + " id") not in row_moves[at]["args"][1][1]:
            raise Unprinted(f"{d['rule']}: the {name} row makes no Permitted of {d['who']} on the scope `{d['scope']}` "
                            f"of the {d['of']} the call carries")
        row_moves.insert(at + 1, {"kind": "refuse", "code": "denied", "rule": d["rule"],
                                  "if": (d["tag"], row_moves[at]["place"], "permitted")})
    for r_ in [x for x in ans_refs if "field" in x]:     # a refusal after the call, where a field of its answer is not the rule's value
        hits = [mv for mv in row_moves if mv["kind"] == "call" and (mv["atom"], mv["action"]) == (r_["atom"], r_["action"])]
        if len(hits) != 1:
            raise Unprinted(f"{r_['rule']}: the {name} row makes {len(hits)} calls of {r_['atom']}'s {r_['action']}")
        mv = hits[0]
        alx = lx.atoms[mv["atom"]]
        arms = [x for x in alx.actions[mv["action"]].answers if "(" in x]
        fs = [f.strip() for x in arms for f in x[x.index("(") + 1:-1].split(",") if f.strip() == r_["field"].replace(" ", "_")]
        if len(fs) != 1:
            raise Unprinted(f"{r_['rule']}: {r_['atom']}'s {r_['action']} answers no one field `{r_['field']}`")
        at_ = row_moves.index(mv) + 1
        while at_ < len(row_moves) and row_moves[at_]["kind"] == "refuse" and row_moves[at_].get("if", ("",))[0] == "tag is":
            at_ += 1
        row_moves.insert(at_, {"kind": "refuse", "code": r_["code"], "carry": ("arm", r_["carry"]),
                               "if": ("field is not", mv["place"], camel(fs[0]), r_["value"]), "rule": r_["rule"]})
    for r_ in [x for x in ans_refs if "field" not in x]:     # a refusal after each call of the row the rule's conditions name, where it answers the arm
        for atom, action, arm in r_["conds"]:
            hits = [mv for mv in row_moves if mv["kind"] == "call" and (mv["atom"], mv["action"]) == (atom, action)]
            if not hits:
                raise Unprinted(f"{r_['rule']}: the {name} row makes no call of {atom}'s {action}")
            for mv in hits:
                carry = ("value", ("answer", mv["place"])) if r_["from"] and r_["from"] == f"{atom}'s {action}" \
                    else ("arm", r_["carry"]) if r_["carry"] and not r_["from"] else None
                if carry is None and r_["carry"]:
                    continue
                row_moves.insert(row_moves.index(mv) + 1, {"kind": "refuse", "code": r_["code"], **({"carry": carry} if carry else {}),
                                                           "if": ("tag is", mv["place"], arm), "rule": r_["rule"]})
    for r_ in repeats:       # the answer of a call made again, ahead of every later call
        hits = [mv for mv in row_moves if mv["kind"] == "call" and (mv["atom"], mv["action"]) == (r_["atom"], r_["action"])]
        if len(hits) != 1:
            raise Unprinted(f"{r_['rule']}: the {name} row makes {len(hits)} calls of {r_['atom']}'s {r_['action']}")
        mv = hits[0]
        # an action whose every answer is one arm answers that arm; any other, the text the memo kept, which is the id it answers
        row_moves.insert(row_moves.index(mv) + 1, {"kind": "answer if", "if": ("tag is", mv["place"], r_["arm"]), "rule": r_["rule"],
                                                   "value": ("arm", flow["success"]) if flow.get("success")
                                                   else ("field", camel(r_["field"]), ("value", ("answer", mv["place"])))})
    for mv in row_moves:     # a follow-up is certain where every other arm of the call it follows is refused above it
        if mv["kind"] != "followed":
            continue
        before = next(q for q in row_moves if q["kind"] in ("call", "followed") and q["place"] == mv["after"])
        arms = [re.match(r"[a-z][a-z-]*", a).group(0) for a in lx.atoms[before["atom"]].actions[before["action"]].answers]
        refused = {r_["if"][2] for r_ in row_moves if r_["kind"] == "refuse" and r_["if"][0] == "tag is"
                   and r_["if"][1] == before["place"]}
        if sorted(refused | {a for a in arms if camel_arm(a) == mv["arm"]}) == sorted(arms):
            mv["certain"] = True
    row_moves, remap = row_key_checks(sl, name, row_moves)
    flow_place = [remap[p] for p in flow_place]
    first_row = place

    def shift(e):
        if isinstance(e, tuple) and e and e[0] == "answer":
            return ("answer", e[1] + first_row)
        if isinstance(e, tuple):
            return tuple(shift(x) if isinstance(x, (tuple, list)) else x for x in e)
        if isinstance(e, list):
            return [shift(x) for x in e]
        return e
    for mv in row_moves:
        if mv["kind"] == "let":
            mv["value"] = shift(mv["value"])
            moves.append(mv)
            continue
        if mv["kind"] in ("refuse", "answer if"):
            c = mv["if"]
            mv["if"] = (c[0], c[1] + first_row) + tuple(shift(x) for x in c[2:])
            if mv["kind"] == "answer if":
                mv["value"] = shift(mv["value"])
            if mv.get("carry"):
                mv["carry"] = shift(mv["carry"])
            moves.append(mv)
            continue
        mv["place"] += first_row
        place += 1
        if mv["kind"] == "followed":
            mv["after"] += first_row
        elif mv["when"] and mv["when"][0] is not None:
            mv["when"] = (mv["when"][0] + first_row, mv["when"][1])
        if mv.get("each"):
            o = mv["each"]["over"]
            mv["each"]["over"] = [x + first_row for x in o] if isinstance(o, list) else o + first_row
            if mv["each"].get("test"):
                mv["each"]["test"] = shift(mv["each"]["test"])
            if mv["each"].get("list") is not None:
                mv["each"]["list"] = shift(mv["each"]["list"])
        if mv.get("if found"):
            mv["if found"] = shift(mv["if found"])
        if mv.get("if none"):
            mv["if none"] = shift(mv["if none"])
        mv["args"] = [shift(x) for x in mv["args"]]
        moves.append(mv)
    # the answer: the arm or the call's answer the flow names, with the rule or the row it is read from (lower_flows)
    bk = re.search(r"\bthe action answers the bearer key, the (\w+)'s actor id, a full stop and the key token \(Term bearer key\)",
                   a.row)
    if bk and (tm := re.match(r"the \w+'s actor id, a full stop \(U\+([0-9A-F]{4,6})\), then the key token:",
                              lx.terms.get("bearer key", ""))) and bk.group(1) in app_inputs and "key token" in lx.draws:
        # Term bearer key: the agent's actor id, a full stop, then the key token the action registers (App answer 28)
        moves.append({"kind": "answer", "rule": "App answer 28, Term bearer key",
                      "value": ("join", [("input", bk.group(1)), ("text", chr(int(tm.group(1), 16))), ("injected", "key token")])})
    elif flow.get("success"):
        moves.append({"kind": "answer", "value": ("arm", flow["success"]), "rule": flow["answer rule"]})
    elif flow["answer"] is not None:
        moves.append({"kind": "answer", "value": ("answer", flow_place[flow["answer"]] + first_row),
                      "rule": flow["answer rule"]})
    elif nw:
        moves += none_where_moves(sl, name, nw, [mv for mv in moves if mv["kind"] == "call"])
    elif rj:
        moves.append(read_join_answer(sl, name, rj, moves))
    elif lr:
        moves.append({"kind": "answer", "rule": lr[2],
                      "value": map_places(lr[1], lambda p: remap[p] + first_row)})
        list_read_checked(name, moves)
    else:
        raise Unprinted(f"the {name} row: no answer the page names")
    if rj:
        read_join_checked(name, rj, moves)
    draw_checks(sl, name, drawn, moves)
    return moves


def deployment_moves(sl: dict, name: str, act) -> tuple[list[dict], list[str]]:
    """A deployment action's moves (Bonds Term deployment action), its rule standing for its row (kitchen_sink.py's
    deployment_actions reads its calls): the input the rule's `for a call carrying a <Term>` names; each call the rule
    names, its arguments read from the rule's words as a row's are; after each, the refusal a rule of the page gives
    where the call answers an arm (`IF the <Atom>'s <Action> that <label> names answers <arm> ... THEN ... MUST answer
    the agent's call <arm> carrying the failure <Atom>'s <Action> answers`), carrying what the arm carries; the
    follow-up call the rule says the call owes (`the follow-up call that <Action> owes`), which `owed` makes; and the
    answer of the run's last call. Called with no session: the run is no action of the app."""
    R, lx = sl["R"], sl["lx"]
    rule, label = act.row, name.split(" (")[0]
    m = re.search(r"\bfor a call carrying an? ([a-z ]+?) THEN\b", rule)
    if not m or m.group(1) not in lx.terms:
        raise Unprinted(f"{label}: the rule names no input of the run (`for a call carrying a <Term>`)")
    inputs = [m.group(1)]
    # the values of the follow-up call the rule names (`, with `shared todo` as the issued by reference and no session
    # duration of the follow-up call that Verify owes`) are `owed`'s (owed_calls), and no argument of the call before it
    said = re.sub(r", with [^,;]*? of the follow-up call that [A-Z][A-Za-z ]+? owes", "", rule)
    # the words that make the calls one action (`, in one transaction, the calls being one action of the deployment`)
    # end the last call's words
    said = re.split(r", in one transaction\b|, the calls being one action of the deployment\b", said)[0]
    calls = []
    for c in act.calls:       # each call's place in the rule as written
        at = said.find(f"{R.possessive(c.atom)} {c.action}")
        calls.append(R.Call(c.atom, c.action, at))
    pseudo = R.AppAction(name, said, calls)
    lx.actions[name] = pseudo
    moves, prior = [], []
    try:
        for c in calls:
            args = call_args(sl, name, c, prior, inputs)
            mv = {"kind": "call", "place": len(prior), "atom": c.atom, "action": c.action, "args": args, "see": False,
                  "when": None, "rule": label}
            moves.append(mv)
            prior.append(mv)
            arms = [x.split("(")[0] for x in lx.atoms[c.atom].actions[c.action].answers]
            refused = []
            for lab, t in sl["rules"].items():
                r = re.match(rf"IF the {re.escape(R.possessive(c.atom))} {re.escape(c.action)} that {re.escape(label)} "
                             rf"names answers ([a-z-]+)\b.*?THEN .*?\bMUST answer the agent's call \1 carrying the "
                             rf"failure {re.escape(R.possessive(c.atom))} {re.escape(c.action)} answers\b", t)
                if r and r.group(1) in arms:
                    moves.append({"kind": "refuse", "code": r.group(1), "carry": ("value", ("answer", mv["place"])),
                                  "if": ("tag is", mv["place"], r.group(1)), "rule": lab})
                    refused.append(r.group(1))
            if re.search(rf"\bthe follow-up call that {re.escape(c.action)} owes\b", rule):
                for f in sl["follows"].get(f"{c.atom} {c.action}", []):
                    # where every other arm is refused above, the call answered the arm the follow-up offer names
                    certain = sorted(refused + [x for x in arms if camel_arm(x) == f["answering"]]) == sorted(arms)
                    fm = {"kind": "followed", "place": len(prior), "after": mv["place"], "arm": f["answering"],
                          "atom": f["atom"], "action": f["action"], "args": [], "rule": f["bond"], "certain": certain}
                    moves.append(fm)
                    prior.append(fm)
    finally:
        del lx.actions[name]
    if not prior:
        raise Unprinted(f"{label}: the rule names no call")
    moves.append({"kind": "answer", "value": ("answer", prior[-1]["place"]), "rule": label})
    return moves, inputs


SEAM_TYPES = {
    "tagOf": ("Value", "string", "the arm a call's answer is in, or the text of an answer that is one word (Permitted's)"),
    "valueOf": ("Value", "Value", "what an answer's arm carries, or a refusal a call answered"),
    "field": ("string", ("Value", "Value"), "a field of a value, by the name it is held under; nothing where it has none"),
    "omitted": ("string", ("Value", "Value"), "an optional input of the call, blank where the call omits it (GRACE-lang Term blank: absent)"),
    "text": ("string", "Value", "a code-quoted value of the page, as a value"),
    "arm": ("string", "Value", "an answer's arm that carries nothing (`ok`; Session's `not-known` failure)"),
    "isText": ("Value", "boolean", "the value is a string (Execution Contract Input 1: one that is none is malformed)"),
    "isWhole": ("Value", "boolean", "the value is a whole number (Execution Contract Input 1, of an input an atom declares one)"),
    "same": ("Value", ("Value", "boolean"), "the two values are the same value (Execution Contract Logic confinement 10's code-point equality, of text)"),
    "filter": (("list", "string"), (("list", "Value"), "Value"), "a filter naming fields' values (an atom's Term filter), each field by the name it is held under"),
    "items": ("Value", ("list", "Value"), "the records an answer holds, in its order"),
    "listOf": (("list", "Value"), "Value", "an answer that is the values one after another, in their order (the form `the answer carries each <record> of <a call's answer> with its <field>`)"),
    "once": (("list", "Value"), ("list", "Value"), "the values that are not blank, the first of equals kept, an optional one as the value it holds (a list worked out: each actor id once, Term person on the list)"),
    "precedes": ("Value", ("Value", "boolean"), "the first instant is before the second, instants compared as instants (Term overdue, Term due today)"),
    "truth": ("boolean", "Value", "a yes or a no as a value an answer carries (the marks overdue and due today)"),
    "number": ("int32", "Value", "a whole number as a value (a place in a sequence: Term place)"),
    "blank": (None, "Value", "the blank value an answer carries for a field that holds none (GRACE-lang Term blank)"),
    "dropSuffix": ("string", ("Value", "Value"), "the value's text with that suffix taken off where it ends in it (Term scope length)"),
    "ordered": (("list", "Value"), ("list", "Value"), "the values in code-point order of their text (Bonds Key 32; Execution Contract Logic confinement 10)"),
    "isAbsent": ("Value", "boolean", "the value is nothing: an input the call omits, or no record a find answers"),
    "isBlank": ("Value", "boolean", "the value is blank: nothing, empty text, or an optional field not given (GRACE-lang Term blank: absent)"),
    "join": (("list", "Value"), "Value", "the values' text, one after another (Term list scope: `<list id>:<standing>`)"),
    "find": ("string", ("Value", ("Value", "Value")), "the record of a list an answer holds whose field is the value, or nothing"),
    "seconds": ("int32", "Value", "a duration of that many seconds, as the target's atoms take one"),
    "wholeSeconds": ("int32", "Value", "a length of time as its whole number of seconds, as Capability's lifespan takes one (Term lifespan)"),
    "beforeLast": ("string", ("Value", "Value"), "the value's text before its last such character, blank where it holds none (Term bearer key)"),
    "afterLast": ("string", ("Value", "Value"), "the value's text after its last such character, blank where it holds none (Term bearer key)"),
    "record": (("list", "string"), (("list", "Value"), "Value"), "an answer of named values, each by the name it is held under (the form `answer none where`'s items)"),
    "nothing": (None, "Value", "no value: an answer not made"),
    "noExpiry": (None, "Value", "the value a Register or Rotate carries as its expiry instant to ask for none (Credential Term no expiry)"),
    "normalizedEmail": ("Value", "Value", "an email as the call carries it, trimmed and every letter A to Z made a to z (Profile Term normalized email)"),
    "trimmed": ("Value", "Value", "a user name as the call carries it, its leading and trailing whitespace taken off (Profile Term trimmed user name)"),
    "domainOf": ("Value", "Value", "the text of an email after its last at sign, blank where it holds none"),
    "inValidEmails": ("Value", "boolean", "the value is a valid email address as the HTML Living Standard defines one (Profile Term valid emails)"),
    "longerThan": ("Value", ("int32", "boolean"), "the value is longer than that many code points (Execution Contract Input 2's count)"),
    "shorterThan": ("Value", ("int32", "boolean"), "the value is shorter than that many code points; blank counts as none (Execution Contract Input 2's count)"),
}


def setting_value(cell: str):
    """A settings table row's value: the names it gives in backticks, a number of seconds or a bare number, else its
    words as they stand."""
    if names := re.findall(r"`([^`]+)`", cell):
        return names
    if m := re.fullmatch(r"(\d+)(?: seconds)?", cell.strip()):
        return int(m.group(1))
    return cell.strip()


def print_picks(page: Path, sl: dict, out: Path, slug: str) -> str:
    """The picks and each setting's value (join.md, *Order inside the step*, its first form): `<slug>_atoms.ts`, the
    atoms the app calls, by the names its Atoms section gives them and in its order, each the module its render builds,
    and the settings table's rows, by atom and setting.

    - An atom is picked where one of the app's rows calls it, an owed call is made of it (the on end calls, the
      follow-up calls and their checks), a deployment action's rule calls it (kitchen_sink.deployment_actions) or it is
      Event Log, where the page names a stream for a journal need (journal_streams); the atoms the app lists and calls
      nowhere (Dropped Connection, Registered Client: the render's and the app's table) are not.
    - Its module: the atom's page link names its folder in the render (`../../atoms/ordering.idd`, `ordering`), the
      lowered build in its gen/ folder where the render has one, else the folder's own service and store.
    - An instance of an atom the app lists more than once (Bonds Term instance name) carries the words its name puts
      before the atom's name (`task`, `list`)."""
    import kitchen_sink
    import shape_measure
    lx = sl["lx"]
    text = sl["text"]
    import os
    rel = page.resolve().relative_to(ROOT)
    # the render: the demo whose pins name the app page (demos/todo/.grace/pins.tsv); each import is relative to `out`
    render = next((d for d in sorted((ROOT / "demos").iterdir()) if (d / ".grace" / "pins.tsv").is_file()
                   and f"\t{rel}\t" in (d / ".grace" / "pins.tsv").read_text(encoding="utf-8")), None)
    if render is None:
        return "no render's pins name the page: no atoms picked"
    to = lambda path: os.path.relpath(render / path, out.resolve()).replace(os.sep, "/")
    called = {c.atom for a in lx.actions.values() for c in a.calls}
    for _, act in kitchen_sink.deployment_actions(page, lx):
        called |= {c.atom for c in act.calls}
    # Event Log: the atom the app's journal needs are served by, called once an append of Task's, Assignment's or Invitation's
    # reaches the commit (journal_streams names each need's stream)
    if journal_streams(text):
        called.add("Event Log")
    ends, follows, _ = owed_calls(page)
    for v in ends.values():
        called |= {c["atom"] for c in v["calls"]}
    for vs in follows.values():
        for f in vs:
            called |= {f["atom"], *(c["atom"] for c in f.get("checks", []))}
    sect = re.search(r"^## Atoms\n(.*?)^## ", text, re.M | re.S)
    lines = re.findall(r"^- \*\*\[([^\]]+)\]\(\.\./\.\./atoms/([a-z-]+)\.idd\)\*\*", sect.group(1) if sect else "", re.M)
    imports, picks, unbuilt = [], [], []
    for name, folder in lines:
        if name not in called:
            continue
        under = folder.replace("-", "_")
        gen = (render / folder / "gen" / f"{under}_service.ts").is_file()
        svc, st = ((f"{folder}/gen/{under}_service.js", f"{folder}/gen/{under}_store.js") if gen
                   else (f"{folder}/{folder}.service.js", f"{folder}/{folder}.store.js"))
        if not (render / svc.replace(".js", ".ts")).is_file():
            unbuilt.append(name)
            continue
        if f"{under}_service" not in {i[0] for i in imports}:
            imports += [(f"{under}_service", to(svc)), (f"{under}_store", to(st))]
        head = re.search(r"^(?:title: |# )(.+)$", (ROOT / "library" / "atoms" / f"{folder}.idd").read_text(encoding="utf-8"), re.M)
        base = head.group(1).strip() if head and name.endswith(" " + head.group(1).strip()) else None
        words = name[: -len(base) - 1] if base else ""
        picks.append((name, base or name, f"{under}_service", f"{under}_store", words))
    found = shape_measure.settings_table(text)
    settings: dict[str, dict] = {}
    for row in (found[1] if found else []):
        if len(row) == 3:
            settings.setdefault(row[0], {})[row[1]] = setting_value(row[2])
    src = (f"// Generated from {rel} by tools/grace/lower_app.py --step; never edited.\n"
           "/** The atoms the app calls, by the names its Atoms section gives them, each the module its render builds "
           "(an instance's words before the atom's name, Bonds Term instance name), and each row of the settings table "
           "by atom and setting. */\n"
           + "".join(f'import * as {n} from "{p}";\n' for n, p in imports)
           + "\nexport const PICKS = [\n"
           + "".join(f'  {{ name: {json.dumps(n)}, atom: {json.dumps(a)}, service: {sv}, store: {st}, instanceWords: '
                     f'{json.dumps(w)} }},\n' for n, a, sv, st, w in picks)
           + "] as const;\n\n"
           f"export const SETTINGS: Record<string, Record<string, unknown>> = {json.dumps(settings, indent=1, ensure_ascii=False)};\n")
    (out / f"{slug}_atoms.ts").write_text(src, encoding="utf-8")
    return (f"{len(picks)} atoms picked, {sum(len(v) for v in settings.values())} settings"
            + (f", {len(unbuilt)} with no build in the render ({', '.join(unbuilt)})" if unbuilt else ""))


def print_step(page: Path, hydra: Path | None, out: Path, rocq: Path | None = None) -> int:
    """Write the step module as Hydra JSON, print it with Hydra's TypeScript coder (lower_build.py's generate) into
    <out>, beside its import shims. The Value type and the Runtime record are the seam's (lower_actions.py's form).
    With <rocq> (`--step-rocq`, unit `proof: the key bond proved once in Rocq (Shared Todo)`): the JSON goes to
    <out>/json and the key statements to <rocq>, the module Hydra's Rocq coder prints is the proof's, and no
    TypeScript is printed."""
    sys.path.insert(0, str(HERE))
    import lower_actions as LA
    from lower_types import annotated
    import lower_build
    sl = step_lexicon(page)
    built = set(sl["lx"].atoms)
    built |= {inst.split(" ")[-1] for inst in built}
    flows, _ = lower_flows(page, built, None)
    owed_ends, owed_follows, _ = owed_calls(page)
    slug = page.parent.name.replace("-", "_")
    seam, svc = f"grace.{slug}_seam", f"grace.{slug}_service"
    T = lambda n: {"variable": f"{seam}.{n}"}
    S, B, I32 = {"literal": "string"}, {"literal": "boolean"}, {"literal": {"integer": "int32"}}
    V = LA.V

    def ty(x):
        if x == "string":
            return S
        if x == "boolean":
            return B
        if x == "int32":
            return I32
        if x == "Value":
            return T("Value")
        if isinstance(x, tuple) and x[0] == "list":
            return {"list": ty(x[1])}
        return LA.fn(ty(x[0]), ty(x[1]))

    def tdef(n, body, d):
        return {"type": {"name": f"{seam}.{n}", "body": {"variables": [], "body": annotated(body, d)}, "constraints": []}}

    def fld(n, t, d):
        return {"name": n, "type": annotated(t, d)}
    rt_fields = [fld(n, ty(b) if a is None else LA.fn(ty(a), ty(b)), d) for n, (a, b, d) in SEAM_TYPES.items()]
    seam_mod = {"name": seam, "metadata": {"description": f"Generated from {page.relative_to(ROOT) if page.is_absolute() else page} by tools/grace/lower_app.py --step", "comments": [], "seeAlso": [], "provisions": []},
                "dependencies": [], "definitions": [
        # The Rocq print gives the opaque value a type of many values (a string: any value can be written as one). The empty
        # record Rocq prints as `unit` has one value, so a statement of two values being the same is true of any two (unit
        # `proof: the key check asks about the value the write carries`, step 1a); the TypeScript print does not change.
        tdef("Value", S if rocq else {"record": []}, "a value an atom's call takes or answers, opaque to the app; its shape is the runtime's"),
        tdef("Runtime", {"record": rt_fields}, "the shared runtime pieces the app's steps read values through, written once per target"),
        tdef("Call", {"record": [fld("atom", S, "the atom instance, by the page's name"),
                                 fld("action", S, "the atom's action, by its page's name"),
                                 fld("args", {"list": T("Value")}, "its arguments, one for each input, in its order"),
                                 fld("answersRefusal", B, "a refusal of the call is its answer, not the action's (App answer 1)"),
                                 fld("seam", T("Value"), "what the host supplies at the seam for the call, by the name the atom reads it under, or nothing")]},
             "a call of an atom's action"),
        tdef("Each", {"record": [fld("atom", S, "the atom instance, by the page's name"),
                                 fld("action", S, "the atom's action, by its page's name"),
                                 fld("args", {"list": {"list": T("Value")}}, "each call's arguments, in the order the answer held the records")]},
             "a call made once for each record an earlier answer holds; its answer is the list of their answers"),
        tdef("Refusal", {"record": [fld("code", S, "the refusal"), fld("carries", T("Value"), "what it carries")]},
             "a refusal that carries a value"),
        tdef("Next", {"union": [fld("call", T("Call"), "make this call, then ask again"),
                                fld("each", T("Each"), "make these calls, then ask again"),
                                fld("refuse", S, "the action answers this refusal; nothing commits"),
                                fld("refuseCarrying", T("Refusal"), "the action answers this refusal, carrying the value"),
                                fld("answer", T("Value"), "the action answers this value")]},
             "what an app action does next"),
    ]}
    rt = V("rt")

    def r(n, *args):
        return LA.app(LA.project(f"{seam}.Runtime", n, rt), *args)

    def lit(s):
        return {"literal": {"string": s}}

    ent = {"on": False}     # an action's step printed over the runner's entries, not the flat answers (accept alone)
    rnm = f"grace.{slug}_runner"

    def ans(k):
        if ent["on"] and isinstance(k, tuple) and k[0] == "each":   # a call made for each record: its answer is the list of the entry's own answers
            entry = LA.prim("optionals.withDefault", LA.record(f"{rnm}.Entry", [("own", {"list": []}), ("kept", {"list": []})]),
                            LA.prim("lists.at", LA.int_lit(k[1]), V("entries")))
            return r("listOf", LA.project(f"{rnm}.Entry", "own", entry))
        if ent["on"] and isinstance(k, tuple):   # a follow-up's answer: the j-th of the `kept` answers of the entry of the call it follows
            entry = LA.prim("optionals.withDefault", LA.record(f"{rnm}.Entry", [("own", {"list": []}), ("kept", {"list": []})]),
                            LA.prim("lists.at", LA.int_lit(k[1]), V("entries")))
            return LA.prim("optionals.withDefault", r("nothing"), LA.prim("lists.at", LA.int_lit(k[2]), LA.project(f"{rnm}.Entry", "kept", entry)))
        if ent["on"]:    # the first of the own answers of the entry at place k (the follow-up answers are the entry's `kept`)
            entry = LA.prim("optionals.withDefault", LA.record(f"{rnm}.Entry", [("own", {"list": []}), ("kept", {"list": []})]),
                            LA.prim("lists.at", LA.int_lit(k), V("entries")))
            return LA.prim("optionals.withDefault", r("nothing"), LA.prim("lists.at", LA.int_lit(0), LA.project(f"{rnm}.Entry", "own", entry)))
        return LA.prim("optionals.withDefault", r("nothing"), LA.prim("lists.at", LA.int_lit(k), V("answers")))

    def expr(e, env):
        kind = e[0]
        # the Value an answer is and the list of Values a worked-out list is are two types: `lst` is the list of either
        lst = lambda x: expr(x, env) if x[0] in ("list var", "items", "map list", "keep list", "bind", "once", "beside", "pairs",
                                                 "placed", "list") else r("items", expr(x, env))
        if kind == "input":
            return (r("omitted", lit(e[1]), V("input")) if e[1] in env["optional"] else r("field", lit(e[1]), V("input")))
        if kind == "session":
            return V("session")
        if kind == "injected":
            return r("field", lit(e[1]), V("injected"))
        if kind == "caller":
            return r("field", lit("principalRef"), r("valueOf", ans(env["places"][env["validate"]])))
        if kind == "text":
            return r("text", lit(e[1]))
        if kind == "arm":
            return r("arm", lit(camel_arm(e[1])))
        if kind == "seconds":
            return r("seconds", LA.int_lit(e[1]))
        if kind == "whole seconds":
            return r("wholeSeconds", LA.int_lit(e[1]))
        if kind == "join":
            return r("join", {"list": [expr(x, env) for x in e[1]]})
        if kind == "value":
            return r("valueOf", expr(e[1], env))
        if kind == "field":
            return r("field", lit(e[1]), expr(e[2], env))
        if kind == "filter":
            return r("filter", {"list": [lit(n) for n, _ in e[1]]}, {"list": [expr(v, env) for _, v in e[1]]})
        if kind == "item field":
            return r("field", lit(e[1]), V("item"))
        if kind == "item":
            return V("item")
        if kind == "part":      # one of the answers for the same item (the form `each` of two calls' answers)
            return r("field", lit(f"p{e[1]}"), V("item"))
        if kind == "carry each":     # the form `the answer carries each <record> of <a call's answer> with its <field> ...`
            keep = LA.prim("lists.filter", LA.lam("item", T("Value"), holds(("and", e[2]), env)),
                           r("items", expr(("answer", e[1]), env)))
            rec = LA.lam("item", T("Value"), r("record", {"list": [lit(n) for n, _ in e[3]]},
                                               {"list": [expr(v, env) for _, v in e[3]]}))
            return r("listOf", LA.prim("lists.map", rec, keep))
        if kind == "drop suffix":
            return r("dropSuffix", lit(e[1]), expr(e[2], env))
        if kind in ("before last", "after last"):
            return r("beforeLast" if kind == "before last" else "afterLast", lit(e[1]), expr(e[2], env))
        if kind == "only":
            return LA.prim("optionals.withDefault", r("nothing"),
                           LA.prim("lists.at", LA.int_lit(0), lst(e[1])))
        if kind == "found":     # the record of an answer that carries each value named, by its field, or nothing
            def carries(f, v):
                if v[0] == "arm":
                    return LA.prim("equality.equal", r("tagOf", r("field", lit(f), V("item"))), lit(camel_arm(v[1])))
                return r("same", r("field", lit(f), V("item")), expr(v, env))
            test = carries(*e[2][0])
            for pv in e[2][1:]:
                test = LA.prim("logic.and", test, carries(*pv))
            return LA.prim("optionals.withDefault", r("nothing"), LA.prim("lists.at", LA.int_lit(0), LA.prim(
                "lists.filter", LA.lam("item", T("Value"), test), r("items", expr(e[1], env)))))
        if kind == "setter":    # the subject whose Look Up answered a reaction name (Term task's reaction), or nothing
            pairs = LA.prim("lists.zipWith", LA.lam("a", T("Value"), LA.lam("b", T("Value"), r(
                "record", {"list": [lit("p0"), lit("p1")]}, {"list": [V("a"), V("b")]}))),
                r("items", expr(e[1], env)), r("items", expr(e[2], env)))
            held = LA.prim("lists.filter", LA.lam("item", T("Value"), LA.prim(
                "ordering.gt", LA.prim("lists.length", r("items", r("field", lit("p1"), V("item")))), LA.int_lit(0))), pairs)
            return r("field", lit(e[3]), r("field", lit("p0"), LA.prim(
                "optionals.withDefault", r("nothing"), LA.prim("lists.at", LA.int_lit(0), held))))
        if kind == "record":
            return r("record", {"list": [lit(n) for n, _ in e[1]]}, {"list": [expr(v, env) for _, v in e[1]]})
        if kind == "no expiry":
            return r("noExpiry")
        if kind == "normalized email":
            return r("normalizedEmail", expr(e[1], env))
        if kind == "trimmed":
            return r("trimmed", expr(e[1], env))
        if kind == "domain":
            return r("domainOf", expr(e[1], env))
        if kind == "is blank":
            return r("isBlank", expr(e[1], env))
        if kind == "not in valid emails":
            return LA.prim("logic.not", r("inValidEmails", expr(e[1], env)))
        if kind in ("longer than", "shorter than"):
            return r("longerThan" if kind == "longer than" else "shorterThan", expr(e[1], env), LA.int_lit(e[2]))
        if kind == "same":
            return r("same", expr(e[1], env), expr(e[2], env))
        if kind == "or":
            out = expr(e[1][0], env)
            for x in e[1][1:]:
                out = LA.prim("logic.or", out, expr(x, env))
            return out
        if kind == "answer":
            k = env["places"].get(e[1])
            if k is None:
                raise Unprinted(f"a value of call {e[1] + 1}, which this path does not make")
            return ans(k)
        # a list worked out from earlier answers (list_read's forms: LIST_FORMS) and what is made of one
        pair = lambda a_, b_: r("record", {"list": [lit("p0"), lit("p1")]}, {"list": [a_, b_]})
        two = lambda f_, xs, ys: LA.prim("lists.zipWith", LA.lam("a", T("Value"), LA.lam("b", T("Value"), f_)), xs, ys)
        if kind in ("var", "list var"):
            return V(e[1])
        if kind == "items":
            return r("items", expr(e[1], env))
        if kind == "list of":           # the Value a list of Values is
            return r("listOf", lst(e[1]))
        if kind == "list":
            return {"list": [expr(x, env) for x in e[1]]}
        if kind == "map list":          # F6: each item as a record of the body
            return LA.prim("lists.map", LA.lam(e[1], T("Value"), expr(e[3], env)), lst(e[2]))
        if kind == "keep list":         # F6: the items the test holds
            return LA.prim("lists.filter", LA.lam(e[1], T("Value"), expr(e[3], env)), lst(e[2]))
        if kind == "bind":              # the lists the body makes of each item, one after another
            return LA.prim("lists.bind", lst(e[2]), LA.lam(e[1], T("Value"), expr(e[3], env)))
        if kind == "once":              # F3: the values of these lists that are not blank, the first of equals kept
            return r("once", LA.prim("lists.concat", {"list": [lst(x) for x in e[1]]}))
        if kind == "beside":            # F1: each item with the answer the call made for the same item gave
            return two(pair(V("a"), V("b")), lst(e[1]), lst(e[2]))
        if kind == "pairs":             # F4: each of one list with each of the other, the first list's order first
            return LA.prim("lists.concat", LA.prim("lists.map", LA.lam("a", T("Value"), LA.prim(
                "lists.map", LA.lam("b", T("Value"), pair(V("a"), V("b"))), lst(e[2]))), lst(e[1])))
        if kind == "placed":            # F5: each item with its number in the sequence, from 1
            xs = lst(e[1])
            nums = LA.prim("lists.map", LA.lam("n", I32, r("number", V("n"))),
                           LA.prim("math.range", LA.int_lit(1), LA.prim("math.add", LA.prim("lists.length", xs), LA.int_lit(1))))
            return two(pair(V("a"), V("b")), xs, nums)
        if kind == "for key":           # F2: the answer of the call made for that key
            zipped = two(pair(V("a"), V("b")), lst(e[1]), lst(e[2]))
            hit = LA.prim("lists.filter", LA.lam("k", T("Value"), r("same", r("field", lit("p0"), V("k")), expr(e[3], env))), zipped)
            return r("field", lit("p1"), LA.prim("optionals.withDefault", r("nothing"), LA.prim("lists.at", LA.int_lit(0), hit)))
        if kind == "holds":             # the list holds the value
            return LA.prim("ordering.gt", LA.prim("lists.length", LA.prim("lists.filter", LA.lam(
                "k", T("Value"), r("same", V("k"), expr(e[2], env))), lst(e[1]))), LA.int_lit(0))
        if kind == "nonempty":
            return LA.prim("ordering.gt", LA.prim("lists.length", lst(e[1])), LA.int_lit(0))
        if kind == "tagged":
            return LA.prim("equality.equal", r("tagOf", expr(e[1], env)), lit(camel_arm(e[2])))
        if kind == "all":
            out = expr(e[1][0], env)
            for x in e[1][1:]:
                out = LA.prim("logic.and", out, expr(x, env))
            return out
        if kind == "not":
            return LA.prim("logic.not", expr(e[1], env))
        if kind == "precedes":
            return r("precedes", expr(e[1], env), expr(e[2], env))
        if kind == "truth":             # a yes or a no as the value an answer carries
            return r("truth", expr(e[1], env))
        if kind == "blank":
            return r("blank")
        if kind == "nothing":
            return r("nothing")
        if kind == "is absent":
            return r("isAbsent", expr(e[1], env))
        if kind == "when made":      # the first value where its call was made on this path, else the second (invite's Create)
            return expr(e[2], env) if e[1][1] in env["places"] else expr(e[3], env)
        if kind == "if":
            return LA.if_else(expr(e[1], env), expr(e[2], env), expr(e[3], env))
        if kind == "fn":                # a function of one value, bound once by a `let` move
            return LA.lam(e[1], T("Value"), expr(e[2], env))
        if kind == "apply":
            return LA.app(V(e[1]), expr(e[2], env))
        if kind == "let in":            # values bound for the body alone
            out = expr(e[2], env)
            for n_, v_ in reversed(e[1]):
                out = LA.let([(n_, expr(v_, env))], out)
            return out
        if kind == "record+":           # a record whose fields are these, and those of each group whose condition holds
            names, values = [{"list": [lit(n_) for n_, _ in e[1]]}], [{"list": [expr(v_, env) for _, v_ in e[1]]}]
            for c_, fs in e[2]:
                names.append(LA.if_else(expr(c_, env), {"list": [lit(n_) for n_, _ in fs]}, {"list": []}))
                values.append(LA.if_else(expr(c_, env), {"list": [expr(v_, env) for _, v_ in fs]}, {"list": []}))
            return r("record", LA.prim("lists.concat", {"list": names}), LA.prim("lists.concat", {"list": values}))
        raise Unprinted(f"no form for the value {e!r}")

    def holds(t, env):
        """A test of an item (the form `each ... whose`)."""
        kind = t[0]
        if kind == "and":
            out = holds(t[1][0], env)
            for x in t[1][1:]:
                out = LA.prim("logic.and", out, holds(x, env))
            return out
        if kind == "tag":
            return LA.prim("equality.equal", r("tagOf", expr(t[1], env)), lit(camel_arm(t[2])))
        if kind == "same":
            return r("same", expr(t[1], env), expr(t[2], env))
        if kind == "blank":
            return r("isBlank", expr(t[1], env))
        if kind == "none among":     # no value of that field the found answers of a call made for each carry equals the item's
            found = LA.prim("lists.filter", LA.lam("held", T("Value"), LA.prim(
                "equality.equal", r("tagOf", V("held")), lit("found"))), r("items", expr(("answer", t[2]), env)))
            values = LA.prim("lists.map", LA.lam("held", T("Value"), r("field", lit(camel(t[3])), r("valueOf", V("held")))), found)
            same = LA.prim("lists.filter", LA.lam("held", T("Value"), r("same", expr(t[1], env), V("held"))), values)
            return LA.prim("logic.not", LA.prim("ordering.gt", LA.prim("lists.length", same), LA.int_lit(0)))
        raise Unprinted(f"no form for the test {t!r}")

    def cond(c, env):
        kind = c[0]
        if kind in ("tag is", "tag is not"):
            k = env["places"][c[1]]
            t = LA.prim("equality.equal", r("tagOf", ans(k)), lit(camel_arm(c[2])))
            return t if kind == "tag is" else LA.prim("logic.not", t)
        if kind == "malformed":
            v = r("field", lit(c[1]), V("input"))
            bad = LA.prim("logic.not", r("isWhole" if c[3] else "isText", v))
            return LA.prim("logic.and", LA.prim("logic.not", r("isAbsent", v)), bad) if c[2] else bad
        if kind == "test":      # a test of the call's inputs alone
            return expr(c[1], env)
        if kind == "refused but":     # the call answered a refusal, and not one a branch of the row reads
            k = env["places"][c[1]]
            t = LA.prim("equality.equal", r("tagOf", ans(k)), lit("refused"))
            for code in c[2]:
                t = LA.prim("logic.and", t, LA.prim("logic.not", LA.prim(
                    "equality.equal", r("tagOf", r("valueOf", ans(k))), lit(camel_arm(code)))))
            return t
        if kind == "field is":     # a field of the value a call answers is the text (App check 43, App check 83)
            return r("same", r("field", lit(c[2]), ans(env["places"][c[1]])), r("text", lit(c[3])))      # the answer is the record
        if kind == "field is not":     # a field of the value a call answers is not the text (App answer 36, 37)
            return LA.prim("logic.not", r("same", r("field", lit(c[2]), r("valueOf", ans(env["places"][c[1]]))), r("text", lit(c[3]))))
        if kind == "record lacks":
            return LA.prim("logic.not", r("same", r("field", lit(camel(c[2])), ans(env["places"][c[1]])), expr(c[3], env)))
        if kind == "no record carrying":
            found = r("find", lit(camel(c[2])), ans(env["places"][c[1]]), expr(c[3], env))
            return LA.prim("logic.or", r("isAbsent", found),
                           LA.prim("logic.not", r("same", r("field", lit(camel(c[4])), found), expr(c[5], env))))
        if kind in ("no record", "record in state"):
            found = r("find", lit(camel(c[2])), ans(env["places"][c[1]]), expr(c[3], env))
            if kind == "no record":
                return r("isAbsent", found)
            return LA.prim("equality.equal", r("tagOf", r("field", lit(camel(c[4])), found)), lit(camel_arm(c[5])))
        raise Unprinted(f"no form for the condition {c!r}")

    def nxt(field, term):
        if ent["on"]:
            if field == "call":
                return LA.inject(f"{rnm}.Plan", "make", {"list": [term]})
            if field == "refuse":
                return LA.inject(f"{rnm}.Plan", "refuse", LA.record(f"{rnm}.Stop", [("code", term), ("carries", {"optional": None})]))
            if field == "answer":
                return LA.inject(f"{rnm}.Plan", "answer", term)
            raise Unprinted("an action made for each record has no entry form yet")
        return LA.inject(f"{seam}.Next", field, term)

    def nxt_carrying(code, carries):
        if ent["on"]:
            return LA.inject(f"{rnm}.Plan", "refuse", LA.record(f"{rnm}.Stop", [("code", code), ("carries", {"optional": carries})]))
        return nxt("refuseCarrying", LA.record(f"{seam}.Refusal", [("code", code), ("carries", carries)]))

    keyapps: list[dict] = []     # `--step-rocq`: each referential integrity check the printed steps make (Bonds Key 24)
    cur = {"name": None, "hook": True}

    def key_application(moves, i, k, env):
        """A refusal on a key check's answer (Bonds Key 24, Key 33 and Key 34), where the check's place is the same on
        every path to it: no call before it is made only where an earlier answer says so."""
        mv = moves[i]
        if not mv["rule"].startswith(("Bonds Key 24", "App check 1, Bonds Key 24", "Bonds Key 33, Key 34")):
            return
        before = [m for m in moves[:i] if m["kind"] in ("call", "followed")]
        if any(m.get("when") or m.get("if none") or m.get("if found") or m.get("each")
               or (m["kind"] == "followed" and not m.get("certain")) for m in before):
            keyapps.append({"action": cur["name"], "left": "a call before the check is made only where an earlier "
                            "answer says so, so the check has no one place among the answers", "rule": mv["rule"]})
            return
        c = mv["if"]
        if c[0] not in ("tag is", "no record", "record lacks"):
            keyapps.append({"action": cur["name"], "left": f"the check's refusal is a `{c[0]}`", "rule": mv["rule"]})
            return
        place = env["places"][c[1]]
        call = next(m for m in moves if m["kind"] in ("call", "followed") and m["place"] == c[1])
        if c[0] in ("no record", "record lacks"):     # the row's read answers the records; the value is the one it is tested for
            v = c[3]
        else:
            v = call["args"][0]
            v = v[1][0][1] if isinstance(v, tuple) and v and v[0] == "filter" else v
        writes = []
        for m in moves[i + 1:]:     # the calls that take the checked value: the check stands ahead of each (Key 22)
            if m["kind"] == "call" and any(arg == v for arg in m["args"]) and (m["atom"], m["action"]) not in writes:
                writes.append((m["atom"], m["action"]))
        if not writes:       # a call takes the checked value only inside a filter: the promise names an input, no filter's field
            keyapps.append({"action": cur["name"], "left": "the call that takes the checked value takes it in a filter "
                            "(" + ", ".join(f"{m['atom']}'s {m['action']}" for m in moves[i + 1:] if m["kind"] == "call"
                                            and any(isinstance(x, tuple) and x[:1] == ("filter",) and any(fv == v for _, fv in x[1])
                                                    for x in m["args"])) + "), and the key promise states the input of a call, "
                            "not the field of a filter", "rule": mv["rule"]})
            return
        keyapps.append({"action": cur["name"], "place": place, "cond": c, "code": mv["code"], "rule": mv["rule"],
                        "check": f"{call['atom']}'s {call['action']}", "bond": call["rule"],
                        "after": [f"{m['atom']}'s {m['action']}" for m in moves[i + 1:] if m["kind"] == "call"],
                        "env": {"optional": sorted(env["optional"])}, "moves": moves, "i": i, "writes": writes, "v": v})

    def gen(moves, i, k, env):
        if i == len(moves):
            raise Unprinted("the moves end with no answer")
        mv = moves[i]
        if mv["kind"] == "answer":
            return nxt("answer", expr(mv["value"], env))
        if mv["kind"] == "answer if" and env["places"].get(mv["if"][1]) is None:
            return gen(moves, i + 1, k, env)      # the answer of a call this path does not make
        if mv["kind"] == "answer if":     # the form `answer none where`: that answer where the call answers the arm
            return LA.if_else(cond(mv["if"], env), nxt("answer", expr(mv["value"], env)), gen(moves, i + 1, k, env))
        if mv["kind"] == "let":      # a list worked out from the answers so far, bound once (list_read)
            return LA.let([(mv["name"], expr(mv["value"], env))], gen(moves, i + 1, k, env))
        if mv["kind"] == "no session":
            return LA.if_else(r("isAbsent", V("session")),
                              nxt_carrying(lit("invalid"), r("arm", lit("notKnown"))),
                              gen(moves, i + 1, k, env))
        if mv["kind"] == "refuse" and mv.get("pass"):     # the refusal the call answered, as it answered it
            return LA.if_else(cond(mv["if"], env), nxt("refuse", r("tagOf", r("valueOf", ans(env["places"][mv["if"][1]])))),
                              gen(moves, i + 1, k, env))
        if mv["kind"] == "refuse" and mv["if"][0] in ("tag is", "tag is not", "no record", "no record carrying", "record lacks",
                                                       "record in state") and env["places"].get(mv["if"][1]) is None:
            return gen(moves, i + 1, k, env)      # a refusal on the answer of a call this path does not make (its branch)
        if mv["kind"] == "refuse":
            if rocq and cur["hook"]:
                key_application(moves, i, k, env)
            then = (nxt_carrying(lit(camel_arm(mv["code"])), expr(mv["carry"], env))
                    if mv.get("carry") else nxt("refuse", lit(camel_arm(mv["code"]))))
            return LA.if_else(cond(mv["if"], env), then, gen(moves, i + 1, k, env))
        if mv["kind"] == "followed":
            # the follow-up the bonds owe: the driver keeps its answer next after the call it follows, where that
            # call answered the arm the follow-up offer names
            q = env["places"].get(mv["after"])
            skip = dict(env, places={**env["places"], mv["place"]: None})
            if ent["on"]:    # over entries a follow-up's answer takes no place of its own: it is kept in the entry of the call it follows
                if q is None:
                    return gen(moves, i + 1, k, skip)
                j = sum(1 for v in env["places"].values() if isinstance(v, tuple) and v[0] == "kept" and v[1] == q)
                return gen(moves, i + 1, k, dict(env, places={**env["places"], mv["place"]: ("kept", q, j)}))
            if q is None:
                return gen(moves, i + 1, k, skip)
            if mv.get("certain"):     # every other arm of the call it follows is refused above
                return gen(moves, i + 1, k + 1, dict(env, places={**env["places"], mv["place"]: k}))
            return LA.if_else(LA.prim("equality.equal", r("tagOf", ans(q)), lit(mv["arm"])),
                              gen(moves, i + 1, k + 1, dict(env, places={**env["places"], mv["place"]: k})),
                              gen(moves, i + 1, k, skip))
        # a call: made where its branch is taken (`where it answers <arm>,`), its answer the next of the answers
        given = bool(mv.get("when")) and mv["when"][0] is None      # a branch on an input of the call, and on no answer
        if mv.get("when") and (mv["when"] in env.get("false", ()) or (not given and env["places"].get(mv["when"][0]) is None)):
            return gen(moves, i + 1, k, env)      # a branch an earlier test found not taken, or on a call not made
        made = dict(env, places={**env["places"], mv["place"]: ("each", k) if ent["on"] and mv.get("each") else k},
                    **({"true": env.get("true", ()) + (mv["when"],)} if given else {}))
        if mv["atom"] == "Session" and mv["action"] == "Validate" and mv["see"]:
            made["validate"] = mv["place"]
        if mv.get("each"):
            if ent["on"] and not (cur["name"] in FLAT_GONE or cur["name"].split(" (")[0] in FLAT_GONE):
                raise Unprinted("an action made for each record has its entry form only once it moves (FLAT_GONE)")
            e = mv["each"]
            overs = e["over"] if isinstance(e["over"], list) else [e["over"]]
            qs = [env["places"].get(o) for o in overs]
            if None in qs:
                raise Unprinted(f"{mv['atom']}'s {mv['action']} is made for each record of a call this path does not make")
            if e.get("list") is not None:      # for each item of a list worked out from the answers so far (list_read)
                held = expr(e["list"], env)
            elif e.get("values"):      # for each of the values the row names (the call's own inputs)
                held = {"list": [expr(x, env) for x in e["values"]]}
            elif len(qs) == 1:
                held = r("items", ans(qs[0]))
            elif len(qs) == 2:      # the answers two calls made for each of the same items gave, item by item
                held = LA.prim("lists.zipWith", LA.lam("a", T("Value"), LA.lam("b", T("Value"), r(
                    "record", {"list": [lit("p0"), lit("p1")]}, {"list": [V("a"), V("b")]}))),
                    r("items", ans(qs[0])), r("items", ans(qs[1])))
            else:
                raise Unprinted(f"{mv['atom']}'s {mv['action']} is made for each of more than two answers' items")
            if "field" in e:
                held = LA.prim("lists.filter", LA.lam("item", T("Value"), LA.prim(
                    "equality.equal", r("tagOf", r("field", lit(e["field"]), V("item"))), lit(camel_arm(e["arm"])))),
                    held)
            elif e.get("test"):
                held = LA.prim("lists.filter", LA.lam("item", T("Value"), holds(e["test"], env)), held)
            if ent["on"]:     # over the entries: the step asks for one call for each record, in one plan, and the entry keeps their answers in order
                the_call = LA.inject(f"{rnm}.Plan", "make", LA.prim("lists.map", LA.lam("item", T("Value"), LA.record(f"{seam}.Call", [
                    ("atom", lit(mv["atom"])), ("action", lit(mv["action"])), ("args", {"list": [expr(x, env) for x in mv["args"]]}),
                    ("answersRefusal", {"literal": {"boolean": False}}), ("seam", r("nothing"))])), held))
            else:
                the_call = nxt("each", LA.record(f"{seam}.Each", [
                    ("atom", lit(mv["atom"])), ("action", lit(mv["action"])),
                    ("args", LA.prim("lists.map", LA.lam("item", T("Value"), {"list": [expr(x, env) for x in mv["args"]]}),
                                     held))]))
        else:
            the_call = nxt("call", LA.record(f"{seam}.Call", [("atom", lit(mv["atom"])), ("action", lit(mv["action"])),
                                                               ("args", {"list": [expr(x, env) for x in mv["args"]]}),
                                                               ("answersRefusal", {"literal": {"boolean": mv["see"]}}),
                                                               ("seam", expr(("record", mv["seam"]), env) if mv.get("seam")
                                                                else r("nothing"))]))
        take = LA.if_else(LA.prim("ordering.gt", LA.prim("lists.length", V("entries" if ent["on"] else "answers")), LA.int_lit(k)),
                          gen(moves, i + 1, k + 1, made), the_call)
        if mv.get("if none"):       # `where none is <adjective>`: made where the earlier call's record is not found
            take = LA.if_else(r("isAbsent", expr(mv["if none"], env)), take, gen(moves, i + 1, k, env))
        if mv.get("if found"):      # `where one stands`: made where the record is found
            take = LA.if_else(LA.prim("logic.not", r("isAbsent", expr(mv["if found"], env))), take,
                              gen(moves, i + 1, k, env))
        if not mv["when"]:
            return take
        q, arm = mv["when"]
        if given and mv["when"] in env.get("true", ()):      # an earlier call found the input there
            return take
        if not given and env["places"].get(q) is None:
            return gen(moves, i + 1, k, env)
        if given:
            test = LA.prim("logic.not", r("isBlank", r("field", lit(arm[1]), V("input"))))
        elif arm == ("holds one",):
            test = LA.prim("ordering.gt", LA.prim("lists.length", r("items", ans(env["places"][q]))),
                           LA.int_lit(0))
        elif arm[0] == "actor type":     # the actor the call answered carries the actor type the branch names (App check 74)
            test = r("same", r("field", lit("actorType"), ans(env["places"][q])), r("text", lit(arm[1])))      # Read Actor answers the actor itself
        elif arm[0] == "not":         # the call it branches on answered another arm than the one named (`does not answer`)
            test = LA.prim("logic.not", LA.prim("equality.equal", r("tagOf", ans(env["places"][q])), lit(camel_arm(arm[1]))))
        elif arm[0] == "refusal":     # the call it branches on answered that refusal (it was made seeing it)
            test = LA.prim("logic.and", LA.prim("equality.equal", r("tagOf", ans(env["places"][q])), lit("refused")),
                           LA.prim("equality.equal", r("tagOf", r("valueOf", ans(env["places"][q]))),
                                   lit(camel_arm(arm[1]))))
        else:
            test = LA.prim("equality.equal", r("tagOf", ans(env["places"][q])), lit(camel_arm(arm)))
        return LA.if_else(test, take, gen(moves, i + 1, k, dict(env, false=env.get("false", ()) + (mv["when"],))))

    defs, left, printed, deployed = [], {}, {}, {}
    left_entries, entered = {}, []     # the actions whose step has no entry form (and why), and those that have one
    for name, flow in flows.items():
        try:
            cur["name"] = name
            n_apps = len(keyapps)
            moves = step_moves(sl, name, flow)
            refuse_seen_owing(name, moves, owed_ends, owed_follows)
            env = {"places": {}, "validate": None, "optional": {i["name"] for i in flow["inputs"] if i["optional"]}}
            body = gen(moves, 0, 0, env)
        except Unprinted as e:
            left[name] = str(e)
            del keyapps[n_apps:]
            continue
        params = [("rt", T("Runtime")), ("input", T("Value")), ("session", T("Value")), ("injected", T("Value")), ("answers", {"list": T("Value")})]
        if name not in FLAT_GONE:
          defs.append(LA.term_def(f"{svc}.{lower_camel_words(name)}", params, T("Next"), body,
                                f"{name}: " + "; ".join(f"{m['kind']}" + (f" {m['atom']}'s {m['action']}" if m["kind"] == "call" else "")
                                                        + (f" ({m['rule']})" if m.get("rule") else "") for m in moves)))
        printed[name] = moves
    import kitchen_sink
    for name, act in kitchen_sink.deployment_actions(page, sl["lx"], sl["text"]):
        # a deployment action (Bonds Term deployment action): its rule stands for its row; its function is named by the
        # rule's label, and the driver makes the calls `owed` owes after its calls
        label = name.split(" (")[0]
        cur["name"] = label
        try:
            moves, ins = deployment_moves(sl, name, act)
            deployed[label] = (name, act)
            refuse_seen_owing(name, moves, owed_ends, owed_follows)
            body = gen(moves, 0, 0, {"places": {}, "validate": None, "optional": set()})
        except Unprinted as e:
            left[name] = str(e)
            continue
        params = [("rt", T("Runtime")), ("input", T("Value")), ("session", T("Value")), ("injected", T("Value")), ("answers", {"list": T("Value")})]
        if label not in FLAT_GONE:      # a deployment action whose entry form prints has no flat function (its label is in FLAT_GONE)
          defs.append(LA.term_def(f"{svc}.{lower_camel_words(label)}", params, T("Next"), body,
                                f"{name}, its input the {', '.join(ins)}: " + "; ".join(
                                    f"{m['kind']}" + (f" {m['atom']}'s {m['action']}" if m["kind"] in ("call", "followed") else "")
                                    + (f" ({m['rule']})" if m.get("rule") else "") for m in moves)))
        printed[name] = moves
    # each action's step over the runner's entries (units `proof: the runner is one printed function, on accept alone`, step 4, and
    # `proof: the runner ends an action itself, and its proofs print for every action`, step 3): the same moves, the places counted
    # over calls alone, what it does next a Plan. An action made for each record has none yet: `left_entries` says why.
    for name in list(printed):
        label = name.split(" (")[0]
        try:
            cur["name"], cur["hook"], ent["on"] = name, False, True
            n_apps = len(keyapps)
            if name in flows:
                flow = flows[name]
                moves = step_moves(sl, name, flow)
                optional = {i["name"] for i in flow["inputs"] if i["optional"]}
            else:
                moves, _ins = deployment_moves(sl, deployed[label][0], deployed[label][1])
                optional = set()
            body = gen(moves, 0, 0, {"places": {}, "validate": None, "optional": optional})
        except Unprinted as e:
            left_entries[name] = str(e)
            del keyapps[n_apps:]
            continue
        finally:
            ent["on"] = False
        defs.append(LA.term_def(f"{svc}.{lower_camel_words(label)}OverEntries",
                                [("rt", T("Runtime")), ("input", T("Value")), ("session", T("Value")), ("injected", T("Value")),
                                 ("entries", {"list": {"variable": f"{rnm}.Entry"}})], {"variable": f"{rnm}.Plan"}, body,
                                f"{name}: " + "; ".join(f"{m['kind']}" + (f" {m['atom']}'s {m['action']}" if m["kind"] in ("call", "followed") else "")
                                                        + (f" ({m['rule']})" if m.get("rule") else "") for m in moves)
                                + ", asked over the entries so far: the places counted over the step's own calls, a follow-up's answer kept in the entry of the call it follows"))
        entered.append(name)
    for n in printed:     # a step whose flat function has gone must have its form over the entries
        if (n in FLAT_GONE or n.split(" (")[0] in FLAT_GONE) and n not in entered:
            raise SystemExit(f"stop: {n}: its flat step is gone (FLAT_GONE) and it has no entry form: {left_entries.get(n, 'not printed')}")
    svc_mod = {"name": svc, "metadata": {"description": f"Generated from {page.relative_to(ROOT) if page.is_absolute() else page} by tools/grace/lower_app.py --step", "comments": [], "seeAlso": [], "provisions": []},
               "dependencies": [{"module": seam}, {"module": rnm}], "definitions": defs}
    twin_mod = None
    gate_all, gate_notproved = (gate_apps(sl, printed, left) if rocq else ([], []))   # the permission checks, read twice
    gateapps = [c for c in gate_all if c["action"] not in FLAT_GONE]     # those whose flat step stays
    if rocq:
        # the planted bugs, one pair for each key check: the check's refusal dropped, and the first call that takes the
        # checked value made ahead of the check (the twins of the unit's step 5); each is printed by the same form
        cur["hook"] = False
        tdefs = []
        for a in keyapps:
            if "left" in a:
                continue
            moves, i = a["moves"], a["i"]
            j = i - 1
            check = moves[j]
            if check["kind"] != "call" or check["place"] != a["cond"][1]:
                a["twins"] = {}
                continue
            v = a["v"]
            w = next((x for x in range(i + 1, len(moves)) if moves[x]["kind"] == "call"
                      and any(arg == v for arg in moves[x]["args"])), None)
            flow = flows[a["action"]]
            variants = {"dropped": moves[:i] + moves[i + 1:]}
            if w is not None:
                variants["ahead"] = moves[:j] + [moves[w]] + moves[j:w] + moves[w + 1:]
            # the planted bugs of the third promise (unit `proof: the key check asks about the value the write carries`,
            # step 5): the check asked about another value of the same type, and the check asked another atom's read
            c = a["cond"]
            callx = next(x for x, m in enumerate(moves) if m["kind"] in ("call", "followed") and m["place"] == c[1])
            other = ("text", "another value")     # a value of the same type, a string, that is not the call's
            val = [dict(m) for m in moves]
            if c[0] == "tag is":
                val[callx]["args"] = [other if arg == v else arg for arg in moves[callx]["args"]]
            else:
                val[i] = dict(moves[i], **{"if": c[:3] + (other,) + c[4:]})
            variants["value"] = val
            ck_pairs = sorted({(m["atom"], m["action"]) for x in keyapps if "left" not in x for m in x["moves"]
                               if m["kind"] in ("call", "followed") and m["place"] == x["cond"][1]})
            alt = next(pr for pr in ck_pairs if pr[0] != moves[callx]["atom"])
            rd = [dict(m) for m in moves]
            rd[callx] = dict(moves[callx], atom=alt[0], action=alt[1])
            variants["read"] = rd
            a["twin_moves"] = variants
            a["twins"] = {}
            for kind, mvs in variants.items():
                env = {"places": {}, "validate": None, "optional": {x["name"] for x in flow["inputs"] if x["optional"]}}
                try:
                    body = gen(mvs, 0, 0, env)
                except Unprinted:
                    continue
                params = [("rt", T("Runtime")), ("input", T("Value")), ("session", T("Value")), ("injected", T("Value")), ("answers", {"list": T("Value")})]
                fn = f"{lower_camel_words(a['action'])}_{a['place']}_{kind}"
                if a["action"] not in FLAT_GONE:
                  tdefs.append(LA.term_def(f"grace.{slug}_twins.{fn}", params, T("Next"), body,
                                         f"{a['action']}, planted bug: " + {"dropped": "the refusal on the check answer dropped",
                                                                         "ahead": "the first call that takes the checked value made ahead of the check",
                                                                         "value": "the check asks about another value of the same type",
                                                                         "read": "the check asks another atom's read"}[kind]))
                a["twins"][kind] = fn
                if kind in ("dropped", "ahead") and a["action"] in entered:
                    # the same planted bug over the runner's entries, for the bond statements (unit `proof: the runner ends an action
                    # itself, and its proofs print for every action`, step 5)
                    cur["name"], ent["on"] = a["action"], True
                    try:
                        ebody = gen(mvs, 0, 0, {"places": {}, "validate": None, "optional": env["optional"]})
                    except Unprinted:
                        ebody = None
                    finally:
                        ent["on"] = False
                    if ebody is not None:
                        eparams = params[:4] + [("entries", {"list": {"variable": f"{rnm}.Entry"}})]
                        tdefs.append(LA.term_def(f"grace.{slug}_twins.{fn}_entries", eparams, {"variable": f"{rnm}.Plan"}, ebody,
                                                 f"{a['action']}, over the runner's entries, planted bug: " + {
                                                     "dropped": "the refusal on the check answer dropped",
                                                     "ahead": "the first call that takes the checked value made ahead of the check"}[kind]))
                        a.setdefault("twins_entries", {})[kind] = f"{fn}_entries"
        params = [("rt", T("Runtime")), ("input", T("Value")), ("session", T("Value")), ("injected", T("Value")), ("answers", {"list": T("Value")})]
        gate_what = {"unread": "the refusal on the answer left out", "dropped": "the check and its refusal left out",
                     "ahead": "the first call the check guards made ahead of it", "subject": "the check asks another subject",
                     "scope": "the check asks another list's scope", "twice": "an earlier check's answer read for this one"}
        for c in gate_all:        # the planted bugs of each permission check (unit `proof: the permission gate proved in Rocq (Shared Todo)`),
                                  # and over the runner's entries (unit `proof: the permission gate is stated over the entries the runner keeps`)
            nec = [x for x in gate_all if x["action"] == c["action"] and x["kind"] == "need"]
            c["twin_moves"], c["twins"], c["twins_entries"] = gate_twins(printed[c["action"]], c, nec), {}, {}
            for kind, mvs in c["twin_moves"].items():
                env = {"places": {}, "validate": None, "optional": {x["name"] for x in flows[c["action"]]["inputs"] if x["optional"]}}
                fn = f"{lower_camel_words(c['action'])}_gate{c['place']}_{kind}"
                if c["action"] not in FLAT_GONE:
                    try:
                        body = gen(mvs, 0, 0, env)
                    except (Unprinted, KeyError):
                        body = None
                    if body is not None:
                        tdefs.append(LA.term_def(f"grace.{slug}_twins.{fn}", params, T("Next"), body,
                                                 f"{c['action']}, planted bug at its permission check {c['place']}: {gate_what[kind]}"))
                        c["twins"][kind] = fn
                if c["action"] in entered:
                    cur["name"], ent["on"] = c["action"], True
                    try:
                        ebody = gen(mvs, 0, 0, env)
                    except (Unprinted, KeyError):
                        ebody = None
                    finally:
                        ent["on"] = False
                    if ebody is not None:
                        tdefs.append(LA.term_def(f"grace.{slug}_twins.{fn}_entries", params[:4] + [("entries", {"list": {"variable": f"{rnm}.Entry"}})],
                                                 {"variable": f"{rnm}.Plan"}, ebody,
                                                 f"{c['action']}, over the runner's entries, planted bug at its permission check {c['place']}: {gate_what[kind]}"))
                        c["twins_entries"][kind] = f"{fn}_entries"
        twin_mod = {"name": f"grace.{slug}_twins", "metadata": {"description": "Generated by tools/grace/lower_app.py --step-rocq: each key check's planted bugs", "comments": [], "seeAlso": [], "provisions": []},
                    "dependencies": [{"module": seam}, {"module": rnm}], "definitions": tdefs}
    work = out / "json-work" if rocq else hydra / f"step-{slug}"
    import shutil
    shutil.rmtree(work, ignore_errors=True)
    (work / "json" / "grace").mkdir(parents=True)
    (work / "json" / "grace" / f"{slug}_seam.json").write_text(json.dumps(seam_mod, indent=1), encoding="utf-8")
    (work / "json" / "grace" / f"{slug}_service.json").write_text(json.dumps(svc_mod, indent=1), encoding="utf-8")
    # the runner, one pure module that names no app, no atom and no action (unit `proof: the runner is one printed function, on
    # accept alone`, step 2), printed beside the seam module to TypeScript and to Rocq
    import lower_runner
    runner_mod, runner_twins = lower_runner.runner_module(slug, str(page.relative_to(ROOT) if page.is_absolute() else page))
    (work / "json" / "grace" / f"{slug}_runner.json").write_text(json.dumps(runner_mod, indent=1), encoding="utf-8")
    # the whole table of owed calls, one module, printed beside the runner to TypeScript (app.ts calls it) and to Rocq
    follow_up_rows(owed_follows, printed)
    owing_mod, owed_twins = owed_rows_module(page, slug, owed_ends, owed_follows, printed, r, lit)
    (work / "json" / "grace" / f"{slug}_owing.json").write_text(json.dumps(owing_mod, indent=1), encoding="utf-8")
    if rocq:
        twin_mod["definitions"] += owed_twins
        (work / "json" / "grace" / f"{slug}_twins.json").write_text(json.dumps(twin_mod, indent=1), encoding="utf-8")
        (work / "json" / "grace" / f"{slug}_runner_twins.json").write_text(json.dumps(runner_twins, indent=1), encoding="utf-8")
        optional = {n: {i["name"] for i in flows[n]["inputs"] if i["optional"]} for n in printed if n in flows}
        owed_said = write_owed_statements(rocq, slug, owed_ends, owed_follows, page)
        owed_bites = write_owed_twin_statements(rocq, slug, owed_ends, page)
        print(f"{rocq}: the table of owed calls: {owed_said[0]} statements for {len(owed_ends)} ending and {len(owed_follows)} followed actions "
              f"({owed_said[1]} app actions named), {owed_bites} planted bugs")
        return print_key_statements(page, slug, svc, keyapps, left, printed, rocq, out, sl, (gate_all, gate_notproved, optional, entered), left_entries)
    src = lower_build.generate(work / "json", hydra, work)
    out.mkdir(parents=True, exist_ok=True)
    for f in sorted(src.rglob("*.ts")):
        dest = out / f.relative_to(src)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(f, dest)
    (out / f"{slug}_left.ts").write_text(
        f"// Generated from {page.relative_to(ROOT) if page.is_absolute() else page} by tools/grace/lower_app.py --step; never edited.\n"
        "/** The actions whose step is not printed, each with the rule or the page line the form stops at; app.ts runs "
        "them as before. */\n"
        f"export const left = {json.dumps(left, indent=1)} as const;\n", encoding="utf-8")
    picks = print_picks(page, sl, out, slug)
    (out / f"{slug}_draws.ts").write_text(
        f"// Generated from {page.relative_to(ROOT) if page.is_absolute() else page} by tools/grace/lower_app.py --step; never edited.\n"
        "/** The values the host draws at the seam, each by its own name (App permission 13, 29, 44): a step reads one as the "
        "value its `injected` argument holds under the name, opaque to it. */\n"
        f"export const draws = {json.dumps(sl['lx'].draws)} as const;\n", encoding="utf-8")
    print(f"{out}: {len(printed)} actions' steps printed, {len(left)} left; {picks}")
    print(f"  {len(entered)} of {len(printed)} steps also printed over the runner's entries; {len(left_entries)} have no entry form:")
    for n, why in left_entries.items():
        print(f"    {n}: {why}")
    for n, mv in printed.items():
        print(f"  {n}: " + ", ".join(f"{m['atom']} {m['action']}" for m in mv if m["kind"] == "call"))
    for n, why in left.items():
        print(f"  left: {n}: {why}")
    return 0




def owed_rows_module(page: Path, slug: str, ends: dict, follows: dict, printed: dict, r, lit) -> tuple[dict, list[dict]]:
    """The whole table of owed calls as one Hydra module, `grace.{slug}_owing` (units `proof: every call a bond owes is made once, and
    no other`, step 4, and `proof: the whole table of owed calls is one printed function, and the app runs it`), printed to Rocq and
    to TypeScript (gen/shared_todo_owing.ts, which app.ts calls), from the rows `owed_calls` reads:
    - the on end calls (Bonds Key 3), for each action an offer names under ends: a function of the runtime, the call's inputs and
      its answer, that gives each on end call, one set for each ended key, the key one input, the keys in code-point order
      (Key 32): the input where the action takes the key, or the answer's records where it answers the keys, and none for none;
    - the follow-up rows, for each action a follow-up offer names under after: a function of the runtime, the app action and the
      answer that gives the calls owed after that answer, where it is not the one the offer names, nothing (Follow-up 1); where it
      is, each referential integrity check of the keys the follow-up call takes (Key 22) and then the follow-up call, its first
      inputs the answer's own, by place (Follow-up 2), and the rest the values the app action's row names (Follow-up 8). An app
      action the row names no value for is owed nothing by that function, and `owedUnnamed` says so apart: the caller stops there;
    - `owedAfter`, of the atom, the action, the app action, the inputs and the answer: the functions above by name, and nothing for
      any other call.
    The print stops where the actions that make a follow-up's call are not the ones its row names a value for.
    Answers the module and, for each of the on end functions, its planted bug in the twins module's form (`grace.{slug}_twins`): the
    function with its last call left out (`...Without<action>`), which the statements of the table must refuse."""
    import lower_actions as LA
    seam, rnm = f"grace.{slug}_seam", f"grace.{slug}_runner"
    S = {"literal": "string"}
    T = lambda n: {"variable": f"{seam}.{n}"}
    V = LA.V
    none = {"list": []}
    owed = lambda kind, atom, action, args: LA.record(f"{rnm}.Owed", [
        ("tag", LA.inject(f"{rnm}.Tag", kind)),
        ("ask", LA.record(f"{seam}.Call", [("atom", lit(atom)), ("action", lit(action)), ("args", {"list": args}),
                                           ("answersRefusal", {"literal": {"boolean": False}}), ("seam", r("nothing"))]))])
    owed_t = {"list": {"variable": f"{rnm}.Owed"}}
    defs, dispatch, twins = [], [], []
    for key, e in ends.items():
        inputs, answer = V("inputs"), V("answer")
        if "input" in e["key"]:
            ks = {"list": [LA.prim("optionals.withDefault", r("nothing"), LA.prim("lists.at", LA.int_lit(e["key"]["input"]), inputs))]}
        else:
            ks = r("ordered", r("items", answer))
        per = [LA.prim("lists.map", LA.lam("key", T("Value"), owed("onEnd", c["atom"], c["action"], [V("key")])), ks) for c in e["calls"]]
        body = per[0] if len(per) == 1 else LA.prim("lists.concat", {"list": per})
        where = "its input" if "input" in e["key"] else "its answer"
        defs.append(LA.term_def(f"grace.{slug}_owing.{owed_name(key)}", [("rt", T("Runtime")), ("inputs", {"list": T("Value")}), ("answer", T("Value"))],
                                owed_t, body,
                                f"the calls owed after {key} ends keys, one set for each key {where} holds, in code-point order (Key 3, Key 32): "
                                + "; ".join(f"{c['atom']}'s {c['action']} ({c['bond']})" for c in e["calls"])))
        left_out = e["calls"][-1]["action"]
        twins.append(LA.term_def(f"grace.{slug}_twins.{owed_twin_name(key, e)}",
                                 [("rt", T("Runtime")), ("inputs", {"list": T("Value")}), ("answer", T("Value"))], owed_t,
                                 per[0] if len(per) == 2 else LA.prim("lists.concat", {"list": per[:-1]}),
                                 f"{owed_name(key)} with {e['calls'][-1]['atom']}'s {left_out} left out: a planted bug of the table"))
        dispatch.append((e["instance"], e["action"], owed_name(key), ("inputs", "answer")))
    unnamed = []
    for key, rows in follows.items():
        answer, app_action = V("answer"), V("appAction")
        parts, odd = [], []
        for f in rows:
            taken = [r("field", lit(p), r("valueOf", answer)) for p in f["takes"]]
            checks = [owed("check", k["atom"], k["action"],
                           [r("record", {"list": [lit(k["filter"])]}, {"list": [taken[k["place"]]]}) if k.get("filter") else taken[k["place"]]])
                      for k in f["checks"]]
            inner = none
            for name, vals in reversed(list(f["supplied"].items())):
                rest = [r("nothing") if x is None else r("text", lit(x)) for x in vals]
                inner = LA.if_else(LA.prim("equality.equal", app_action, lit(name)),
                                   {"list": checks + [owed("followUp", f["atom"], f["action"], taken + rest)]}, inner)
            parts.append(LA.if_else(LA.prim("equality.equal", r("tagOf", answer), lit(f["answering"])), inner, none))
            named = None
            for name in f["supplied"]:
                is_name = LA.prim("equality.equal", app_action, lit(name))
                named = is_name if named is None else LA.prim("logic.or", is_name, named)
            odd.append(LA.prim("logic.and", LA.prim("equality.equal", r("tagOf", answer), lit(f["answering"])),
                               LA.prim("logic.not", named) if named is not None else {"literal": {"boolean": True}}))
        body = parts[0]
        for more in parts[1:]:
            body = LA.prim("lists.concat2", body, more)
        defs.append(LA.term_def(f"grace.{slug}_owing.{owed_name(key)}", [("rt", T("Runtime")), ("appAction", S), ("answer", T("Value"))],
                                owed_t, body,
                                f"the calls owed after {key} answers, for an app action: " + "; ".join(
                                    f"where it answers {f['answering']}, {', '.join(k['atom'] + chr(39) + 's ' + k['action'] + ' (' + k['bond'] + ')' for k in f['checks'])}"
                                    f" then {f['atom']}'s {f['action']} ({f['bond']}; Follow-up 1, Follow-up 2, Follow-up 8)" for f in rows)))
        flag = odd[0]
        for more in odd[1:]:
            flag = LA.prim("logic.or", flag, more)
        dispatch.append((rows[0]["instance"], rows[0]["after"], owed_name(key), ("appAction", "answer")))
        unnamed.append((rows[0]["instance"], rows[0]["after"], flag, key))
    # the table, one function: the atom and the action by the page's names; any other call owes nothing
    inputs, answer = V("inputs"), V("answer")
    args_of = {("inputs", "answer"): [V("rt"), inputs, answer], ("appAction", "answer"): [V("rt"), V("appAction"), answer]}
    body = none
    for inst, act, fn_name, sig in reversed(dispatch):
        body = LA.if_else(LA.prim("logic.and", LA.prim("equality.equal", V("atom"), lit(inst)), LA.prim("equality.equal", V("action"), lit(act))),
                          LA.app(V(f"grace.{slug}_owing.{fn_name}"), *args_of[sig]), body)
    params = [("rt", T("Runtime")), ("atom", S), ("action", S), ("appAction", S), ("inputs", {"list": T("Value")}), ("answer", T("Value"))]
    defs.append(LA.term_def(f"grace.{slug}_owing.owedAfter", params, owed_t, body,
                            "the calls the bonds owe after a call answers: the table's rows by the atom's and the action's names (Bonds Term owed call; Key 3, "
                            "Key 22, Follow-up 1), and nothing for any other call; an app action is named where a follow-up call is owed after the call, none "
                            "(the empty text) where the call is made outside every app action"))
    flag_body = {"literal": {"boolean": False}}
    for inst, act, flag, key in reversed(unnamed):
        flag_body = LA.if_else(LA.prim("logic.and", LA.prim("equality.equal", V("atom"), lit(inst)), LA.prim("equality.equal", V("action"), lit(act))),
                               flag, flag_body)
    defs.append(LA.term_def(f"grace.{slug}_owing.owedUnnamed", [("rt", T("Runtime")), ("atom", S), ("action", S), ("appAction", S), ("answer", T("Value"))],
                            {"literal": "boolean"}, flag_body,
                            "the call answers what a follow-up offer names and the app action is one its row of the Actions table names no value of the follow-up "
                            "call for (Bonds Follow-up 8): the follow-up call is owed nothing by owedAfter, and the caller stops"))
    return {"name": f"grace.{slug}_owing", "metadata": {"description": f"Generated from {page.relative_to(ROOT) if page.is_absolute() else page} by "
            "tools/grace/lower_app.py --step: the whole table of owed calls", "comments": [], "seeAlso": [], "provisions": []},
            "dependencies": [{"module": seam}, {"module": rnm}], "definitions": defs}, twins


def owed_twin_name(key: str, e: dict) -> str:
    """The on end function of an ending action with its last call left out: `owedAfterListDeleteListWithoutRevokeListInvitations`."""
    return owed_name(key) + "Without" + "".join(w[:1].upper() + w[1:] for w in e["calls"][-1]["action"].split())


def owed_name(key: str) -> str:
    """`owedAfter` and the key's words: `Credential Verify` is `owedAfterCredentialVerify`."""
    return "owedAfter" + "".join(w[:1].upper() + w[1:] for w in key.split())


def follow_up_rows(follows: dict, printed: dict) -> None:
    """Stop where a printed step makes the call a follow-up offer names after, and the offer's row names no value for that action
    (Follow-up 8: each action that verifies says `shared todo` and no session duration), so no printed step is owed nothing for want
    of a value. An action the flow interprets (no step is printed) is named by the row, and need not be a step."""
    for key, rows in follows.items():
        makers = sorted(n.split(" (")[0] if " (" in n else n for n, moves in printed.items()
                        if any(m.get("kind") == "call" and f"{m['atom']} {m['action']}" == key for m in moves))
        for f in rows:
            named = sorted(n.split(" (")[0] for n in f["supplied"])
            if not set(makers) <= set(named):
                raise SystemExit(f"stop: {key}: the printed steps of {', '.join(sorted(set(makers) - set(named)))} make the call, and the follow-up "
                                 f"row of {f['atom']}'s {f['action']} names values for {', '.join(named) or 'none'} only (Bonds Follow-up 8)")


def write_owed_twin_statements(rocq: Path, slug: str, ends: dict, page: Path) -> int:
    """The planted bugs of the table's on end calls, shown false (unit `proof: the whole table of owed calls is one printed function, and the
    app runs it`, step 5): for each action that ends a key, the table with its last on end call left out (`grace.{slug}_twins`), against the
    statement that the calls owed are the page's (Key 3, `owed_<action>_calls`). Each is refused by a world: a runtime whose records are the
    answer itself (gate_witness.v's `G`) and a call whose answer holds one, which the page's list outruns."""
    rel = page.relative_to(ROOT) if page.is_absolute() else page
    q = lambda x: '"' + x + '"'
    lst = lambda xs: "[" + "; ".join(xs) + "]"
    head = f"(* Generated from {rel} by tools/grace/lower_app.py --step-rocq; never edited. *)\n\n"
    req = f"Require Import Stdlib.Strings.String Stdlib.Lists.List.\nRequire Import grace.{slug}_seam grace.{slug}_runner grace.{slug}_twins gate_witness.\nImport ListNotations. Open Scope string_scope.\n\n"
    st, pf = [head, req.replace(" gate_witness.", ".")], [head, req.replace("gate_witness.", f"gate_witness {slug}_owed_twin_statements.")]
    for key, en in ends.items():
        tw, stem = owed_twin_name(key, en), f"owed_{lower_camel_words(key)}"
        pairs = lst([f"({q(c['atom'])}, {q(c['action'])})" for c in en["calls"]])
        ks = "runtime_ordered rt (runtime_items rt answer)"
        shape = pairs if "input" in en["key"] else f"flat_map (fun c => map (fun _ => c) ({ks})) {pairs}"
        nm = f"twin_{stem}_without_{lower_camel_words(en['calls'][-1]['action'])}"
        st.append(f"(* Key 3: the table without {en['calls'][-1]['atom']}'s {en['calls'][-1]['action']}, said to owe the page's on end calls after {key} *)\n"
                  f"Definition {nm} : Prop :=\n  forall rt inputs answer, map (fun o => (call_atom (owed_ask o), call_action (owed_ask o))) "
                  f"(grace.{slug}_twins.{tw} rt inputs answer) = {shape}.\n\n")
        pf.append(f"Theorem {nm}_false : ~ {nm}.\nProof. unfold {nm}. intro H. specialize (H (G false) [] \"x\"). cbn in H. discriminate H. Qed.\n"
                  f"Print Assumptions {nm}_false.\n\n")
    (rocq / "twins").mkdir(parents=True, exist_ok=True)
    (rocq / "twins" / f"{slug}_owed_twin_statements.v").write_text("".join(st), encoding="utf-8")
    (rocq / "twins" / f"{slug}_owed_twins.v").write_text("".join(pf), encoding="utf-8")
    return len(ends)


def write_owed_statements(rocq: Path, slug: str, ends: dict, follows: dict, page: Path) -> tuple[int, int]:
    """`{slug}_owed_statements.v` and `{slug}_owed_proofs.v` (unit `proof: every call a bond owes is made once, and no other`, step 4):
    of each follow-up row printed as `grace.{slug}_owing`, what the bonds say it owes, one statement for each rule and each app
    action the row names values for, proved by owed_form.v's `owed_proof`.
    - Follow-up 1: an answer other than the one the offer names owes nothing; the named answer owes the follow-up call once, and
      the calls owed are the referential integrity checks (Key 22) and then the follow-up, in that order;
    - Follow-up 2: the follow-up's first inputs are the answer's fields, each in the place the offer's takes line gives it, and the
      checks' arguments are the answer's fields of the places they name;
    - Follow-up 8: the rest of the follow-up's inputs are the values the app action's row names (the page's Actions table), one set
      for each action that makes the call.
    - Key 3 (unit `proof: the whole table of owed calls is one printed function, and the app runs it`): of each action that ends a key, the
      on end calls owed are the page's, each once for each ended key and in the page's order, and nothing else; each carries the ended key
      as its one input; where the action answers the keys and holds none, nothing is owed;
    - the table, `owedAfter`: each ending or followed action, by its names, is that action's function, and any call the table does not
      name owes nothing; `owedUnnamed` is true where a followed call answers the arm the offer names for an app action no row names, and
      nowhere else.
    Each statement is read of any runtime and any answer. Returns the statements and the app actions they name."""
    rel = page.relative_to(ROOT) if page.is_absolute() else page
    q = lambda x: '"' + x + '"'
    lst = lambda xs: "[" + "; ".join(xs) + "]"
    head = f"(* Generated from {rel} by tools/grace/lower_app.py --step-rocq; never edited. *)\n\n"
    req = ("Require Import Stdlib.Strings.String Stdlib.Lists.List.\nRequire Import grace.{slug}_seam grace.{slug}_runner grace.{slug}_owing owed_form.\n"
           "Import ListNotations. Open Scope string_scope.\n\n").format(slug=slug)
    st, pf = [head, req], [head, req.replace(" owed_form.", f" owed_form {slug}_owed_statements.")]
    rocq.mkdir(parents=True, exist_ok=True)
    names = 0
    acts = 0
    for key, rows in follows.items():
        if len(rows) != 1:
            raise SystemExit(f"stop: {key}: {len(rows)} follow-up rows follow the call; the owed statements are stated for one")
        f = rows[0]
        fn = owed_name(key)
        stem = f"owed_{lower_camel_words(key)}"
        tag = f["answering"]
        taken = [f'runtime_field rt {q(p)} (runtime_valueOf rt answer)' for p in f["takes"]]
        n = len(taken)
        checks = []
        for k in f["checks"]:
            arg = f'runtime_record rt {lst([q(k["filter"])])} {lst([taken[k["place"]]])}' if k.get("filter") else taken[k["place"]]
            checks.append(f'({q(k["atom"])}, {q(k["action"])}, {lst([arg])})')
        out = [("other", f"forall rt appAction answer, runtime_tagOf rt answer <> {q(tag)} -> {fn} rt appAction answer = []",
                f"Follow-up 1: after {key} answers anything but {tag}, nothing is owed")]
        for name, vals in f["supplied"].items():
            label = name.split(" (")[0]
            sfx = lower_camel_words(label)
            call = f'{fn} rt {q(name)} answer'
            guard = f"forall rt answer, runtime_tagOf rt answer = {q(tag)} ->"
            rest = [("runtime_nothing rt" if x is None else f"runtime_text rt {q(x)}") for x in vals]
            tags = [*(["Tag_Check tt"] * len(f["checks"])), "Tag_FollowUp tt"]
            out += [
                (f"{sfx}_once", f"{guard} map (fun o => (call_atom (owed_ask o), call_action (owed_ask o))) (filter is_follow_up ({call})) = "
                                f"{lst([f'({q(f['atom'])}, {q(f['action'])})'])}",
                 f"Follow-up 1: after {key} answers {tag} for {name}, {f['atom']}'s {f['action']} is owed once"),
                (f"{sfx}_order", f"{guard} map owed_tag ({call}) = {lst([f'({t})' for t in tags])}",
                 f"Key 22, Follow-up 1: for {name}, the referential integrity checks are owed, and then the follow-up call, and nothing else"),
                (f"{sfx}_checks", f"{guard} map (fun o => (call_atom (owed_ask o), call_action (owed_ask o), call_args (owed_ask o))) (filter is_check ({call})) = {lst(checks)}",
                 f"Key 22, Follow-up 2: for {name}, each check takes the answer's own field of the place the offer's takes line names"),
                (f"{sfx}_takes", f"{guard} map (fun o => firstn {n} (call_args (owed_ask o))) (filter is_follow_up ({call})) = {lst([lst(taken)])}",
                 f"Follow-up 2: for {name}, the follow-up's first {n} inputs are the answer's fields {', '.join(f['takes'])}, in that order"),
                (f"{sfx}_supplies", f"{guard} map (fun o => skipn {n} (call_args (owed_ask o))) (filter is_follow_up ({call})) = {lst([lst(rest)])}",
                 f"Follow-up 8: for {name}, the rest of the follow-up's inputs are the values its row of the Actions table names"),
            ]
            acts += 1
        for sfx, body, why in out:
            nm = f"{stem}_{sfx}"
            st.append(f"(* {why} *)\nDefinition {nm} : Prop := {body}.\n\n")
            pf.append(f"Theorem {nm}_holds : {nm}.\nProof. unfold {nm}. owed_proof. Qed.\nPrint Assumptions {nm}_holds.\n\n")
            names += 1
    # --- the on end calls (Key 3) and the table (unit `proof: the whole table of owed calls is one printed function, and the app runs it`)
    ask = "(fun o => (call_atom (owed_ask o), call_action (owed_ask o)))"
    args = "(fun o => call_args (owed_ask o))"
    named_pairs = []
    for key, en in ends.items():
        fn, stem = owed_name(key), f"owed_{lower_camel_words(key)}"
        pairs = lst([f"({q(c['atom'])}, {q(c['action'])})" for c in en["calls"]])
        said = ", ".join(f"{c['atom']}'s {c['action']}" for c in en["calls"])
        call = f"{fn} rt inputs answer"
        if "input" in en["key"]:
            i = en["key"]["input"]
            k = f"match nth_error inputs {i} with Some v => v | None => runtime_nothing rt end"
            rows = [("calls", f"forall rt inputs answer, map {ask} ({call}) = {pairs}",
                     f"Key 3: after {key}, each on end call the page names is owed once, in the page's order, and no other: {said}"),
                    ("key", f"forall rt inputs answer, map {args} ({call}) = repeat [{k}] {len(en['calls'])}",
                     f"Key 3: each carries the ended key, the call's input at place {i}, as its one input")]
        else:
            ks = "runtime_ordered rt (runtime_items rt answer)"
            rows = [("calls", f"forall rt inputs answer, map {ask} ({call}) = flat_map (fun c => map (fun _ => c) ({ks})) {pairs}",
                     f"Key 3: after {key} answers the keys it ends, each on end call the page names is owed once for each of them, instance by instance in the page's order, and no other: {said}"),
                    ("keys", f"forall rt inputs answer, map {args} ({call}) = flat_map (fun _ => map (fun k => [k]) ({ks})) {pairs}",
                     f"Key 3, Key 32: after {key}, each call carries one ended key as its one input, the keys in code-point order"),
                    ("none", f"forall rt inputs answer, {ks} = [] -> {call} = []",
                     f"Key 3: after {key} answers no key (the keys, in code-point order, are none), nothing is owed")]
        rows.append(("on_end", f"forall rt inputs answer, forallb is_on_end ({call}) = true", f"Key 3: every call owed after {key} is an on end call"))
        tactic = {"calls": "owed_end_equal", "keys": "owed_end_equal", "none": "owed_end_none", "on_end": "owed_end_on_end"}
        for sfx, body, why in rows:
            nm = f"{stem}_{sfx}"
            how = f"owed_end_key inputs {en['key']['input']}" if (sfx == "key") else ("owed_end_none H" if sfx == "none" else tactic[sfx])
            intro = "intros rt inputs answer H" if sfx == "none" else "intros rt inputs answer"
            st.append(f"(* {why} *)\nDefinition {nm} : Prop := {body}.\n\n")
            pf.append(f"Theorem {nm}_holds : {nm}.\nProof. unfold {nm}. {intro}. unfold {fn}. {how}. Qed.\nPrint Assumptions {nm}_holds.\n\n")
            names += 1
        named_pairs.append((en["instance"], en["action"], fn, "inputs answer"))
    for key, rows_ in follows.items():
        named_pairs.append((rows_[0]["instance"], rows_[0]["after"], owed_name(key), "appAction answer"))
    every = lst([f"({q(a)}, {q(b)})" for a, b, _, _ in named_pairs])
    table = []
    for a, b, fn, sig in named_pairs:
        table.append((f"owed_after_{lower_camel_words(a + ' ' + b)}",
                      f"forall rt appAction inputs answer, owedAfter rt {q(a)} {q(b)} appAction inputs answer = {fn} rt {sig}",
                      f"the table: after {a}'s {b} answers, what is owed is what its row owes ({fn})"))
    table.append(("owed_after_other", f"forall rt atom action appAction inputs answer, ~ In (atom, action) {every} -> owedAfter rt atom action appAction inputs answer = []",
                  "the table: any call it does not name owes nothing"))
    for key, rows_ in follows.items():
        f = rows_[0]
        a, b = rows_[0]["instance"], rows_[0]["after"]
        names_ = [n for n in f["supplied"]]
        base = f"owed_unnamed_{lower_camel_words(a + ' ' + b)}"
        for n in names_:
            table.append((f"{base}_{lower_camel_words(n.split(' (')[0])}",
                          f"forall rt answer, owedUnnamed rt {q(a)} {q(b)} {q(n)} answer = false",
                          f"Follow-up 8: after {key}, the app action {n} is one its row names the values for: not unnamed"))
        hyp = " -> ".join(f"appAction <> {q(n)}" for n in names_)
        table.append((f"{base}_unnamed", f"forall rt appAction answer, runtime_tagOf rt answer = {q(f['answering'])} -> {hyp} -> owedUnnamed rt {q(a)} {q(b)} appAction answer = true",
                      f"Follow-up 8: after {key} answers {f['answering']}, an app action no row names a value for is unnamed"))
        table.append((f"{base}_other_arm", f"forall rt appAction answer, runtime_tagOf rt answer <> {q(f['answering'])} -> owedUnnamed rt {q(a)} {q(b)} appAction answer = false",
                      f"Follow-up 1: after {key} answers anything but {f['answering']}, there is nothing to name"))
    followed = lst([f"({q(r_[0]['instance'])}, {q(r_[0]['after'])})" for r_ in follows.values()])
    table.append(("owed_unnamed_other", f"forall rt atom action appAction answer, ~ In (atom, action) {followed} -> owedUnnamed rt atom action appAction answer = false",
                  "Follow-up 8: a call no follow-up offer names has no app action to name"))
    for nm, body, why in table:
        tac = "owed_dispatch_other" if nm.endswith("_other") else "owed_dispatch"
        st.append(f"(* {why} *)\nDefinition {nm} : Prop := {body}.\n\n")
        pf.append(f"Theorem {nm}_holds : {nm}.\nProof. unfold {nm}. {tac}. Qed.\nPrint Assumptions {nm}_holds.\n\n")
        names += 1
    (rocq / f"{slug}_owed_statements.v").write_text("".join(st), encoding="utf-8")
    (rocq / f"{slug}_owed_proofs.v").write_text("".join(pf), encoding="utf-8")
    return names, acts


class KeyFinding(Exception):
    """The bond lines and the atoms' signatures say another check, or another input, than the moves the step was printed
    from: the print stops and names the check (unit `proof: the key check asks about the value the write carries`, step 3)."""


def value_reading(sl: dict, a: dict, w: tuple[str, str]) -> dict:
    """What the key check asks about, for one check `a` (a key application) and one call `w` of its writes that takes the
    checked value (unit `proof: the key check asks about the value the write carries`). Read twice and compared:

    - from the bond lines and the atoms' signatures alone: the need of the write's atom (the atom's own `Term need key`
      line) that the offering atom's key offer serves (served_needs), the input of the write's action that the atom's own
      page ties to that key (need_input), and the check's read: the offer's `calls` read and the input of it that is the
      key, or, where the row reads many records (App check 1: the offering atom's read that takes more than the key), the
      field the offering atom's records carry the key in (camel of its field of the key);
    - from the moves the step was printed from: the check call's atom, action and the place of the value among its
      arguments, and the place of the value among the write's.

    Where the two disagree the print stops and names the check (KeyFinding). Answers `form` ("same": the check's own
    argument i is the value; "held": the check's answer holds the value, `ok` says how), the check's atom and action, i, the
    write's atom and action, and k."""
    lx = sl["lx"]
    moves, c = a["moves"], a["cond"]
    call = next(m for m in moves if m["kind"] in ("call", "followed") and m["place"] == c[1])
    ck = (call["atom"], call["action"])
    wcall = next(m for m in moves[a["i"] + 1:] if m["kind"] == "call" and (m["atom"], m["action"]) == w and a["v"] in m["args"])
    k_moves = wcall["args"].index(a["v"])
    where = f"{a['action']}'s check at place {a['place']} ({a['check']}), the call of {w[0]}'s {w[1]}"
    alx_w = lx.atoms[w[0]]
    ins_w = alx_w.actions[w[1]].inputs
    # the needs of the write's atom that an offer of the check's atom serves, and the input of the write each names
    cands = []
    for n, o, inst in sl["served"]:
        if n["atom"] != w[0] or n["line"]["kind"] != "key":
            continue
        # the offer serves the check's atom (the offering atom), or, where the row checks a child (Bonds Key 33, Key 34),
        # the need is the check's atom's own
        if o["instance"] != ck[0] and n["atom"] != ck[0]:
            continue
        got = need_input(alx_w, ins_w, n, o)
        if len(got) == 1:
            cands.append((n, o, got[0]))
    if w[0] == ck[0] and c[0] in ("tag is", "no record") and alx_w.key in ins_w:
        # the write is the checked atom's own action: it takes the atom's own record key (no key need: the check is the
        # app's, App check 1), the input named the key in its signature
        key = alx_w.key
        k_sig = ins_w.index(key)
        if c[0] == "tag is":
            ins_c = lx.atoms[ck[0]].actions[ck[1]].inputs
            i_sig, i_moves = ins_c.index(key), call["args"].index(a["v"])
            if (i_sig, k_sig) != (i_moves, k_moves):
                raise KeyFinding(f"{where}: the signatures put the value at input {i_sig} of the check and {k_sig} of the write, the step at {i_moves} and {k_moves}")
            return {"form": "same", "ck": ck, "i": i_sig, "w": w, "k": k_sig}
        field = camel(alx_w.fields[key])
        if camel(c[2]) != field or k_sig != k_moves:
            raise KeyFinding(f"{where}: the signatures put the key in the records' {field} and at input {k_sig} of the write, the step in {camel(c[2])} and at {k_moves}")
        return {"form": "held", "ck": ck, "ok": ("found", field), "w": w, "k": k_sig}
    if len({g for _, _, g in cands}) != 1 and c[0] != "record lacks":
        # several needs name one input, or none does: the signatures name no one input
        raise KeyFinding(f"{where}: the atoms' signatures name {sorted({g for _, _, g in cands})} as the input(s) the key "
                         f"needs of {w[0]} take from {ck[0]}, not one input")
    if c[0] == "tag is":
        n, o, name = cands[0]
        k_sig = ins_w.index(name)
        read = key_check(lx, n, o, "")
        if isinstance(read, str) or "filter" in read:
            raise KeyFinding(f"{where}: {read if isinstance(read, str) else 'the existence check takes a filter'}")
        ins_c = lx.atoms[read["atom"]].actions[read["action"]].inputs
        okey = o["fields"]["key"]
        if (read["atom"], read["action"]) != ck:
            raise KeyFinding(f"{where}: the bond lines name {read['atom']}'s {read['action']} as the existence check, the step makes {ck[0]}'s {ck[1]}")
        i_sig = ins_c.index(okey)
        i_moves = call["args"].index(a["v"])
        if (i_sig, k_sig) != (i_moves, k_moves):
            raise KeyFinding(f"{where}: the signatures put the value at input {i_sig} of the check and {k_sig} of the write, the step at {i_moves} and {k_moves}")
        return {"form": "same", "ck": ck, "i": i_sig, "w": w, "k": k_sig}
    # the row reads records (many, or one the app named): the answer holds the value
    if c[0] == "no record":
        fields = set()
        for n, o, name in cands:
            ofk = lx.atoms[o["instance"]].fields.get(o["fields"]["key"])
            if o["instance"] == ck[0] and ofk:
                fields.add(camel(ofk))
        field = camel(c[2])
        if field not in fields:
            raise KeyFinding(f"{where}: the offering atom's records carry the key in {sorted(fields)}, the step looks in {field}")
        n, o, name = cands[0]
        k_sig = ins_w.index(name)
        if k_sig != k_moves:
            raise KeyFinding(f"{where}: the signatures put the value at input {k_sig} of the write, the step at {k_moves}")
        return {"form": "held", "ck": ck, "ok": ("found", field), "w": w, "k": k_sig}
    if c[0] == "record lacks":
        # Bonds Key 33 and 34: the child's record carries the parent key in the field the need's key names
        needs = [(n, o) for n, o, _ in sl["served"] if n["atom"] == ck[0] and n["line"]["kind"] == "key"]
        fields = {camel(lx.atoms[ck[0]].fields[n["line"]["fields"]["key"]]) for n, o in needs
                  if n["line"]["fields"]["key"] in lx.atoms[ck[0]].fields}
        field = camel(c[2])
        if field not in fields:
            raise KeyFinding(f"{where}: the child's records carry the parent key in {sorted(fields)}, the step looks in {field}")
        if len(ins_w) <= k_moves:
            raise KeyFinding(f"{where}: the write takes no input {k_moves}")
        return {"form": "held", "ck": ck, "ok": ("field_is", field), "w": w, "k": k_moves}
    raise KeyFinding(f"{where}: no reading of a refusal on `{c[0]}`")


def _expr_val(e, names: bool) -> str:
    """A value of the page the way the witness world (key_witness.v's W) holds it: a field of the input answers its own
    name where `names` is true and the input otherwise, a code-quoted text itself, anything else the input's `x`."""
    if isinstance(e, tuple) and e and e[0] == "input":
        return e[1] if names else "x"
    if isinstance(e, tuple) and e and e[0] == "text":
        return str(e[1])
    return "x"


def _absent_val(c) -> str:
    """The answer (key_witness.v's string) a check gives where it says the parent is absent."""
    return camel_arm(c[2]) if c[0] == "tag is" else ("absent" if c[0] == "no record" else "other")


def _bond_hint(a: dict, kind: str, wcall: tuple, callx: int, place: int, c: tuple):
    """The entries (as key_witness.v's strings, a hint Rocq checks by running the step on them) that show a planted bug of a bond
    statement false (entries_witness.v's `refute_bond`): where the refusal on the check's answer is dropped, the step on the entries
    that end at the write with the check answering absent; where the write is made ahead of the check, the step on the entries that
    end at it. None where the planted bug leaves that write's statement as it was (the write made ahead is another one)."""
    moves, tm, i = a["moves"], a["twin_moves"].get(kind), a["i"]
    if tm is None:
        return None
    am = _mode(moves[:callx])
    # another call of the check's own atom and action before the write holds the statement (runner_form.v's bond_in_step names the check by
    # atom and action, and by the key only where the value is an argument) wherever the world's one value, `x`, is the key of both
    # (move to list reads the source list and then the destination): no entries in that world show the bug false, and it is shown not proved.
    # Where the write is made ahead of the check, the calls before the check are the ones that count; where the refusal is dropped, the calls before the write.
    def other_checks(upto: int) -> bool:
        return any(m["kind"] == "call" and (m["atom"], m["action"]) == (moves[callx]["atom"], moves[callx]["action"])
                   for x, m in enumerate(moves[:upto]) if x != callx)
    if kind == "dropped":
        wi = next((x for x in range(callx + 1, len(moves)) if moves[x]["kind"] == "call" and (moves[x]["atom"], moves[x]["action"]) == wcall), None)
        if wi is None or wi <= i or other_checks(wi):
            return None
        ans = _pass_answers(tm, wi - 1, am, True)       # the refusal at `i` has gone from the twin
        if len(ans) <= place:
            return None
        ans[place] = _absent_val(c)
        return am, ans
    if kind == "ahead" and (tm[i - 1]["atom"], tm[i - 1]["action"]) == wcall and not other_checks(callx):
        return am, _pass_answers(tm, i - 1, am, True)
    return None


def _pass_answers(moves: list, upto: int, names: bool, entries: bool = False) -> list:
    """The answers (key_witness.v's strings, a tag being the string itself) that let a step run through `moves[:upto]` and
    make the call at `upto`: each call before it answers `x`, but where a refusal after it holds unless the answer is an
    arm (`tag is not valid`) the answer is that arm, and where a refusal tests the answer against a value it is that value.
    Over the runner's entries (`entries`) a follow-up's answer takes no place of its own: it is kept in the entry of the call it follows.
    A hint, not a proof: Rocq runs the step on the answers and refuses a wrong one."""
    pos, arms = {}, {}
    for m in moves[:upto]:
        if m["kind"] in ("call", "followed"):
            if entries and m["kind"] == "followed":
                continue
            if m.get("if found") or m.get("if none"):
                continue         # a call made only where a record stands, or an input is left out: not on this path
            w = m.get("when")
            if w and isinstance(w[1], tuple) and w[1][0] == "not":
                pass             # made where the call answered another arm than the one named: any other answer will do
            elif w and w[1] != ("holds one",) and w[1][0] != "refusal" and w[0] in pos:
                arms[w[0]] = camel_arm(w[1])
            elif w and w[1] != ("holds one",):
                continue
            pos[m["place"]] = len(pos)
    ans = ["x"] * len(pos)
    for q, arm in arms.items():
        ans[pos[q]] = arm
    for m in moves[:upto]:
        if m["kind"] == "refuse" and m.get("if"):
            c = m["if"]
            if c[0] == "tag is not" and c[1] in pos:
                ans[pos[c[1]]] = camel_arm(c[2])
            elif c[0] in ("no record", "record lacks") and c[1] in pos:
                ans[pos[c[1]]] = _expr_val(c[3], names)
    return ans


def _list(xs: list) -> str:
    return "[" + "; ".join(json.dumps(x) for x in xs) + "]"


# The actions whose flat step has left (unit `proof: the runner ends an action itself, and its proofs print for every action`,
# step 6): the app drives them over the runner's entries, so the flat step and the flat statements of it (key, value, twin and
# gate statements) are not printed; their bond statements, over the entries, are. Each action that moves to the runner joins it.
FLAT_GONE = frozenset({"leave list", "read invitations", "read list", "move to list", "finish reset", "change password", "revoke agent key", "remove agent", "App permission 49", "accept", "who am I", "who I act for", "read my email", "sign out", "set user name", "set my place", "rename list", "make list", "add task", "edit task", "move task", "delete task", "restore task", "set due date", "clear due date", "set reaction", "replace reaction", "clear reaction", "clear any reaction", "take", "drop", "unassign", "reassign", "complete", "reopen task", "cancel invitation", "decline", "make agent", "add agent", "delete list", "sign in", "finish sign up", "remove person", "accept and sign up", "invite", "request reset", "request sign up"})


def print_key_statements(page: Path, slug: str, svc: str, keyapps: list[dict], left: dict, printed: dict,
                         rocq: Path, out: Path, sl: dict, gate: tuple | None = None, left_entries: dict | None = None) -> int:
    """`--step-rocq`: the key kind's promise (Bonds Key 21 to 24) applied to each referential integrity check the
    printed steps make, as Rocq statements (shared_todo_key_statements.v) and the one line that proves each
    (shared_todo_keys.v). The promise is key_form.v's `key_kept`, written once for every step function; an application
    names the step, the place of the check among the answers and what the check's answer says where the parent is
    absent, read from the same moves the step is printed from. A check no one place holds, and an action not printed,
    are listed by name as not proved: no count hides them (the unit's change (c)).

    Unit `proof: the key check asks about the value the write carries` adds, for each check and each call that takes its
    value: the third promise (key_form.v's `key_same` or `key_held`, read twice by value_reading: from the bond lines and
    the signatures, and from the moves, and the print stops naming the check where they disagree); that the call is made
    (`reached`) and that the check can say the parent is absent (`says_absent`), each with the answers it runs the step on
    as a hint Rocq checks; and, for each check, four planted bugs (the refusal dropped, the write made ahead, another
    value asked about, another atom's read asked), each shown false by a proof of its negation.

    Unit `proof: the permission gate proved in Rocq (Shared Todo)` adds, through `print_gate_statements`, the permission
    promise (gate_form.v) for every permission check of every printed step: read twice (`gate_apps`: the moves, and the
    page's `Term need permission` line parsed afresh, a disagreement stopping the print naming the action), proved, shown
    made and shown to go on, with each check's planted bugs (`gate_twins`) shown false."""
    seam = f"grace.{slug}_seam"
    rt = f"{seam}.runtime_"
    q = lambda t: json.dumps(t)
    def rans(k):
        return (f"(hydra.core.lib.optionals.withDefault ({rt}nothing rt) "
                f"(hydra.core.lib.lists.at_ ({k})%Z answers))")

    def rexpr(e, opt):
        if e[0] == "input":
            return f"({rt}{'omitted' if e[1] in opt else 'field'} rt {q(e[1])}%string input)"
        raise Unprinted(f"no statement form for the value {e!r}")

    def rcond(c, opt):
        a = rans(c[1])
        if c[0] == "tag is":
            return f"{rt}tagOf rt {a} = {q(camel_arm(c[2]))}%string"
        found = f"({rt}find rt {q(camel(c[2]))}%string {a} {rexpr(c[3], opt)})"
        if c[0] == "no record":
            return f"{rt}isAbsent rt {found} = true"
        raise Unprinted(f"no statement form for the condition {c!r}")
    stated, notstated, seen = [], [], set()
    for a in keyapps:
        if "left" in a:
            key = (a["action"], a["left"])
            if key not in seen:
                seen.add(key)
                notstated.append((a["action"], a["left"]))
            continue
        c = dict(a["cond"], **{}) if isinstance(a["cond"], dict) else a["cond"]
        c = (c[0], a["place"]) + tuple(c[2:])       # the place among the answers, not the move's own number
        try:
            if c[0] == "record lacks":
                text = (f"hydra.core.lib.logic.not ({rt}same rt ({rt}field rt {q(camel(c[2]))}%string {rans(c[1])}) "
                        f"{rexpr(c[3], a['env']['optional'])}) = true")
            else:
                text = rcond(c, a["env"]["optional"])
        except Unprinted as e:
            notstated.append((a["action"], str(e)))
            continue
        stated.append((a, text))
    head = f"(* Generated from {page.relative_to(ROOT) if page.is_absolute() else page} by tools/grace/lower_app.py --step-rocq; never edited. *)\n\n"
    name_of = lambda a: lower_camel_words(a["action"])
    names = {}
    st = [head, f"Require Import Stdlib.Strings.String Stdlib.ZArith.ZArith.\nRequire Import hydra.lib.base hydra.core.lib.lists "
                f"hydra.core.lib.logic hydra.core.lib.optionals.\nRequire Import {seam} grace.{slug}_service key_form.\n\n"]
    pf = [head, f"Require Import Stdlib.Strings.String Stdlib.ZArith.ZArith.\nRequire Import hydra.lib.base hydra.core.lib.lists "
                f"hydra.core.lib.logic hydra.core.lib.optionals.\nRequire Import {seam} grace.{slug}_service key_form "
                f"{slug}_key_statements.\n\n"]
    tst = [head, f"Require Import Stdlib.Strings.String Stdlib.ZArith.ZArith.\nRequire Import hydra.lib.base hydra.core.lib.lists "
                 f"hydra.core.lib.logic hydra.core.lib.optionals.\nRequire Import {seam} grace.{slug}_twins key_form.\n\n"]
    tpf = [head, f"Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.\nRequire Import hydra.lib.base hydra.core.lib.lists "
                 f"hydra.core.lib.logic hydra.core.lib.optionals.\nRequire Import {seam} grace.{slug}_twins key_form key_witness "
                 f"{slug}_twin_statements.\nImport ListNotations. Open Scope string_scope.\n\n"]
    vst = [head, f"Require Import Stdlib.Strings.String Stdlib.ZArith.ZArith.\nRequire Import hydra.lib.base hydra.core.lib.lists "
                 f"hydra.core.lib.logic hydra.core.lib.optionals.\nRequire Import {seam} grace.{slug}_service key_form key_witness.\n\n"]
    vpf = [head, f"Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.\nRequire Import hydra.lib.base hydra.core.lib.lists "
                 f"hydra.core.lib.logic hydra.core.lib.optionals.\nRequire Import {seam} grace.{slug}_service key_form key_witness "
                 f"{slug}_value_statements.\nImport ListNotations. Open Scope string_scope.\n\n"]
    reached_done = set()
    unproved_v = []
    vcount = {"same": 0, "held": 0, "reach": 0, "absent": 0, "twins": 0}
    for n, (a, text) in enumerate([x for x in stated if x[0]["action"] not in FLAT_GONE], 1):
        nm = f"key_{name_of(a)}_{a['place']}"
        names[nm] = names.get(nm, 0) + 1
        st.append(f"(* Key check {n}: {a['action']}: {a['check']}, the answer at place {a['place']} among the answers "
                  f"({a['bond']}); where it says the parent is absent, the step refuses {a['code']} ({a['rule']}); "
                  f"the calls after it: {', '.join(a['after']) or 'none'}. *)\n"
                  f"Definition {nm} : Prop :=\n  key_kept grace.{slug}_service.{name_of(a)} {a['place']} "
                  f"(fun rt input session injected answers => {text}).\n\n")
        pf.append(f"Theorem {nm}_holds : {nm}.\nProof. key_proof. Qed.\nPrint Assumptions {nm}_holds.\n\n")
        for w, (wa, wn) in enumerate(a["writes"], 1):
            st.append(f"(* Key check {n}, call {w}: {wa}'s {wn} takes the checked value, so the step makes it only with the check "
                      f"among the answers. *)\nDefinition {nm}_w{w} : Prop :=\n  key_precedes grace.{slug}_service.{name_of(a)} "
                      f"{a['place']} {q(wa)}%string {q(wn)}%string.\n\n")
            pf.append(f"Theorem {nm}_w{w}_holds : {nm}_w{w}.\nProof. precedes_proof. Qed.\nPrint Assumptions {nm}_w{w}_holds.\n\n")
        for kind, fn in (a.get("twins") or {}).items():
            if kind == "dropped":
                tst.append(f"Definition twin_{nm}_dropped : Prop :=\n  key_kept grace.{slug}_twins.{fn} {a['place']} "
                           f"(fun rt input session injected answers => {text}).\n\n")
                tpf.append(f"Goal twin_{nm}_dropped.\nProof. Fail (solve [key_proof]). Abort.\n\n")
            elif kind == "ahead":
                wa, wn = a["writes"][0]
                tst.append(f"Definition twin_{nm}_ahead : Prop :=\n  key_precedes grace.{slug}_twins.{fn} {a['place']} "
                           f"{q(wa)}%string {q(wn)}%string.\n\n")
                tpf.append(f"Goal twin_{nm}_ahead.\nProof. Fail (solve [precedes_proof]). Abort.\n\n")
        # the third promise (unit `proof: the key check asks about the value the write carries`): what each check asks
        fn = name_of(a)
        svc_fn = f"grace.{slug}_service.{fn}"
        moves, c = a["moves"], tuple(a["cond"])
        callx = next(x for x, m in enumerate(moves) if m["kind"] in ("call", "followed") and m["place"] == c[1])

        def stmt(f, rd):
            ok = ""
            if rd["form"] == "held":
                ok = f"({rd['ok'][0]} {q(rd['ok'][1])}%string) "
                head_ = f"key_held {f} {a['place']} {q(rd['ck'][0])}%string {q(rd['ck'][1])}%string {ok}"
            else:
                head_ = f"key_same {f} {a['place']} {q(rd['ck'][0])}%string {q(rd['ck'][1])}%string {rd['i']} "
            return head_ + f"{q(rd['w'][0])}%string {q(rd['w'][1])}%string {rd['k']}"

        rds = [value_reading(sl, a, w) for w in a["writes"]]
        for w, ((wa, wn), rd) in enumerate(zip(a["writes"], rds), 1):
            vst.append(f"(* Key check {n}, call {w}: {a['check']} is asked about the very value {wa}'s {wn} takes"
                       f" ({'its own argument ' + str(rd['i']) if rd['form'] == 'same' else 'the answer holds it'}, "
                       f"read from the bond lines and the signatures, and the same as the moves). *)\n"
                       f"Definition value_{nm}_w{w} : Prop :=\n  {stmt(svc_fn, rd)}.\n\n")
            widx = next(x for x in range(a["i"] + 1, len(moves)) if moves[x]["kind"] == "call"
                        and (moves[x]["atom"], moves[x]["action"]) == (wa, wn) and a["v"] in moves[x]["args"])
            if rd["form"] == "held" and (moves[widx].get("when") or (None, None))[1] == ("holds one",) and _same_on_inputs(moves[:widx]):
                # a call made where a list answer holds one: same_proof does not step through the length test of the answer
                unproved_v.append(f"value_{nm}_w{w}")
            else:
                vpf.append(f"Theorem value_{nm}_w{w}_holds : value_{nm}_w{w}.\nProof. same_proof. Qed.\n"
                           f"Print Assumptions value_{nm}_w{w}_holds.\n\n")
                vcount[rd["form"]] += 1
            # step 1d: the write is reached (once for each call of one step)
            key = (fn, wa, wn)
            if key not in reached_done:
                reached_done.add(key)
                slug_ = re.sub(r"[^A-Za-z0-9]+", "_", f"{wa}_{wn}")
                vst.append(f"(* {a['action']} makes {wa}'s {wn} on some inputs and answers: the promise is not true of a call never made. *)\n"
                           f"Definition reach_{fn}_{slug_} : Prop :=\n  reached {svc_fn} {q(wa)}%string {q(wn)}%string.\n\n")
                rm = _mode(moves[:widx])
                vpf.append(f"Theorem reach_{fn}_{slug_}_holds : reach_{fn}_{slug_}.\nProof. unfold reach_{fn}_{slug_}. reach {str(rm).lower()} {_list(_pass_answers(moves, widx, rm))}. Qed.\nPrint Assumptions reach_{fn}_{slug_}_holds.\n\n")
                vcount["reach"] += 1
        # step 1d: the check can say the parent is absent
        absent_val = _absent_val
        pre = lambda mode: _pass_answers(moves, callx, mode) + [absent_val(c)]
        for mode in (False, True):
            if len(pre(mode)) != a["place"] + 1:
                raise KeyFinding(f"{a['action']}'s check at place {a['place']} ({a['check']}): the calls before it are not each made on one path, "
                                 f"so no answers are named for the witness")
        vst.append(f"(* {a['action']}'s check ({a['check']}) can say the parent is absent: the promise is not true of a check that never does. *)\n"
                   f"Definition absent_{nm} : Prop :=\n  says_absent {svc_fn} {a['place']} {q(moves[callx]['atom'])}%string "
                   f"{q(moves[callx]['action'])}%string\n    (fun rt input session injected answers => {text}).\n\n")
        am = _mode(moves[:callx])
        vpf.append(f"Theorem absent_{nm}_holds : absent_{nm}.\nProof. unfold absent_{nm}. say_absent {str(am).lower()} {_list(pre(am))}. Qed.\n"
                   f"Print Assumptions absent_{nm}_holds.\n\n")
        vcount["absent"] += 1
        # step 5: each planted bug is false, by a proof of its negation
        tm = a.get("twin_moves") or {}
        tw = a.get("twins") or {}
        rd0, (wa0, wn0) = rds[0], a["writes"][0]
        for kind in ("dropped", "ahead", "value", "read"):
            if kind not in tw:
                continue
            f = f"grace.{slug}_twins.{tw[kind]}"
            if kind in ("value", "read"):
                tst.append(f"Definition twin_{nm}_{kind} : Prop :=\n  {stmt(f, rd0)}.\n\n")
                tpf.append(f"Goal twin_{nm}_{kind}.\nProof. Fail (solve [same_proof]). Abort.\n\n")
            mvs = tm[kind]
            w0 = next(x for x in range(a["i"] + 1, len(moves)) if moves[x]["kind"] == "call" and (moves[x]["atom"], moves[x]["action"]) == (wa0, wn0))
            nm_ = _mode(moves[:w0])
            if kind == "dropped":
                ans = pre(nm_)
                tac = "refute_kept"
            elif kind == "ahead":
                w2 = next(x for x, m in enumerate(mvs) if m["kind"] == "call" and (m["atom"], m["action"]) == (wa0, wn0) and a["v"] in m["args"])
                ans = _pass_answers(mvs, w2, nm_)
                tac = "refute_precedes"
            else:
                w2 = next(x for x, m in enumerate(mvs) if m["kind"] == "call" and (m["atom"], m["action"]) == (wa0, wn0)
                          and x > callx)
                ans = _pass_answers(mvs, w2, nm_)
                tac = "refute_held" if rd0["form"] == "held" else "refute_same"
            tpf.append(f"Theorem twin_{nm}_{kind}_false : ~ twin_{nm}_{kind}.\nProof. unfold twin_{nm}_{kind}. {tac} {str(nm_).lower()} {_list(ans)}. Qed.\n"
                       f"Print Assumptions twin_{nm}_{kind}_false.\n\n")
            vcount["twins"] += 1
    # the key bond over the runner's entries (unit `proof: the runner ends an action itself, and its proofs print for every action`,
    # step 3): for each check and each call that takes its value, runner_form.v's `bond_in_step` of the step printed over
    # entries, its three promises in one: wherever the step makes the call, the step on the entries before it made the check, on
    # the very value the call takes, its refusal not read as an answer, and the check's answer does not say the parent is absent.
    # The proof names the place of the check among the entries; Rocq checks it (`bond_proof`).
    bst = [head, f"Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.\nRequire Import hydra.lib.base hydra.core.lib.lists "
                 f"hydra.core.lib.logic hydra.core.lib.optionals.\nRequire Import {seam} grace.{slug}_service runner_form.\n\n"]
    bpf = [head, f"Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.\nRequire Import hydra.lib.base hydra.core.lib.lists "
                 f"hydra.core.lib.logic hydra.core.lib.optionals.\nRequire Import {seam} grace.{slug}_service key_form runner_form {slug}_bond_statements.\n\n"]
    bnot, bcount, btcount, brcount = [], 0, 0, 0
    btst = [head, f"Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.\nRequire Import hydra.lib.base hydra.core.lib.lists "
                  f"hydra.core.lib.logic hydra.core.lib.optionals.\nRequire Import {seam} grace.{slug}_twins runner_form.\n\n"]
    btpf = [head, f"Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.\nRequire Import hydra.lib.base hydra.core.lib.lists "
                  f"hydra.core.lib.logic hydra.core.lib.optionals.\nRequire Import {seam} grace.{slug}_twins key_form runner_form {slug}_bond_twin_statements.\n\n"]
    brf = [head, f"Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.\nRequire Import hydra.lib.base hydra.core.lib.lists "
                 f"hydra.core.lib.logic hydra.core.lib.optionals.\nRequire Import {seam} grace.{slug}_twins key_form runner_form gate_witness entries_witness {slug}_bond_twin_statements.\n"
                 f"Import ListNotations. Open Scope string_scope.\n\n"]
    S_ = f"grace.{slug}_seam"
    for n, (a, text) in enumerate(stated, 1):
        moves, c = a["moves"], tuple(a["cond"])
        callx = next(x for x, m in enumerate(moves) if m["kind"] in ("call", "followed") and m["place"] == c[1])
        label = a["action"].split(" (")[0]
        if left_entries and a["action"] in left_entries:
            bnot.append((a["action"], f"the check at place {a['place']}: {left_entries[a['action']]}"))
            continue
        if moves[callx]["kind"] != "call":
            bnot.append((a["action"], f"the check at place {a['place']} is a follow-up's answer, which takes no place of its own over entries"))
            continue
        place = sum(1 for m in moves[:callx] if m["kind"] == "call")     # the check's place among the entries: one for each call before it
        if c[0] == "tag is":
            absent = f"(fun _ a => {S_}.runtime_tagOf rt a = {q(camel_arm(c[2]))}%string)"
        elif c[0] == "no record":
            absent = f"(fun ky a => {S_}.runtime_isAbsent rt ({S_}.runtime_find rt {q(camel(c[2]))}%string a ky) = true)"
        else:     # record lacks
            absent = f"(fun ky a => hydra.core.lib.logic.not ({S_}.runtime_same rt ({S_}.runtime_field rt {q(camel(c[2]))}%string a) ky) = true)"
        fnm = f"grace.{slug}_service.{lower_camel_words(label)}OverEntries"
        nm = f"bond_{name_of(a)}_{a['place']}"
        for w, (wa, wn) in enumerate(a["writes"], 1):
            rd = value_reading(sl, a, (wa, wn))
            ckpred = f"{S_}.call_atom ck = {q(rd['ck'][0])}%string /\\ {S_}.call_action ck = {q(rd['ck'][1])}%string"
            if rd["form"] == "same":
                ckpred += f" /\\ List.nth_error ({S_}.call_args ck) {rd['i']} = Some ky"
            bst.append(f"(* Key check {n}, call {w} ({a['action']}): wherever the step over entries makes {wa}'s {wn} with the value in its argument {rd['k']}, "
                       f"the step on the entries before it made {rd['ck'][0]}'s {rd['ck'][1]} "
                       f"({'asking about that value' if rd['form'] == 'same' else 'whose answer holds that value'}), its refusal not read as an answer, "
                       f"and the answer it was given does not say the parent is absent ({a['bond']}). *)\n"
                       f"Definition {nm}_w{w} (rt : {S_}.Runtime) : Prop :=\n"
                       f"  bond_in_step ({S_}.Value * {S_}.Value * {S_}.Value)\n"
                       f"    (fun g d => let '(input, session, injected) := g in {fnm} rt input session injected d)\n"
                       f"    (fun q ky => {S_}.call_atom q = {q(wa)}%string /\\ {S_}.call_action q = {q(wn)}%string /\\ List.nth_error ({S_}.call_args q) {rd['k']} = Some ky)\n"
                       f"    (fun ck ky => {ckpred})\n"
                       f"    {absent}.\n\n")
            bpf.append(f"Theorem {nm}_w{w}_holds (rt : {S_}.Runtime) : {nm}_w{w} rt.\nProof. bond_proof {place}. Qed.\nPrint Assumptions {nm}_w{w}_holds.\n\n")
            bcount += 1
            for kind, tfn in (a.get("twins_entries") or {}).items():      # the planted bugs: the check's refusal dropped, the write ahead of the check
                btst.append(f"Definition twin_{nm}_w{w}_{kind} (rt : {S_}.Runtime) : Prop :=\n"
                            f"  bond_in_step ({S_}.Value * {S_}.Value * {S_}.Value)\n"
                            f"    (fun g d => let '(input, session, injected) := g in grace.{slug}_twins.{tfn} rt input session injected d)\n"
                            f"    (fun q ky => {S_}.call_atom q = {q(wa)}%string /\\ {S_}.call_action q = {q(wn)}%string /\\ List.nth_error ({S_}.call_args q) {rd['k']} = Some ky)\n"
                            f"    (fun ck ky => {ckpred})\n"
                            f"    {absent}.\n\n")
                hint = _bond_hint(a, kind, (wa, wn), callx, place, c)
                if hint is None:        # no entries show it false: it is shown not proved
                    btpf.append(f"Goal forall rt : {S_}.Runtime, twin_{nm}_w{w}_{kind} rt.\nProof. intro rt. Fail (solve [bond_proof {place}]). Abort.\n\n")
                    btcount += 1
                else:                   # shown false by a computed case
                    brf.append(f"Theorem twin_{nm}_w{w}_{kind}_false : ~ twin_{nm}_w{w}_{kind} (G {str(hint[0]).lower()}).\n"
                               f"Proof. unfold twin_{nm}_w{w}_{kind}. refute_bond {str(hint[0]).lower()} {_list(hint[1])}. Qed.\nPrint Assumptions twin_{nm}_w{w}_{kind}_false.\n\n")
                    brcount += 1
    bst.append("(* Not stated, each with why:\n" + "".join(f"   {x}: {y}\n" for x, y in bnot) + "   *)\n")
    why = ("a value_ statement of a call made where a list answer holds one, which same_proof does not step through (a refusal on two "
           "input values being the same is not the reason: the witness's second mode, `W true`, reads each field as its own name)")
    if unproved_v:
        vpf.append(f"(* Stated and not shown, each with why: {why}:\n" + "".join(f"   {x}\n" for x in unproved_v) + "   *)\n")
    st.append("(* Not stated, each with why:\n" + "".join(f"   {x}: {y}\n" for x, y in notstated if x not in FLAT_GONE)
              + "   not printed (left to app.ts): " + "; ".join(f"{k}" for k in left) + ". *)\n")
    rocq.mkdir(parents=True, exist_ok=True)
    (rocq / f"{slug}_key_statements.v").write_text("".join(st), encoding="utf-8")
    (rocq / f"{slug}_keys.v").write_text("".join(pf), encoding="utf-8")
    (rocq / f"{slug}_value_statements.v").write_text("".join(vst), encoding="utf-8")
    (rocq / f"{slug}_values.v").write_text("".join(vpf), encoding="utf-8")
    (rocq / f"{slug}_bond_statements.v").write_text("".join(bst), encoding="utf-8")
    (rocq / f"{slug}_bonds.v").write_text("".join(bpf), encoding="utf-8")
    (rocq / "twins").mkdir(exist_ok=True)
    (rocq / "twins" / f"{slug}_bond_twin_statements.v").write_text("".join(btst), encoding="utf-8")
    (rocq / "twins" / f"{slug}_bond_twins.v").write_text("".join(btpf), encoding="utf-8")
    (rocq / "twins" / f"{slug}_bond_twin_false.v").write_text("".join(brf), encoding="utf-8")
    (rocq / "twins" / f"{slug}_twin_statements.v").write_text("".join(tst), encoding="utf-8")
    (rocq / "twins" / f"{slug}_twins.v").write_text("".join(tpf), encoding="utf-8")
    if gate:
        gate_all, gate_notproved, optional, entered = gate
        gateapps = [c for c in gate_all if c["action"] not in FLAT_GONE]
        gc = print_gate_statements(slug, rocq, gateapps, gate_notproved, printed, optional, left)
        ge = print_gate_statements(slug, rocq, gate_all, gate_notproved, printed, optional, left, entries=(entered, left_entries or {}))
        print(f"{rocq}: the permission gate over the runner's entries: {ge['checks']} checks of {len(ge['actions'])} actions' steps, "
              f"{ge['known']} known-caller statements, {ge['made']} shown made, {ge['goes']} shown to go on, {ge['twins']} planted bugs shown false; "
              f"{ge['flat_only']} checks of {ge['flat_only_actions']} actions' steps with no entry form (stated over the flat step alone), {ge['named']} named with a reason")
        print(f"{rocq}: the permission gate: {gc['checks']} checks of {len(gc['actions'])} actions' steps ({gc['need']} the need names), "
              f"{gc['known']} known-caller statements, {gc['made']} shown made, {gc['goes']} shown to go on, {gc['twins']} planted bugs shown false; "
              f"{len(gate_notproved)} actions the need names are not printed")
    print(f"{rocq}: {len([x for x in stated if x[0]['action'] not in FLAT_GONE])} key checks stated over {len({a['action'] for a, _ in stated if a['action'] not in FLAT_GONE})} actions' steps, "
          f"{len(notstated)} checks not stated, {len(left)} actions left; {len(printed)} steps printed; the third promise: "
          f"{bcount} bond_in_step statements over entries ({len(bnot)} checks not stated, {brcount} planted bugs of the bond statements shown false by a computed case, {btcount} shown not proved), "
          f"{vcount['same']} key_same and {vcount['held']} key_held, {vcount['reach']} calls shown reached, {vcount['absent']} checks shown able "
          f"to say absent, {vcount['twins']} twins shown false")
    return 0


# ---------------------------------------------------------------------------------------------------------------------
# The permission gate (unit `proof: the permission gate proved in Rocq (Shared Todo)`; Bonds permission 2 to 6): the
# promise of demos/todo/app/proof/gate_form.v, applied to each permission check the printed steps make.

class GateFinding(Exception):
    """The page's `Term need permission` line says another action, scope or order than the moves the step was printed
    from: the print stops and names the action (the unit's step 3)."""


def need_line_gates(text: str) -> dict[str, list[tuple[str, str]]]:
    """The page's `Term need permission` line read afresh, not through the lexicon the steps were printed from: each action
    it names, with the scopes `<noun>:standing` it gives, in the line's order (bonds.md Term per-action field)."""
    m = re.search(r"^Term need permission: .*?\bactions (.+?); calls ", text, re.M)
    if not m:
        raise GateFinding("the page has no `Term need permission` line naming actions and calls")
    out: dict[str, list[tuple[str, str]]] = {}
    for part in m.group(1).split(" / "):
        name, _, scopes = part.partition(": ")
        got = [re.fullmatch(r"<([^>]+)>:([a-z-]+)", s.strip()) for s in scopes.split(", ")]
        if not name.strip() or not all(got):
            raise GateFinding(f"the need line's entry `{part}` is not an action and its `<noun>:standing` scopes")
        out[name.strip()] = [g.groups() for g in got]
    return out


def _mentions(x, target) -> bool:
    return x == target or (isinstance(x, (tuple, list)) and any(_mentions(y, target) for y in x))


def gate_apps(sl: dict, printed: dict, left: dict) -> tuple[list[dict], list[tuple[str, str]]]:
    """Every permission check of every printed step, read from the moves, and each need check read again from the need
    line and compared: its action, its order, its subject (the caller) and its scope (`<noun>:standing`, the noun an input
    of the row or the caller). A disagreement stops the print, naming the action. Returns the checks and the actions the
    need names that are not printed, each with why."""
    need = need_line_gates(sl["text"])
    apps, notproved = [], []
    for name, moves in printed.items():
        k, one_path, here = 0, True, []
        for i, m in enumerate(moves):
            if m["kind"] not in ("call", "followed"):
                continue
            if (m["atom"], m["action"]) == ("Permissions", "Permitted") and any(
                    q["kind"] in ("call", "followed") and q.get("when") and q["when"][0] == m["place"] for q in moves):
                pass      # the Permitted a later call of the row is made under (make list's Read Actor branch, move to list's): a branch, no gate
            elif (m["atom"], m["action"]) == ("Permissions", "Permitted"):
                if not one_path or m["kind"] != "call":
                    raise GateFinding(f"{name}: a permission check is made only where an earlier answer says so, so it has no one place among the answers")
                if m["place"] != k:
                    raise GateFinding(f"{name}: the permission check labelled {m['place']} is the {k}th call, so its place among the answers is not its label")
                r = next((j for j in range(i + 1, len(moves)) if moves[j]["kind"] == "refuse" and moves[j].get("if")
                          and moves[j]["if"][0] in ("tag is", "tag is not") and moves[j]["if"][1] == m["place"]
                          and moves[j]["if"][2] == "permitted"), None)
                if r is None:
                    raise GateFinding(f"{name}: the permission check at place {k} has no refusal on its answer")
                ref = moves[r]
                here.append({"action": name, "place": k, "i": i, "r": r, "pol": ref["if"][0] == "tag is not",
                             "kind": "need" if ref["rule"].startswith("Term need permission") else "other",
                             "rule": ref["rule"], "code": ref["code"], "subject": m["args"][0], "scope": m["args"][1]})
            if m.get("when") or m.get("if none") or m.get("if found") or m.get("each") or m["kind"] == "followed":
                one_path = False
            k += 1
        mine = [c for c in here if c["kind"] == "need"]
        if name in need or mine:
            want = need.get(name, [])
            expect = [(("caller",), ("join", [("caller",) if n == "caller" else ("input", n), ("text", f":{s}")])) for n, s in want]
            got = [(c["subject"], c["scope"]) for c in mine]
            if expect != got:
                raise GateFinding(f"{name}: the need line gives the scopes {[f'<{n}>:{s}' for n, s in want]} in this order, and the step "
                                  f"asks {[c['scope'] for c in mine]} of {[c['subject'] for c in mine]}")
            for c, (n, s) in zip(mine, want):
                c["noun"], c["standing"] = n, s
                # the scope is built on the list the calls touch: some call after the check carries the same input
                # (in a call's argument, or in a refusal that tests an answer against it: cancel invitation's Key 33 context)
                if n != "caller" and not any(_mentions(mm["args"] if mm["kind"] in ("call", "followed") else mm.get("if"), ("input", n))
                                             for mm in moves[c["i"] + 1:]
                                             if mm["kind"] in ("call", "followed", "refuse") and (mm.get("atom"), mm.get("action")) != ("Permissions", "Permitted")):
                    raise GateFinding(f"{name}: the scope `<{n}>:{s}` is built on the {n}, and no call or refusal after the check carries that input")
        apps.extend(here)
    for name in need:
        if name not in printed:
            notproved.append((name, left.get(name, "the step is not printed")))
    return apps, notproved


_GUARDS = (("Permissions", "Permitted"), ("Session", "Validate"))


def _same_on_inputs(moves: list) -> bool:
    """A refusal among `moves` tests two values against each other (`same`), as the witness's one text for every field
    makes true."""
    def has(t):
        return isinstance(t, tuple) and (t[0] == "same" or (t[0] == "or" and any(has(x) for x in t[1])))
    return any(m["kind"] == "refuse" and m.get("if") and m["if"][0] == "test" and has(m["if"][1]) for m in moves)


def _mode(moves: list) -> bool:
    """The witness's mode for a step run through `moves` (key_witness.v's W and gate_witness.v's G): `false` reads every
    field as one text, which is what a refusal on two input values being the same (`_same_on_inputs`) fires on ahead of the
    call; `true` reads each field as its own name, so two inputs differ and the refusal does not fire. Chosen by that
    condition, never by an action's name."""
    return _same_on_inputs(moves)


def gate_twins(moves: list, c: dict, need_checks: list) -> dict[str, list]:
    """The planted bugs of one permission check (the unit's step 5), each the step's moves changed: the refusal on the
    answer left out (`unread`); the check and its refusal left out (`dropped`); the first call the check guards made
    ahead of it (`ahead`); and, of a check the need names, another subject (`subject`), another list's scope (`scope`),
    and, of a later check, the earlier check's answer read for it (`twice`)."""
    i, r = c["i"], c["r"]
    v = {"unread": moves[:r] + moves[r + 1:], "dropped": [m for x, m in enumerate(moves) if x not in (i, r)]}
    w = next((x for x in range(r + 1, len(moves)) if moves[x]["kind"] == "call" and (moves[x]["atom"], moves[x]["action"]) not in _GUARDS), None)
    wfirst = next(x for x, m in enumerate(moves) if m["kind"] == "call" and (m["atom"], m["action"]) not in _GUARDS)
    if w is not None and i < wfirst:
        v["ahead"] = moves[:i] + [moves[w]] + moves[i:w] + moves[w + 1:]
    if c["kind"] == "need":
        subj = list(moves)
        subj[i] = dict(moves[i], args=[("text", "another value")] + list(moves[i]["args"][1:]))
        v["subject"] = subj
        scope = list(moves)
        scope[i] = dict(moves[i], args=[moves[i]["args"][0], ("join", [("text", "another list"), moves[i]["args"][1][1][1]])])
        v["scope"] = scope
        prior = [x for x in need_checks if x["place"] < c["place"]]
        if prior:
            tw = list(moves)
            tw[r] = dict(moves[r], **{"if": (moves[r]["if"][0], moves[prior[-1]["i"]]["place"], "permitted")})
            v["twice"] = [m for x, m in enumerate(tw) if x != i]
    return v


def _gate_answers(moves: list, c: dict, kind: str, twin: list, names: bool = False) -> tuple[str, list]:
    """The statement a planted bug fails, and the answers (key_witness.v's strings) a witness runs the changed step on."""
    guard = next((x for x, m in enumerate(twin) if m["kind"] == "call" and (m["atom"], m["action"]) not in _GUARDS), None)
    if kind in ("unread",) or (kind == "dropped" and c["kind"] != "need"):
        return "ends", _pass_answers(moves, c["i"], names) + ["denied" if c["pol"] else "permitted"]
    if kind == "ahead":
        return "first", _pass_answers(twin, c["i"], names)
    return "asks", _pass_answers(twin, guard, names)


def print_gate_statements(slug: str, rocq: Path, gateapps: list[dict], notproved: list, printed: dict, optional: dict, left: dict,
                          entries: tuple | None = None) -> dict:
    """The permission gate's statements (`{slug}_gate_statements.v`), the proofs (`{slug}_gates.v`) and the planted bugs'
    statements and proofs of their negation (`twins/{slug}_gate_twin_statements.v`, `twins/{slug}_gate_twins.v`).

    With `entries` (the actions that have an entry form, and why the others have none; unit `proof: the permission gate is stated
    over the entries the runner keeps`) the same statements over each such step's print over the runner's entries, by
    gate_entries_form.v's promise, in `{slug}_gate_entry_statements.v`, `{slug}_gate_entries.v` and the twins beside them; a check
    of an action with no entry form is named in the file's closing comment with that reason, and the comment's last lines
    carry the count rocq-check.sh reads again."""
    seam, rt, q = f"grace.{slug}_seam", f"grace.{slug}_seam.runtime_", json.dumps
    E = "_e" if entries else ""
    runner = f"grace.{slug}_runner"
    entered, left_entries = entries if entries else (None, {})
    stem = f"{slug}_gate_entry" if entries else f"{slug}_gate"
    head = ("(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)\n\n")
    form = "key_form gate_form gate_witness gate_entries_form entries_witness" if entries else "key_form gate_form gate_witness"
    imp = (f"Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.\nRequire Import hydra.lib.base hydra.core.lib.lists "
           f"hydra.core.lib.logic hydra.core.lib.optionals.\nRequire Import {seam} {runner + ' ' if entries else ''}grace.{slug}_service {form}")
    st, pf = [head, imp + ".\nImport ListNotations. Open Scope string_scope.\n\n"], [head, imp + f" {stem}_statements.\nImport ListNotations. Open Scope string_scope.\n\n"]
    tst = [head, imp + f" grace.{slug}_twins.\nImport ListNotations. Open Scope string_scope.\n\n"]
    tpf = [head, imp + f" grace.{slug}_twins {stem}_twin_statements.\nImport ListNotations. Open Scope string_scope.\n\n"]
    if entries:     # the answer at place k: the first of the own answers of the entry there (the entry the step reads it from)
        rans = lambda k: (f"(hydra.core.lib.optionals.withDefault ({rt}nothing rt) (hydra.core.lib.lists.at_ (0)%Z ({runner}.entry_own "
                          f"(hydra.core.lib.optionals.withDefault ({runner}.Build_Entry [] []) (hydra.core.lib.lists.at_ ({k})%Z answers)))))")
    else:
        rans = lambda k: f"(hydra.core.lib.optionals.withDefault ({rt}nothing rt) (hydra.core.lib.lists.at_ ({k})%Z answers))"
    blocked = lambda g, pol: (f"(fun rt input session injected answers => {rt}tagOf rt {rans(g)} {'<>' if pol else '='} \"permitted\"%string)")

    def ex(e, opt):
        if e == ("caller",):
            return f"caller_of{E} rt answers"
        if e[0] == "input":
            return f"{rt}{'omitted' if e[1] in opt else 'field'} rt {q(e[1])}%string input"
        if e[0] == "text":
            return f"{rt}text rt {q(e[1])}%string"
        if e[0] == "join":
            return f"{rt}join rt [" + "; ".join(ex(x, opt) for x in e[1]) + "]"
        raise GateFinding(f"no statement form for the value {e!r}")

    count = {"checks": 0, "need": 0, "actions": set(), "known": 0, "made": 0, "goes": 0, "twins": 0, "flat_only": 0, "named": 0}
    flat_only: dict[str, list] = {}
    named: list = []
    by_action = {}
    for c in gateapps:
        if entries and c["action"] not in entered:
            (named if c["action"] in FLAT_GONE else flat_only.setdefault(c["action"], [])).append(c)
            count["named" if c["action"] in FLAT_GONE else "flat_only"] += 1
            continue
        by_action.setdefault(c["action"], []).append(c)
    for name, cs in by_action.items():
        fn = lower_camel_words(name)
        f = f"grace.{slug}_service.{fn}" + ("OverEntries" if entries else "")
        opt = optional.get(name, set())
        moves = printed[name]
        count["actions"].add(name)
        # permission 6: a call with no known caller, the session not answered valid, is refused before any check
        st.append(f"(* {name}: a call whose session Session's Validate does not answer valid has no known caller, and the step refuses it "
                  f"(Bonds permission 6; App answer 34). *)\nDefinition gate_{fn}_known{E} : Prop :=\n  gate_ends{E} {f} 0 "
                  f"(fun rt input session injected answers => {rt}tagOf rt {rans(0)} <> \"valid\"%string).\n\n")
        pf.append(f"Theorem gate_{fn}_known{E}_holds : gate_{fn}_known{E}.\nProof. unfold gate_{fn}_known{E}. ends_proof{E}. Qed.\nPrint Assumptions gate_{fn}_known{E}_holds.\n\n")
        count["known"] += 1
        needs = [x for x in cs if x["kind"] == "need"]
        for c in cs:
            g = c["place"]
            nm = f"gate_{fn}_{g}"
            what = (f"Term need permission asks `<{c['noun']}>:{c['standing']}` of the known caller (Bonds permission 2, 3)" if c["kind"] == "need"
                    else f"{c['rule']} asks the permission check and refuses `{c['code']}` where it answers "
                         f"{'anything but permitted' if c['pol'] else 'permitted'}")
            b = blocked(g, c["pol"])
            # a check that stands before all of the action's work has nothing made ahead of it (gate_first); a later one (App
            # check 22's, App check 81's) follows reads the action makes first, and is stated by the rest
            wfirst = next(x for x, m in enumerate(moves) if m["kind"] == "call" and (m["atom"], m["action"]) not in _GUARDS)
            first_stated = c["i"] < wfirst
            st.append(f"(* {name}, permission check at place {g}: {what}. *)\n"
                      f"Definition {nm}_ends{E} : Prop :=\n  gate_ends{E} {f} {g} {b}.\n\n"
                      + (f"Definition {nm}_first{E} : Prop :=\n  gate_first{E} {f} {g}.\n\n" if first_stated else "")
                      + f"Definition {nm}_denies{E} : Prop :=\n  gate_denies{E} {f} {g} {b}.\n\n"
                      f"Definition {nm}_made{E} : Prop :=\n  check_made{E} {f} {g}.\n\n"
                      f"Definition {nm}_goes{E} : Prop :=\n  goes_on{E} {f} {g} {b}.\n\n")
            pf += [f"Theorem {nm}_ends{E}_holds : {nm}_ends{E}.\nProof. unfold {nm}_ends{E}. ends_proof{E}. Qed.\nPrint Assumptions {nm}_ends{E}_holds.\n\n"]
            if first_stated:
                pf.append(f"Theorem {nm}_first{E}_holds : {nm}_first{E}.\nProof. unfold {nm}_first{E}. first_proof{E}. Qed.\nPrint Assumptions {nm}_first{E}_holds.\n\n")
            pf += [f"Theorem {nm}_denies{E}_holds : {nm}_denies{E}.\nProof. unfold {nm}_denies{E}. denies_proof{E}. Qed.\nPrint Assumptions {nm}_denies{E}_holds.\n\n"]
            widx = next(x for x in range(c["r"] + 1, len(moves)) if moves[x]["kind"] == "call" and (moves[x]["atom"], moves[x]["action"]) not in _GUARDS)
            pf.append(f"Theorem {nm}_made{E}_holds : {nm}_made{E}.\nProof. unfold {nm}_made{E}. made_check{E} false {_list(_pass_answers(moves, c['i'], False))}. Qed.\n"
                      f"Print Assumptions {nm}_made{E}_holds.\n\n")
            count["checks"] += 1
            count["made"] += 1
            # go_on runs the step on the witness's mode: where a refusal on two input values being the same stands before the
            # action's own work, the witness reads each field as its own name (G true), so the two differ and the refusal does not fire
            gm = _mode(moves[:widx])
            pf.append(f"Theorem {nm}_goes{E}_holds : {nm}_goes{E}.\nProof. unfold {nm}_goes{E}. go_on{E} {str(gm).lower()} {_list(_pass_answers(moves, widx, gm))}. Qed.\n"
                      f"Print Assumptions {nm}_goes{E}_holds.\n\n")
            count["goes"] += 1
            asks = lambda fnn: (f"gate_asks{E} {fnn} {g} (fun rt input answers => {ex(c['subject'], opt)}) "
                                f"(fun rt input answers => {ex(c['scope'], opt)})")
            if c["kind"] == "need":
                count["need"] += 1
                st.append(f"Definition {nm}_asks{E} : Prop :=\n  {asks(f)}.\n\n")
                pf.append(f"Theorem {nm}_asks{E}_holds : {nm}_asks{E}.\nProof. unfold {nm}_asks{E}. asks_proof{E}. Qed.\nPrint Assumptions {nm}_asks{E}_holds.\n\n")
            # the planted bugs, each false by a proof of its negation
            for kind, tm in (c.get("twin_moves") or {}).items():
                tfn = c["twins_entries" if entries else "twins"].get(kind)
                if tfn is None:
                    continue
                stmt, ans = _gate_answers(moves, c, kind, tm)
                lo = 0 if stmt == "asks" else c["i"] + (kind == "unread")
                hi = next((x for x, m in enumerate(tm) if x >= lo and m["kind"] == "call" and (stmt == "ends" or (m["atom"], m["action"]) not in _GUARDS)), len(tm))
                # a refusal on two input values being the same fires before the call this twin is told apart by (or, of a refusal
                # left out, in its place) where the witness reads every field as one text: G true reads each as its own name
                gm = stmt in ("asks", "ends") and _same_on_inputs(tm[lo:hi])
                if gm:
                    stmt, ans = _gate_answers(moves, c, kind, tm, True)
                tf = f"grace.{slug}_twins.{tfn}"
                body = {"ends": f"gate_ends{E} {tf} {g} {b}", "first": f"gate_first{E} {tf} {g}", "asks": asks(tf)}[stmt]
                tnm = f"twin_{nm}_{kind}{E}"
                tst.append(f"Definition {tnm} : Prop :=\n  {body}.\n\n")
                tpf.append(f"Theorem {tnm}_false : ~ {tnm}.\nProof. unfold {tnm}. refute_{stmt}{E} {str(gm).lower()} {_list(ans)}. Qed.\nPrint Assumptions {tnm}_false.\n\n")
                count["twins"] += 1
    if entries:
        for n, cs in flat_only.items():
            why = left_entries.get(n, "the action has no entry form")
            for c in cs:
                st.append(f"(* flat only: {n}, permission check at place {c['place']}: stated over the flat step alone; its step has no entry form: {why} *)\n")
        for c in named:
            st.append(f"(* named: {c['action']}, permission check at place {c['place']}: the flat step has gone and the step has no entry form *)\n")
        total = count["checks"] + count["flat_only"] + count["named"]
        count["flat_only_actions"] = len(flat_only)
        st.append(f"(* count: {total} checks in {len(count['actions']) + len(flat_only) + len({c['action'] for c in named})} steps = {count['checks']} over entries + {count['flat_only']} over the flat step alone "
                  f"+ {count['named']} named. *)\n")
    else:
        st.append("(* Not stated, each with why:\n" + "".join(f"   {n}: the need names it, and {why}\n" for n, why in notproved)
                  + "   not printed (left to app.ts): " + "; ".join(f"{k}" for k in left) + ". *)\n")
    rocq.mkdir(parents=True, exist_ok=True)
    (rocq / "twins").mkdir(exist_ok=True)
    (rocq / f"{stem}_statements.v").write_text("".join(st), encoding="utf-8")
    (rocq / (f"{slug}_gate_entries.v" if entries else f"{slug}_gates.v")).write_text("".join(pf), encoding="utf-8")
    (rocq / "twins" / f"{stem}_twin_statements.v").write_text("".join(tst), encoding="utf-8")
    (rocq / "twins" / f"{stem}_twins.v").write_text("".join(tpf), encoding="utf-8")
    return count


def camel_arm(code: str) -> str:
    """A refusal's or an arm's name as the target holds it: `not-known` as notKnown."""
    return re.sub(r"[-_ ](.)", lambda m: m.group(1).upper(), code)


def lower_camel_words(name: str) -> str:
    """An app action's name as a function's: `rename list` as renameList."""
    w = name.split()
    return w[0].lower() + "".join(x[:1].upper() + x[1:] for x in w[1:])


# ---------------------------------------------------------------------------------------------------------------------
# `--connector`: the connector's tools, printed from the page's `## Connector` table (unit `tooling: the connector's
# table is printed`; Shared Todo's Connector section: a build generates the connector's tool list from the table, and no
# line of the connector is written apart from the page). One entry a row, in the table's order: the tool's name, made
# from the action's as the connector names it (an action's spaces as `_`), the action, its inputs as the Actions table
# names them, and the row's Description cell whole. The answer is not printed here: it is the printed flow's.

def tool_name(action: str) -> str:
    """An action's name as its tool's: `read my lists` as read_my_lists (demos/todo/app/connector.ts, toolName)."""
    return action.replace(" ", "_")


def connector_tools(text: str) -> list[dict]:
    """The Connector table's rows as tools; a stop, naming the row, where a row names no action of the Actions table,
    where the actions Term human actions leaves out and the rows are not the same set, where a row's inputs are not its action's, or where
    a Description is blank."""
    sys.path.insert(0, str(HERE))
    import resolve as R
    actions = {name: R.row_inputs(cell) for name, _, cell in R.app_rows(text)}
    m = re.search(r"^## Connector\n((?:(?!^## ).*\n)*)", text, re.M)
    if not m:
        raise SystemExit("stop: the page has no ## Connector section")
    rows, head = [], None
    for line in m.group(1).splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if head is None:
            head = cells
            if not {"Tool", "Inputs", "Description"} <= set(head):
                raise SystemExit(f"stop: the Connector table's columns are {head}, with no Tool, Inputs or Description")
            continue
        if set("".join(cells)) <= set("-: "):
            continue
        rows.append(dict(zip(head, cells)))
    if not rows:
        raise SystemExit("stop: the Connector section holds no table rows")
    tools = []
    for r in rows:
        name = r["Tool"]
        if name not in actions:
            raise SystemExit(f"stop: the Connector row {name!r} names no action of the Actions table")
        try:
            inputs = R.row_inputs(r["Inputs"])
        except SystemExit as e:
            raise SystemExit(f"stop: the Connector row {name!r}: {e}") from None
        if inputs != actions[name]:
            said = ", ".join(i["name"] + (" (optional)" if i["optional"] else "") for i in actions[name]) or "none"
            raise SystemExit(f"stop: the Connector row {name!r} names the inputs {r['Inputs']!r}, and its action's are "
                             f"{said!r} (the Actions table)")
        if not r.get("Description", "").strip():
            raise SystemExit(f"stop: the Connector row {name!r} has a blank Description")
        tools.append({"name": tool_name(name), "action": name, "inputs": inputs, "description": r["Description"]})
    t = re.search(r"^Term human actions: (.+?): the actions that are a person's alone", text, re.M)
    if not t:
        raise SystemExit("stop: the page has no Term human actions")
    humans = (R.name_list(t.group(1).replace(",", " ,").split(), actions)
              or [x.strip() for x in re.split(r",(?: and)? | and ", t.group(1))])
    said = [a for a in actions if a not in humans]      # the actions an agent may call: every action but the human actions
    if extra := [x["action"] for x in tools if x["action"] not in said]:
        raise SystemExit(f"stop: the Connector row {extra[0]!r} names an action Term human actions names")
    if missing := [x for x in said if x not in {y["action"] for y in tools}]:
        raise SystemExit(f"stop: {missing[0]!r} is no human action, and no row of the Connector table is its")
    return tools


def print_connector(page: Path, out: Path) -> int:
    tools = connector_tools(page.read_text(encoding="utf-8"))
    rel = str(page.relative_to(ROOT) if page.is_absolute() else page)
    src = (f"// Generated from {rel} by tools/grace/lower_app.py --connector; never edited.\n"
           "// The connector's tools, one for each row of the page's Connector table, in its order: the tool's name, its "
           "action,\n// its inputs as the Actions table names them and the row's Description; a tool's answer is its "
           "action's flow's.\n"
           f"export const tools = {json.dumps(tools, indent=1)} as const;\n")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(src, encoding="utf-8")
    print(f"{out}: {len(tools)} tools")
    for x in tools:
        print(f"  {x['name']}: {', '.join(i['name'] + ('?' if i['optional'] else '') for i in x['inputs']) or 'none'}; "
              f"{x['description']}")
    return 0


def journal_streams(text: str) -> dict[str, str]:
    """The streams the app supplies at the seam on every append of an atom's journal need (Bonds journal 8, Event Log
    Term supplied stream): the paragraph under *What undoes a write* names each, `Task's in the stream `task events``,
    one for each atom the page lists, with Event Log among its atoms. The name stays as the page has it: the host turns it
    into the bytes of the string in the encoding Execution Contract Logic confinement 10 names (UTF-8)."""
    atoms = set(re.findall(r"^- \*\*\[([^\]]+)\]\(", text, re.M))
    if "Event Log" not in atoms:
        raise SystemExit("stop: the page lists no Event Log among its Atoms, and its journals are Event Log's streams")
    out: dict[str, str] = {}
    for atom, stream in re.findall(r"(?:^|[ ,])([A-Z][A-Za-z ]*?)'s in the stream `([^`]+)`", text, re.M):
        atom = atom.strip().split(": ")[-1]
        if atom not in atoms:
            raise SystemExit(f"stop: a journal stream of {atom!r}, an atom the page does not list")
        if atom in out or stream in out.values():
            raise SystemExit(f"stop: the stream {stream!r} or the atom {atom!r} is named twice")
        out[atom] = stream
    if not out:
        raise SystemExit("stop: the page names no stream for any journal need")
    return out


def print_journals(page: Path, out: Path) -> int:
    streams = journal_streams(page.read_text(encoding="utf-8"))
    rel = str(page.relative_to(ROOT) if page.is_absolute() else page)
    src = (f"// Generated from {rel} by tools/grace/lower_app.py --journals; never edited.\n"
           "// The stream the app supplies at the seam on every append of an atom's journal need (Bonds journal 8, Event Log "
           "Term supplied stream,\n// Operation 24), by the atom's name: the string, which the host sends as its bytes in "
           "UTF-8 (Execution Contract Logic confinement 10).\n"
           f"export const streams: Record<string, string> = {json.dumps(streams, indent=1)};\n")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(src, encoding="utf-8")
    print(f"{out}: {len(streams)} streams")
    for a, s in streams.items():
        print(f"  {a}: {s}")
    return 0


def main(argv: list[str]) -> int:
    if "--journals" in argv: return print_journals(Path(argv[1]), Path(argv[argv.index("--journals") + 1]))  # noqa: E701
    if "--connector" in argv: return print_connector(Path(argv[1]), Path(argv[argv.index("--connector") + 1]))  # noqa: E701
    if "--owed" in argv:
        return print_owed(Path(argv[1]), Path(argv[argv.index("--owed") + 1]))
    if "--step-rocq" in argv:      # --step-rocq <json dir> <statements dir>: the proof's side of --step
        i = argv.index("--step-rocq")
        return print_step(Path(argv[1]), None, Path(argv[i + 1]), Path(argv[i + 2]))
    if "--step" in argv:
        i = argv.index("--step")
        return print_step(Path(argv[1]), Path(argv[i + 1]), Path(argv[i + 2]))
    page, out = Path(argv[1]), Path(argv[2])
    built = set()
    if "--built" in argv:
        built = {x.strip() for x in argv[argv.index("--built") + 1].split(",")}
    # `--actions a,b,...`: the build's module, the actions it lowers; every other action is left, waiting for its module
    module = None
    if "--actions" in argv:
        module = [x.strip() for x in argv[argv.index("--actions") + 1].split(",")]
    flows, left = lower_flows(page, built, module)
    src = ("// Generated from " + str(page.relative_to(ROOT) if page.is_absolute() else page) + " by tools/grace/lower_app.py;"
           " never edited.\n// The flows of the app's actions whose rows call only built atoms; each run through "
           "store/runner.ts's runApp by app.ts.\n"
           f"export const flows = {json.dumps(flows, indent=1)} as const;\n"
           f"/** Actions left out, each with the atoms it waits for. */\nexport const waiting = {json.dumps(left)} as const;\n")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(src, encoding="utf-8")
    print(f"{out}: {len(flows)} actions lowered, {len(left)} waiting")
    for n, f in flows.items():
        print(f"  {n}: {'session, ' if f['session'] else ''}{'gate ' + f['gate']['standing'] if f['gate'] else 'ungated'}; "
              f"{len(f['checks'])} checks; calls {', '.join(c['atom'] + ' ' + c['action'] for c in f['calls'])}; "
              f"answer {'call ' + str(f['answer'] + 1) if f['answer'] is not None else 'none read'}"
              f"{'; read ' + ', '.join(f['read']) if f.get('read') else ''}; inputs "
              f"{', '.join(i['name'] + ('?' if i['optional'] else '') for i in f['inputs']) or 'none'}")
    for n, w in left.items():
        print(f"  waits: {n} ({', '.join(w)})")
    return 0


def lower_flows(page: Path, built: set, module: list | None) -> tuple[dict, dict]:
    """Each action's flow, as data (main's print), and the actions left out with what each waits for."""
    p = subprocess.run([sys.executable, str(HERE / "resolve.py"), str(page), "--json"], capture_output=True, text=True,
                       check=True)
    app = json.loads(p.stdout)
    text = page.read_text(encoding="utf-8")
    m = re.search(r"Every action but (.+?) is called with a session", text)
    sessionless = set()
    if m:   # the names, read as resolve.py reads a list of actions (a name may hold `and`: `accept and sign up`)
        sys.path.insert(0, str(HERE))
        import resolve as R
        sessionless = set(R.name_list(m.group(1).replace(",", " ,").split(), app["actions"]) or
                          [x.strip() for x in re.split(r", | and ", m.group(1))])
    rules = {r["label"]: r for r in app["rules"]}
    sys.path.insert(0, str(HERE))
    import resolve as R
    lx = R.build_app_lexicon(page)
    # an atom held in more than one instance (Shared Todo's `task Ordering` and `list Ordering`): the Atoms section
    # links each instance's name to the atom's page, so an instance is built where its atom is
    atoms_sec = text.split("\n## Atoms", 1)[1].split("\n## ", 1)[0] if "\n## Atoms" in text else ""
    titles = {}
    for inst, f in re.findall(r"\*\*\[([^\]]+)\]\([./]*atoms/([a-z-]+)\.idd\)\*\*", atoms_sec):
        titles[inst] = f
    base = {}
    for inst, f in titles.items():
        same = [t for t, g in titles.items() if g == f]
        if len(same) > 1:   # the atom's own name is the instance's last word (`list Ordering` of Ordering)
            base[inst] = inst.split(" ")[-1]
    if module and (unknown := [m for m in module if m not in app["actions"]]):
        raise SystemExit(f"stop: --actions names no action of the page: {unknown}")
    flows, left = {}, {}
    for name, a in app["actions"].items():
        if module is not None and name not in module:
            left[name] = ["another module"]
            continue
        calls = [{"atom": atoms_of(c), "action": c.split(" ", 1)[1].split("'s ", 1)[-1] if "'s " not in c
                  else c.split("'s ", 1)[1]} for c in a["calls"]]
        for c, raw in zip(calls, a["calls"]):
            c["atom"] = re.sub(r"'s?$", "", raw.split(" ")[0]) if raw.split(" ")[0].endswith("'") else c["atom"]
            c["action"] = re.sub(r"^.+?'s? ", "", raw)
        for c, w in zip(calls, a.get("when") or [None] * len(calls)):
            if w:
                c["when"] = {"call": w[0], "answers": w[1]}
        for c in calls:
            if c["atom"] in base:
                c["of"] = base[c["atom"]]
        waits = sorted({c["atom"] for c in calls if c.get("of", c["atom"]) not in built})
        if waits:
            left[name] = waits
            continue
        gate = None
        if lx.gates is not None:      # the need line's first entry for the action (bonds.md Term per-action field)
            first = need_gates(lx, name)[:1]
            asks = [(a, x) for c in lx.need.get("calls", []) for a, alx in lx.atoms.items() for x in alx.actions
                    if x.lower() == c.lower()]
            if first and len(asks) != 1:
                raise SystemExit(f"stop: the need's calls name {len(asks)} atom actions, not one")
            if first:
                gate = {"rule": first[0]["rule"], "standing": first[0]["standing"], "on": first[0]["on"],
                        "asks": list(asks[0])}
        for lab in app["gates"]["by rule"].get(name, []):
            r = rules.get(lab, {})
            if r.get("form") == "gate":
                gate = {"rule": lab, "standing": r["standing"], "on": r["on"]["by"],
                        "asks": [r["asks"]["atom"], r["asks"]["action"]]}
        checks = []
        for lab, r in rules.items():
            if r.get("verdict") == "resolved" and r.get("form") in ("confirm", "refuse where") and name in r["actions"]:
                checks.append({"rule": lab, "form": r["form"], **{k: r[k] for k in ("call", "where", "refusal", "answers",
                                                                                    "per action") if k in r}})
        answer = None
        for lab in ("App answer 3",):
            r = rules.get(lab) or {}
            pa = (r.get("per action") or {}).get(name)
            if pa and "answer of" in pa:
                atom, act = pa["answer of"]
                answer = next((i for i, c in enumerate(calls) if c["atom"] == atom and c["action"] == act), None)
        answer_rule = "App answer 3" if answer is not None else None
        success = None
        for lab, r in rules.items():
            if r.get("verdict") != "resolved" or name not in r.get("actions", []):
                continue
            if r.get("form") == "answer on success":      # `<actions> MUST answer ok on success` (no app page holds it now)
                success, answer_rule = r["answer"], lab
            elif r.get("form") == "answer of a call":     # the answer of one call of the row, by place (Todo's)
                if (pa := (r.get("per action") or {}).get(name, {})).get("call") is not None:
                    answer, answer_rule = pa["call"], lab
        # the row's own answer: `the action answers ok`, or `the action answers the task id Add answers` (Shared Todo
        # since the unit `app: the designs' moves that need no ruling`, chain.md: App answer 4 and App answer 15 are
        # gone, their answers written into the rows; App answer 3 and App answer 16 leave out the actions whose row
        # names the action's answer)
        row, depth, bare = lx.actions[name].row, 0, []
        for ch in row:      # the row's words with every parenthesis taken out, as call_words reads a call's
            depth += (ch == "(") - (ch == ")")
            if depth == 0 and ch != ")":
                bare.append(ch)
        row = re.sub(r"\s+", " ", "".join(bare))
        if (m := re.search(r"\bthe action answers (.+?)\s*(?=; |\.(?:\s|$)|\|?$)", row)):
            said, answer, success = m.group(1).strip(), None, None
            # `the task id Add answers`, `the actor id Mint Actor Id answers`: an earlier call's answer, the last such
            # call of the row; `ok, Task's Move's answer`: that call's answer, the arm said first; `the issued answer of
            # that Session's Issue`: the answer of the row's last such call
            hit = (re.fullmatch(r"the [a-z ]+? (?:(.+?)'s? )?([A-Z][A-Za-z ]+?) answers(?:, .*)?", said)
                   or re.fullmatch(r"(?:[a-z][a-z-]*, )?(.+?)'s? ([A-Z][A-Za-z ]+?)'s answer", said)
                   or re.fullmatch(r"the [a-z-]+ answer of that (.+?)'s? ([A-Z][A-Za-z ]+)", said))
            at = [i for i, c in enumerate(calls) if hit and c["action"] == hit.group(2)
                  and (hit.group(1) is None or c["atom"] == hit.group(1))]
            if re.fullmatch(r"[a-z][a-z-]*", said):
                success = said
            elif at:
                answer = at[-1]
            answer_rule = f"the {name} row" if success or answer is not None else None
        read = {}
        for lab, r in rules.items():
            if r.get("verdict") == "resolved" and name in r.get("actions", []):
                f = r.get("form")
                if f == "answer every":
                    read["every"] = {"rule": lab, "record": r["record"], "atom": r["atom"], "where": r["where"]}
                elif f == "none outside":
                    read["none outside"] = {"rule": lab, "of": r["of"]}
                elif f == "order":
                    read["order"] = {"rule": lab, **r["by"]}
                elif f == "carry" and "carries" in read:
                    # a second carry rule over the same records (App check 19's count beside App check 12's fields):
                    # its items join the first's, in page order
                    read["carries"] = {"rule": f"{read['carries']['rule']}, {lab}",
                                       "items": read["carries"]["items"] + r["carries"]}
                elif f == "carry":
                    read["carries"] = {"rule": lab, "items": r["carries"]}
                elif f == "answer a field":
                    # one field of the record a call answers in its found arm (no app page holds it now)
                    read["field"] = {"rule": lab, "call": r["call"], "inputs": r["inputs"], "arm": r["arm"],
                                     "record": r["record"], "field": r["field"], "projection": r["projection"]}
                elif f == "answer none where":
                    # the call's none arm answered as none (no app page holds it now)
                    read["none where"] = {"rule": lab, "call": r["call"], "inputs": r["inputs"], "answers": r["answers"]}
        read = from_bonds(R, lx, name, text, read)
        if a.get("inputs") is None:
            raise SystemExit(f"stop: {name}: the Actions table has no Inputs column")
        flows[name] = {"session": name not in sessionless, "inputs": a["inputs"], "gate": gate, "checks": checks,
                       "calls": calls, "answer": answer, **({"success": success} if success else {}),
                       **({"answer rule": answer_rule} if answer_rule else {}),
                       **({"read": read} if read else {})}
    return flows, left


if __name__ == "__main__":
    sys.exit(main(sys.argv))
