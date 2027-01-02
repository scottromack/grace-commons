#!/usr/bin/env python3
"""Place an atom's lowered files in the render's folder with their SpecDD contracts (unit `build: Task lowers by
form`, step 5; assets/design/lowering-task.md, *Files and their spec types*), with no AI.

    python3 tools/grace/emit_demo.py library/atoms/task.idd <built grace dir> demos/todo

<built grace dir> is lower_build.py's output with gen_tests.py's tests beside it
(<hydra-ts>/build-out/gen/src/main/typescript/grace). Writes, under <render>/<atom>/:

- gen/: the generated files as Hydra and gen_tests.py wrote them, never edited (their import shims included).
- <atom>.model.ts and <atom>.service.ts: the design's names, each a re-export of the generated module, a file
  beside it as the import shims are; <atom>.test.ts runs the generated tests. A page with a table of runs in its
  `## Example` has no test in gen/ and no test runtime of its own: gen_tests.py prints its <atom>.test.ts beside the
  service, once gen/ is there (the tests are the page's rows, run through the store's own runner, as Reaction's).
- <atom>.model.sdd (model), <atom>.service.sdd (service) and <atom>.store.sdd (schema): `Owns` and `Can modify`
  their own files and nothing else; with <atom>.sdd (module), which names the folder and owns no file, each has one
  `Must` line: built from the named pattern at its pin (the last commit of the page, which must have no uncommitted
  edits), never edited; change the pattern and build again. No spec restates a rule of the atom: the rule-to-code
  link is the generated code's own labels (unit `tooling: SpecDD is used minimally`).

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
import lower_types as LT  # noqa: E402
import gen_tests as GT  # noqa: E402

# The runtime pieces (Runtime in the seam), each with the form that would replace it.
PIECES = [
    ("isBlank", "GRACE-lang Term blank", "a lowering of GRACE-lang's Term blank (White_Space code points) to a predicate"),
    ("isMalformed", "Execution Contract Input 1, Input 2 where the runtime holds a string cap",
     "a lowering of Input 1's well-formed text, and Input 2's cap on a string, to a predicate"),
    ("normalize", "Term description; Description 1, 2, 3, 8 (the description policy)",
     "a lowering of the description policy: trim by Term blank, then normal form C (Term normal form C, Unicode 16.0)"),
    ("descriptionCap", "Term description cap; Capability requirement 5", "a bound read from the deployment's declarations"),
    ("noteCap", "Task: Term note cap; Capability requirement 6",
     "a bound read from the deployment's declarations, at the page's default (4096 code points)"),
    ("stringCap", "List: Term string cap; Capability requirement 3", "a bound read from the deployment's declarations"),
    ("defaultWindow", "Term default window", "a duration constant lowered from the Term's text"),
    ("isMalformedWindow", "Term window", "a lowering of Term window's malformed clause (not blank and not a duration, or below zero)"),
    ("instantKey", "Execution Contract Logic confinement 10; PRECEDES", "the runtime layer's instant type and its order"),
    ("instantMinus", "Term window start (now - the window)", "the runtime layer's declared instant arithmetic"),
    ("maxPayloadSize", "Event Log: Term max payload size; Operation 5", "a bound read from the deployment's declarations"),
    ("isMalformedSuppliedStream", "Event Log: Term supplied stream; Operation 25",
     "a lowering of Term supplied stream's malformed clause (none, empty, or not bytes) to a predicate"),
    ("isOmittedBytes", "Shared vocabulary: Term omitted, of bytes; Event Log Operation 22",
     "a lowering of Term omitted to the target's absent value"),
    ("isMalformedBytes", "Shared vocabulary: Term malformed, of bytes; Event Log Operation 22",
     "a lowering of the binary type's well-formedness (integers 0 to 255) to a predicate"),
    ("isMalformedInt", "Ordering: Term place (a whole number); Operation 4; Execution Contract Input 1",
     "a lowering of the whole-number type's well-formedness to a predicate"),
    ("byteLength", "Event Log: Term max payload size (a count of bytes); Operation 5", "the binary type's length in the runtime layer"),
    ("isMalformedQuery", "Event Log: Term query's malformed clause; Operation 15",
     "a lowering of Term query: a record type of its ranges and a predicate over them"),
    ("queryMatches", "Event Log: Term query; Invariant 5.1; Execution Contract Query 2",
     "a lowering of Term query's ranges to a predicate on the event, both ends inside"),
    ("instantPlusSeconds", "Session: Term expiry deadline (issued_at + session_duration); Operation 10",
     "the runtime layer's declared instant arithmetic, an instant plus whole seconds"),
    ("isBlankInt", "Session: GRACE-lang Term blank, of a whole number; Operation 6, 8, 55",
     "a lowering of Term blank to the whole-number type's absent value"),
    ("filterMatches", "Session: Term filter; Operation 37, 53, 61",
     "a lowering of Term filter's cases to a record type and a predicate on the session"),
    ("defaultSessionDuration", "Session: Term default session duration; Capability requirement 2",
     "a bound read from the deployment's declarations, at the page's default (12 hours)"),
    ("tokenEntropy", "Session: Term token entropy", "a bound read from the deployment's declarations"),
    ("zeroDuration", "Session: Term zero duration", "a constant lowered from the Term's text (no length)"),
    ("maximumLength", "Session: Term bounds, maximum length; String 6", "a bound read from the deployment's declarations"),
    ("trim", "Profile: Term trimmed user name (GRACE-lang Term blank); Operation 3, 7, 8, 11, 12, 13, 23",
     "a string primitive in Hydra's library taking off GRACE-lang Term blank's White_Space"),
    ("normalizeEmail", "Profile: Term normalized email; Profile 1; Operation 2, 5, 18, 19",
     "a lowering of the Term's two steps (trim, A to Z lowered) to Hydra's string primitives"),
    ("inValidEmails", "Profile: Term valid emails; Operation 2",
     "a matcher generated from the HTML Living Standard's valid email address grammar"),
    ("emailCap", "Profile: Term email cap; Operation 2", "a bound read from the deployment's declarations, at the page's "
                                                         "default (254 code points)"),
    ("userNameCap", "Profile: Term user name cap; Operation 3", "a bound read from the deployment's declarations, at "
                                                                "the page's default (64 code points)"),
    ("inEmptyMaterial", "Credential: Term empty material; Operation 2, 31",
     "a lowering of the Term's two cases (absent, size zero) to Hydra's string primitives"),
    ("credentialFilterMatches", "Credential: Term filter; Operation 51, 73, 83",
     "a lowering of Term filter's cases to a record type and a predicate on the credential"),
    ("lengthBound", "Credential: Term length bound; String 7, 9, 11", "a bound read from the deployment's declarations, "
                                                                   "at the page's default (1,024 code points)"),
    ("defaultValidity", "Credential: Term default validity; Capability requirement 7; Operation 13, 62, 71, 72",
     "a bound the deployment declares, none for unbounded; the test deployment's 30 days"),
    ("defaultValidityFor", "Credential: Term default validity, per credential type; Capability requirement 7; Operation 13, 62, 87, 88",
     "a setting the deployment declares per credential type, none for a type it declares none; the test deployment's 30 days"),
    ("noExpiry", "Credential: Term no expiry; Operation 85, 86",
     "a spelling the Execution Contract gives a Term's value on the wire (none yet), in place of the runtime's"),
    ("defaultLifespan", "Invitation: Term default lifespan; Capability requirement 4; Operation 4",
     "a bound read from the deployment's declarations, at the page's default (7 days)"),
    ("memoWindow", "Idempotency Result Memo: Term memo window; Capability requirement 4; Operation 3, 4",
     "a bound read from the deployment's declarations, at the page's default (24 hours), in whole seconds"),
    ("inLifespanBounds", "Invitation: Term lifespan bounds; Capability requirement 5; Operation 3",
     "a range read from the deployment's declarations, at the page's default (1 hour through 90 days)"),
    ("tokenDigest", "Invitation: Term token digest; Term filter; Operation 42",
     "the deployment's digest function at the seam: the Read carrying the digest of a filter's token, as the call's "
     "own token digest is carried, so the runtime digests nothing"),
    ("invitationFilterMatches", "Invitation: Term filter; Operation 42, 44",
     "a lowering of Term filter's cases to a record type and a predicate on the invitation"),
    ("grantFilterMatches", "Permissions: Term filter; Operation 26, 39, 41",
     "a lowering of Term filter's cases to a record type and a predicate on the grant"),
    ("inRecognizedKinds", "Deletion Record: Term recognized kinds; Operation 7",
     "a set read from the deployment's declarations, the page's two kinds and every kind the deployment declares"),
    ("patternNameCap", "Deletion Record: Term pattern name cap; Operation 8, 14, 19",
     "a bound read from the deployment's declarations, at the page's default (128 code points)"),
    ("referenceCap", "Deletion Record: Term reference cap; Operation 9, 14; Term continuation key",
     "a bound read from the deployment's declarations, at the page's default (256 code points)"),
    ("pageSize", "Deletion Record: Term page size; Operation 15",
     "a bound read from the deployment's declarations, at the page's default (1,000 deletion records)"),
    ("isMalformedInstant", "Deletion Record: Term window start, Term window end; Operation 27",
     "a lowering of `malformed where it is not an instant` to the runtime layer's instant parse"),
    ("isMalformedContinuationKey", "Deletion Record: Term continuation key; Operation 26",
     "a lowering of Term continuation key's malformed clause to a record type (instant, destroyed id) and a predicate on it"),
    ("keyValueCap", "Deletion Record: Term key value cap; Operation 32; Capability requirement 11",
     "a bound read from the deployment's declarations, at the page's default (16 key values)"),
    ("isMalformedKeyValues", "Deletion Record: Term key values; Operation 33",
     "a lowering of Term key values' malformed clause (not a list of word and value pairs) to a record type and a predicate"),
    ("isBlankContinuationKey", "Deletion Record: GRACE-lang Term blank, of a continuation key; Term matching deletion record",
     "a lowering of GRACE-lang Term blank to a structured input's absence"),
    ("listingKeyAfter", "Deletion Record: Term listing key; Term matching deletion record; Operation 15, 16",
     "a lowering of Term listing key's order (instant, then id by code point) to a comparison"),
    ("readDate", "Due Date: Term calendar date (the year, the month and the day a due day names, as written); Operation 3",
     "a lowering of ISO 8601's extended calendar date form (YYYY-MM-DD) to a parse in Hydra's string primitives"),
]


def section(name: str, lines: list[str]) -> str:
    return f"{name}:\n" + "".join(f"  {x}\n" for x in lines) + "\n"


def sdd(header: list[str], spec: str, sections: list[tuple[str, list[str]]]) -> str:
    return "".join(f"# {h}\n" for h in header) + f"\nSpec: {spec}\n\n" + "".join(section(n, ls) for n, ls in sections if ls)


def main(argv: list[str]) -> int:
    page, built, render = Path(argv[1]), Path(argv[2]), Path(argv[3])
    lx = R.build_lexicon(page)
    atom = page.stem
    pt = json.loads(subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(page), "--no-locks"],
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
        # everything emit_demo writes goes; the atom's proof folder, which rocq-check.sh keeps, stays
        for child in d.iterdir():
            if child.name == "proof":
                continue
            shutil.rmtree(child) if child.is_dir() else child.unlink()
    gen = d / "gen"
    shutil.copytree(built, gen)
    # an atom whose page is tested by its table of runs (gen_tests.py, gen_atom_runs) has its test beside its service
    by_runs = bool(GT.runs_of(page.read_text(encoding="utf-8")))
    rt_dir = render / "runtime"
    rt_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy(HERE / "testdata" / "test-runtime.ts.txt", rt_dir / "runtime.ts")
    # each bound the page declares, at the page's own default (`256 code points where a deployment declares none`):
    # the shared runtime holds one value under a name two atoms may both use (List's and Permissions' string cap)
    lx = R.build_lexicon(page)
    caps = []
    for t, defn in sorted(lx.terms.items()):
        m = re.search(r"(\d[\d,]*) (?:code ?points|codepoints|bytes) where a deployment declares none", defn or "")
        if t.endswith(" cap") and m:
            caps.append(f"{LT.lower_camel(t)}: {int(m.group(1).replace(',', ''))}")
    if not by_runs:
        (gen / f"{atom}-test-runtime.ts").write_text(
            "// A shim the build writes: the generated tests' runtime, pointed at the render's runtime (AI-built),\n"
            "// with each bound the page declares at the page's own default.\n"
            'import { rt as shared } from "../../runtime/runtime.js";\n'
            f"export const rt = {{ ...shared{''.join(', ' + c for c in caps)} }};\n", encoding="utf-8")
    # Hydra names a module's file by its namespace, so a dash in the page's name is an underscore there
    mod = atom.replace("-", "_")
    model_src, seam_src, service_src, store_src = f"{mod}.ts", f"{mod}_seam.ts", f"{mod}_service.ts", f"{mod}_store.ts"
    for f in (model_src, seam_src, service_src, store_src) if by_runs else (model_src, seam_src, service_src, f"{atom}.test.ts", store_src):
        if not (gen / f).exists():
            raise SystemExit(f"stop: the built dir holds no {f}")
    note = "A file the build writes beside the generated module (lowering-task.md, the design's name); never edited."
    (d / f"{atom}.model.ts").write_text(f"// {note}\nexport * from \"./gen/{mod}.js\";\n", encoding="utf-8")
    (d / f"{atom}.service.ts").write_text(f"// {note}\nexport * from \"./gen/{mod}_service.js\";\n"
                                          f"export type * from \"./gen/{mod}_seam.js\";\n", encoding="utf-8")
    if not by_runs:
        (d / f"{atom}.test.ts").write_text(f"// {note} It runs the generated tests.\nimport \"./gen/{atom}.test.js\";\n",
                                           encoding="utf-8")
    (d / f"{atom}.store.ts").write_text(f"// {note}\nexport * from \"./gen/{store_src[:-3]}.js\";\n", encoding="utf-8")
    # the generated service run through the store's runner: what the generated tests import under GRACE_STORE
    fns = re.findall(r"^export function (\w+) ", (gen / service_src).read_text(encoding="utf-8"), re.M)
    # an atom with other tables (Event Log's one row per stream) hands them to the runner too
    tables = ", tables" if re.search(r"^export const tables\b", (gen / store_src).read_text(encoding="utf-8"), re.M) else ""
    (d / f"{atom}.stored.ts").write_text(
        f"// {note} The generated tests' service, run through the store's runner (../store/stored.ts):\n"
        f"// ../store/swap-hooks.mjs points the generated tests here when GRACE_STORE names a store.\n"
        f"import * as service from \"./gen/{service_src[:-3]}.js\";\n"
        f"import {{ table, plans{tables} }} from \"./gen/{store_src[:-3]}.js\";\n"
        f"import {{ stored }} from \"../store/stored.js\";\n\n"
        f"const s = stored({{ service, table, plans{tables} }}, Object.keys(plans));\n"
        + "".join(f"export const {fn} = s[{json.dumps(fn.rstrip('_'))}];\n" for fn in fns), encoding="utf-8")

    if by_runs:
        # the page's rows, one test each, through the service, table and read plans just written beside it
        tests, stops = GT.gen_atom_runs(page, d)
        if stops:
            raise SystemExit("stop: " + "; ".join(stops))
        (d / f"{atom}.test.ts").write_text(tests, encoding="utf-8")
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
