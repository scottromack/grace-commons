#!/usr/bin/env python3
"""Place an atom's lowered files in the render's folder with their SpecDD contracts (unit `build: Task lowers by
form`, step 5; assets/design/lowering-task.md, *Files and their spec types*), with no AI.

    python3 tools/grace/emit_demo.py library/atoms/task.idd <built grace dir> demos/todo

<built grace dir> is lower_build.py's output with gen_tests.py's tests beside it
(<hydra-ts>/build-out/gen/src/main/typescript/grace). Writes, under <render>/<atom>/:

- gen/: the generated files as Hydra and gen_tests.py wrote them, never edited (their import shims included).
- <atom>.model.ts and <atom>.service.ts: the design's names, each a re-export of the generated module, a file
  beside it as the import shims are; <atom>.test.ts runs the generated tests.
- <atom>.model.sdd (model), <atom>.service.sdd (service) and <atom>.store.sdd (schema): `Owns` and `Can modify`
  their own files and nothing else; with <atom>.sdd (module), which names the folder and owns no file, each has one
  `Must` line: built from the named pattern at its pin (the last commit of the page, which must have no uncommitted
  edits), never edited; change the pattern and build again. No spec restates a rule of the atom: the rule-to-code
  link is the generated code's own labels (unit `tooling: SpecDD is used minimally`, Scott 2026-11-30 10:50 AM
  Central, "Use it minimally and probably replace in future").

and under <render>/runtime/ the shared runtime pieces (AI-built, tools/grace/testdata/test-runtime.ts.txt) with
runtime.sdd, which keeps its full contract: a piece written by hand or by AI is built under its spec. The generated
tests' runtime import is pointed there by a shim. The `ai-built:` lines for CORNERS.md are printed, one per runtime
piece, for the render's CORNERS.md.

Every rule of the page must be one the grammar reads and the resolver kinds (a label it cannot read stops the build);
Check and Invariant rules are the tests'.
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

# The runtime pieces (Runtime in the seam), each with the form that would replace it.
PIECES = [
    ("isBlank", "GRACE-lang Term blank", "a lowering of GRACE-lang's Term blank (White_Space code points) to a predicate"),
    ("isMalformed", "Execution Contract Input 1", "a lowering of Input 1's well-formed text to a predicate"),
    ("normalize", "Term description; Description 1, 2, 3, 8 (the description policy)",
     "a lowering of the description policy: trim by Term blank, then normal form C (Term normal form C, Unicode 16.0)"),
    ("descriptionCap", "Term description cap; Capability requirement 5", "a bound read from the deployment's declarations"),
    ("stringCap", "List: Term string cap; Capability requirement 3", "a bound read from the deployment's declarations"),
    ("defaultWindow", "Term default window", "a duration constant lowered from the Term's text"),
    ("isMalformedWindow", "Term window", "a lowering of Term window's malformed clause (not blank and not a duration, or below zero)"),
    ("instantKey", "Execution Contract Logic confinement 10; PRECEDES", "the runtime layer's instant type and its order"),
    ("instantMinus", "Term window start (now - the window)", "the runtime layer's declared instant arithmetic"),
]


def section(name: str, lines: list[str]) -> str:
    return f"{name}:\n" + "".join(f"  {x}\n" for x in lines) + "\n"


def sdd(header: list[str], spec: str, sections: list[tuple[str, list[str]]]) -> str:
    return "".join(f"# {h}\n" for h in header) + f"\nSpec: {spec}\n\n" + "".join(section(n, ls) for n, ls in sections if ls)


def main(argv: list[str]) -> int:
    page, built, render = Path(argv[1]), Path(argv[2]), Path(argv[3])
    lx = R.build_lexicon(page)
    atom = page.stem
    pt = json.loads(subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(page)],
                                   capture_output=True, text=True, check=True).stdout)
    kinds = {r["label"]: r["kind"] for r in R.run(page, pt)}
    # the pin: the commit the page stands at, so the spec names what the code was built from
    git = ["git", "-C", str(page.resolve().parent)]
    if subprocess.run(git + ["diff", "--quiet", "HEAD", "--", page.resolve().name]).returncode:
        raise SystemExit(f"stop: {page} has uncommitted edits; commit the page before building from it")
    pin = subprocess.run(git + ["log", "-1", "--format=%h", "--", page.resolve().name],
                         capture_output=True, text=True, check=True).stdout.strip()
    if not pin:
        raise SystemExit(f"stop: {page} is in no commit")

    d = render / atom
    if d.exists():
        shutil.rmtree(d)
    gen = d / "gen"
    shutil.copytree(built, gen)
    rt_dir = render / "runtime"
    rt_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy(HERE / "testdata" / "test-runtime.ts.txt", rt_dir / "runtime.ts")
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
    head = [f"Built from {src} at {pin} by tools/grace/emit_demo.py; never edited."]
    must = [("Must", [f"Be built from {src} at {pin} and never edited: change the pattern and build again."])]

    def spec(name: str, kind: str, files: list[str], extra: list[tuple[str, list[str]]] = ()) -> None:
        (d / name).write_text(sdd(head, f"{lx.record.capitalize()} {kind}", [
            *extra, ("Owns", files), ("Can modify", files), *must]), encoding="utf-8")

    # the module spec owns no file: it names the folder; the generated tests carry no spec (lowering-task.md)
    spec(f"{atom}.sdd", "(module)", [], [
        ("Purpose", [f"The {lx.record.capitalize()} atom ({src}), lowered by form."]),
        ("Structure", [f"./{atom}.model.ts", f"./{atom}.service.ts", f"./{atom}.store.ts", f"./{atom}.stored.ts",
                       f"./{atom}.test.ts", "./gen/"]),
        ("Depends on", ["../runtime/", "../store/"]),
    ])
    spec(f"{atom}.model.sdd", "record (model)", [f"./{atom}.model.ts", f"./gen/{model_src}"])
    spec(f"{atom}.service.sdd", "actions (service)", [f"./{atom}.service.ts", f"./gen/{service_src}", f"./gen/{seam_src}"])
    spec(f"{atom}.store.sdd", "table and read plans (schema)",
         [f"./{atom}.store.ts", f"./gen/{store_src}", f"./{atom}.stored.ts"])
    (rt_dir / "runtime.sdd").write_text(sdd([
        "The shared runtime pieces (lowering-task.md, *Runtime pieces every atom shares*): written once per target,",
        "AI-built in their first version and counted in CORNERS.md, one ai-built line each."], "Runtime (service)", [
        ("Owns", ["./runtime.ts"]),
        ("Can modify", ["./runtime.ts"]),
        ("Exposes", [f"rt.{p}: {why}" for p, why, _ in PIECES]),
        ("Must", ["Each piece holds the rule it names, and nothing else; a piece whose lowering exists is replaced by it."]),
    ]), encoding="utf-8")
    print(f"{d}: {len(kinds)} rules kinded, built from {src} at {pin}; specs: {atom}.sdd, {atom}.model.sdd, "
          f"{atom}.service.sdd, {atom}.store.sdd")
    for p, why, form in PIECES:
        print(f"ai-built: runtime/runtime.ts rt.{p} ({why}) · form: {form} · replace when: its lowering exists")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
