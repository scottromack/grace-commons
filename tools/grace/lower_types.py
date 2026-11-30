#!/usr/bin/env python3
"""Lower an atom's record to a Hydra type module, in Hydra's JSON module form (the form of
hydra/dist/json/**), from the page's own lines through resolve.py's lexicon.

    python3 tools/grace/lower_types.py library/atoms/task.idd <out dir>

Writes <out dir>/grace/<atom>.json: one union type for the record's state (its value-set members, each a
unit case) and one record type. A field EVERY record MUST carry (a `State N: EVERY <record> MUST carry ...`
rule) is required; every other field is optional. Ids and text are strings; an instant is a string
annotated `instant` (ISO 8601, Execution Contract Logic confinement 11), until the runtime layer gives it a type.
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
        out |= {f.strip() for f in re.split(r",\s*|\s+and\s+", m.group(1)) if f.strip()}
    return out


def lower(page: Path) -> dict:
    lx = R.build_lexicon(page)
    text = R.above_status(page.read_text(encoding="utf-8"))
    atom = page.stem.replace("-", "_")
    ns = f"grace.{atom}"
    req = required_fields(text, lx.record)
    state_name = f"{ns}.{camel(lx.record)}State"
    members = [m for m, of in lx.members.items() if of == f"{lx.record} state"]
    defs = []
    if members:
        defs.append(type_def(state_name, annotated(
            {"union": [{"name": m, "type": "unit"} for m in members]},
            f"The {lx.record} state (Term {lx.record} state): {' | '.join(members)}")))
    fields = []
    for phrase, proj in lx.fields.items():
        if proj == "state":
            t = {"variable": state_name}
        else:
            t = {"literal": "string"}
            if "instant" in phrase:
                t = annotated(t, "instant")
        if phrase not in req and proj != "state":
            t = {"optional": t}
        fields.append({"name": lower_camel(proj), "type": t})
    defs.append(type_def(f"{ns}.{camel(lx.record)}", annotated(
        {"record": fields}, f"One {lx.record} (Term records: {lx.terms.get('records', '')})")))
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
