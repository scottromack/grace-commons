#!/usr/bin/env python3
"""The Rocq side of the unit (`spec-first: the tree's type, the check and the interpreter are Hydra modules`, steps 5, 7 and 8):
print the tree's type, the interpreter and the check with stock Hydra to Rocq, with List's spec and the planted specs as data, compile
them with the hand-written part of Hydra's Rocq library (nothing else, no axiom of ours), and compute in Rocq:

  - the check on List, on each plant and on each spec the check passes: the same problems, for the same reasons, the TypeScript print gave
    (harness.py checks);
  - `Print Assumptions` of `interpret` and of `check`: closed under the global context;
  - the interpreter's read_list over 10,000 records, timed, and its answers on four calls;
  - the interpreter's answers to the calls on the specs the check passes (planted.answers): each outcome as the TypeScript print gave it;
  - the interpreter's answers to every run up to two deep over List's four actions, the corner strings among the values, and to the eleven
    runs of List's table (calls.ts), each outcome compared with the TypeScript print's, the host's four judgments handed over as a table:
    the TypeScript's own answer for each string the calls use. Timed.

    python3 tools/spec/rocq_run.py <hydra clone> <hydra run folder> [work dir]     prints one JSON object

The files this writes of its own (the data module's JSON, the test .v) are made here and are no part of what Hydra printed.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import harness  # noqa: E402
import interpreter as I  # noqa: E402
import planted  # noqa: E402
import spec_term  # noqa: E402

DATA = "grace.spec_data"
RECORDS = 10000


def data_module(specs: dict[str, dict]) -> dict:
    defs = []
    for name, term in specs.items():
        defs.append(I.LA.term_def(f"{DATA}.{name}", [], {"variable": f"{I.NS}.Spec"}, term, f"a spec: {name}"))
    return {"name": DATA, "metadata": {"description": "List's spec term and the planted specs, from tools/spec/spec_term.py and planted.py", "comments": [],
                                       "seeAlso": [], "provisions": []},
            "dependencies": [{"module": I.NS}, {"module": I.TR}], "definitions": defs}


def coq_string(s: str) -> str:
    return '"' + s.replace('"', '""') + '"'


def coq_problem(p: dict) -> str:
    case = "; ".join(f'Build_Lit [{"; ".join(coq_string(w) for w in l["atom"])}] {"true" if l["positive"] else "false"}' for l in p["missing"])
    return f'Build_Problem {coq_string(p["point"])} {coq_string(p["action"])} [{"; ".join(str(i) + "%Z" for i in p["at"])}] [{case}]'


RENDER = r"""
Definition host_for (bounds : list Z) : Host :=
  Build_Host (fun s => String.eqb s "") (fun s => String.prefix "!" s) (fun s => hydra.core.lib.strings.length s) bounds (fun s => if String.prefix "t" s then Some s else None).
Definition ren_answer (a : Answer) : string :=
  match a with
  | Answer_Member m => String.append "member " m
  | Answer_Value v => String.append "value " v
  | Answer_Found f => String.concat "" ["found "; found_member f; "("; String.concat "," (found_values f); ")"]
  end.
Definition ren_write (w : Write) : string :=
  match w with
  | Write_Put s => String.concat "" ["put "; stored_rec s; "("; String.concat "," (List.map (fun c => String.concat "" [cell_name c; "="; cell_value c]) (stored_cells s)); ")"]
  | Write_Remove r => String.concat "" ["remove "; removal_rec r; " "; removal_key r]
  end.
Definition render (o : Outcome) : string :=
  match o with
  | Outcome_Refused w => String.append "refused " w
  | Outcome_Unreadable _ => "unreadable"
  | Outcome_Answered a => String.concat "" ["answered "; ren_answer (answered_answer a); " ["; String.concat "; " (List.map ren_write (answered_writes a)); "]"]
  end.
Definition key_of (s : Stored) : string :=
  match List.find (fun c => String.eqb (cell_name c) "fld_1_1") (stored_cells s) with Some c => cell_value c | None => "" end.
Definition apply_write (cs : list Stored) (w : Write) : list Stored :=
  match w with
  | Write_Put s => List.app (List.filter (fun x => negb (String.eqb (key_of x) (key_of s))) cs) [s]
  | Write_Remove r => List.filter (fun x => negb (String.eqb (key_of x) (removal_key r))) cs
  end.
Definition step (sp : Spec) (h : Host) (cs : list Stored) (c : Call) : string * list Stored :=
  let o := interpret sp h c cs in
  (render o, match o with Outcome_Answered a => List.fold_left apply_write (answered_writes a) cs | _ => cs end).
"""
HEAD = ["Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.",
        "Require Import grace.spec_tree grace.spec_interp grace.spec_check grace.spec_data.",
        "Import ListNotations. Open Scope string_scope. Open Scope Z_scope.", ""]


def coq_input(x) -> str:
    # null is an input that is no string, false one the call leaves out (calls.ts)
    return "Input_NotText tt" if x is None else "Input_LeftOut tt" if x is False else f"Input_Text {coq_string(x)}"


def coq_call(action: str, inputs: list, allocated: str, now: str | None = None) -> str:
    at = "None" if now is None else f"(Some {coq_string(now)})"
    return f'Build_Call {coq_string(action)} [{"; ".join(coq_input(x) for x in inputs)}] {coq_string(allocated)} {at}'


def coq_store(store: list[dict]) -> str:
    return "[" + "; ".join(f'Build_Stored {coq_string(r["rec"])} [{"; ".join(f"Build_Cell {coq_string(n)} {coq_string(v)}" for n, v in r["cells"])}]' for r in store) + "]"


def answers_file(cases: list[dict], names: dict[str, str]) -> str:
    """The calls on the specs the check passes: each outcome in words, as the TypeScript print renders it."""
    out = list(HEAD) + [RENDER, ""]
    for i, c in enumerate(cases, 1):
        for j, k in enumerate(c["calls"], 1):
            bounds = "[" + "; ".join(f"{b}%Z" for b in c["bounds"]) + "]"
            out.append(f"Example answers_{i}_{j} : fst (step grace.spec_data.{names[c['name']]} (host_for {bounds}) {coq_store(c['store'])} ({coq_call(k['action'], k['inputs'], k['allocated'], k.get('now'))})) = {coq_string(k['expect'])}.")
            out.append("Proof. vm_compute. reflexivity. Qed.")
    return "\n".join(out) + "\n"


def calls_file(c: dict) -> str:
    """Every run up to two deep and the eleven rows, over the host's table: what calls.ts wrote, as Rocq data."""
    out = list(HEAD) + [RENDER, "",
                        "(* the host: its four judgments of each string the calls use, as the TypeScript print's host gave them; the one bound is 3 *)"]
    rows = "; ".join(f'({coq_string(x["s"])}, ({"true" if x["blank"] else "false"}, {"true" if x["malformed"] else "false"}, {x["length"]}%Z))' for x in c["strings"])
    out += [f"Definition tbl : list (string * (bool * bool * Z)) := [{rows}].",
            "Definition look (s : string) : bool * bool * Z :=",
            "  match List.find (fun p => String.eqb (fst p) s) tbl with Some p => snd p | None => (false, false, 0) end.",
            "Definition host : Host := Build_Host (fun s => fst (fst (look s))) (fun s => snd (fst (look s))) (fun s => snd (look s)) [3%Z] (fun s => None).",
            "Definition lst : Spec := grace.spec_data.List.",
            "Definition EXPS : list string := [" + "; ".join(coq_string(e) for e in c["exp"]) + "].",
            "Definition word (n : nat) : string := List.nth n EXPS \"\".", ""]
    out.append("Definition CALLS : list (string * list Input) := [" + "; ".join(f'({coq_string(a)}, [{"; ".join(coq_input(x) for x in ins)}])' for a, ins in c["calls"]) + "].")
    out.append("Definition mk (c : string * list Input) (alloc : string) : Call := Build_Call (fst c) (snd c) alloc None.")
    out.append("Definition FIRST : list nat := [" + "; ".join(f"{i}%nat" for i in c["first"]) + "].")
    out.append("Definition SECOND : list (list nat) := [" + ";\n  ".join("[" + "; ".join(f"{i}%nat" for i in row) + "]" for row in c["second"]) + "].")
    out.append("""Definition pairs_ok : bool :=
  forallb (fun d => let '(c1, e1, es) := d in
    let '(r1, cs1) := step lst host [] (mk c1 "L1") in
    andb (String.eqb r1 (word e1))
      (forallb (fun p => let '(c2, e2) := p in String.eqb (fst (step lst host cs1 (mk c2 "L2"))) (word e2)) (List.combine CALLS es)))
    (List.combine (List.combine CALLS FIRST) SECOND).""")
    out.append("Time Example every_run_two_deep : pairs_ok = true.\nProof. vm_compute. reflexivity. Qed.\n")
    out.append("Definition run_row (l : list (string * list Input * string * nat)) : bool :=")
    out.append("  fst (List.fold_left (fun acc x => let '(ok, cs) := acc in let '(a, ins, alloc, e) := x in")
    out.append("      let '(r, cs') := step lst host cs (Build_Call a ins alloc None) in (andb ok (String.eqb r (word e)), cs')) l (true, [])).")
    for r in c["rows"]:
        items = "; ".join(f'({coq_string(c["actions"][k["kind"]])}, [{"; ".join(coq_input(x) for x in k["inputs"])}], {coq_string(k["allocated"])}, {e}%nat)' for k, e in zip(r["calls"], r["exp"]))
        out.append(f"Example row_{r['row']} : run_row [{items}] = true.\nProof. vm_compute. reflexivity. Qed.")
    return "\n".join(out) + "\n"


def test_file(expect: dict[str, list[dict]], names: dict[str, str]) -> str:
    """The hand-written test: the check's problems computed in Rocq are the TypeScript print's, one list each; the read over 10,000 records."""
    out = ["Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith hydra.lib.base.",
           "Require Import grace.spec_tree grace.spec_interp grace.spec_check grace.spec_data.",
           "Import ListNotations. Open Scope string_scope. Open Scope Z_scope.", ""]
    for n, ps in expect.items():
        out.append(f"Example check_{names[n]} : grace.spec_check.check grace.spec_data.{names[n]} = [{'; '.join(coq_problem(p) for p in ps)}].")
        out.append("Proof. vm_compute. reflexivity. Qed.")
    out += ["", "(* the host: blank is the empty string here, nothing is malformed, a length is the string's own, the one bound is 1024 *)",
            "Definition host : Host := Build_Host (fun s => String.eqb s \"\") (fun s => false) (fun s => hydra.core.lib.strings.length s) [1024] (fun s => None).",
            "Definition rec1 (id name author : string) : Stored :=",
            "  Build_Stored \"rec_1\" [Build_Cell \"fld_1_1\" id; Build_Cell \"fld_1_2\" name; Build_Cell \"fld_1_3\" author].",
            f"Definition ids : list string := List.map (fun n => \"L\" ++ hydra.core.lib.literals.printInt32 n) (hydra.core.lib.math.range 1 {RECORDS}).",
            "Definition store : list Stored := List.map (fun id => rec1 id \"name\" \"author\") ids.",
            "Definition read (id : string) : Outcome :=",
            f"  interpret grace.spec_data.List host (Build_Call \"act_4\" [Input_Text id] \"L0\" None) store.",
            "(* the last record, the first, one that is not there, and a blank *)",
            f"Example read_last : read \"L{RECORDS}\" = Outcome_Answered (Build_Answered (Answer_Found (Build_Found \"found\" [\"name\"; \"author\"])) []).",
            "Proof. vm_compute. reflexivity. Qed.",
            f"Example read_none : read \"L{RECORDS + 1}\" = Outcome_Answered (Build_Answered (Answer_Member \"none\") []).",
            "Proof. vm_compute. reflexivity. Qed.",
            "Time Definition t1 := ltac:(let v := eval vm_compute in (read \"L1\") in exact v).",
            f"Time Definition t2 := ltac:(let v := eval vm_compute in (read \"L{RECORDS}\") in exact v).",
            f"Time Definition t3 := ltac:(let v := eval vm_compute in (read \"L{RECORDS + 1}\") in exact v).",
            "Print Assumptions interpret.", "Print Assumptions grace.spec_check.check."]
    return "\n".join(out) + "\n"


def main(argv: list[str]) -> int:
    hydra, run = Path(argv[0]).resolve(), Path(argv[1]).resolve()
    work = Path(argv[2]).resolve() if len(argv) > 2 else Path(tempfile.mkdtemp(prefix="spec-rocq-"))
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    term, left = spec_term.spec_term(ROOT / "library" / "atoms" / "list.idd")
    ps = planted.plants(term)
    cases = planted.answers(term)
    specs = {"List": term, **{f"plant{i}": t for i, (_n, t, _e) in enumerate(ps, 1)}, **{f"answer{i}": c["term"] for i, c in enumerate(cases, 1)}}
    ts = harness.checks(run)
    # the TypeScript print's problems, in the one order, are what Rocq must compute
    expect = {"List": ts["problems"]["List"], **{f"plant{i}": ts["problems"][n] for i, (n, _t, _e) in enumerate(ps, 1)},
              **{f"answer{i}": ts["problems"][f"answers: {c['name']}"] for i, c in enumerate(cases, 1)}}
    names = {k: k for k in specs}
    answer_names = {c["name"]: f"answer{i}" for i, c in enumerate(cases, 1)}
    json_dir = work / "json"
    harness.modules_json(json_dir)
    (json_dir / "grace" / "spec_data.json").write_text(json.dumps(data_module(specs)), encoding="utf-8")
    kjson = work / "kjson" / "hydra" / "core"
    kjson.mkdir(parents=True)
    for m in ("model", "packaging", "paths", "typing", "util"):
        shutil.copy(hydra / "dist" / "json" / "hydra-kernel" / "src" / "main" / "json" / "hydra" / "core" / f"{m}.json", kjson / f"{m}.json")
    t0 = time.time()
    harness.print_to(run, "rocq", work / "kjson", work / "printed-kernel")
    harness.print_to(run, "rocq", json_dir, work / "printed")
    printed_s = time.time() - t0
    subprocess.run(["bash", str(ROOT / "tools" / "grace" / "rocq-assemble.sh"), str(hydra), str(work / "tree"),
                    str(work / "printed-kernel" / "src" / "main" / "rocq"), str(work / "printed" / "src" / "main" / "rocq")], check=True, capture_output=True)
    tree = work / "tree"
    (tree / "spec_check_run.v").write_text(test_file(expect, names), encoding="utf-8")
    (tree / "spec_answers_run.v").write_text(answers_file(cases, answer_names), encoding="utf-8")
    t1 = time.time()
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "grace" / "rocq_run.py"), str(tree), str(work / "assumptions.txt")], capture_output=True, text=True)
    compiled_s = time.time() - t1
    res: dict = {"printed s": round(printed_s, 1), "compiled s": round(compiled_s, 1), "rocq_run": (r.stdout + r.stderr).strip()[-1500:], "ok": r.returncode == 0}
    if r.returncode == 0:
        env = {**os.environ}
        p = subprocess.run(["coqc", "-Q", ".", "", "-time", "spec_check_run.v"], cwd=tree, capture_output=True, text=True, env=env)
        out = p.stdout + p.stderr
        res["assumptions"] = sorted(set(re.findall(r"^(Closed under the global context)$", out, re.M)))
        res["axioms"] = sorted(set(re.findall(r"^(\w+) :", "\n".join(l for l in out.splitlines() if re.match(r"^\w+ :", l)), re.M)) - set())
        res["times"] = [float(x) for x in re.findall(r"Finished transaction in ([0-9.]+) secs", out)]
        # each `vm_compute.` of the test file, in its order: the check on List and on each plant, then the two reads over 10,000 records
        vm = [float(x) for x in re.findall(r"\[vm_compute\.\] ([0-9.]+) secs", out)]
        res["check seconds"] = dict(zip(["List"] + [f"plant{i}" for i in range(1, len(vm))], vm[:-2]))
        res["read seconds"] = vm[-2:]
        res["out tail"] = out[-1200:]
        # every run up to two deep and the eleven rows: made after the files above compiled, and compiled alone, timed
        data = harness.calls(run)
        (tree / "spec_calls_run.v").write_text(calls_file(data), encoding="utf-8")
        t2 = time.time()
        q = subprocess.run(["coqc", "-Q", ".", "", "-time", "spec_calls_run.v"], cwd=tree, capture_output=True, text=True, env=env)
        res["calls"] = {"runs": len(data["calls"]) ** 2 + len(data["calls"]), "calls compared": len(data["calls"]) ** 2 + len(data["calls"]), "rows": len(data["rows"]),
                        "strings": len(data["strings"]), "compiled s": round(time.time() - t2, 1), "ok": q.returncode == 0,
                        "vm_compute s": [float(x) for x in re.findall(r"\[vm_compute\.\] ([0-9.]+) secs", q.stdout + q.stderr)],   # every run two deep, then the eleven rows
                        "out tail": "\n".join(l for l in (q.stdout + q.stderr).splitlines() if not l.startswith("Chars"))[-600:]}
        res["ok"] = res["ok"] and q.returncode == 0
    print(json.dumps(res, indent=1))
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
