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
        out |= {re.sub(r"^(?:an?|the) ", "", f.strip()) for f in re.split(r",\s*|\s+and\s+", m.group(1)) if f.strip()}
    return out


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


def per_rows(lx) -> dict[tuple[str, str], list[str]]:
    """(owner, noun) -> the owner's fields kept one for each <noun> (Term `of a <noun>, ...`)."""
    out: dict[tuple[str, str], list[str]] = {}
    for f, owner in lx.field_of.items():
        m = re.match(r"of an? ([a-z]+),", lx.terms.get(f, ""))
        if m and m.group(1) in lx.fields:
            out.setdefault((owner, m.group(1)), []).append(f)
    return out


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
    for phrase, proj in lx.fields.items():
        if phrase in lx.field_of:
            continue
        if proj == lx.state_proj:
            t = {"variable": state_name}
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
