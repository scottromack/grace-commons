#!/usr/bin/env python3
"""Lower an atom's record to a Hydra type module, in Hydra's JSON module form (the form of
hydra/dist/json/**), from the page's own lines through resolve.py's lexicon.

    python3 tools/grace/lower_types.py library/atoms/task.idd <out dir>

Writes <out dir>/grace/<atom>.json: one union type for the record's state (its value-set members, each a
unit case) and one record type. A field EVERY record MUST carry (a `State N: EVERY <record> MUST carry ...`
rule) is required; every other field is optional. Ids and text are strings; an instant is a string
annotated `instant` (ISO 8601, Execution Contract Logic confinement 11), until the runtime layer gives it a type.

A field's type is read from its Term (build: Event Log): a Term saying `integer` is Hydra's default integer, int32
(the TypeScript target holds it as a number, exact to 2^53, and its add does not wrap; int64 would be a bigint, which
no JSON the store and the tests write can hold), one saying `sequence of bytes` is binary (an array of byte values). A field whose entry is a `Field of:` another owner and whose Term reads `of a <noun>, ...` is no
field of the record: it is a field of one row of that owner per <noun> (Event Log's next sequence number, one for
each stream), lowered as a second record type keyed by the <noun>'s field. Such an owner's field with no `of a`
(a log's name) is the instance's, supplied by the deployment, and is no type.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import resolve as R  # noqa: E402


def camel(s: str) -> str:
    return "".join(w[:1].upper() + w[1:] for w in re.split(r"[ _-]+", s) if w)


def lower_camel(s: str) -> str:
    c = camel(s)
    return c[:1].lower() + c[1:]


def annotated(body: dict, description: str) -> dict:
    return {"annotated": {"body": body, "annotation": {"map": [
        {"key": {"variable": "description"}, "value": {"literal": {"string": description}}}]}}}


def type_def(name: str, body: dict) -> dict:
    return {"type": {"name": name, "body": {"variables": [], "body": body, "constraints": []}}}


def required_fields(text: str, record: str) -> set[str]:
    out: set[str] = set()
    for m in re.finditer(rf"^State \d+: EVERY {re.escape(record)} MUST carry (.+)\.$", text, re.M):
        # `State 15: EVERY session MUST carry a session id.`: the field is the session id
        out |= {re.sub(r"^(?:an?|the) ", "", f.strip()) for f in re.split(r",\s*|\s+and\s+|\s+AND\s+", m.group(1)) if f.strip()}
    return out


def unstored(text: str, lx) -> set[str]:
    """The fields a rule says the atom never stores (Invitation's `State 14: The atom MUST NOT store the invitation
    token.`): no column of the record. The call may still carry or answer one (Invitation's Initiate answers it)."""
    return {m.group(1) for m in re.finditer(r"^State [\d.]+: The atom MUST NOT store the ([a-z ]+)\.$", text, re.M)
            if m.group(1) in lx.fields}


def field_type(lx, phrase: str) -> dict:
    d = lx.terms.get(phrase, "")
    # an owner's field kept one per <noun> takes the type of the record field its Term names (`of a stream, the
    # sequence number the next event ... carries`)
    m = re.match(r"of an? ([a-z]+),", d)
    if m and phrase in lx.field_of:
        after = d[m.end():]
        hits = [(mm.start(), f) for f in lx.fields if f not in (phrase, m.group(1)) and f not in lx.field_of
                for mm in [re.search(rf"\bthe {re.escape(f)}\b", after)] if mm]
        if hits:
            return field_type(lx, min(hits)[1])
    if re.search(r"\binteger\b|\bwhole number\b", d):
        return {"literal": {"integer": "int32"}}
    if "sequence of bytes" in d:
        return {"literal": "binary"}
    t: dict = {"literal": "string"}
    if "instant" in phrase:
        t = annotated(t, "instant")
    return t


def pair_list_type(lx, ns: str) -> tuple[str, dict, dict] | None:
    """A field the call supplies as a list of pairs (resolve.pair_list: Deletion Record's key values, each a key word
    paired with an opaque value): (the field, its type, a list of the element's record, and the element's type
    definition, a record of two strings named for the word's Term and `value`), or None (unit `proof: generated checks
    for Deletion Record`)."""
    pl = R.pair_list(lx)
    if not pl:
        return None
    el = f"{ns}.{camel(pl['element'])}"
    d = type_def(el, annotated({"record": [{"name": lower_camel(x), "type": {"literal": "string"}} for x in pl["parts"]]},
                               f"One {pl['element']} (Term {pl['element']}): {lx.terms[pl['element']]}"))
    return pl["input"], {"list": {"variable": el}}, d


def per_rows(lx) -> dict[tuple[str, str], list[str]]:
    """(owner, noun) -> the owner's fields kept one for each <noun> (Term `of a <noun>, ...`)."""
    out: dict[tuple[str, str], list[str]] = {}
    for f, owner in lx.field_of.items():
        m = re.match(r"of an? ([a-z]+),", lx.terms.get(f, ""))
        if m and m.group(1) in lx.fields:
            out.setdefault((owner, m.group(1)), []).append(f)
    return out


def other_records(lx) -> dict[str, tuple[str, list[str]]]:
    """Owner -> (its key field, its fields): a record of its own the page keeps beside its main record (Actor Identity's
    actor, `Field of: Actor`, identified by the actor id, Identity 10), none of whose fields is kept one per <noun>."""
    rows = {f for fs in per_rows(lx).values() for f in fs}
    out: dict[str, tuple[str, list[str]]] = {}
    for owner in sorted({o for os_ in lx.fields_of.values() for o in os_}):
        fs = [f for f, os_ in lx.fields_of.items() if owner in os_]
        key = lx.identities.get(owner.lower())
        if key in fs and not set(fs) & rows:
            out[owner] = (key, fs)
    return out


def other_required(text: str, owner: str, key: str, f: str) -> bool:
    """An other record's field is required where it is the key or a State rule says EVERY <owner> MUST carry it."""
    return f == key or bool(re.search(rf"^State [\d.]+: EVERY {re.escape(owner.lower())} MUST carry [^\n]*\b{re.escape(f)}\b",
                                      text, re.M))


def lower(page: Path) -> dict:
    lx = R.build_lexicon(page)
    text = R.above_status(page.read_text(encoding="utf-8"))
    atom = page.stem.replace("-", "_")
    ns = f"grace.{atom}"
    req = required_fields(text, lx.record)
    state_name = f"{ns}.{camel(lx.record)}State"
    members = [m for m, of in lx.members.items() if of == lx.state]
    defs = []
    if members:
        defs.append(type_def(state_name, annotated(
            {"union": [{"name": m, "type": "unit"} for m in members]},
            f"The {lx.state} (Term {lx.state}): {' | '.join(members)}")))
    fields = []
    never = unstored(text, lx)
    pairs = pair_list_type(lx, ns)
    if pairs:
        defs.append(pairs[2])
    for phrase, proj in lx.fields.items():
        if phrase in lx.field_of or phrase in never:
            continue
        if proj == lx.state_proj:
            t = {"variable": state_name}
        elif pairs and phrase == pairs[0]:
            t = pairs[1]
        else:
            t = field_type(lx, phrase)
        if phrase not in req and proj != lx.state_proj:
            t = {"optional": t}
        fields.append({"name": lower_camel(proj), "type": t})
    defs.append(type_def(f"{ns}.{camel(lx.record)}", annotated(
        {"record": fields}, f"One {lx.record} (Term records: {lx.terms.get('records', '')})")))
    for (owner, noun), fs in per_rows(lx).items():
        row = [{"name": lower_camel(lx.fields[noun]), "type": field_type(lx, noun)}] + \
              [{"name": lower_camel(lx.fields[f]), "type": field_type(lx, f)} for f in fs]
        defs.append(type_def(f"{ns}.{camel(owner)}{camel(noun)}", annotated(
            {"record": row}, f"One row of {owner} for each {noun}: {', '.join(fs)} (Term {fs[0]})")))
    for owner, (key, fs) in other_records(lx).items():
        row = [{"name": lower_camel(lx.fields[f]), "type": field_type(lx, f) if other_required(text, owner, key, f)
                else {"optional": field_type(lx, f)}} for f in fs]
        defs.append(type_def(f"{ns}.{camel(owner)}", annotated(
            {"record": row}, f"One {owner.lower()} (Term {owner.lower()}), identified by the {key}")))
    return {"name": ns,
            "metadata": {"description": f"Generated from library/atoms/{page.name} by tools/grace/lower_types.py",
                         "comments": [], "seeAlso": [], "provisions": []},
            "dependencies": [],
            "definitions": defs}


def main(argv: list[str]) -> int:
    page, out = Path(argv[1]), Path(argv[2])
    mod = lower(page)
    p = out / "grace" / f"{page.stem.replace('-', '_')}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(mod, indent=2) + "\n", encoding="utf-8")
    print(p)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
