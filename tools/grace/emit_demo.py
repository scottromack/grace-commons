#!/usr/bin/env python3
"""Place an atom's lowered files in the render's folder with their SpecDD contracts (unit `build: Task lowers by
form`, step 5; assets/design/lowering-task.md, *Files and their spec types*), with no AI.

    python3 tools/grace/emit_demo.py library/atoms/task.idd <built grace dir> demos/todo

<built grace dir> is lower_build.py's output with gen_tests.py's tests beside it
(<hydra-ts>/build-out/gen/src/main/typescript/grace). Writes, under <render>/<atom>/:

- gen/: the generated files as Hydra and gen_tests.py wrote them, never edited (their import shims included).
- <atom>.model.ts and <atom>.service.ts: the design's names, each a re-export of the generated module, a file
  beside it as the import shims are; <atom>.test.ts runs the generated tests.
- <atom>.sdd (module), <atom>.model.sdd (model), <atom>.service.sdd (service): `Owns` and `Can modify` their own
  files and nothing else, and every `Must` / `Must not` line is a rule of the page, quoted with its label.

and under <render>/runtime/ the shared runtime pieces (AI-built, tools/grace/testdata/<atom>-test-runtime.ts.txt) with
runtime.sdd; the generated tests' runtime import is pointed there by a shim. The `ai-built:` lines for CORNERS.md
are printed, one per runtime piece, for the render's CORNERS.md.

Placement of a rule: every rule the resolver calls code goes to the service, whatever its label (Description 4, 5 and
9 are Add's guards); otherwise by label, Identity, State and Description to the model, Concurrency and Re-adding to
the service; Capability requirement, Composition note and External check to the
module's Must, Non-goal to its Must not. Check and Invariant rules are the tests'. A label in no place stops it.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import resolve as R  # noqa: E402

MODEL = ("Identity", "State", "Description")
SERVICE = ("Operation", "Concurrency", "Re-adding")
MODULE_MUST = ("Capability requirement", "Composition note", "External check")
MODULE_MUST_NOT = ("Non-goal",)
TESTS = ("Check", "Invariant")

# The runtime pieces (Runtime in the seam), each with the form that would replace it.
PIECES = [
    ("isBlank", "GRACE-lang Term blank", "a lowering of GRACE-lang's Term blank (White_Space code points) to a predicate"),
    ("isMalformed", "Execution Contract Input 1", "a lowering of Input 1's well-formed text to a predicate"),
    ("normalize", "Term description; Description 1, 2, 3, 8 (the description policy)",
     "a lowering of the description policy: trim by Term blank, then normal form C (Term normal form C, Unicode 16.0)"),
    ("descriptionCap", "Term description cap; Capability requirement 5", "a bound read from the deployment's declarations"),
    ("defaultWindow", "Term default window", "a duration constant lowered from the Term's text"),
    ("isMalformedWindow", "Term window", "a lowering of Term window's malformed clause (not blank and not a duration, or below zero)"),
    ("instantKey", "Execution Contract Logic confinement 10; PRECEDES", "the runtime layer's instant type and its order"),
    ("instantMinus", "Term window start (now - the window)", "the runtime layer's declared instant arithmetic"),
]


def rule_lines(text: str) -> dict[str, str]:
    out = {}
    for m in re.finditer(r"^\s*([A-Z][a-z-]+(?: [a-z]+)*? \d+[a-z]?(?:\.\d+)?): (.+)$", text, re.M):
        out.setdefault(m[1], m[2].strip())
    return out


def place(label: str) -> str:
    head = re.sub(r" \d.*$", "", label)
    for name, heads in (("model", MODEL), ("service", SERVICE), ("must", MODULE_MUST), ("must not", MODULE_MUST_NOT),
                        ("tests", TESTS)):
        if head in heads:
            return name
    raise SystemExit(f"stop: {label}: a label in no place")


def section(name: str, lines: list[str]) -> str:
    return f"{name}:\n" + "".join(f"  {x}\n" for x in lines) + "\n"


def sdd(header: list[str], spec: str, sections: list[tuple[str, list[str]]]) -> str:
    return "".join(f"# {h}\n" for h in header) + f"\nSpec: {spec}\n\n" + "".join(section(n, ls) for n, ls in sections if ls)


def quote(lines: dict[str, str], labels: list[str]) -> list[str]:
    return [f"{lab}: {lines[lab]}" for lab in labels]


def main(argv: list[str]) -> int:
    page, built, render = Path(argv[1]), Path(argv[2]), Path(argv[3])
    text = R.above_status(page.read_text(encoding="utf-8"))
    lx = R.build_lexicon(page)
    atom = page.stem
    pt = json.loads(subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(page)],
                                   capture_output=True, text=True, check=True).stdout)
    kinds = {r["label"]: r["kind"] for r in R.run(page, pt)}
    lines = rule_lines(text)
    by = {"model": [], "service": [], "must": [], "must not": [], "tests": []}
    for lab in kinds:
        if lab not in lines:
            raise SystemExit(f"stop: {lab}: no line of the page carries it")
        by["service" if kinds[lab] == "code" else place(lab)].append(lab)

    d = render / atom
    if d.exists():
        shutil.rmtree(d)
    gen = d / "gen"
    shutil.copytree(built, gen)
    rt_dir = render / "runtime"
    rt_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy(HERE / "testdata" / f"{atom}-test-runtime.ts.txt", rt_dir / "runtime.ts")
    (gen / f"{atom}-test-runtime.ts").write_text(
        "// A shim the build writes: the generated tests' runtime, pointed at the render's runtime (AI-built).\n"
        'export { rt } from "../../runtime/runtime.js";\n', encoding="utf-8")
    model_src, seam_src, service_src = f"{atom}.ts", f"{atom}_seam.ts", f"{atom}_service.ts"
    store_src = f"{atom.replace('-', '_')}_store.ts"
    for f in (model_src, seam_src, service_src, f"{atom}.test.ts", store_src):
        if not (gen / f).exists():
            raise SystemExit(f"stop: the built dir holds no {f}")
    note = "A file the build writes beside the generated module (lowering-task.md, the design's name); never edited."
    (d / f"{atom}.model.ts").write_text(f"// {note}\nexport * from \"./gen/{atom}.js\";\n", encoding="utf-8")
    (d / f"{atom}.service.ts").write_text(f"// {note}\nexport * from \"./gen/{atom}_service.js\";\n"
                                          f"export type * from \"./gen/{atom}_seam.js\";\n", encoding="utf-8")
    (d / f"{atom}.test.ts").write_text(f"// {note} It runs the generated tests.\nimport \"./gen/{atom}.test.js\";\n",
                                       encoding="utf-8")
    (d / f"{atom}.store.ts").write_text(f"// {note}\nexport * from \"./gen/{store_src[:-3]}.js\";\n", encoding="utf-8")
    # the generated service run through the store's runner: what the generated tests import under GRACE_STORE
    fns = re.findall(r"^export function (\w+) ", (gen / service_src).read_text(encoding="utf-8"), re.M)
    (d / f"{atom}.stored.ts").write_text(
        f"// {note} The generated tests' service, run through the store's runner (../store/stored.ts):\n"
        f"// ../store/swap-hooks.mjs points the generated tests here when GRACE_STORE names a store.\n"
        f"import * as service from \"./gen/{service_src[:-3]}.js\";\n"
        f"import {{ table, plans }} from \"./gen/{store_src[:-3]}.js\";\n"
        f"import {{ stored }} from \"../store/stored.js\";\n\n"
        f"const s = stored({{ service, table, plans }}, Object.keys(plans));\n"
        + "".join(f"export const {fn} = s[{json.dumps(fn.rstrip('_'))}];\n" for fn in fns), encoding="utf-8")

    src = f"library/atoms/{page.name}"
    head = [f"Generated from {src} by tools/grace/emit_demo.py: every Must line is a rule of the page, with its label.",
            "Do not edit: change the pattern and rebuild (todo.sdd, Must not)."]
    what = re.search(r"^## What it is\n\n(.+?)\n", text, re.M | re.S)
    purpose = what[1].strip() if what else f"The {lx.record} atom, lowered by form."
    acts = []
    for name, a in lx.actions.items():
        ins = ", ".join(a.inputs)
        acts.append(f"{a.sig}({ins}) answers {' or '.join(a.answers)}" +
                    (f"; refuses {', '.join(a.refuses)}" if a.refuses else "") + f" ([{name}])")
    (d / f"{atom}.sdd").write_text(sdd(head + ["The module spec: what the atom owns, needs and offers."],
        f"{lx.record.capitalize()} (module)", [
        ("Purpose", [purpose]),
        ("Structure", [f"./{atom}.model.ts", f"./{atom}.service.ts", f"./{atom}.store.ts", f"./{atom}.stored.ts",
                       f"./{atom}.test.ts", "./gen/"]),
        ("References", [f"../../../{src}", "../runtime/runtime.sdd", "../store/store.sdd"]),
        ("Depends on", ["../runtime/", "../store/"]),
        ("Exposes", acts),
        ("Must", ["# Rules addressed to the deployment, a composing pattern or an auditor: contract lines, no code."]
         + quote(lines, by["must"])),
        ("Must not", quote(lines, by["must not"])),
    ]), encoding="utf-8")
    (d / f"{atom}.model.sdd").write_text(sdd(head + ["The model spec: the record, its states, its Identity, State and "
                                                     "Description rules."], f"{lx.record.capitalize()} record (model)", [
        ("Owns", [f"./{atom}.model.ts", f"./gen/{model_src}"]),
        ("Can modify", [f"./{atom}.model.ts", f"./gen/{model_src}"]),
        ("Must", quote(lines, by["model"])),
    ]), encoding="utf-8")
    (d / f"{atom}.service.sdd").write_text(sdd(head + ["The service spec: the actions, one function each; the seam "
                                                       "types are the service's, in their own generated file because "
                                                       "Hydra's printer cannot hold types and terms in one module."],
        f"{lx.record.capitalize()} actions (service)", [
        ("Owns", [f"./{atom}.service.ts", f"./gen/{service_src}", f"./gen/{seam_src}"]),
        ("Can modify", [f"./{atom}.service.ts", f"./gen/{service_src}", f"./gen/{seam_src}"]),
        ("Exposes", acts),
        ("Must", quote(lines, by["service"])),
    ]), encoding="utf-8")
    (d / f"{atom}.store.sdd").write_text(sdd([
        f"Generated from {src} by tools/grace/lower_store.py and tools/grace/emit_demo.py.",
        "Do not edit: change the pattern and rebuild (todo.sdd, Must not).",
        "The store spec: the atom's table and the read plan of each action, read off the lowered actions' terms."],
        f"{lx.record.capitalize()} table and read plans (schema)", [
        ("Owns", [f"./{atom}.store.ts", f"./gen/{store_src}", f"./{atom}.stored.ts"]),
        ("Can modify", [f"./{atom}.store.ts", f"./gen/{store_src}", f"./{atom}.stored.ts"]),
        ("References", ["../store/store.sdd", "../store/runner.sdd"]),
        ("Must", ["One table per record type, one column per field the record carries and no other (Execution "
                  "Contract, Data layer contract).",
                  "Each action reads only what its read plan names, and each read is a find or a filter over the "
                  "records the lowered action reads."]),
    ]), encoding="utf-8")
    (rt_dir / "runtime.sdd").write_text(sdd([
        "The shared runtime pieces (lowering-task.md, *Runtime pieces every atom shares*): written once per target,",
        "AI-built in their first version and counted in CORNERS.md, one ai-built line each."], "Runtime (service)", [
        ("Owns", ["./runtime.ts"]),
        ("Can modify", ["./runtime.ts"]),
        ("Exposes", [f"rt.{p}: {why}" for p, why, _ in PIECES]),
        ("Must", ["Each piece holds the rule it names, and nothing else; a piece whose lowering exists is replaced by it."]),
    ]), encoding="utf-8")
    print(f"{d}: model {len(by['model'])}, service {len(by['service'])}, module must {len(by['must'])}, "
          f"must not {len(by['must not'])}, tests {len(by['tests'])} (in {atom}.test.ts)")
    for p, why, form in PIECES:
        print(f"ai-built: runtime/runtime.ts rt.{p} ({why}) · form: {form} · replace when: its lowering exists")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
