#!/usr/bin/env python3
"""Tests for tools/grace/rocq_statements.py, the statement printer, read on Task's own rules and the modules
Hydra's coder printed for it (demos/todo/task/proof/printed): the forms it takes (refusals, effects, answers,
frames), the refusal order, an admitted call, the names it reads from the printed modules and the stops (a name
missing, Hydra's hydra_fix, two readings), and the modules it writes; then on List, the second atom (every refusal
ruled out, the seam's included; several actions; OR; its four modules); then on Event Log, the third (a value the
seam supplies, the byte layer, a row kept per stream, the answer's arms, a refusal that must not be answered); and the
host's laws and the hypotheses an atom's invariants owe (unit `proof: what the host owes is stated; Read's rules; Task
with Reopen`); and the invariant form, each invariant kept by each action that writes (unit `proof: the invariants are
kept by every action`); and Ordering, the fourth (unit `proof: generated checks for Ordering`: a key of two fields, a run
of places, a whole-number input, a take out carrying the record); and Permissions, the fifth (unit `proof: generated
checks for Permissions`: a match against the call's pair, `a string input`, ONLY IF, the seam's guard beside the page's,
an answer under OR, a pair held once); and Session, the sixth (unit `proof: generated checks for Session`: the maximum
length, the zero duration, Term lapsed and the derived effective status, an answer's nested member, the expiry deadline,
a refusal of no record, the host's fresh id); and Actor Identity, the seventh (unit `proof: generated checks for Actor
Identity`: values the host reads at the seam, a revocation status as of now, the found record, a cache the build keeps
none of, a refusal only the runner answers, a record of the page's other record, every field of the record); and
Profile, the eighth (unit `proof: generated checks for Profile`: the page's own normalized and trimmed inputs, a set an
outside standard defines, a key the calls carry under another name, an optional field against a value, clear, erase,
an arm carrying a Term derived from the fields, a lookup by a field another Identity rule names, what every record
carries); and Credential, the ninth (unit `proof: generated checks for Credential`: a class of records by a state and a
window reading, EXISTS for a pair or the key, the deployment's functions at the seam, a supplied optional input and the
value asked for none, an unbounded bound, the record a check runs against, the prior and its successor, a list of the
seam's own records, what every record in one state carries and the record its field names); and Notification, the
tenth (unit `proof: generated checks for Notification`: a refusal of the page's own that only the runner answers, a
label with a letter, a stamp the resolver names per action, record per successful call, the stored record answered, a
list of keys and an empty one under a condition, no key of a record in some states answered, what a record carrying a
field stands in, exactly one of a set of fields, and an instant rule closing on a citation); and Assignment, the
eleventh (unit `proof: generated checks for Assignment`: a record of one member EXISTS for an input, the old record a
call writes and the new, under the host's fresh key, the stand and stamp a call names under its own writes, the one
record of a member carrying a field, owed, a list of the records carrying an input and its order, and two records of a
member that share no field); and Invitation, the twelfth (unit `proof: generated checks for Invitation`: a key the seam
computes from the call's token, a refusal carrying the status it names, a set Term of members, the window a Term reads,
the expiry bound with its default, a fresh key and a field never stored the seam allocates, an answer arm of an input and
a field, a journal record carrying the action and the record, a change over a set's frames, and the matching records
answered with a derived status, their order and a field each carries); and Favorite, the thirteenth (unit `proof:
generated checks for Favorite`: a key a Term names as two fields, the branch where the lookup by key finds none, a frame
on the record it would find left out there, an answer one of two arms and one ONLY IF a record of a member EXISTS for
the key, a list of the action's own member with its fields, its empty lists and its order by two fields, and two records
that share no key; and, by unit `tooling: the printer reads Favorite's Operation 26 to 28`, an answer IF a record of a
member EXISTS for the key, owing the key's invariant, and a member list's MUST NOT answer of a member or of another
input); and Due Date, the fourteenth (unit `proof: generated checks for Due Date`: a key of one field no host allocates,
its absence and its found record, a record carrying the call's key and field under the absence, a take out of the record
carrying the key, a found answer stated where the answer before the lookup does not hold, and the date range the
generated membership reads, as a refusal and as what every record carries); and Deletion Record, the fifteenth (unit
`proof: generated checks for Deletion Record`: a key of two fields named one by one, its absence and its found record, a
list of pairs the call supplies, each pair's parts tested on their own, the count of them and two sharing a word, a
record carrying every input it names, a paged listing's answer, order and frame, and the invariants of two fields, a
set and a value that is not blank; and the lowering the statements are about, lowered again).

    python3 tools/grace/test_rocq_statements.py
"""
from __future__ import annotations

import json
import re
import shutil
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import rocq_statements as RS  # noqa: E402

import built_page  # noqa: E402
PAGE = built_page.page("task", proof=True)  # Task as its proof folder was printed from it: its demo's pin (the folder's own pin.txt left with the unit `proof: Task's folder printed again from its page, Read Active with it`)
LIVE = ROOT / "library" / "atoms" / "task.idd"   # the page as it stands, which rocq-check.sh prints the proof folder from
PROOF = ROOT / "demos" / "todo" / "task" / "proof"
PRINTED = PROOF / "printed"


def pretest(page: Path = PAGE) -> dict:
    p = subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(page)],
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
    (* not Operation 15: no task EXISTS for the task id OR the task is removed *)
    grace.task.task_removedAt task = None ->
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
            "Description 4", "Description 5", "Description 9",
            # Restore's, and the second arm of each `no task EXISTS ... OR the task is removed` guard, stated apart
            "Operation 69", "Operation 70", "Operation 71", "Operation 72",
            "Operation 7 (found)", "Operation 15 (found)", "Operation 18 (found)", "Operation 61 (found)",
            # the note's (unit `build: the open count and the note`)
            "Operation 78", "Operation 79", "Operation 81", "Operation 82",
            # Move's (unit `proof: Task proved again on its rewritten page`, 532b7e6c)
            "Operation 86", "Operation 87", "Operation 87 (found)", "Operation 88", "Operation 89", "Operation 90"}
    check("the form takes Task's 38 refusal rules as 43 statements", set(by) == want and not unstated,
          (sorted(by), unstated))
    others = {o["label"]: o["form"] for o in pr.others}
    check("what no form takes yet: a rule of several obligations and one the resolver stops at",
          # Identity 4 (`[Add] MUST NOT take a task id from the business caller`) the frame form's since the unit
          # `lane: a frame form for "an action takes no <field> from its caller"`
          others == {"Operation 44": "several obligations",
                     "Operation 75": "[Action] MUST carry <effect>", "Operation 76": "[Action] MUST carry <effect>",
                     # Read's order (be9b1936), the generated tests' as Operation 51's is
                     "Operation 85": "[Action] MUST order <effect>",
                     # Read Active's order, as Read's
                     "Operation 98": "[Action] MUST order <effect>"},
          others)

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
    check("Operation 9 assumes no invalid-description or invalid-note rule holds, each negated whole",
          sum(h.startswith("~ (grace.task.task_state task = (grace.task.TaskState_Pending tt) /\\") for h in h9) == 5
          and h9[-1].startswith("(exists o : grace.task.Task, In o (grace.task_seam.read_tasks reads)"), h9)
    h5 = by["Description 5"].hyps
    check("EXCEEDS reads a length against the runtime's bound",
          # the normalized description since the final shape (f5db55e4)
          h5[-1] == "(Z.of_nat (String.length (grace.task_seam.runtime_normalize rt description)) > "
                    "(grace.task_seam.runtime_descriptionCap rt))%Z", h5)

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
    # two fields with blank) and 67 (every field but three left as it was), stated since `proof: what the host owes is
    # stated; Read's rules; Task with Reopen`; Move's Operation 91 and 92, and Operation 48 for it, since `proof: Task
    # proved again on its rewritten page`
    eff, eff_un = pr.run_effects()
    check("the effect form states its 25 rules as 31 statements, none stopped",
          len(pr.effects) == 25 and len(eff) == 31 and not eff_un, ([s.label for s in eff], eff_un))
    s66 = next(s for s in eff if s.label == "Operation 66")
    check("a replace of two optional fields with blank: every task written carries None in each, one written at least",
          "grace.task.task_completedAt w = None)" in s66.text and "grace.task.task_completedBy w = None)" in s66.text
          and "(exists w : grace.task.Task, In (grace.task_seam.Write_Record w)" in s66.text, s66.text)
    # the page as it stands, which the build of Restore (unit `build: Task takes Restore, and the screen offers Undo`)
    # brought the demo to: the proof folder is printed from it
    live = RS.Printer(LIVE, pretest(LIVE), PRINTED)
    leff_live, _ = live.run_effects()
    s67 = next(s for s in leff_live if s.label == "Operation 67")
    check("every field but the three named left: each other field of every task written is the addressed task's",
          "grace.task.task_description w = grace.task.task_description task /\\ " in s67.text
          and "grace.task.task_listId w = grace.task.task_listId task)" in s67.text
          and "task_state w" not in s67.text and "task_completedAt w" not in s67.text and "(exists w" not in s67.text,
          s67.text)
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

    # the answer form: all eighteen, Read's six among them (a list of tasks, read as membership), Read Active's Operation
    # 95 and 97, and the five the parser reads from the signature (GRACE-lang Closed vocabulary 36: Complete, Reopen,
    # Delete, Restore and Move answer ok); Operation 4 under the hypothesis Invariant 6.1 owes, where it stopped on two
    # readings; Read Active's Operation 93 is stopped, the form having none for an answer of the tasks of a set
    ans, ans_un = pr.run_form(pr.answers, pr.answer_statement)
    ab = {s.label: s for s in ans}
    no_form_93 = "an answer of 'task in the active set of the list id'"
    check("the answer form states all eighteen, Read Active's Operation 95 and 97 among them, its Operation 93 stopped",
          sorted(ab) == sorted(["Operation 10", "Operation 51", "Operation 55", "Operation 57", "Operation 59", "Operation 4",
                                "Operation 28", "Operation 29", "Operation 45", "Operation 47", "Operation 49",
                                "Operation 95", "Operation 97",
                                "Complete signature 1", "Reopen signature 1", "Delete signature 1", "Restore signature 1",
                                "Move signature 1"])
          and ans_un == [{"label": "Operation 93", "why": no_form_93}],
          (sorted(ab), ans_un))
    with tempfile.TemporaryDirectory() as td:
        idle_f = Path(td) / "x_one_outcome_idle.txt"
        idle_f.write_text("# header\n\nRevoke identity_8 # said again by the writes\nPending For operation_19\n", encoding="utf-8")
        idle = pr.idle_named(str(idle_f))
    check("a folder's idle list is `<Action> <statement> # <reason>`: comments and blanks skipped, the action's words kept, the reason optional",
          idle == {("Revoke", "identity_8"): "said again by the writes", ("Pending For", "operation_19"): ""}
          and pr.idle_named(None) == {}, idle)
    a4 = ab["Operation 4"]
    check("Operation 4: any task the condition finds, under Invariant 6.1, named and owed by the atom's invariants",
          a4.owed == ["invariant_6_1"] and "invariant_6_1 rt reads ->" in a4.text and "(that : grace.task.Task)" in a4.text
          and "grace.task_seam.addOutcome_answer out = grace.task.task_taskId that" in a4.text
          and "Owed by the atom's invariants" in pr.owed_defs["invariant_6_1"][1], a4.text)
    a28, a47 = ab["Operation 28"], ab["Operation 47"]
    check("Read's window the call carries or takes: the default where it is blank, the host owing a blank one well-formed",
          a28.laws == ["blank_not_malformed"]
          and "(if grace.task_seam.runtime_isBlank rt window then grace.task_seam.runtime_defaultWindow rt else window)"
          in a28.text and "-> In t (grace.task_seam.readOutcome_answer out))" in a28.text, a28.text)
    check("no tasks is the empty list", "(grace.task_seam.readOutcome_answer out) = nil" in a47.text and not a47.laws, a47.text)
    with tempfile.TemporaryDirectory() as tmp:
        page2 = Path(tmp) / "task.idd"
        page2.write_text(PAGE.read_text().replace("Invariant 6.1: Two tasks", "Invariant 6.1: No two tasks"))
        pr2 = RS.Printer(page2, pre, PRINTED)
        _, un2 = pr2.run_form(pr2.answers, pr2.answer_statement)
        check("with no rule of the page forbidding two matches, Operation 4 stops on its two readings",
              [u["label"] for u in un2] == ["Operation 4", "Operation 93"]
              and "two readings" in un2[0]["why"] and un2[1]["why"] == no_form_93, un2)

    # the frame form ranges over every call: a refusal writes nothing by its form
    nots, nots_un = pr.run_form(pr.nots, pr.frame_statement)
    f56 = next(s for s in nots if s.label == "Operation 56")
    f46 = next(s for s in nots if s.label == "Operation 46")
    check("the frame form states nine over every call, Read's Operation 30, 46 and 68 and Read Active's 96 among them, Identity 4 over two",
          sorted(s.label for s in nots) == ["Identity 4", "Operation 12", "Operation 30", "Operation 46", "Operation 52",
                                            "Operation 56", "Operation 60", "Operation 68", "Operation 96"]
          and "| inl _ => True" in f56.text and "readTaskOutcome_writes out = nil" in f56.text
          # Operation 84 (be9b1936), Add's new task carrying no last edit instant: the frame form keeps a field of an
          # addressed record, and Add addresses none; the lowering places it and the generated tests check it
          and [(u["label"], u["why"]) for u in nots_un] == [
              ("Operation 84", "a field kept on the addressed record, with no lookup by key"),
              ("Operation 94", "MUST NOT answer task outside the active set of the list id")],
          (f56.text, nots_un))
    check("Operation 46: a done task whose completion instant precedes the window start is not answered, no law taken",
          "~ In t (grace.task_seam.readOutcome_answer out)" in f46.text and not f46.laws
          and "hydra.core.lib.ordering.lt (grace.task_seam.runtime_instantKey rt c)" in f46.text, f46.text)

    # the modules it writes from the page the demo was built from are the proof folder's (rocq-check.sh prints them
    # so at the build). The unit `app: due dates, important, moving tasks and a completed view` (2026-12-07) puts
    # the live page ahead of its build ([Move], Operation 86 to 92), as the unit `app: a list shows its open count, a
    # task carries a note` did, so the check reads the page at the pin until a build unit prints the folder again
    built = RS.Printer(PAGE, pre, PRINTED)
    beff_built, _ = built.run_effects()
    bans_built, _ = built.run_form(built.answers, built.answer_statement)
    bnots_built, _ = built.run_form(built.nots, built.frame_statement)
    check("the three new modules, printed from the page the demo was built from, are the proof folder's",
          built.module(beff_built, RS.EFFECT) == (PROOF / "task_effect_statements.v").read_text()
          and built.module(bans_built, RS.ANSWER) == (PROOF / "task_answer_statements.v").read_text()
          and built.module(bnots_built, RS.FRAME) == (PROOF / "task_frame_statements.v").read_text(), "differs")

    # List, the second atom: every refusal of an action ruled out, the seam's invalid-request included
    lpage, lproof = ROOT / "library" / "atoms" / "list.idd", ROOT / "demos" / "todo" / "list" / "proof"
    lpre = json.loads(subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(lpage)],
                                     capture_output=True, text=True, check=True).stdout)
    lp = RS.Printer(lpage, lpre, lproof / "printed")
    lst, lun = lp.run()
    leff, leff_un = lp.run_effects()
    # named fields (unit `proof: no printed statement is false of the printed code, and four open actions close`): a rule's
    # words that are a Term over several fields name the field its `per action` row gives the action; a field a rule only
    # mentions is not named; the rule that names no field stops the printer
    def printer_of(slug):
        pg = ROOT / "library" / "atoms" / f"{slug}.idd"
        return RS.Printer(pg, pretest(pg), ROOT / "demos" / "todo" / slug / "proof" / "printed")
    npr, apr = printer_of("notification"), printer_of("assignment")
    nact = {a.name: a for a in npr.lx.actions.values()}
    aact = {a.name: a for a in apr.lx.actions.values()}
    try:
        apr.named_fields(aact["Reassign For Task"])
        stops = ""
    except RS.Unstated as e:
        stops = str(e)
    check("Notification: [Deliver], [Fail] and [Expire] name the stamp each writes, so no fields statement says it is kept",
          {"delivery instant", "failure instant", "lapse instant"} == {f for n in ("Deliver", "Fail", "Expire")
                                                                        for f in npr.named_fields(nact[n]) if f.endswith("instant")}
          and all("terminal stamp" not in npr.named_fields(nact[n]) for n in ("Deliver", "Fail", "Expire")),
          [sorted(npr.named_fields(nact[n])) for n in ("Deliver", "Fail", "Expire")])
    check("Assignment: [Recall] keeps its task reference (Operation 12 mentions it and sets none); a rule naming no field stops the printer",
          "task reference" not in apr.named_fields(aact["Recall"]) and "Operation 62" in stops and "no field" in stops,
          (sorted(apr.named_fields(aact["Recall"])), stops))
    check("a value set the rules compare gets one trusted statement of what equal means and the instance it gives: Notification's",
          any("Axiom equal_notification_state : forall a b : grace.notification.NotificationState" in l
              for l in npr.value_set_equalities())
          and any("#[export] Instance equal_means_notification_state" in l for l in npr.value_set_equalities())
          and printer_of("list").value_set_equalities() == [], npr.value_set_equalities())
    # an answer that is a list says its order (unit `proof: an answer that is a list says its order, on Pending For alone`):
    # Execution Contract Read 5's, from the contract and the rule's tree, with what it takes of the read named
    ans_text = (ROOT / "demos/todo/notification/proof/notification_answer_statements.v").read_text()
    op19 = ans_text.split("Definition operation_19 : Prop :=")[1].split("Definition operation_33")[0]
    check("Notification: [Pending For]'s statement gives the ids of one list of the records, strictly in Read 5's order, the creation "
          "instant's key then the id",
          "exists l : list grace.notification.Notification, " in op19 and "Stdlib.Sorting.Sorted.StronglySorted" in op19
          and op19.count("hydra.core.lib.ordering.lt (grace.notification_seam.runtime_instantKey rt (grace.notification.notification_createdAt") == 2
          and "hydra.core.lib.ordering.lt (grace.notification.notification_notificationId a) (grace.notification.notification_notificationId b) = true" in op19
          and "their order is Execution Contract Read 5's: the ids of one list" in op19, op19[:600])
    check("Notification: what the order takes of the read is named, owed by the store: the read lists each notification id once",
          "notification_ids_listed_once rt reads ->" in op19 and "owed by the store: Execution Contract Database 8" in op19
          and "Definition notification_ids_listed_once" in ans_text and "NoDup (List.map" in ans_text, ans_text[:900])
    check("no other folder prints an ordered list answer: Assignment, Permissions, Due Date and List have none",
          not any("Stdlib.Sorting.Sorted" in (ROOT / f"demos/todo/{a}/proof/{m}_answer_statements.v").read_text()
                  for a, m in (("assignment", "assignment"), ("permissions", "permissions"), ("due-date", "due_date"), ("list", "list"))
                  if (ROOT / f"demos/todo/{a}/proof/{m}_answer_statements.v").exists()), "")
    check("a folder's value sets are a module of their own, which its one-outcome file reads: Notification's, none for List",
          npr.value_sets_module().startswith("(* Generated from library/atoms/notification.idd") and "equal_notification_state" in npr.value_sets_module()
          and "Require Export notification_value_sets." in (ROOT / "demos/todo/notification/proof/notification_one_outcome.v").read_text()
          and printer_of("list").value_sets_module() == "", "")
    # a `MUST NOT write` rule says an absence as a refusal does (unit `tooling: the lowering reads EXISTS for in a rule that
    # does not write`): List's Operation 9 reads `IF no list EXISTS for the list id`, Operation 5's wording; the lowering
    # lowers Delete List through it, and the statement printed from it is the proof folder's (List's four modules, below)
    with tempfile.TemporaryDirectory() as td:
        low = subprocess.run([sys.executable, str(HERE / "lower_actions.py"), str(lpage), td], capture_output=True, text=True)
    check("List: Operation 9 reads `no list EXISTS for the list id`, and the lowering lowers Delete List through it, none stopped",
          "Operation 9: IF no list EXISTS for the list id THEN [Delete List] MUST NOT write." in lpage.read_text()
          and "lowered Delete List: 7 parts" in low.stdout and "stopped" not in low.stdout and low.returncode == 0,
          low.stdout[-300:] + low.stderr[-200:])
    lans, lans_un = lp.run_form(lp.answers, lp.answer_statement)
    lnots, lnots_un = lp.run_form(lp.nots, lp.frame_statement)
    check("List: 9 statements of 9 rules, none unstated; a rule naming two actions is stated for each; the seam's Execution "
          "Contract Input 3 is stated for each of three actions, and Execution Contract Input 4 for the two that write a list",
          sorted(s.label for s in lst) == ["Execution Contract Input 3 [Delete List]", "Execution Contract Input 3 [Make List]",
                                          "Execution Contract Input 3 [Rename List]", "Operation 1 [Delete List]",
                                          "Operation 1 [Rename List]", "Operation 2 [Make List]", "Operation 2 [Rename List]",
                                          "Operation 3", "Operation 5"]
          and sorted(s.label for s in leff) == ["Execution Contract Input 4 [Make List]", "Execution Contract Input 4 [Rename List]",
                                               "Execution Contract Read 8 [Delete List]", "Execution Contract Read 8 [Make List]",
                                               "Execution Contract Read 8 [Rename List]",
                                               "Execution Contract Read 8, the fields [Rename List]", "List 1", "List 4", "List 6"]
          and len(lans) == 5 and len(lnots) == 4 and not (lun or leff_un or lans_un or lnots_un),
          ([s.label for s in lst + leff + lans + lnots], lun, leff_un, lans_un, lnots_un))
    # the any-build form (unit `proof: List's statements hold any build to one outcome`): List's statements are over any
    # function of the action's type, a Section's Variable, and name the printed function nowhere; no other atom's are
    lmods = [lp.module(lst), lp.module(leff, RS.EFFECT), lp.module(lans, RS.ANSWER), lp.module(lnots, RS.FRAME)]
    check("List: every statement is over any build of the action's type: a Section of Variables, the printed function named nowhere",
          all("Section AnyBuild." in m and "End AnyBuild." in m and not re.search(r"grace\.list_service\.\w", m.split("Section AnyBuild.")[1]) for m in lmods)
          and "Variable makeList : forall (_ : grace.list_seam.Runtime)" in lmods[0]
          and "Definition operation_2_make_list : Prop :=" in lmods[0], [m[:300] for m in lmods])
    i3m = next(s for s in lst if s.label == "Execution Contract Input 3 [Rename List]")
    check("List: Execution Contract Input 3 states a malformed list id, a malformed name or a list id over the cap answers invalid-request",
          "grace.list_seam.runtime_isMalformed rt listId = true \\/ grace.list_seam.runtime_isMalformed rt name = true \\/ "
          "(Z.of_nat (String.length listId) > (grace.list_seam.runtime_stringCap rt))%Z" in i3m.text
          and "renameList rt reads listId name = inl (grace.list_seam.RenameListRejection_InvalidRequest tt)" in i3m.text, i3m.text)
    i4m = next(s for s in leff if s.label == "Execution Contract Input 4 [Rename List]")
    check("List: Execution Contract Input 4 states every list a rename writes carries the list id and the name the call carries",
          "grace.list.list_listId w = listId" in i4m.text and "grace.list.list_name w = name" in i4m.text
          and "renameList rt reads listId name = inr out" in i4m.text, i4m.text)
    tmod = RS.Printer(PAGE, pretest(), PRINTED)
    tst, _ = tmod.run()
    check("another atom's statements are not over any build: Task's module has no Section and names its printed function",
          "Section AnyBuild." not in tmod.module(tst) and "grace.task_service." in tmod.module(tst), tmod.module(tst)[:300])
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
    # the caller form (unit `lane: a frame form for "an action takes no <field> from its caller"`): two calls on one
    # read, each carrying any inputs, every list either writes carrying one list id; read by the rule's wording, which
    # the resolver stops at (take, the page's own verb)
    i3 = next(s for s in lnots if s.label == "Identity 3")
    check("List: Identity 3, the caller form: two calls on one read, any inputs, every list written carrying one list id",
          "(name : string) (author : string) (name' : string) (author' : string)," in i3.text
          and "match makeList rt reads name author, makeList rt reads name' author' with"
              in i3.text
          and "| inr out, inr out' =>" in i3.text and "| _, _ => True" in i3.text
          and "forall w w' : grace.list_seam.Write, In w (grace.list_seam.makeListOutcome_writes out) -> In w' " in i3.text
          and "grace.list_seam.Write_Record r, grace.list_seam.Write_Record r' => grace.list.list_listId r = "
              "grace.list.list_listId r' | _, _ => True end" in i3.text
          and not any(o["label"] == "Identity 3" for o in lp.others), i3.text)
    ai = RS.Printer(ROOT / "library" / "atoms" / "actor-identity.idd",
                    pretest(ROOT / "library" / "atoms" / "actor-identity.idd"),
                    ROOT / "demos" / "todo" / "actor-identity" / "proof" / "printed")
    ai_nots, ai_un = ai.run_form(ai.nots, ai.frame_statement)
    # the record the field is a field of, and a call that carries no input (unit `lane: Actor Identity's Identity 12
    # stated, Mint Actor Id writing an actor row`): [Mint Actor Id] writes an actor row, the record the page keeps beside
    # its attestation, and takes nothing from its caller, so its two calls are one
    i12 = next((s for s in ai_nots if s.label == "Identity 12"), None)
    check("Actor Identity: Identity 12, the caller form over the actor row [Mint Actor Id] writes, a call of no input",
          i12 is not None
          and "forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read)," in i12.text
          and "match grace.actor_identity_service.mintActorId rt reads, grace.actor_identity_service.mintActorId rt reads "
              "with" in i12.text
          and "grace.actor_identity_seam.Write_Actor r, grace.actor_identity_seam.Write_Actor r' => "
              "grace.actor_identity.actor_actorId r = grace.actor_identity.actor_actorId r' | _, _ => True end" in i12.text
          and not any(u["label"] == "Identity 12" for u in ai_un), i12.text if i12 else ai_un)
    # unit `proof: one outcome is one line an action, and an unchanging field prints`: A <record>'s <field> MUST NOT change,
    # printed for every action that addresses a record by the key the call carries, and the one-outcome file of the folder
    lkinv = RS.Invariants(lp)
    lkept, lkept_un = lkinv.run(set())
    unch = {s.name: s for s in lkept if "_unchanging_" in s.name}
    check("List: Invariant 2.1 (a list's author MUST NOT change) is printed for Rename List and Delete List, the actions "
          "that address a list by the id the call carries, and for neither Make List nor Read List",
          sorted(unch) == ["invariant_2_1_unchanging_delete_list", "invariant_2_1_unchanging_rename_list"]
          and not any(u["label"].startswith("Invariant 2.1") for u in lkept_un), (sorted(unch), lkept_un))
    ur = unch.get("invariant_2_1_unchanging_rename_list")
    check("List: the unchanging statement is over any build: the list the call addresses is the first the read holds that "
          "carries the id, and every list the call writes carries its author",
          ur is not None and "read_lists reads = before ++ list :: after ->" in ur.text
          and "Forall (fun r : grace.list.List => grace.list.list_listId r <> listId) before ->" in ur.text
          and "grace.list.list_listId list = listId ->" in ur.text and "renameList rt reads listId name = inr out ->" in ur.text
          and "forall w : grace.list.List, In (grace.list_seam.Write_Record w) (grace.list_seam.renameListOutcome_writes out) -> "
              "grace.list.list_author w = grace.list.list_author list." in ur.text, ur.text if ur else None)
    check("List: the form reads only a rule of the shape `A <record>'s <field> MUST NOT change`: a field the record lacks, "
          "and a rule of another shape, are no unchanging rule",
          lkinv.unchanging_fields("A list's author MUST NOT change between two versions of the list.") == ["author"]
          and lkinv.unchanging_fields("A list's author and name MUST NOT change.") == ["author", "name"]
          and lkinv.unchanging_fields("A list MUST NOT change the author.") is None
          and lkinv.unchanging_fields("A move MUST NOT change the relative order of the entries.") is None
          and lkinv.unchanging_fields("A shape MUST NOT change.") is None, "reads")
    r8 = {s.name: s.text for s in leff if "read_8" in s.name and "_fields_" not in s.name}
    r8f = {s.name: s.text for s in leff if "_read_8_fields_" in s.name}
    check("List: Execution Contract Read 8 is printed for each action whose rules name a write: a record for Make and Rename, "
          "the take out of the id the call carries for Delete, none for Read",
          sorted(r8) == ["execution_contract_read_8_delete_list", "execution_contract_read_8_make_list",
                         "execution_contract_read_8_rename_list"]
          and "w = grace.list_seam.Write_TakeOut listId." in r8["execution_contract_read_8_delete_list"]
          and "exists r : grace.list.List, w = grace.list_seam.Write_Record r" in r8["execution_contract_read_8_rename_list"], sorted(r8))
    check("List: Execution Contract Read 8, the fields, is printed for Rename List alone (the one action that writes a record under the key "
          "the call carries): every field its rules do not name keeps the addressed list's value",
          list(r8f) == ["execution_contract_read_8_fields_rename_list"]
          and "grace.list.list_author w = grace.list.list_author list" in r8f["execution_contract_read_8_fields_rename_list"]
          and "list_name w = " not in r8f["execution_contract_read_8_fields_rename_list"].split("->")[-1], list(r8f))
    oo = lp.one_outcome_module([("refusal", lst), ("effect", leff), ("answer", lans), ("frame", lnots), ("invariant", lkept)])
    check("List: the one-outcome file holds, for each of four actions, the statements about it alone as one definition of "
          "what passes, the contract's Read 8 among them, a theorem proved by the one line, and a theorem for two builds",
          all(f"Theorem {a}_one_outcome " in oo and f"Theorem {a}_two_builds " in oo and f"Definition passes_{a} " in oo
              for a in ("make_list", "rename_list", "delete_list", "read_list"))
          and "execution_contract_read_8_rename_list f /\\" in oo and "execution_contract_read_8_delete_list f /\\" in oo
          and "read_8_read_list" not in oo and "Definition frame_" not in oo
          and "one_outcome renameList. Unshelve. Qed." in oo
          and "invariant_2_1_unchanging_rename_list f.\n" in oo, oo[:300])
    bites = lp.one_outcome_bites()
    check("List: the file that shows the method bites takes each statement of Rename List away in turn, and names the "
          "statements the one outcome of one call has no use for",
          bites.count("[Rename List] without") == 12 and bites.count("a branch stays open") >= 25
          and "[Rename List] without invariant_1_1_kept_by_rename_list: idle" in bites
          and "[Rename List] without execution_contract_read_8_fields_rename_list: idle" in bites
          and "[Delete List] without invariant_2_1_unchanging_delete_list: idle" in bites
          and "[Rename List] without list_4: a branch stays open" in bites, bites.count("without"))
    check("List: the proof folder's one-outcome file and the file that shows the method bites print again",
          oo == (lproof / "list_one_outcome.v").read_text() and bites == (lproof / "list_one_outcome_bites.v").read_text(),
          "differs")

    lp.rules = [r for r in lp.rules if r.label != "Operation 1"]
    _, un8 = lp.run_form(lp.answers, lp.answer_statement)
    check("a refusal the function can answer with no stated rule stops every admitted statement of the action",
          any(u["label"] == "Operation 8" and "invalid-id" in u["why"] for u in un8), un8)

    # Event Log, the third atom: a value the seam supplies, the byte layer, a row kept per stream, the answer's arms,
    # a refusal a rule says must not be answered (under the host's laws), the query's malformed test by its own piece
    # Event Log as its proof folder was printed from it (built_page): the unit `bonds: the established names`
    # (2026-12-23) renamed its Term payload cap to max payload size, and the printed seam follows the next build
    epage, eproof = built_page.page("event-log", proof=True), ROOT / "demos" / "todo" / "event-log" / "proof"
    epre = json.loads(subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(epage)],
                                     capture_output=True, text=True, check=True).stdout)
    ep = RS.Printer(epage, epre, eproof / "printed")
    est, eun = ep.run()
    eeff, eeff_un = ep.run_effects()
    eans, eans_un = ep.run_form(ep.answers, ep.answer_statement)
    enots, enots_un = ep.run_form(ep.nots, ep.frame_statement)
    held = sorted(u["label"] for u in eun + eeff_un + eans_un + enots_un)
    check("Event Log: 20 of 20 stated, none stopped",
          len(est) == 5 and len(eeff) == 5 and len(eans) == 5 and len(enots) == 5 and not held, held)
    # `The business caller MUST NOT supply <field>`, naming no action (unit `lane: a form for "The business caller MUST
    # NOT supply <x> [to [A]]"`): the caller form over the one action whose printed function writes an event
    e26 = next((s for s in enots if s.label == "Operation 26"), None)
    check("Event Log: Operation 26, the caller form over [Append], the one writer of an event: every event written "
          "carries one stream",
          e26 is not None
          and "match grace.event_log_service.append rt reads data, grace.event_log_service.append rt reads data' with"
              in e26.text
          and "grace.event_log_seam.Write_Record r, grace.event_log_seam.Write_Record r' => "
              "grace.event_log.event_stream r = grace.event_log.event_stream r' | _, _ => True end" in e26.text
          and any(s.label == "Operation 21" for s in enots), e26.text if e26 else [s.label for s in enots])
    o15 = next(s for s in est if s.label == "Operation 15")
    check("an input of no string whose Term says what makes it malformed: the runtime's piece for it",
          "grace.event_log_seam.runtime_isMalformedQuery rt query = true" in o15.hyps, o15.hyps)
    o25 = next(s for s in est if s.label == "Operation 25")
    o5 = next(s for s in est if s.label == "Operation 5")
    check("a value the app supplies at the seam is the read's, tested by its own malformed test",
          "grace.event_log_seam.runtime_isMalformedSuppliedStream rt (grace.event_log_seam.read_suppliedStream reads) = true"
          in o25.hyps, o25.hyps)
    check("a bound on bytes counts them by the runtime's byte count, never as Rocq counts a string",
          "(grace.event_log_seam.runtime_byteLength rt data > (grace.event_log_seam.runtime_maxPayloadSize rt))%Z" in o5.hyps
          and "String.length" not in o5.text, o5.hyps)
    s6 = next(s for s in eeff if s.label == "State 6")
    check("a row kept per stream: the first the read holds, or none and the number the page begins it at (State 5)",
          "(State 5)" in s6.text and "nextSequenceNumber = 1%Z" in s6.text
          and "(nextSequenceNumber + 1)%Z" in s6.text, s6.text)
    o4 = next(s for s in eans if s.label == "Operation 4")
    o28 = next(s for s in eans if s.label == "Operation 28")
    check("an answer's arm carries a field of the record written, and an arm any event the condition finds, under the "
          "hypothesis Identity 5 owes",
          "match grace.event_log_seam.appendOutcome_answer out with grace.event_log_seam.AppendAnswer_Appended a =>"
          in o4.text and "(grace.event_log_seam.ReadEventAnswer_Event event)" in o28.text
          and "grace.event_log.event_stream event = (grace.event_log_seam.read_suppliedStream reads)" in o28.hyps
          and "identity_5 rt reads" in o28.hyps and "In event (grace.event_log_seam.read_events reads)" in o28.hyps
          and o28.owed == ["identity_5"], (o4.text, o28.hyps))
    o6 = next(s for s in enots if s.label == "Operation 6")
    check("MUST NOT answer a refusal ranges over every call's refusals, under the three laws the host owes",
          "| inl r => " in o6.text and "r <> (grace.event_log_seam.AppendRejection_InvalidPayload tt)" in o6.text
          and o6.laws == ["cap_whole", "empty_bytes_not_omitted", "empty_bytes_well_formed"]
          and "(* the host owes it: Term max payload size: a whole number no less than 0 *)" in o6.text
          and not ep.laws_wanted, o6.text)
    ep2 = RS.Printer(epage, epre, eproof / "printed")
    ep2.lx.terms["max payload size"] = ep2.lx.terms["max payload size"].replace("no less than 0", "")
    n2, _ = ep2.run_form(ep2.nots, ep2.frame_statement)
    o6b = next(s for s in n2 if s.label == "Operation 6")
    check("a law whose rule the page does not carry is not assumed: the statement goes without it, the law reported",
          "cap_whole" not in o6b.laws and [w["label"] for w in ep2.laws_wanted] == ["Operation 6"]
          and ep2.laws_wanted[0]["law"].startswith("cap_whole"), (o6b.laws, ep2.laws_wanted))
    check("Event Log's four modules are the proof folder's",
          ep.module(est) == (eproof / "event_log_statements.v").read_text()
          and ep.module(eeff, RS.EFFECT) == (eproof / "event_log_effect_statements.v").read_text()
          and ep.module(eans, RS.ANSWER) == (eproof / "event_log_answer_statements.v").read_text()
          and ep.module(enots, RS.FRAME) == (eproof / "event_log_frame_statements.v").read_text(), "differs")

    # the invariant form (unit `proof: the invariants are kept by every action`): each invariant read as a property of
    # one read, kept by each action that writes; an owed one read from the answers' module; the others unstated, why
    # read from the page the proof folder was printed from, as the modules above are ([Move], an eighth action that
    # writes, since `proof: Task proved again on its rewritten page`)
    tinv = RS.Invariants(built)
    tkept, tkept_un = tinv.run({n for s in bans_built for n in s.owed})
    tmod = tinv.module(tkept)
    check("Task: 40 statements, five invariants by each of the eight actions that write",
          len(tkept) == 40 and sorted({s.label for s in tkept}) == ["Identity 5", "Invariant 6.1", "Invariant 7.1",
                                                                   "Invariant 7.2", "Invariant 7.3"]
          and {s.action for s in tkept} == {"Add", "Edit", "Complete", "Reopen", "Delete", "Restore", "Move",
                                            "Delete List Tasks"},
          sorted({(s.label, s.action) for s in tkept}))
    check("an invariant the answers take as owed is read from their module, not printed twice",
          "Require Import task_answer_statements." in tmod and "Definition invariant_6_1 " not in tmod
          and "invariant_6_1 rt (after reads (grace.task_seam.addOutcome_writes out))" in tmod, tmod[:400])
    check("the read after the writes: a record write puts under the key, a take out removes, an append is no record",
          "| grace.task_seam.Write_Record r => r :: List.filter (fun o => negb (String.eqb (grace.task.task_taskId o) "
          "(grace.task.task_taskId r))) rs" in tmod and "| grace.task_seam.Write_TakeOut k =>" in tmod
          and "Write_Append" not in tmod.split("Definition after")[0], tmod[:1200])
    why = {u["label"]: u["why"] for u in tkept_un}
    check("an invariant about the calls made, or between two versions, is unstated and says which",
          "history" in why.get("Invariant 2.1", "") and "transition" in why.get("Invariant 9.1", "")
          and "transition" in why.get("Invariant 5.2", ""), why)
    check("Task's invariant module, printed from the page the demo was built from, is the proof folder's",
          tmod == (PROOF / "task_invariant_statements.v").read_text(), "differs")
    live2 = RS.Printer(LIVE, pretest(LIVE), PRINTED)
    live2.page_text = live2.page_text.replace("Invariant 7.1: IF last edit instant DOES NOT EQUAL blank THEN",
                                              "Invariant 7.1: IF last edit instant EQUALS blank THEN")
    _, un2 = RS.Invariants(live2).run(set())
    check("an invariant in a wording no form reads is unstated, never guessed",
          any(u["label"] == "Invariant 7.1" and "does not read" in u["why"] for u in un2), un2)
    einv = RS.Invariants(ep)
    ekept, ekept_un = einv.run({n for s in eans for n in s.owed})
    ewhy = {u["label"]: u["why"] for u in ekept_un}
    check("Event Log: Identity 5, Invariant 3.1 and 6.1 by Append; 3.2 unstated as an order of two records",
          sorted(s.name for s in ekept) == ["identity_5_kept_by_append", "invariant_3_1_kept_by_append",
                                            "invariant_6_1_kept_by_append"]
          and "order of two records" in ewhy.get("Invariant 3.2", "") and "put_eventLogStreams" in einv.module(ekept),
          (sorted(s.name for s in ekept), ewhy))
    linv = RS.Invariants(lp)
    lkept, _ = linv.run(set())
    check("Event Log's and List's invariant modules are the proof folders'",
          (einv.module(ekept) == (eproof / "event_log_invariant_statements.v").read_text(),
           linv.module(lkept) == (lproof / "list_invariant_statements.v").read_text()) == (True, True), "differs")

    # Ordering, the fourth (unit `proof: generated checks for Ordering`): a key of two fields, a run of places, a
    # whole-number input, a take out that carries the record, and an OR arm on an input the action is not given
    # Ordering as its demo was built from it, the pin ordering.sdd names (built_page): the unit `app: lists keep the
    # person's order, a new list at the bottom` (2026-12-08) renamed its list id the sequence key, and the proof folder
    # follows the next build of Ordering (unit `build: the todo render takes Ordering's sequence key ...`, at eea064bd)
    opage = built_page.page("ordering")
    oproof = ROOT / "demos" / "todo" / "ordering" / "proof"
    op = RS.Printer(opage, pretest(opage), oproof / "printed")
    ost, oun = op.run()
    oeff, oeff_un = op.run_effects()
    oans, oans_un = op.run_form(op.answers, op.answer_statement)
    onots, _ = op.run_form(op.nots, op.frame_statement)
    oinv = RS.Invariants(op)
    okept, okept_un = oinv.run({n for s in oans for n in s.owed})
    otext = {s.name: s.text for s in ost + oeff + oans + onots}
    check("Ordering: every refusal stated, Operation 1 for the actions given one id with its other arm dropped",
          not oun and "operation_1_remove_item_everywhere" in otext
          and "sequenceKey" not in otext["operation_1_remove_item_everywhere"].split("Definition")[1], oun)
    check("a key of two fields: the record the call addresses carries both parts, the absence is of the pair",
          "~ (grace.ordering.entry_sequenceKey r = sequenceKey /\\ grace.ordering.entry_itemId r = itemId)" in otext["operation_3"]
          and "grace.ordering.entry_itemId entry = itemId ->" in otext["operation_4"], otext["operation_3"][-600:])
    check("a whole-number input is malformed by the runtime's whole-number test",
          "runtime_isMalformedInt rt destination = true" in otext["operation_1_move_item"].split("inl")[0]
          or "runtime_isMalformedInt rt destination = false" in otext["operation_4"], otext["operation_4"][:900])
    check("NOT IN the whole numbers from the first place to the last: below 1 or above the entries of the list",
          "((destination < 1)%Z \\/ (Z.of_nat (List.length (List.filter" in otext["operation_4"], otext["operation_4"])
    check("the bottom is one after the number the list holds, and a replace of the run's field writes the addressed "
          "record (the others are the run's)",
          "+ 1)%Z" in otext["ordering_2"] and "grace.ordering.entry_sequenceKey w = grace.ordering.entry_sequenceKey entry" in otext["ordering_3"]
          and "forall w" not in otext["ordering_3"].split("exists out")[1], otext["ordering_3"][-500:])
    check("a take out that carries the record: the record itself, the addressed one or every one carrying the value",
          "In (grace.ordering_seam.Write_TakeOut entry)" in otext["ordering_4"]
          and "In (grace.ordering_seam.Write_TakeOut t)" in otext["operation_14"], otext["ordering_4"][-300:])
    check("an answer of the field of the record the call's key names, written or as the read holds it",
          "\\/ ((forall w" in otext["operation_2"] and "\\/ ((forall w" in otext["operation_10"]
          and "Forall (fun e : grace.ordering.Entry => grace.ordering.entry_sequenceKey e <> sequenceKey)" in otext["operation_7"],
          otext["operation_2"][-500:])
    check("Operation 6, an answer in place order, is unstated; Invariant 2.1 and 2.2 between two versions",
          [u["label"] for u in oans_un] == ["Operation 6"]
          and {u["label"] for u in okept_un} == {"Invariant 2.1", "Invariant 2.2"}, (oans_un, okept_un))
    omod = oinv.module(okept)
    check("the store's put and take out compare both parts of the key; Invariant 1.1 within one sequence, by five "
          "actions",
          "String.eqb (grace.ordering.entry_sequenceKey o) (grace.ordering.entry_sequenceKey r) && String.eqb" in omod
          and "| grace.ordering_seam.Write_TakeOut k => List.filter (fun o => negb (String.eqb "
              "(grace.ordering.entry_sequenceKey o) (grace.ordering.entry_sequenceKey k) &&" in omod
          and "grace.ordering.entry_sequenceKey a = grace.ordering.entry_sequenceKey b -> grace.ordering.entry_itemId a = "
              "grace.ordering.entry_itemId b -> a = b" in omod and len(okept) == 5, omod[:1500])
    check("Ordering's five modules are the proof folder's",
          (op.module(ost) == (oproof / "ordering_statements.v").read_text(),
           op.module(oeff, RS.EFFECT) == (oproof / "ordering_effect_statements.v").read_text(),
           op.module(oans, RS.ANSWER) == (oproof / "ordering_answer_statements.v").read_text(),
           op.module(onots, RS.FRAME) == (oproof / "ordering_frame_statements.v").read_text(),
           omod == (oproof / "ordering_invariant_statements.v").read_text()) == (True,) * 5, "differs")

    # Permissions, the fifth (unit `proof: generated checks for Permissions`): a match of an active record against the
    # call's pair (Term pair, Term matches), `a string input` read over each string input, an answer ONLY IF and one
    # for a pair nothing matches (before, both printed as an answer to every call), the seam's malformed guard beside
    # the page's blank and cap rules, an answer under OR, the record written carrying the pair, and the page's rule
    # that a pair is held once owed by Operation 33 and kept by both writers
    ppage = ROOT / "library" / "atoms" / "permissions.idd"
    pproof = ROOT / "demos" / "todo" / "permissions" / "proof"
    pp = RS.Printer(ppage, pretest(ppage), pproof / "printed")
    pst, pun = pp.run()
    peff, peff_un = pp.run_effects()
    pans, pans_un = pp.run_form(pp.answers, pp.answer_statement)
    pnots, _ = pp.run_form(pp.nots, pp.frame_statement)
    pinv = RS.Invariants(pp)
    pkept, pkept_un = pinv.run({n for s in pans for n in s.owed})
    ptext = {s.name: s.text for s in pst + peff + pans + pnots}
    # `The business caller MUST NOT supply a grant id to [Grant]` (unit `lane: a form for "The business caller MUST NOT
    # supply <x> [to [A]]"`): the caller form over the action named
    check("Permissions: Identity 4, the caller form over [Grant]: every grant the two calls write carries one grant id",
          "match grace.permissions_service.grant rt reads subjectRef actionScope, grace.permissions_service.grant rt "
          "reads subjectRef' actionScope' with" in ptext.get("identity_4", "")
          and "grace.permissions.grant_grantId r = grace.permissions.grant_grantId r'" in ptext.get("identity_4", ""),
          ptext.get("identity_4", ""))
    pair = ("grace.permissions.grant_status o = (grace.permissions.GrantState_Active tt) /\\ "
            "grace.permissions.grant_subjectRef o = subjectRef /\\ grace.permissions.grant_actionScope o = actionScope")
    check("Permissions: every refusal stated; String 6 over each string input, the seam's malformed guard after the "
          "page's",
          not pun and "(Z.of_nat (String.length subjectRef) > (grace.permissions_seam.runtime_stringCap rt))%Z) \\/ "
          "((Z.of_nat (String.length actionScope)" in ptext["string_6"]
          and "not Execution Contract Input 3" in ptext["operation_1"], ptext.get("string_6", "")[-600:])
    check("an active record matching the call's pair, and none matching it",
          f"(exists o : grace.permissions.Grant, In o (grace.permissions_seam.read_grants reads) /\\ {pair})"
          in ptext["operation_34"] and f"~ (exists o : grace.permissions.Grant" in ptext["operation_1"],
          ptext["operation_34"][-500:])
    check("ONLY IF: where the call answers permitted, the match holds; for a pair none matches, denied",
          '(grace.permissions_seam.permittedOutcome_answer out = "permitted"%string -> (exists o' in ptext["operation_17"]
          and "Operation 18: no grant matches the pair" in ptext["operation_18"]
          and '= "denied"%string.' in ptext["operation_18"], ptext["operation_17"][-400:])
    check("an answer under OR is one hypothesis, the disjunction",
          "%Z) \\/ ((Z.of_nat (String.length actionScope)" in ptext["string_7"], ptext["string_7"][-500:])
    check("the record written carries the pair; the grant id answered is the written one's where no frame holds",
          "grace.permissions.grant_subjectRef w = subjectRef /\\ grace.permissions.grant_actionScope w = actionScope"
          in ptext["operation_1"] and "not Operation 34: an active grant matches the pair" in ptext["operation_3"],
          ptext["operation_1"][-400:])
    check("Operation 33 owes Invariant 11.1; Grant concurrency 1 is a count over the calls together, unstated",
          ["invariant_11_1"] == [n for s in pans if s.name == "operation_33" for n in s.owed]
          and any(u["label"] == "Grant concurrency 1" and "over the calls together" in u["why"] for u in peff_un),
          (pans, peff_un))
    check("leave EVERY record other than the addressed: every record written or taken out is the call's",
          "-> grace.permissions.grant_grantId w = grantId) /\\\n      (forall k : string" in ptext["identity_8"],
          ptext["identity_8"][-400:])
    # Operation 26 as the designs left it (unit `tooling: the tools read Permissions' Read of a filter, and its designs
    # land`, 2026-12-25; read.md): [Read] answers EVERY grant the filter matches, active AND revoked alike. The
    # generator states nothing for it, and prints why: resolve.py reads no `the filter matches` (no rule of the page is
    # reworded for the generator, change 13). The proof folder, printed from the page before the filter, still holds the
    # old Operation 26, every grant of the two states answered, until it is printed again (stage F)
    o26 = next((o for o in pp.others if o["label"] == "Operation 26"), {})
    check("Operation 26, every grant the filter matches answered, is stated nothing, by the reason the generator prints",
          "operation_26" not in ptext and o26.get("form") == "not resolved"
          and o26.get("why") == "no input, field, term, member, bound or record on the page reads it", o26)
    check("Invariant 5.1 and 11.1 kept by [Grant] and [Revoke]",
          sorted(s.name for s in pkept) == ["invariant_11_1_kept_by_grant", "invariant_11_1_kept_by_revoke",
                                            "invariant_5_1_kept_by_grant", "invariant_5_1_kept_by_revoke"], pkept)
    # the proof folder against the page it was printed from (built_page: the demo's pin, as Credential's and
    # Assignment's), the live page having moved past it with the filter; the old page's Operation 26 the form
    # `EVERY record of the states named is answered`
    fpage = built_page.page("permissions", proof=True)
    fp = RS.Printer(fpage, pretest(fpage), pproof / "printed")
    fst, _ = fp.run()
    feff, _ = fp.run_effects()
    fans, _ = fp.run_form(fp.answers, fp.answer_statement)
    fnots, _ = fp.run_form(fp.nots, fp.frame_statement)
    finv = RS.Invariants(fp)
    fkept, _ = finv.run({n for s in fans for n in s.owed})
    check("EVERY record of the states named is answered (Operation 26 of the page the proof folder was printed from)",
          "(grace.permissions.grant_status t = (grace.permissions.GrantState_Active tt) \\/ "
          "grace.permissions.grant_status t = (grace.permissions.GrantState_Revoked tt)) -> In t"
          in next((s.text for s in fans if s.name == "operation_26"), ""), fpage)
    check("Permissions' five modules are the proof folder's",
          (fp.module(fst) == (pproof / "permissions_statements.v").read_text(),
           fp.module(feff, RS.EFFECT) == (pproof / "permissions_effect_statements.v").read_text(),
           fp.module(fans, RS.ANSWER) == (pproof / "permissions_answer_statements.v").read_text(),
           fp.module(fnots, RS.FRAME) == (pproof / "permissions_frame_statements.v").read_text(),
           finv.module(fkept) == (pproof / "permissions_invariant_statements.v").read_text()) == (True,) * 5, "differs")

    # Session, the sixth (unit `proof: generated checks for Session`): `the maximum length` counted in code points, a
    # whole-number input against the zero duration and tested blank by isBlankInt, Term lapsed and Term effective
    # status derived (never the stored field), a member inside an answer's arm and an arm carrying the record's fields,
    # ONLY IF on one comparison, the expiry deadline's declared sum, a refusal of no record free of the guards that
    # read one, and the host's fresh session id under Invariant 7.3
    spage = ROOT / "library" / "atoms" / "session.idd"
    sproof = ROOT / "demos" / "todo" / "session" / "proof"
    sp = RS.Printer(spage, pretest(spage), sproof / "printed")
    sst, sun = sp.run()
    seff, seff_un = sp.run_effects()
    sans, sans_un = sp.run_form(sp.answers, sp.answer_statement)
    snots, _ = sp.run_form(sp.nots, sp.frame_statement)
    sinv = RS.Invariants(sp)
    skept, _ = sinv.run({n for s in sans for n in s.owed})
    stext = {s.name: s.text for s in sst + seff + sans + snots}
    check("Session: String 7, 9, 10 over the maximum length; Operation 8 against 0; a blank duration by isBlankInt",
          "(Z.of_nat (String.length principalRef) > (grace.session_seam.runtime_maximumLength rt))%Z" in stext["string_7"]
          and "(sessionDuration <= 0)%Z" in stext["operation_8"]
          and "runtime_isBlankInt rt sessionDuration = false" in stext["operation_8"]
          and {u["label"] for u in sun} == {"Operation 76"}, [u["label"] for u in sun])
    lapse = ("grace.session.session_status session = (grace.session.SessionState_Active tt) /\\ hydra.core.lib.ordering.lt "
             "(grace.session_seam.runtime_instantKey rt (grace.session_seam.read_now reads)) "
             "(grace.session_seam.runtime_instantKey rt (grace.session.session_expiresAt session)) = false")
    check("Term lapsed; the effective status derived, not the stored field; members inside the invalid arm",
          lapse in stext["operation_16"] and "session_effectiveStatus" not in stext["operation_18"]
          and "(grace.session_seam.ValidateAnswer_Invalid (grace.session_seam.ValidationFailure_NotKnown tt))"
          in stext["operation_14"]
          and "(grace.session_seam.ValidateAnswer_Valid (grace.session_seam.Build_ValidateValid "
              "(grace.session.session_principalRef session) (grace.session.session_expiresAt session)))" in stext["operation_18"]
          and "-> grace.session.session_status session = (grace.session.SessionState_Active tt))." in stext["operation_17"],
          stext.get("operation_16", "")[-500:])
    check("the expiry deadline: the written record's issuance instant plus the duration, the default where blank",
          "grace.session.session_expiresAt w = (grace.session_seam.runtime_instantPlusSeconds rt "
          "(grace.session.session_issuedAt w) (if grace.session_seam.runtime_isBlankInt rt sessionDuration then "
          "grace.session_seam.runtime_defaultSessionDuration rt else sessionDuration))" in stext["operation_10"],
          stext["operation_10"][-400:])
    check("no session for the digest: no guard that reads a session; Invariant 7.3 takes the host's fresh session id",
          "session_status" not in stext["operation_22"] and "before after" not in stext["operation_22"]
          and "Capability requirement 14: the host supplies a session id no session has carried"
          in next(s.text for s in skept if s.name == "invariant_7_3_kept_by_issue")
          and "Capability requirement" not in next(s.text for s in skept if s.name == "invariant_7_1_kept_by_issue"),
          stext["operation_22"][-400:])
    smod = sinv.module(skept)
    check("Session's five modules are the proof folder's",
          (sp.module(sst) == (sproof / "session_statements.v").read_text(),
           sp.module(seff, RS.EFFECT) == (sproof / "session_effect_statements.v").read_text(),
           sp.module(sans, RS.ANSWER) == (sproof / "session_answer_statements.v").read_text(),
           sp.module(snots, RS.FRAME) == (sproof / "session_frame_statements.v").read_text(),
           smod == (sproof / "session_invariant_statements.v").read_text()) == (True,) * 5, "differs")

    # Actor Identity, the seventh (unit `proof: generated checks for Actor Identity`): a seam value set against its
    # member (the left Term's, even where the resolver names the other set's), a revocation status named revoked as of
    # now, `an attestation EXISTS for the attestation id` as the record the call addresses, a cache the build keeps none
    # of, storage-failure answered by the runner, EXACTLY ONE of either record per admitted call, an input recorded as
    # the field it is named apart from, the supplied proof, the host's allocated actor id, every field of the record
    apage = ROOT / "library" / "atoms" / "actor-identity.idd"
    aproof = ROOT / "demos" / "todo" / "actor-identity" / "proof"
    ap = RS.Printer(apage, pretest(apage), aproof / "printed")
    ast, aun = ap.run()
    aeff, aeff_un = ap.run_effects()
    aans, aans_un = ap.run_form(ap.answers, ap.answer_statement)
    anots, _ = ap.run_form(ap.nots, ap.frame_statement)
    ainv = RS.Invariants(ap)
    akept, _ = ainv.run({n for s in aans for n in s.owed})
    atext = {s.name: s.text for s in ast + aeff + aans + anots}
    check("Actor Identity: 9 refusals, 6 effects, 13 answers, 6 frames, 2 invariants kept",
          (len(ast), len(aeff), len(aans), len(anots), len(akept)) == (9, 6, 13, 6, 2),
          (len(ast), len(aeff), len(aans), len(anots), len(akept)))
    check("Actor Identity: the registry answer and the checks read off the seam; Operation 32 reads the proof check",
          "grace.actor_identity_seam.read_registryAnswer reads = (grace.actor_identity_seam.RegistryAnswer_Material tt)"
          in atext["operation_9"]
          and "grace.actor_identity_seam.read_credentialCheck reads = (grace.actor_identity_seam.CredentialCheck_Failed tt)"
          in atext["operation_9"]
          and "-> grace.actor_identity_seam.read_proofCheck reads = (grace.actor_identity_seam.ProofCheck_Held tt))."
          in atext["operation_32"] and "cached" not in atext["operation_32"].split("*)", 1)[1],
          atext["operation_32"][-300:])
    check("Actor Identity: a revocation named as of now; the found attestation bound by the lookup",
          "(exists from : string, grace.actor_identity_seam.read_revocationStatusRevokedFrom reads = Some from /\\ "
          "hydra.core.lib.ordering.lt (grace.actor_identity_seam.runtime_instantKey rt (grace.actor_identity_seam.read_now "
          "reads)) (grace.actor_identity_seam.runtime_instantKey rt from) = false)" in atext["operation_36"]
          and "grace.actor_identity_seam.read_attestations reads = before ++ attestation :: after ->" in atext["operation_19"],
          atext["operation_19"][:400])
    check("Actor Identity: no statement where the cache holds; Mint Actor Id's actor and allocated id; the actor's "
          "Read Actor unstated",
          any(u["label"] == "Verification caching 5" for u in aans_un)
          and "List.length (List.filter (fun w => match w with grace.actor_identity_seam.Write_Actor _ => true"
          in atext["operation_43"]
          and "grace.actor_identity_seam.mintActorIdOutcome_answer out = (grace.actor_identity_seam.read_allocatedActorId reads)"
          in atext["operation_44"]
          and any(u["label"] == "Operation 46" for u in aun), [u["label"] for u in aun + aans_un])
    check("Actor Identity: the inputs as their fields, the supplied proof, every field of the record",
          "grace.actor_identity.attestation_actionRef w = actionRef" in atext["operation_38"]
          and "grace.actor_identity.attestation_proof w = (grace.actor_identity_seam.read_proof reads)" in atext["operation_1"]
          and "(grace.actor_identity_seam.ReadAttestationAnswer_Attestation attestation)" in atext["operation_49"]
          and "grace.actor_identity.attestation_proof t = grace.actor_identity.attestation_proof o" in atext["operation_28"],
          atext["operation_38"][-300:])
    amod = ainv.module(akept)
    check("Actor Identity's five modules are the proof folder's",
          (ap.module(ast) == (aproof / "actor_identity_statements.v").read_text(),
           ap.module(aeff, RS.EFFECT) == (aproof / "actor_identity_effect_statements.v").read_text(),
           ap.module(aans, RS.ANSWER) == (aproof / "actor_identity_answer_statements.v").read_text(),
           ap.module(anots, RS.FRAME) == (aproof / "actor_identity_frame_statements.v").read_text(),
           amod == (aproof / "actor_identity_invariant_statements.v").read_text()) == (True,) * 5, "differs")

    # Profile, the eighth (unit `proof: generated checks for Profile`): the page's own normalized email and trimmed user
    # name, the valid emails as the runtime's set, the owner carried as the actor id, the trimmed user name against the
    # optional user name, clear and erase, the display name of an answer's arm, Find By Email's lookup by the email, and
    # what every profile carries
    ppage = ROOT / "library" / "atoms" / "profile.idd"
    pproof = ROOT / "demos" / "todo" / "profile" / "proof"
    pp = RS.Printer(ppage, pretest(ppage), pproof / "printed")
    pst, pun = pp.run()
    peff, peff_un = pp.run_effects()
    pans, pans_un = pp.run_form(pp.answers, pp.answer_statement)
    pnots, pnots_un = pp.run_form(pp.nots, pp.frame_statement)
    pinv = RS.Invariants(pp)
    pkept, pkept_un = pinv.run({n for s in pans for n in s.owed})
    ptext = {s.name: s.text for s in pst + peff + pans + pnots}
    check("Profile: 9 refusals, 8 effects, 8 answers, 5 frames, 18 invariants kept, none unstated",
          (len(pst), len(peff), len(pans), len(pnots), len(pkept)) == (9, 8, 8, 5, 18)
          and not (pun or peff_un or pans_un or pnots_un or pkept_un),
          (len(pst), len(peff), len(pans), len(pnots), len(pkept), pun + peff_un + pans_un + pnots_un + pkept_un))
    check("Profile: the normalized email, the valid emails and the trimmed user name are the runtime's",
          "grace.profile_seam.runtime_inValidEmails rt (grace.profile_seam.runtime_normalizeEmail rt email) = false"
          in ptext["operation_2"]
          and "(Z.of_nat (String.length (grace.profile_seam.runtime_trim rt userName)) > "
              "(grace.profile_seam.runtime_userNameCap rt))%Z" in ptext["operation_3_create"],
          ptext["operation_2"][-400:])
    check("Profile: the owner the call carries as the actor id addresses the profile; the user name an option",
          "grace.profile.profile_actorId profile = actorId ->" in ptext["operation_15"]
          and "(Some (grace.profile_seam.runtime_trim rt userName)) = grace.profile.profile_userName profile ->"
          in ptext["operation_13"]
          and "grace.profile.profile_userName profile = None ->" in ptext["operation_23"],
          ptext["operation_23"][:600])
    check("Profile: clear, erase, no user name recorded, the owner recorded",
          "grace.profile.profile_userName w = None)" in ptext["operation_12"]
          and "In (grace.profile_seam.Write_Erase profile) (grace.profile_seam.destroyOutcome_writes out)" in ptext["profile_6"]
          and "grace.profile.profile_userName w = None)" in ptext["operation_8"]
          and "grace.profile.profile_actorId w = actorId)" in ptext["operation_6"], ptext["profile_6"][-300:])
    check("Profile: the display name of the found arm; Find By Email's lookup by the normalized email, a string",
          "(match grace.profile.profile_userName profile with Some x => x | None => grace.profile.profile_email profile end)"
          in ptext["operation_18"]
          and "grace.profile_seam.runtime_isMalformed rt email = false ->" in ptext["operation_18"]
          and "Forall (fun r : grace.profile.Profile => grace.profile.profile_email r <> "
              "(grace.profile_seam.runtime_normalizeEmail rt email)) before ->" in ptext["operation_18"],
          ptext["operation_18"][:700])
    pmod = pinv.module(pkept)
    check("Profile: what every profile carries; an erase takes the record out of the read after",
          "forall (t : grace.profile.Profile) (x : string), In t (grace.profile_seam.read_profiles reads) -> "
          "grace.profile.profile_userName t = Some x -> (Z.of_nat (String.length x) <= "
          "grace.profile_seam.runtime_userNameCap rt)%Z." in pmod
          and "grace.profile_seam.runtime_normalizeEmail rt (grace.profile.profile_email t) = "
              "(grace.profile.profile_email t)." in pmod
          and "| grace.profile_seam.Write_Erase k => List.filter" in pmod
          and "| grace.profile_seam.Write_TakeOut k => List.filter (fun o => negb (String.eqb "
              "(grace.profile.profile_actorId o) (grace.profile.profile_actorId k))) rs" in pmod, pmod[:1500])
    check("Profile: the proof folder's five modules print again",
          (pp.module(pst) == (pproof / "profile_statements.v").read_text(),
           pp.module(peff, RS.EFFECT) == (pproof / "profile_effect_statements.v").read_text(),
           pp.module(pans, RS.ANSWER) == (pproof / "profile_answer_statements.v").read_text(),
           pp.module(pnots, RS.FRAME) == (pproof / "profile_frame_statements.v").read_text(),
           pmod == (pproof / "profile_invariant_statements.v").read_text()) == (True,) * 5, "differs")

    # Credential, the ninth (unit `proof: generated checks for Credential`): the effective-active class and its window, EXISTS
    # for the pair and for the credential id, the derivation and check functions at the seam, a supplied expiry instant and
    # no expiry, the unbounded default validity, the credential Verify checks against, Rotate's prior and successor,
    # Read's list of ReadCredential, and what every revoked or rotated credential carries
    # the page as its proof folder was printed from it: the final shape (7605cb33) moved the page ahead of its proofs,
    # whose redraw a proof unit owes, as Task's was (532b7e6c)
    cpage = built_page.page("credential", proof=True)
    cproof = ROOT / "demos" / "todo" / "credential" / "proof"
    cp = RS.Printer(cpage, pretest(cpage), cproof / "printed")
    cst, cun = cp.run()
    ceff, ceff_un = cp.run_effects()
    cans, cans_un = cp.run_form(cp.answers, cp.answer_statement)
    cnots, cnots_un = cp.run_form(cp.nots, cp.frame_statement)
    cinv = RS.Invariants(cp)
    ckept, ckept_un = cinv.run({n for s in cans for n in s.owed})
    ctext = {s.name: s.text for s in cst + ceff + cans + cnots}
    check("Credential: 21 refusals, 23 effects, 13 answers, 2 frames, 15 invariants kept",
          (len(cst), len(ceff), len(cans), len(cnots), len(ckept)) == (21, 23, 13, 2, 15) and not (cun or ceff_un),
          (len(cst), len(ceff), len(cans), len(cnots), len(ckept), cun + ceff_un))
    check("Credential: the answers and frames unstated, each with why",
          [u["label"] for u in cans_un] == ["Operation 52", "Operation 73", "Operation 83"]
          and "carries no effective status" in cans_un[0]["why"] and "unit" in cans_un[1]["why"]
          and [u["label"] for u in cnots_un] == ["Operation 17", "Operation 19", "Operation 20", "Operation 25",
                                                 "Operation 64", "Operation 53"],
          (cans_un, cnots_un))
    ea = ("grace.credential.credential_status o = (grace.credential.CredentialState_Active tt) /\\ "
          "(grace.credential.credential_expiresAt o = None \\/ exists e : string, grace.credential.credential_expiresAt o "
          "= Some e /\\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt "
          "(grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true)")
    check("Credential: an effective-active credential for the pair; none for the credential id; one beside it",
          f"grace.credential.credential_principalRef o = principalRef /\\ grace.credential.credential_credentialType o = "
          f"credentialType /\\ {ea}) ->" in ctext["operation_6"]
          and "~ (grace.credential.credential_status credential = (grace.credential.CredentialState_Active tt) /\\ "
              in ctext["operation_28"]
          and "grace.credential.credential_credentialId o <> grace.credential.credential_credentialId credential /\\ "
              in ctext["operation_65"], ctext["operation_6"][-700:])
    check("Credential: the seam's functions, a supplied expiry instant, no expiry, an unbounded default",
          "grace.credential_seam.read_derivationFunction reads = (grace.credential_seam.DerivationFunction_NoFunction tt) ->"
          in ctext["operation_4"]
          and "grace.credential_seam.runtime_isBlank rt expiresAt = false /\\ expiresAt <> "
              "(grace.credential_seam.runtime_noExpiry rt) /\\ hydra.core.lib.ordering.lt" in ctext["operation_5"]
          and "expiresAt = (grace.credential_seam.runtime_noExpiry rt) ->" in ctext["operation_85"]
          and "(grace.credential_seam.runtime_defaultValidity rt) <> None ->" in ctext["operation_13"]
          and "(exists d : Z, (grace.credential_seam.runtime_defaultValidity rt) = Some d /\\ "
              "grace.credential.credential_expiresAt w = Some (grace.credential_seam.runtime_instantPlusSeconds rt "
              "(grace.credential_seam.read_now reads) d))" in ctext["operation_13"], ctext["operation_13"][-600:])
    check("Credential: the credential Verify checks against, and the check function's answer on its verifier",
          "(* the latest registration instant of them, and the first credential id of those that share it *)"
          in ctext["operation_70"]
          and "(forall o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) -> "
              "(grace.credential.credential_credentialId o) = (grace.credential.credential_credentialId c) -> o = c) ->"
          in ctext["operation_70"]
          and "grace.credential_seam.read_checkFunction reads (grace.credential.credential_verifier c) = "
              "(grace.credential_seam.CheckFunction_NoMatch tt) ->" in ctext["operation_22"]
          and "match grace.credential_seam.verifyOutcome_answer out with grace.credential_seam.VerifyAnswer_Verified v => "
              "grace.credential_seam.verifyVerified_principalRef v = principalRef" in ctext["operation_84"],
          ctext["operation_70"][-900:])
    check("Credential: Rotate's prior and successor, apart by key, the host's id material naming no credential",
          "Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> "
          "grace.credential_seam.read_allocatedCredentialId reads) (grace.credential_seam.read_credentials reads) ->"
          in ctext["operation_37"]
          and "grace.credential.credential_credentialId w = grace.credential.credential_credentialId credential -> "
              "grace.credential.credential_status w = (grace.credential.CredentialState_Rotated tt))" in ctext["operation_37"]
          and "grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential -> "
              "grace.credential.credential_principalRef w = grace.credential.credential_principalRef credential" in ctext["operation_35"]
          and "grace.credential_seam.rotateOutcome_answer out = grace.credential.credential_credentialId w)"
          in ctext["operation_41"], ctext["operation_37"][-700:])
    check("Credential: Read's list of ReadCredential: every matching credential, in order; Verify and Read write nothing",
          "grace.credential_seam.runtime_credentialFilterMatches rt filter t = true -> exists a : "
          "grace.credential_seam.ReadCredential" in ctext["operation_51"]
          and "grace.credential_seam.readOutcome_answer out) = before ++ a :: rest -> forall b" in ctext["operation_69"]
          and "grace.credential_seam.verifyOutcome_writes out = nil" in ctext["operation_26"], ctext["operation_69"][-500:])
    cmod = cinv.module(ckept)
    check("Credential: what every revoked or rotated credential carries; 7.2 kept takes 7.1 and the host's id material",
          "grace.credential.credential_status t = (grace.credential.CredentialState_Revoked tt) -> exists x : string, "
          "grace.credential.credential_revokedByRef t = Some x /\\ grace.credential_seam.runtime_isBlank rt x = false."
          in cmod
          and "(* Invariant 7.1 holds of the read too *)\n    invariant_7_1 rt reads ->" in cmod
          and [u["label"] for u in ckept_un][:3] == ["Invariant 2.1", "Invariant 3.1", "Invariant 1.1"], cmod[:1500])
    check("Credential: the proof folder's five modules print again",
          (cp.module(cst) == (cproof / "credential_statements.v").read_text(),
           cp.module(ceff, RS.EFFECT) == (cproof / "credential_effect_statements.v").read_text(),
           cp.module(cans, RS.ANSWER) == (cproof / "credential_answer_statements.v").read_text(),
           cp.module(cnots, RS.FRAME) == (cproof / "credential_frame_statements.v").read_text(),
           cmod == (cproof / "credential_invariant_statements.v").read_text()) == (True,) * 5, "differs")

    # Notification, the tenth (unit `proof: generated checks for Notification`): Operation 7 and 15 (the runner's
    # storage-failure) no guard of an admitted call, Operation 18b's text, State 8's stamp per action, Operation 1 per
    # successful call, Operation 17's stored record, Operation 19's keys and Operation 33's empty list, Operation 20, and
    # Invariant 3.1 kept under 4.2, 4.4 and 4.6
    npage = ROOT / "library" / "atoms" / "notification.idd"
    nproof = ROOT / "demos" / "todo" / "notification" / "proof"
    np_ = RS.Printer(npage, pretest(npage), nproof / "printed")
    nst, nun = np_.run()
    neff, neff_un = np_.run_effects()
    nans, nans_un = np_.run_form(np_.answers, np_.answer_statement)
    nnots, nnots_un = np_.run_form(np_.nots, np_.frame_statement)
    ninv = RS.Invariants(np_)
    nkept, nkept_un = ninv.run({n for s in nans for n in s.owed})
    ntext = {s.name: s.text for s in nst + neff + nans + nnots}
    check("Notification: 14 refusals, 9 effects, 6 answers, 4 frames, 36 invariants kept",
          (len(nst), len(neff), len(nans), len(nnots), len(nkept)) == (14, 9, 6, 4, 36) and not (neff_un or nans_un),
          (len(nst), len(neff), len(nans), len(nnots), len(nkept), neff_un + nans_un))
    check("Notification: the runner's storage-failure unstated, no guard of an admitted call; 18b's text",
          [u["label"] for u in nun] == ["Operation 15"] * 3 + ["Operation 7"]
          and "database refuses" not in "".join(ntext.values())
          and "(* Operation 18b: IF a notification id is malformed THEN [Status Of] MUST answer not-known" in ntext["operation_18b"],
          nun)
    check("Notification: State 8's stamp per action, from now; Operation 1 per successful call",
          "grace.notification.notification_deliveredAt w = Some (grace.notification_seam.read_now reads)" in ntext["state_8_deliver"]
          and "grace.notification.notification_expiredAt w = Some (grace.notification_seam.read_now reads)" in ntext["state_8_expire"]
          and "(grace.notification_seam.createOutcome_writes out)) = 1." in ntext["operation_1"], ntext["state_8_deliver"][-400:])
    check("Notification: the stored record answered; the ids of every pending one of the recipient; none where refused",
          "grace.notification_seam.statusOfOutcome_answer out = notification." in ntext["operation_17"]
          and "grace.notification.notification_status t = (grace.notification.NotificationState_Pending tt) -> "
              "grace.notification.notification_recipientRef t = recipientRef -> In (grace.notification.notification_notificationId t)"
              in ntext["operation_19"]
          and "(* not String 9: recipient reference EQUALS blank *)" in ntext["operation_19"]
          and "(grace.notification_seam.pendingForOutcome_answer out) = nil." in ntext["operation_33"]
          and "(* String 8: recipient reference EXCEEDS string cap *)" in ntext["string_8"], ntext["operation_19"])
    check("Notification: no terminal notification's id answered, under Identity 5; Operation 13 unstated",
          "identity_5 rt reads ->" in ntext["operation_20"]
          and "~ In (grace.notification.notification_notificationId t) (grace.notification_seam.pendingForOutcome_answer out)"
              in ntext["operation_20"]
          and [u["label"] for u in nnots_un] == ["Operation 13"] and "the atom keeps none" in nnots_un[0]["why"], nnots_un)
    nmod = ninv.module(nkept)
    check("Notification: what a record carrying a stamp stands in; exactly one stamp, kept under 4.2, 4.4, 4.6; 8.1",
          "grace.notification.notification_deliveredAt t <> None -> grace.notification.notification_status t = "
          "(grace.notification.NotificationState_Delivered tt)." in nmod
          and "List.length (List.filter (fun o : option string => match o with Some _ => true | None => false end) "
              "(grace.notification.notification_deliveredAt t :: grace.notification.notification_failedAt t :: "
              "grace.notification.notification_expiredAt t :: nil)) = 1%nat." in nmod
          and "(* Invariant 4.6 holds of the read too *)\n    invariant_4_6 rt reads ->" in nmod
          and "Definition invariant_8_1_kept_by_deliver" in nmod
          and nmod.index("Definition invariant_4_2 ") < nmod.index("Definition invariant_3_1 "), nmod[:1500])
    check("Notification: the proof folder's five modules print again",
          (np_.module(nst) == (nproof / "notification_statements.v").read_text(),
           np_.module(neff, RS.EFFECT) == (nproof / "notification_effect_statements.v").read_text(),
           np_.module(nans, RS.ANSWER) == (nproof / "notification_answer_statements.v").read_text(),
           np_.module(nnots, RS.FRAME) == (nproof / "notification_frame_statements.v").read_text(),
           nmod == (nproof / "notification_invariant_statements.v").read_text()) == (True,) * 5, "differs")

    # Assignment, the eleventh (unit `proof: generated checks for Assignment`): Operation 6's EXISTS of an active
    # assignment for the task reference, a refusal and Assign's guard; the old and the new [Reassign] writes (State 7,
    # Operation 18, 19, 30b, 38) under Capability requirement 5; Operation 50 and 53 under the call's own stand;
    # Operation 12 and 25 under Invariant 1.1 owed; Operation 26's condition kept; Operation 27's list and 28's order
    apage = built_page.page("assignment", proof=True)  # Assignment as its proof folder was printed from it
    aproof = ROOT / "demos" / "todo" / "assignment" / "proof"
    ap_ = RS.Printer(apage, pretest(apage), aproof / "printed")
    ast_, aun = ap_.run()
    aeff, aeff_un = ap_.run_effects()
    aans, aans_un = ap_.run_form(ap_.answers, ap_.answer_statement)
    anots, anots_un = ap_.run_form(ap_.nots, ap_.frame_statement)
    ainv = RS.Invariants(ap_)
    akept, akept_un = ainv.run({n for s in aans for n in s.owed})
    atext = {s.name: s.text for s in ast_ + aeff + aans + anots}
    check("Assignment: 10 refusals, 17 effects, 8 answers, 4 frames, 16 invariants kept",
          (len(ast_), len(aeff), len(aans), len(anots), len(akept)) == (10, 17, 8, 4, 16)
          and not (aeff_un or aans_un or anots_un),
          (len(ast_), len(aeff), len(aans), len(anots), len(akept), aeff_un + aans_un + anots_un))
    check("Assignment: the runner's storage-failure unstated; Operation 6's active assignment for the task reference",
          [u["label"] for u in aun] == ["Operation 7", "Operation 13", "Operation 22"]
          and "(exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\\ "
              "grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\\ "
              "grace.assignment.assignment_taskRef o = taskRef) ->" in atext["operation_6"]
          and "(* not Operation 6: an active assignment EXISTS for the task reference *)\n    ~ (exists o" in atext["operation_1"],
          aun)
    fresh = ("Forall (fun r : grace.assignment.Assignment => grace.assignment.assignment_assignmentId r <> "
             "grace.assignment_seam.read_allocatedAssignmentId reads) (grace.assignment_seam.read_assignments reads) ->")
    old_ = "grace.assignment.assignment_assignmentId w = grace.assignment.assignment_assignmentId assignment ->"
    new_ = "grace.assignment.assignment_assignmentId w <> grace.assignment.assignment_assignmentId assignment ->"
    check("Assignment: [Reassign]'s old and new, told apart by key under Capability requirement 5",
          all(fresh in atext[n] for n in ("state_7", "operation_18", "operation_19", "operation_30b", "operation_38"))
          and f"{old_} grace.assignment.assignment_transferredAt w = Some (grace.assignment_seam.read_now reads))" in atext["state_7"]
          and f"{old_} grace.assignment.assignment_status w = (grace.assignment.AssignmentState_Transferred tt))" in atext["operation_18"]
          and f"{new_} grace.assignment.assignment_status w = (grace.assignment.AssignmentState_Active tt) /\\ "
              "grace.assignment.assignment_taskRef w = grace.assignment.assignment_taskRef assignment)" in atext["operation_19"]
          and "negb (String.eqb (grace.assignment.assignment_assignmentId y) (grace.assignment.assignment_assignmentId "
              "assignment)) | _ => false end) (grace.assignment_seam.reassignOutcome_writes out)) = 1" in atext["operation_19"]
          and f"{new_} grace.assignment.assignment_assignedAt w = grace.assignment_seam.read_now reads)" in atext["operation_30b"]
          and f"{new_} grace.assignment.assignment_assigneeRef w = newAssigneeRef)" in atext["operation_38"]
          and fresh not in atext["state_6"], atext["state_7"][-600:])
    check("Assignment: Operation 50 and 53 over the records the call stands in recalled",
          "grace.assignment.assignment_status w = (grace.assignment.AssignmentState_Recalled tt) -> "
          "grace.assignment.assignment_recalledAt w = Some (grace.assignment_seam.read_now reads))." in atext["operation_50"]
          and "match grace.assignment.assignment_status y with grace.assignment.AssignmentState_Recalled _ => true | _ => "
              "false end" in atext["operation_53"], atext["operation_53"][-500:])
    check("Assignment: Operation 12 and 25 under Invariant 1.1 owed; Operation 26 where no active one carries it",
          "invariant_1_1 rt reads ->" in atext["operation_12"] and "invariant_1_1 rt reads ->" in atext["operation_25"]
          and "grace.assignment_seam.activeForOutcome_answer out = (grace.assignment_seam.ActiveForAnswer_Assignment o)."
              in atext["operation_25"]
          and "~ (exists o : grace.assignment.Assignment, In o (grace.assignment_seam.read_assignments reads) /\\ "
              "grace.assignment.assignment_status o = (grace.assignment.AssignmentState_Active tt) /\\ "
              "grace.assignment.assignment_taskRef o = taskRef) ->" in atext["operation_26"]
          and "forall a b : grace.assignment.Assignment, In a (grace.assignment_seam.read_assignments reads) -> In b "
              "(grace.assignment_seam.read_assignments reads) -> grace.assignment.assignment_status a = "
              "(grace.assignment.AssignmentState_Active tt) ->" in ap_.owed_defs["invariant_1_1"][1], atext["operation_26"])
    check("Assignment: History For's records both ways and their order; 28a left in another form",
          "In t (grace.assignment_seam.historyForOutcome_answer out) -> In t (grace.assignment_seam.read_assignments "
          "reads) /\\ grace.assignment.assignment_taskRef t = taskRef)" in atext["operation_27"]
          and "hydra.core.lib.ordering.lt (grace.assignment_seam.runtime_instantKey rt (grace.assignment.assignment_assignedAt "
              "b)) (grace.assignment_seam.runtime_instantKey rt (grace.assignment.assignment_assignedAt a)) = false)"
              in atext["operation_28"]
          and [o["label"] for o in ap_.others] == ["Operation 28a"], ap_.others)
    amod = ainv.module(akept)
    check("Assignment: Invariant 1.1 read from the answers, kept by every writer; Hydra's order loaded",
          "Require Import assignment_answer_statements." in amod and "Definition invariant_1_1_kept_by_reassign" in amod
          and "Require hydra.core.lib.ordering." in amod
          and "Require hydra.core.lib.ordering." in ap_.module(aans, RS.ANSWER)
          and "Require hydra.core.lib.ordering." not in ap_.module(aeff, RS.EFFECT), amod[:800])
    check("Assignment: the proof folder's five modules print again",
          (ap_.module(ast_) == (aproof / "assignment_statements.v").read_text(),
           ap_.module(aeff, RS.EFFECT) == (aproof / "assignment_effect_statements.v").read_text(),
           ap_.module(aans, RS.ANSWER) == (aproof / "assignment_answer_statements.v").read_text(),
           ap_.module(anots, RS.FRAME) == (aproof / "assignment_frame_statements.v").read_text(),
           amod == (aproof / "assignment_invariant_statements.v").read_text()) == (True,) * 5, "differs")

    # Invitation, the twelfth (unit `proof: generated checks for Invitation`): the token digest the seam computes for the
    # call (Term token digest), Operation 16's set Term and Operation 17's status on the refusal, Operation 20's window,
    # Operation 8 and 14 from the seam's allocation, Operation 12's expiry bound and its default, Operation 61's arm,
    # Operation 68 on the bulk revoke, Operation 54 to 56 over the set Operation 53 stands, and [Read]'s matching records
    ipage = ROOT / "library" / "atoms" / "invitation.idd"
    iproof = ROOT / "demos" / "todo" / "invitation" / "proof"
    ip_ = RS.Printer(ipage, pretest(ipage), iproof / "printed")
    ist, iun = ip_.run()
    ieff, ieff_un = ip_.run_effects()
    ians, ians_un = ip_.run_form(ip_.answers, ip_.answer_statement)
    inots, inots_un = ip_.run_form(ip_.nots, ip_.frame_statement)
    iinv = RS.Invariants(ip_)
    ikept, ikept_un = iinv.run({n for s in ians for n in s.owed})
    itext = {s.name: s.text for s in ist + ieff + ians + inots}
    # The unit `atom: Invitation's Revoke names the invitation by its id` (2026-12-10) moved [Revoke] from the token to
    # the invitation id, past the demo's pin: every statement of [Revoke] stops, its reason the printed revoke's token
    # parameter, owed until `build: the live app takes sharing` builds from the settled page and the proof prints again
    # (was 22 refusals, 25 effects, 15 invariants kept, with no stop but Operation 7 and Operation 27)
    owed_revoke = "the printed revoke takes (rt, reads, invitationToken, revokedByRef, reason), where the signature gives"
    check("Invitation: 16 refusals, 21 effects, 7 answers, 5 frames, 12 invariants kept; [Revoke]'s owed to the rebuild",
          (len(ist), len(ieff), len(ians), len(inots), len(ikept)) == (16, 21, 7, 5, 12)
          and all(owed_revoke in u["why"] for u in iun + ieff_un + ians_un)
          and len(iun + ieff_un + ians_un) == 10
          and [u["label"] for u in inots_un] == ["Operation 7", "Operation 27"],
          (len(ist), len(ieff), len(ians), len(inots), len(ikept), iun + ieff_un + ians_un + inots_un))
    check("Invitation: the key the seam computes; Operation 16's stored terminals and the status the refusal names",
          "grace.invitation.invitation_tokenDigest invitation = (grace.invitation_seam.read_tokenDigest reads) ->"
          in itext["operation_16_accept"]
          and "(grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Accepted tt) \\/ "
              "grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Declined tt) \\/ "
              "grace.invitation.invitation_status invitation = (grace.invitation.InvitationState_Revoked tt)) ->"
              in itext["operation_16_accept"]
          and "= inl (grace.invitation_seam.AcceptRejection_AlreadyResolved (grace.invitation.invitation_status "
              "invitation))." in itext["operation_16_accept"]
          and "grace.invitation_seam.DeclineRejection_Expired tt" in itext["operation_20_decline"], itext["operation_16_accept"])
    check("Invitation: Operation 8 and 14 from the seam's allocation; Operation 12's expiry bound with its default",
          "grace.invitation.invitation_tokenDigest w = grace.invitation_seam.read_allocatedTokenDigest reads)."
          in itext["operation_8"]
          and "grace.invitation_seam.initiateOutcome_answer out = grace.invitation_seam.read_allocatedInvitationToken "
              "reads." in itext["operation_14"]
          and "grace.invitation.invitation_expiresAt w = grace.invitation_seam.runtime_instantPlusSeconds rt "
              "(grace.invitation.invitation_initiatedAt w) (if grace.invitation_seam.runtime_isBlankInt rt lifespan then "
              "grace.invitation_seam.runtime_defaultLifespan rt else lifespan))." in itext["operation_12"], itext["operation_12"])
    check("Invitation: Operation 61's arm; Operation 68 on the bulk revoke; Operation 56 over Operation 53's set",
          "(grace.invitation_seam.AcceptAnswer_Accepted (grace.invitation_seam.Build_AcceptAccepted acceptingIdentityRef "
          "(grace.invitation.invitation_offeredScope invitation)))." in itext["operation_61"]
          and "grace.invitation_seam.event_action e = \"Revoke List Invitations\"%string /\\ In "
              "(grace.invitation_seam.Write_Record (grace.invitation_seam.event_invitation e))"
              in itext["operation_68_revoke_list_invitations"]
          and "grace.invitation.invitation_context r = context /\\ grace.invitation.invitation_status r = "
              "(grace.invitation.InvitationState_Pending tt) /\\ hydra.core.lib.ordering.lt" in itext["operation_56"]
          and "grace.invitation.invitation_revokedAt w = Some (grace.invitation_seam.read_now reads))."
              in itext["operation_54"], itext["operation_56"][-600:])
    check("Invitation: [Read]'s matching records, their effective status and their order",
          "then \"pending\"%string else \"expired\"%string | grace.invitation.InvitationState_Accepted _ => "
          "\"accepted\"%string" in itext["operation_42"]
          and "hydra.core.lib.ordering.lt (grace.invitation_seam.readInvitation_invitationId b) "
              "(grace.invitation_seam.readInvitation_invitationId a) = false))." in itext["operation_66"]
          and "grace.invitation_seam.readInvitation_invitationId a = grace.invitation.invitation_invitationId t)"
              in itext["operation_67"], itext["operation_42"][-500:])
    imod = iinv.module(ikept)
    check("Invitation: Invariant 11.1, no two records of one key, kept by every writer",
          "grace.invitation.invitation_tokenDigest a = grace.invitation.invitation_tokenDigest b -> a = b." in imod
          and "Definition invariant_11_1_kept_by_revoke_list_invitations" in imod, imod[:800])
    # While [Revoke]'s statements are owed to the rebuild (above), the proof folder still holds the token's: every
    # statement that prints is in its module byte for byte below its first line (the comment quoting the rule, whose
    # words Operation 15 changed), and the answers and frames print whole; once the proof is printed from the settled
    # page, the five modules print again whole, as before
    ifolder = [(iproof / f).read_text() for f in ("invitation_statements.v", "invitation_effect_statements.v",
                                                  "invitation_answer_statements.v", "invitation_invariant_statements.v")]
    check("Invitation: the proof folder's statements print again, [Revoke]'s owed to the rebuild",
          all(st.text.split("\n", 1)[1] in ifolder[0] for st in ist)
          and all(st.text.split("\n", 1)[1] in ifolder[1] for st in ieff)
          and ip_.module(ians, RS.ANSWER) == ifolder[2]
          and ip_.module(inots, RS.FRAME) == (iproof / "invitation_frame_statements.v").read_text(),
          "differs")

    # Favorite, the thirteenth (unit `proof: generated checks for Favorite`): the key Term pair names, [Mark]'s branch
    # where no favorite carries it (Operation 3 to 5) with Operation 7 left out, [Unmark]'s frame there (Operation 11),
    # [Look Up]'s arms and its ONLY IF (Operation 13, 14), [List]'s member list (Operation 16 to 18, 24, 25) and
    # Invariant 1.1 over the key's two fields; [Look Up]'s IF (Operation 26) and [List]'s two MUST NOT answer frames
    # (Operation 27, 28)
    fpage = ROOT / "library" / "atoms" / "favorite.idd"
    fproof = ROOT / "demos" / "todo" / "favorite" / "proof"
    fp_ = RS.Printer(fpage, pretest(fpage), fproof / "printed")
    fst, fun_ = fp_.run()
    feff, feff_un = fp_.run_effects()
    fans, fans_un = fp_.run_form(fp_.answers, fp_.answer_statement)
    fnots, fnots_un = fp_.run_form(fp_.nots, fp_.frame_statement)
    finv = RS.Invariants(fp_)
    fkept, fkept_un = finv.run({n for s in fans for n in s.owed})
    ftext = {s.name: s.text for s in fst + feff + fans + fnots}
    # Favorite Final Critique 9 wrote Operation 26 (an EXISTS condition outside the absence form) and Operation 27 and
    # 28 (a member list's MUST NOT answer); unit `tooling: the printer reads Favorite's Operation 26 to 28` states the
    # three, and every code-bearing rule of the one-call forms is stated
    check("Favorite: 8 refusals, 5 effects, 12 answers, 7 frames, 2 invariants kept",
          (len(fst), len(feff), len(fans), len(fnots), len(fkept)) == (8, 5, 12, 7, 2)
          and not fun_ + feff_un + fans_un + fnots_un,
          (len(fst), len(feff), len(fans), len(fnots), len(fkept), fun_ + feff_un + fans_un + fnots_un))
    nofav = ("~ (exists o : grace.favorite.Favorite, In o (grace.favorite_seam.read_favorites reads) /\\ "
             "grace.favorite.favorite_personReference o = personReference /\\ grace.favorite.favorite_itemReference o = "
             "itemReference) ->")
    check("Favorite: [Mark] where no favorite carries the pair, Operation 7 left out; [Unmark] writes nothing there",
          nofav in ftext["operation_3"] and "Operation 7" not in ftext["operation_3"]
          and "grace.favorite.favorite_personReference w = personReference /\\ grace.favorite.favorite_itemReference w = "
              "itemReference)." in ftext["operation_3"]
          and "grace.favorite.favorite_firstMarkedInstant w = grace.favorite_seam.read_now reads)." in ftext["operation_4"]
          and nofav in ftext["operation_11"] and "grace.favorite_seam.unmarkOutcome_writes out = nil" in ftext["operation_11"],
          ftext["operation_3"])
    check("Favorite: [Look Up] answers one of its arms, and marked only where a marked favorite carries the pair",
          '(grace.favorite_seam.lookUpOutcome_answer out = "marked"%string \\/ grace.favorite_seam.lookUpOutcome_answer '
          'out = "unmarked"%string).' in ftext["operation_13"]
          and "-> (exists o : grace.favorite.Favorite, In o (grace.favorite_seam.read_favorites reads) /\\ "
              "grace.favorite.favorite_personReference o = personReference /\\ grace.favorite.favorite_itemReference o = "
              "itemReference /\\ grace.favorite.favorite_status o = (grace.favorite.FavoriteState_Marked tt)))."
              in ftext["operation_14"], ftext["operation_14"])
    check("Favorite: [List]'s marked favorites both ways, their fields, empty lists and order",
          "exists a : grace.favorite_seam.ListFavorites, In a (grace.favorite_seam.listOutcome_answer out) /\\ "
          "grace.favorite_seam.listFavorites_itemReference a = grace.favorite.favorite_itemReference t" in ftext["operation_16"]
          and "(forall a : grace.favorite_seam.ListFavorites, In a (grace.favorite_seam.listOutcome_answer out) -> exists t"
              in ftext["operation_16"] and "not Operation 24" in ftext["operation_16"]
          and "(grace.favorite_seam.listOutcome_answer out) = nil." in ftext["operation_18"]
          and "(grace.favorite_seam.listOutcome_answer out) = nil." in ftext["operation_24"]
          and "hydra.core.lib.ordering.lt (grace.favorite_seam.listFavorites_itemReference b) "
              "(grace.favorite_seam.listFavorites_itemReference a) = false))." in ftext["operation_25"],
          ftext["operation_16"][-700:])
    # (unit `tooling: the printer reads Favorite's Operation 26 to 28`) Operation 26: marked where a marked favorite
    # carries the pair, Invariant 1.1 owed, where Operation 22 and 23 do not hold
    o26 = next(s for s in fans if s.label == "Operation 26")
    check("Favorite: [Look Up] answers marked where a marked favorite carries the pair, Invariant 1.1 owed, not 22 or 23",
          o26.owed == ["invariant_1_1"] and "    invariant_1_1 rt reads ->" in ftext["operation_26"]
          and "(* not Operation 22:" in ftext["operation_26"] and "(* not Operation 23:" in ftext["operation_26"]
          and "grace.favorite_seam.runtime_isBlank rt itemReference = false ->" in ftext["operation_26"]
          and "(exists o : grace.favorite.Favorite, In o (grace.favorite_seam.read_favorites reads) /\\ "
              "grace.favorite.favorite_personReference o = personReference /\\ grace.favorite.favorite_itemReference o = "
              "itemReference /\\ grace.favorite.favorite_status o = (grace.favorite.FavoriteState_Marked tt)) ->"
              in ftext["operation_26"]
          and 'grace.favorite_seam.lookUpOutcome_answer out = "marked"%string.' in ftext["operation_26"],
          ftext["operation_26"])
    lsame = ("grace.favorite_seam.listFavorites_itemReference a = grace.favorite.favorite_itemReference t /\\ "
             "grace.favorite_seam.listFavorites_firstMarkedInstant a = grace.favorite.favorite_firstMarkedInstant t)")
    check("Favorite: [List] answers no unmarked favorite, every one answered held, by its fields, outside unmarked",
          "(forall a : grace.favorite_seam.ListFavorites, In a (grace.favorite_seam.listOutcome_answer out) -> exists t : "
          "grace.favorite.Favorite, In t (grace.favorite_seam.read_favorites reads) /\\ grace.favorite.favorite_status t <> "
          "(grace.favorite.FavoriteState_Unmarked tt) /\\ " + lsame in ftext["operation_27"]
          and "(* every call *)" in ftext["operation_27"], ftext["operation_27"])
    check("Favorite: [List] answers no favorite of another person, every one answered held, by its fields, carrying "
          "the call's",
          "(forall a : grace.favorite_seam.ListFavorites, In a (grace.favorite_seam.listOutcome_answer out) -> exists t : "
          "grace.favorite.Favorite, In t (grace.favorite_seam.read_favorites reads) /\\ "
          "grace.favorite.favorite_personReference t = personReference /\\ " + lsame in ftext["operation_28"]
          and "(* every call *)" in ftext["operation_28"], ftext["operation_28"])
    fmod = finv.module(fkept)
    # Invariant 1.1 is printed once, in the answers' module, where Operation 26 owes it, and the invariant module reads
    # it from there (unit `tooling: the printer reads Favorite's Operation 26 to 28`)
    fans_mod = fp_.module(fans, RS.ANSWER)
    check("Favorite: Invariant 1.1, no two records of one pair, owed by Operation 26, kept by [Mark] and [Unmark]",
          "grace.favorite.favorite_personReference a = grace.favorite.favorite_personReference b -> "
          "grace.favorite.favorite_itemReference a = grace.favorite.favorite_itemReference b -> a = b." in fans_mod
          and "Definition invariant_1_1 " not in fmod
          and "Require Import favorite_answer_statements." in fmod
          and "Definition invariant_1_1_kept_by_unmark" in fmod, fmod[:800])
    check("Favorite: the proof folder's five modules print again",
          (fp_.module(fst) == (fproof / "favorite_statements.v").read_text(),
           fp_.module(feff, RS.EFFECT) == (fproof / "favorite_effect_statements.v").read_text(),
           fp_.module(fans, RS.ANSWER) == (fproof / "favorite_answer_statements.v").read_text(),
           fp_.module(fnots, RS.FRAME) == (fproof / "favorite_frame_statements.v").read_text(),
           fmod == (fproof / "favorite_invariant_statements.v").read_text()) == (True,) * 5, "differs")
    # GRACE-lang Closed vocabulary 36 (unit `tooling: an action's one answer is read from its signature`): Favorite with
    # Operation 8 and 12 (`[Mark] MUST answer ok`, `[Unmark] MUST answer ok`) cut reads each from its signature, and
    # its refusal, effect, answer and frame modules print as the proof folder's but for the two labels; with the rules
    # on the page none is read
    cut_rules = ("Operation 8: [Mark] MUST answer ok.\n", "Operation 12: [Unmark] MUST answer ok.\n")
    fpre = [r["label"] for r in pretest(fpage)["rows"]]
    check("Favorite: with Operation 8 and 12 on the page, no answer is read from a signature",
          RS.R.one_answers(RS.R.build_lexicon(fpage)) == [] and not [r for r in fpre if r.endswith(" signature 1")],
          fpre)
    (ROOT / "build").mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=ROOT / "build") as tmp:  # the grammar reads a page inside the tree; build/ is ignored
        cut = Path(tmp) / "library" / "atoms" / "favorite.idd"
        cut.parent.mkdir(parents=True)
        ctext = fpage.read_text()
        for r in cut_rules:
            ctext = ctext.replace(r, "")
        cut.write_text(ctext)
        cpre = pretest(cut)
        cp_ = RS.Printer(cut, cpre, fproof / "printed")
        cmods = (cp_.module(cp_.run()[0]), cp_.module(cp_.run_effects()[0], RS.EFFECT),
                 cp_.module(cp_.run_form(cp_.answers, cp_.answer_statement)[0], RS.ANSWER),
                 cp_.module(cp_.run_form(cp_.nots, cp_.frame_statement)[0], RS.FRAME))
        swap = {"Operation 8": "Mark signature 1", "operation_8": "mark_signature_1",
                "Operation 12": "Unmark signature 1", "operation_12": "unmark_signature_1"}
        want = []
        for f in ("favorite_statements.v", "favorite_effect_statements.v", "favorite_answer_statements.v",
                  "favorite_frame_statements.v"):
            w = (fproof / f).read_text()
            for a, b in swap.items():
                w = re.sub(rf"\b{a}\b", b, w)
            want.append(w)
        check("Favorite cut of Operation 8 and 12: Mark and Unmark answer ok from their signatures, stated the same "
              "but for the two labels",
              [r["label"] for r in cpre["rows"] if r["label"].endswith(" signature 1")] == ["Mark signature 1",
                                                                                         "Unmark signature 1"]
              and tuple(want) == cmods and "Definition mark_signature_1 " in cmods[2],
              [i for i, (a, b) in enumerate(zip(want, cmods)) if a != b])

    # Due Date, the fourteenth (unit `proof: generated checks for Due Date`): the key of one field (Identity 1), its
    # absence (Operation 5, 10, 14) and its found record (6, 7, 13), [Set]'s record of the call's key and due day under
    # the absence (5), [Clear]'s take out of the record carrying the key (9), [Read]'s found answer where Operation 15 does
    # not hold (13), and the date range read by the generated membership (Operation 3, Invariant 3.1)
    dpage = ROOT / "library" / "atoms" / "due-date.idd"
    dproof = ROOT / "demos" / "todo" / "due-date" / "proof"
    dp_ = RS.Printer(dpage, pretest(dpage), dproof / "printed")
    dst, dun = dp_.run()
    deff, deff_un = dp_.run_effects()
    dans, dans_un = dp_.run_form(dp_.answers, dp_.answer_statement)
    dnots, dnots_un = dp_.run_form(dp_.nots, dp_.frame_statement)
    dinv = RS.Invariants(dp_)
    dkept, dkept_un = dinv.run({n for s in dans for n in s.owed})
    dtext = {s.name: s.text for s in dst + deff + dans + dnots}
    check("Due Date: 4 refusals, 3 effects, 6 answers, 3 frames, 4 invariants kept, Invariant 2.1 alone unstated",
          (len(dst), len(deff), len(dans), len(dnots), len(dkept)) == (4, 3, 6, 3, 4)
          and not dun + deff_un + dans_un + dnots_un and [u["label"] for u in dkept_un] == ["Invariant 2.1"],
          f"{(len(dst), len(deff), len(dans), len(dnots), len(dkept))} {dkept_un}")
    nodue = ("(exists o : grace.due_date.DueDate, In o (grace.due_date_seam.read_dueDates reads) /\\ "
             "grace.due_date.dueDate_itemReference o = itemReference)")
    check("Due Date: [Set] where no due date carries the item reference records one of the call's two values",
          f"~ {nodue} ->" in dtext["operation_5"]
          and "grace.due_date.dueDate_itemReference w = itemReference /\\ grace.due_date.dueDate_dueDay w = dueDay)."
              in dtext["operation_5"], dtext["operation_5"])
    check("Due Date: [Clear] takes out the due date it addresses, where one carries the item reference",
          f"    {nodue} ->" in dtext["operation_9"]
          and "In (grace.due_date_seam.Write_TakeOut dueDate) (grace.due_date_seam.clearOutcome_writes out)."
              in dtext["operation_9"] and f"~ {nodue} ->" in dtext["operation_10"], dtext["operation_9"])
    check("Due Date: [Read] answers found, the addressed due date's due day, where Operation 15 does not hold",
          "(* not Operation 15:" in dtext["operation_13"]
          and "grace.due_date_seam.runtime_isMalformed rt itemReference = false ->" in dtext["operation_13"]
          and "grace.due_date.dueDate_itemReference dueDate = itemReference ->" in dtext["operation_13"]
          and "(grace.due_date_seam.ReadAnswer_Found (grace.due_date_seam.Build_ReadFound (grace.due_date.dueDate_dueDay "
              "dueDate)))." in dtext["operation_13"], dtext["operation_13"])
    inr = "grace.due_date_service.inDateRange (grace.due_date_seam.runtime_readDate rt dueDay)"
    check("Due Date: the date range by the generated membership of the due day the runtime reads, refused and kept",
          f"(grace.due_date_seam.runtime_isBlank rt dueDay = true \\/ {inr} = false) ->" in dtext["operation_3"]
          and f"    {inr} = true ->" in dtext["operation_6"], dtext["operation_3"])
    dmod = dinv.module(dkept)
    check("Due Date: Invariant 3.1, every due date's due day in the date range, kept by [Set] and [Clear]",
          "-> grace.due_date_service.inDateRange (grace.due_date_seam.runtime_readDate rt (grace.due_date.dueDate_dueDay "
          "t)) = true." in dmod and "Definition invariant_3_1_kept_by_set" in dmod
          and "Definition invariant_3_1_kept_by_clear" in dmod, dmod[:800])
    check("Due Date: the proof folder's five modules print again",
          (dp_.module(dst) == (dproof / "due_date_statements.v").read_text(),
           dp_.module(deff, RS.EFFECT) == (dproof / "due_date_effect_statements.v").read_text(),
           dp_.module(dans, RS.ANSWER) == (dproof / "due_date_answer_statements.v").read_text(),
           dp_.module(dnots, RS.FRAME) == (dproof / "due_date_frame_statements.v").read_text(),
           dmod == (dproof / "due_date_invariant_statements.v").read_text()) == (True,) * 5, "differs")

    # Deletion Record, the fifteenth (unit `proof: generated checks for Deletion Record`). The lowering first, gated to its
    # page's words: the key values a list of the page's KeyValue pairs, each pair's word and value tested on its own
    # (Operation 28 to 30), two sharing a word and the count of them (31, 32), the list's own malformed test (33), the
    # continuation key's blank test of its own type (26) and the listing read off Term matching deletion record's wording
    # since Final Critique 9 (15)
    rpage = ROOT / "library" / "atoms" / "deletion-record.idd"
    rproof = ROOT / "demos" / "todo" / "deletion-record" / "proof"
    with tempfile.TemporaryDirectory() as td:
        for tool in ("lower_types.py", "lower_actions.py"):
            subprocess.run([sys.executable, str(HERE / tool), str(rpage), td], capture_output=True, text=True, check=True)
        rtypes = (Path(td) / "grace" / "deletion_record.json").read_text()
        rseam = (Path(td) / "grace" / "deletion_record_seam.json").read_text()
        rsvc = (Path(td) / "grace" / "deletion_record_service.json").read_text()
    check("Deletion Record's lowering: the key values a list of KeyValue pairs, its own malformed and blank tests",
          '"name": "grace.deletion_record.KeyValue"' in rtypes
          and '"list": {\n' in rtypes and '"variable": "grace.deletion_record.KeyValue"' in rtypes
          and '"name": "isMalformedKeyValues"' in rseam and '"name": "isBlankContinuationKey"' in rseam
          and '"name": "keyValueCap"' in rseam, rseam[:300])
    check("Deletion Record's lowering: each pair's part, two sharing a word, the count, and the listing",
          rsvc.count('"hydra.core.lib.lists.find"') >= 8 and '"hydra.core.lib.lists.length"' in rsvc
          and '"grace.deletion_record.KeyValue"' in rsvc
          and '"grace.deletion_record_service.listDestroyed"' in rsvc, rsvc[:300])
    rp_ = RS.Printer(rpage, pretest(rpage), rproof / "printed")
    rst, run_ = rp_.run()
    reff, reff_un = rp_.run_effects()
    rans, rans_un = rp_.run_form(rp_.answers, rp_.answer_statement)
    rnots, rnots_un = rp_.run_form(rp_.nots, rp_.frame_statement)
    rinv = RS.Invariants(rp_)
    rkept, rkept_un = rinv.run({n for s in rans for n in s.owed})
    rtext = {s.name: s.text for s in rst + reff + rans + rnots}
    check("Deletion Record: 18 refusals, 2 effects, 5 answers, 4 frames, 4 invariants kept; Operation 10 and 11 unstated",
          (len(rst), len(reff), len(rans), len(rnots), len(rkept)) == (18, 2, 5, 4, 4)
          and sorted(u["label"] for u in run_ + reff_un + rans_un + rnots_un) == ["Operation 10", "Operation 11"],
          f"{(len(rst), len(reff), len(rans), len(rnots), len(rkept))} {run_ + rnots_un}")
    pairkey = ("(exists o : grace.deletion_record.DeletionRecord, In o (grace.deletion_record_seam.read_deletionRecords "
               "reads) /\\ grace.deletion_record.deletionRecord_destroyedPattern o = destroyedPattern /\\ "
               "grace.deletion_record.deletionRecord_destroyedId o = destroyedId)")
    check("Deletion Record: the key's two fields, its absence before every invalid-request (Execution Contract Refusal 1)",
          f"    {pairkey} ->" in rtext["operation_4"] and f"~ {pairkey} ->" in rtext["operation_7"], rtext["operation_4"])
    check("Deletion Record: a pair's word tested on its own, two pairs sharing a word, the count of them",
          "(exists p : grace.deletion_record.KeyValue, In p keyValues /\\ grace.deletion_record_seam.runtime_isBlank rt "
          "(grace.deletion_record.keyValue_keyWord p) = true)" in rtext["operation_29"]
          and "String.eqb (grace.deletion_record.keyValue_keyWord q) (grace.deletion_record.keyValue_keyWord p)) keyValues)) "
              "> 1)%Z)" in rtext["operation_31"]
          and "(Z.of_nat (List.length keyValues) > (grace.deletion_record_seam.runtime_keyValueCap rt))%Z" in rtext["operation_32"],
          rtext["operation_29"])
    check("Deletion Record: [Record Destruction] records one carrying each of the call's six inputs",
          "grace.deletion_record.deletionRecord_actorRef w = actorRef /\\ grace.deletion_record.deletionRecord_keyValues "
          "w = keyValues)." in rtext["operation_1"], rtext["operation_1"])
    check("Deletion Record: [Read Deletion Record] answers the record the call addresses",
          "(grace.deletion_record_seam.ReadDeletionRecordAnswer_DeletionRecord deletionRecord)." in rtext["operation_12"]
          and "grace.deletion_record.deletionRecord_destroyedId deletionRecord = destroyedId ->" in rtext["operation_12"],
          rtext["operation_12"])
    check("Deletion Record: the listing's page, its order, and only matching records answered",
          "(Z.of_nat (List.length (grace.deletion_record_seam.listDestroyedOutcome_answer out)) <= "
          "(grace.deletion_record_seam.runtime_pageSize rt))%Z" in rtext["operation_15"]
          and "grace.deletion_record_seam.runtime_listingKeyAfter rt continuationKey" in rtext["operation_15"]
          and "Forall (fun b : grace.deletion_record.DeletionRecord => ~ (hydra.core.lib.ordering.lt" in rtext["operation_16"]
          and "In t (grace.deletion_record_seam.read_deletionRecords reads) /\\ " in rtext["operation_24"]
          and "runtime_isMalformedInstant rt windowStart = false" in rtext["operation_15"], rtext["operation_16"])
    rmod = rinv.module(rkept)
    check("Deletion Record: Invariant 2.1 over the key's two fields, 4.1 by the recognized kinds, 4.2 and 4.3 not blank",
          "Definition invariant_2_1 " in rmod and "runtime_inRecognizedKinds rt (grace.deletion_record.deletionRecord_"
          "authorityKind t) = true" in rmod and "runtime_isBlank rt (grace.deletion_record.deletionRecord_actorRef t) = "
          "false" in rmod, rmod[:600])
    check("Deletion Record: the proof folder's five modules print again",
          (rp_.module(rst) == (rproof / "deletion_record_statements.v").read_text(),
           rp_.module(reff, RS.EFFECT) == (rproof / "deletion_record_effect_statements.v").read_text(),
           rp_.module(rans, RS.ANSWER) == (rproof / "deletion_record_answer_statements.v").read_text(),
           rp_.module(rnots, RS.FRAME) == (rproof / "deletion_record_frame_statements.v").read_text(),
           rmod == (rproof / "deletion_record_invariant_statements.v").read_text()) == (True,) * 5, "differs")

    print(f"{len(problems)} problem(s)")
    for p in problems:
        print("  " + p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
