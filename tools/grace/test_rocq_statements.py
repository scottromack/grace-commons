#!/usr/bin/env python3
"""Tests for tools/grace/rocq_statements.py, the statement printer, read on Task's own rules and the modules
Hydra's coder printed for it (demos/todo/task/proof/printed): the forms it takes (refusals, effects, answers,
frames), the refusal order, an admitted call, the names it reads from the printed modules and the stops (a name
missing, Hydra's hydra_fix, two readings), and the modules it writes; then on List, the second atom (every refusal
ruled out, the seam's included; several actions; OR; its four modules); then on Event Log, the third (a value the
seam supplies, the byte layer, a row kept per stream, the answer's arms, a refusal that must not be answered).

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

import built_page  # noqa: E402
PAGE = built_page.page("task")  # Task as its demo was built from it, the pin task.sdd names
PROOF = ROOT / "demos" / "todo" / "task" / "proof"
PRINTED = PROOF / "printed"


def pretest() -> dict:
    p = subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(PAGE)],
                       capture_output=True, text=True, check=True)
    return json.loads(p.stdout)


OPERATION_16 = """(* Operation 16: IF the task state EQUALS done THEN [Complete] MUST answer not-pending. *)
Definition operation_16 : Prop :=
  forall (rt : grace.task_seam.Runtime) (reads : grace.task_seam.Read) (taskId : string) (completer : string) (before after : list grace.task.Task) (task : grace.task.Task),
    (* not Operation 42: the completer EQUALS blank *)
    grace.task_seam.runtime_isBlank rt completer = false ->
    (* not Operation 43: the completer is malformed *)
    grace.task_seam.runtime_isMalformed rt completer = false ->
    (* not Operation 36: the task id is malformed *)
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    (* the task the call addresses: the first of the read's tasks that carries the task id the call carries *)
    grace.task_seam.read_tasks reads = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    (* Operation 16: the task state EQUALS done *)
    grace.task.task_state task = (grace.task.TaskState_Done tt) ->
    grace.task_service.complete rt reads taskId completer = inl (grace.task_seam.CompleteRejection_NotPending tt)."""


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
            "Operation 61", "Operation 62", "Operation 63", "Operation 64",
            "Description 4", "Description 5", "Description 9"}
    check("the form takes Task's 25 refusal rules", set(by) == want and not unstated, (sorted(by), unstated))
    others = {o["label"]: o["form"] for o in pr.others}
    check("what no form takes yet: a rule of several obligations and one the resolver stops at",
          others == {"Operation 44": "several obligations", "Identity 4": "not resolved"}, others)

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
                     "(grace.task_seam.read_tasks reads)" and len(h15) == 3, h15)
    h9 = by["Operation 9"].hyps
    check("Operation 9 assumes no invalid-description rule holds, each negated whole",
          sum(h.startswith("~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\\") for h in h9) == 3
          and h9[-1].startswith("(exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads)"), h9)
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

    # the effect form: 18 rules, Operation 48 once for each of its five actions; Reopen's Operation 66 (a replace of
    # two fields with blank) and 67 (a frame over all fields but two) are in no statement form yet
    eff, eff_un = pr.run_effects()
    check("the effect form states 16 of its 18 rules as 20 statements; Operation 66 and 67 stop",
          len(pr.effects) == 18 and len(eff) == 20 and {u["label"] for u in eff_un} == {"Operation 66", "Operation 67"},
          ([s.label for s in eff], eff_un))
    s7 = next(s for s in eff if s.label == "State 7")
    check("State 7: an admitted Complete writes the completion instant from the injected now, one record at least",
          "grace.task.task_state task <> (grace.task.TaskState_Done tt) ->" in s7.text
          and "exists out : grace.task_seam.CompleteOutcome," in s7.text
          and "grace.task.task_completedAt w = Some (grace.task_seam.read_now reads)" in s7.text
          and "(exists w : grace.task.Task, In (grace.task_seam.Write_Record w)" in s7.text, s7.text)
    s14 = next(s for s in eff if s.label == "Operation 14")
    check("leave asks no write: every record written, and no `one at least`",
          "(exists w" not in s14.text and "(forall w" in s14.text, s14.text)
    s2 = next(s for s in eff if s.label == "Operation 2")
    check("an admitted Add is no matched add: Operation 60's condition negated",
          any(h.startswith("~ ((exists o : grace.task.Task, In o") for h in s2.hyps), s2.hyps)
    s53 = next(s for s in eff if s.label == "Operation 53")
    check("an append per task taken out: as many appends as take outs, each take out's task carried",
          "Write_Append" in s53.text and "Write_TakeOut" in s53.text and "grace.task_seam.event_task e" in s53.text,
          s53.text)

    # the answer form: Read's rules stop on forms the printer lacks (no longer on hydra_fix, 3abeb967), Operation 4 on
    # two readings, five stated
    ans, ans_un = pr.run_form(pr.answers, pr.answer_statement)
    why = {u["label"]: u["why"] for u in ans_un}
    check("the answer form states five and stops six, each with why",
          sorted(s.label for s in ans) == ["Operation 10", "Operation 51", "Operation 55", "Operation 57", "Operation 59"]
          and set(why) == {"Operation 4", "Operation 28", "Operation 29", "Operation 45", "Operation 47", "Operation 49"}
          and not any("hydra_fix" in w for w in why.values())
          and why.get("Operation 4", "").startswith("two readings"), (sorted(s.label for s in ans), why))

    # the frame form ranges over every call: a refusal writes nothing by its form
    nots, nots_un = pr.run_form(pr.nots, pr.frame_statement)
    f56 = next(s for s in nots if s.label == "Operation 56")
    check("the frame form states five over every call (Read's Operation 30 among them), and Operation 46 stops",
          sorted(s.label for s in nots) == ["Operation 12", "Operation 30", "Operation 52", "Operation 56", "Operation 60"]
          and "| inl _ => True" in f56.text and "readTaskOutcome_writes out = nil" in f56.text
          and {u["label"] for u in nots_un} == {"Operation 46"}, (f56.text, nots_un))

    # the modules it writes are the proof folder's
    check("the three new modules are the proof folder's",
          pr.module(eff, RS.EFFECT) == (PROOF / "task_effect_statements.v").read_text()
          and pr.module(ans, RS.ANSWER) == (PROOF / "task_answer_statements.v").read_text()
          and pr.module(nots, RS.FRAME) == (PROOF / "task_frame_statements.v").read_text(), "differs")

    # List, the second atom: every refusal of an action ruled out, the seam's invalid-request included
    lpage, lproof = ROOT / "library" / "atoms" / "list.idd", ROOT / "demos" / "todo" / "list" / "proof"
    lpre = json.loads(subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(lpage)],
                                     capture_output=True, text=True, check=True).stdout)
    lp = RS.Printer(lpage, lpre, lproof / "printed")
    lst, lun = lp.run()
    leff, leff_un = lp.run_effects()
    lans, lans_un = lp.run_form(lp.answers, lp.answer_statement)
    lnots, lnots_un = lp.run_form(lp.nots, lp.frame_statement)
    check("List: 17 statements of 15 rules, none unstated; a rule naming two actions is stated for each",
          sorted(s.label for s in lst) == ["Operation 1 [Delete List]", "Operation 1 [Rename List]",
                                          "Operation 2 [Make List]", "Operation 2 [Rename List]", "Operation 3", "Operation 5"]
          and len(leff) == 3 and len(lans) == 5 and len(lnots) == 3 and not (lun or leff_un or lans_un or lnots_un),
          ([s.label for s in lst + leff + lans + lnots], lun, leff_un, lans_un, lnots_un))
    o8 = next(s for s in lans if s.label == "Operation 8")
    check("an admitted Delete List rules out the seam's invalid-request (Execution Contract Input 3) and invalid-id",
          o8.hyps[:3] == ["grace.list_seam.runtime_isMalformed rt listId = false",
                          "(Z.of_nat (String.length listId) <= (grace.list_seam.runtime_stringCap rt))%Z",
                          "grace.list_seam.runtime_isBlank rt listId = false"], o8.hyps)
    o3 = next(s for s in lst if s.label == "Operation 3")
    check("a condition joined by OR: the rule's own a disjunction, an earlier one each disjunct negated",
          "(grace.list_seam.runtime_isBlank rt author = true \\/ " in o3.text
          and "grace.list_seam.runtime_isBlank rt name = false" in o3.hyps, o3.text)
    check("List's four modules are the proof folder's",
          lp.module(lst) == (lproof / "list_statements.v").read_text()
          and lp.module(leff, RS.EFFECT) == (lproof / "list_effect_statements.v").read_text()
          and lp.module(lans, RS.ANSWER) == (lproof / "list_answer_statements.v").read_text()
          and lp.module(lnots, RS.FRAME) == (lproof / "list_frame_statements.v").read_text(), "differs")
    lp.rules = [r for r in lp.rules if r.label != "Operation 1"]
    _, un8 = lp.run_form(lp.answers, lp.answer_statement)
    check("a refusal the function can answer with no stated rule stops every admitted statement of the action",
          any(u["label"] == "Operation 8" and "invalid-id" in u["why"] for u in un8), un8)

    # Event Log, the third atom: a value the seam supplies, the byte layer, a row kept per stream, the answer's arms,
    # a refusal a rule says must not be answered; Read printed as a plain function since the read's parameter is
    # `reads` (unit `lowering: the transaction read is not named read`), so only the query's malformed test stops
    epage, eproof = ROOT / "library" / "atoms" / "event-log.idd", ROOT / "demos" / "todo" / "event-log" / "proof"
    epre = json.loads(subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(epage)],
                                     capture_output=True, text=True, check=True).stdout)
    ep = RS.Printer(epage, epre, eproof / "printed")
    est, eun = ep.run()
    eeff, eeff_un = ep.run_effects()
    eans, eans_un = ep.run_form(ep.answers, ep.answer_statement)
    enots, enots_un = ep.run_form(ep.nots, ep.frame_statement)
    held = sorted(u["label"] for u in eun + eeff_un + eans_un + enots_un)
    check("Event Log: 16 of 18 stated; Operation 15 and 16 stop on the query's malformed test, none on hydra_fix",
          len(est) == 4 and len(eeff) == 5 and len(eans) == 4 and len(enots) == 3
          and held == ["Operation 15", "Operation 16"]
          and all("malformed Query" in u["why"] for u in eun + eeff_un + eans_un + enots_un), held)
    o25 = next(s for s in est if s.label == "Operation 25")
    o5 = next(s for s in est if s.label == "Operation 5")
    check("a value the app supplies at the seam is the read's, tested by its own malformed test",
          "grace.event_log_seam.runtime_isMalformedSuppliedStream rt (grace.event_log_seam.read_suppliedStream reads) = true"
          in o25.hyps, o25.hyps)
    check("a bound on bytes counts them by the runtime's byte count, never as Rocq counts a string",
          "(grace.event_log_seam.runtime_byteLength rt data > (grace.event_log_seam.runtime_payloadCap rt))%Z" in o5.hyps
          and "String.length" not in o5.text, o5.hyps)
    s6 = next(s for s in eeff if s.label == "State 6")
    check("a row kept per stream: the first the read holds, or none and the number the page begins it at (State 5)",
          "(State 5)" in s6.text and "nextSequenceNumber = 1%Z" in s6.text
          and "(nextSequenceNumber + 1)%Z" in s6.text, s6.text)
    o4 = next(s for s in eans if s.label == "Operation 4")
    o28 = next(s for s in eans if s.label == "Operation 28")
    check("an answer's arm carries a field of the record written, and an arm the record the call addresses",
          "match grace.event_log_seam.appendOutcome_answer out with grace.event_log_seam.AppendAnswer_Appended a =>"
          in o4.text and "(grace.event_log_seam.ReadEventAnswer_Event event)" in o28.text
          and "grace.event_log.event_stream event = (grace.event_log_seam.read_suppliedStream reads)" in o28.hyps,
          (o4.text, o28.hyps))
    o6 = next(s for s in enots if s.label == "Operation 6")
    check("MUST NOT answer a refusal ranges over every call's refusals",
          "| inl r => " in o6.text and "r <> (grace.event_log_seam.AppendRejection_InvalidPayload tt)" in o6.text, o6.text)
    check("Event Log's four modules are the proof folder's",
          ep.module(est) == (eproof / "event_log_statements.v").read_text()
          and ep.module(eeff, RS.EFFECT) == (eproof / "event_log_effect_statements.v").read_text()
          and ep.module(eans, RS.ANSWER) == (eproof / "event_log_answer_statements.v").read_text()
          and ep.module(enots, RS.FRAME) == (eproof / "event_log_frame_statements.v").read_text(), "differs")

    print(f"{len(problems)} problem(s)")
    for p in problems:
        print("  " + p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
