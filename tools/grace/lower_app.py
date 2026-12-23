#!/usr/bin/env python3
"""Lower an app page's actions to their flows, as data (unit `build: the to-do app's actions, a first slice`, step 3).

    python3 tools/grace/lower_app.py library/apps/todo/index.md demos/todo/app/gen/todo_flow.ts [--built a,b,...]

Reads what tools/grace/resolve.py hands the build for an app page (run_app: the Actions table's rows, each row's atom
calls in the row's order; the gate rules; the checks; the answers) and prints one flow per action whose row calls only
built atoms (`--built`, the atoms with a generated demo under demos/todo/): its calls in order, whether it is called with
a session (the Actions section's sentence `Every action but <actions> is called with a session`, App answer 1), its gate
(App permission: the standing its scope names and the input the list id comes from, or ungated), its confirm and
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
                              "calls": R.term_calls(lx, "shown name")})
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


def main(argv: list[str]) -> int:
    page, out = Path(argv[1]), Path(argv[2])
    built = set()
    if "--built" in argv:
        built = {x.strip() for x in argv[argv.index("--built") + 1].split(",")}
    # `--actions a,b,...`: the build's module, the actions it lowers; every other action is left, waiting for its module
    module = None
    if "--actions" in argv:
        module = [x.strip() for x in argv[argv.index("--actions") + 1].split(",")]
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
        for lab in app["gates"]["by rule"].get(name, []):
            r = rules[lab]
            if r.get("form") == "gate":
                gate = {"rule": lab, "standing": r["standing"], "on": r["on"]["by"],
                        "asks": [r["asks"]["atom"], r["asks"]["action"]]}
        checks = []
        for lab, r in rules.items():
            if r.get("verdict") == "resolved" and r.get("form") in ("confirm", "refuse where") and name in r["actions"]:
                checks.append({"rule": lab, "form": r["form"], **{k: r[k] for k in ("call", "where", "refusal", "answers")
                                                                    if k in r}})
        answer = None
        for lab in ("App answer 3",):
            r = rules.get(lab) or {}
            pa = (r.get("per action") or {}).get(name)
            if pa and "answer of" in pa:
                atom, act = pa["answer of"]
                answer = next((i for i, c in enumerate(calls) if c["atom"] == atom and c["action"] == act), None)
        success = None
        for lab, r in rules.items():
            if r.get("verdict") != "resolved" or name not in r.get("actions", []):
                continue
            if r.get("form") == "answer on success":      # App answer 4: the action answers ok on success
                success = r["answer"]
            elif r.get("form") == "answer of a call":     # App answer 15: the answer of one call of the row, by place
                answer = (r.get("per action") or {}).get(name, {}).get("call", answer)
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
                    # one field of the record a call answers in its found arm (App check 20)
                    read["field"] = {"rule": lab, "call": r["call"], "inputs": r["inputs"], "arm": r["arm"],
                                     "record": r["record"], "field": r["field"], "projection": r["projection"]}
                elif f == "answer none where":
                    # the call's none arm answered as none (App check 21)
                    read["none where"] = {"rule": lab, "call": r["call"], "inputs": r["inputs"], "answers": r["answers"]}
        read = from_bonds(R, lx, name, text, read)
        if a.get("inputs") is None:
            raise SystemExit(f"stop: {name}: the Actions table has no Inputs column")
        flows[name] = {"session": name not in sessionless, "inputs": a["inputs"], "gate": gate, "checks": checks,
                       "calls": calls, "answer": answer, **({"success": success} if success else {}),
                       **({"read": read} if read else {})}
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


if __name__ == "__main__":
    sys.exit(main(sys.argv))
