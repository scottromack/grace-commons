#!/usr/bin/env python3
"""Tests for tools/grace/rocq_statements.py, the statement printer, read on Task's own rules and the modules
Hydra's coder printed for it (demos/todo/task/proof/printed): the form it takes, the refusal order, the names it
reads from the printed modules and the stop where one is missing, and the module it writes.

    python3 tools/grace/test_rocq_statements.py
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import rocq_statements as RS  # noqa: E402

PAGE = ROOT / "library" / "atoms" / "task.idd"
PROOF = ROOT / "demos" / "todo" / "task" / "proof"
PRINTED = PROOF / "printed"


def pretest() -> dict:
    p = subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(PAGE)],
                       capture_output=True, text=True, check=True)
    return json.loads(p.stdout)


OPERATION_16 = """(* Operation 16: IF the task state EQUALS done THEN [Complete] MUST answer not-pending. *)
Definition operation_16 : Prop :=
  forall (rt : grace.task_seam.Runtime) (read : grace.task_seam.Read) (taskId : string) (completer : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* not Operation 42: the completer EQUALS blank *)
    grace.task_seam.runtime_isBlank rt completer = false ->
    (* not Operation 43: the completer is malformed *)
    grace.task_seam.runtime_isMalformed rt completer = false ->
    (* not Operation 36: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks read = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* Operation 16: the task state EQUALS done *)
    grace.task.task_state task = (grace.task.TaskState_Done tt) ->
    grace.task_service.complete rt read taskId completer = inl (grace.task_seam.CompleteRejection_NotPending tt)."""


def main() -> int:
    pre = pretest()
    problems: list[str] = []

    def check(name: str, ok: bool, got) -> None:
        print(("ok   " if ok else "FAIL ") + name)
        if not ok:
            problems.append(f"{name}: {got}")

    pr = RS.Printer(PAGE, pre, PRINTED)
    stmts, unstated = pr.run()
    by = {s.label: s for s in stmts}

    # the form: every conditional answer of a refusal the action lists, and nothing else
    want = {"Operation 35", "Operation 36", "Operation 37", "Operation 39", "Operation 40", "Operation 7",
            "Operation 8", "Operation 9", "Operation 32", "Operation 33", "Operation 34", "Operation 15",
            "Operation 16", "Operation 42", "Operation 43", "Operation 18", "Operation 54", "Operation 58",
            "Description 4", "Description 5", "Description 9"}
    check("the form takes Task's 21 refusal rules", set(by) == want and not unstated, (sorted(by), unstated))
    others = {o["label"]: o["form"] for o in pr.others}
    check("an effect, an answer of ok and a conditional answer of records are other forms",
          others.get("Operation 17") == "[Action] MUST stand <effect>"
          and others.get("Operation 10") == "IF <condition> THEN [Action] MUST answer <its answer>"
          and others.get("Operation 49", "").startswith("IF <condition> THEN [Action] MUST answer"), others)

    # Operation 16, whole: the statement the first proof's script proves
    check("Operation 16's statement", by["Operation 16"].text == OPERATION_16, by["Operation 16"].text)

    # the refusal order: a refusal listed before is assumed not to hold; one of the same refusal is not
    h36 = by["Operation 36"].hyps
    check("Operation 36 assumes invalid-completer does not hold, and nothing of not-known",
          h36 == ["grace.task_seam.runtime_isBlank rt completer = false",
                  "grace.task_seam.runtime_isMalformed rt completer = false",
                  "grace.task_seam.runtime_isMalformed rt taskId = true"], h36)
    h40 = by["Operation 40"].hyps
    check("Operation 40 does not assume the list id is not blank (Operation 39 answers the same)",
          h40 == ["grace.task_seam.runtime_isMalformed rt listId = true"], h40)
    h15 = by["Operation 15"].hyps
    check("Operation 15, an absence: no task the read holds carries the task id",
          h15[-1] == "Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) "
                     "(grace.task_seam.read_tasks read)" and len(h15) == 3, h15)
    h9 = by["Operation 9"].hyps
    check("Operation 9 assumes no invalid-description rule holds, each negated whole",
          sum(h.startswith("~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\\") for h in h9) == 3
          and h9[-1].startswith("(exists o : grace.task.Task, In o (grace.task_seam.read_tasks read)"), h9)
    h5 = by["Description 5"].hyps
    check("EXCEEDS reads a length against the runtime's bound",
          h5[-1] == "(Z.of_nat (String.length description) > (grace.task_seam.runtime_descriptionCap rt))%Z", h5)

    # names come from the printed modules: one the coder did not print stops the rule and names it
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp) / "printed"
        shutil.copytree(PRINTED, t)
        seam = t / "grace" / "task_seam.v"
        seam.write_text(seam.read_text().replace("CompleteRejection_NotPending", "CompleteRejection_Elsewhere"))
        _, un = RS.Printer(PAGE, pre, t).run()
        check("a refusal the printed seam lacks stops its rule, named",
              un == [{"label": "Operation 16",
                      "why": "the printed modules define no grace.task_seam.CompleteRejection_NotPending"}], un)
        svc = t / "grace" / "task_service.v"
        svc.write_text(svc.read_text().replace("fun (completer : string)", "fun (completedBy : string)"))
        _, un = RS.Printer(PAGE, pre, t).run()
        check("a parameter the printed function does not take stops every rule of its action",
              {u["label"] for u in un} == {"Operation 15", "Operation 16", "Operation 36", "Operation 42", "Operation 43"}
              and all("the printed complete takes" in u["why"] for u in un), un)

    # the module it writes is the proof folder's task_statements.v
    check("the module is task_statements.v", pr.module(stmts) == (PROOF / "task_statements.v").read_text(),
          "differs")

    print(f"{len(problems)} problem(s)")
    for p in problems:
        print("  " + p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
