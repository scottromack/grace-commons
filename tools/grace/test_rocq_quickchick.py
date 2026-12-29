#!/usr/bin/env python3
"""Tests for tools/grace/rocq_quickchick.py, which makes each generated statement a QuickChick test (unit `proof:
QuickChick hunts broken cases in Task's generated statements`): on Task's five statement modules, every statement
read; the binders a statement pins take their range (the addressed record's split, an answer read out, a member, an
equation), the others are generated, the runtime through the harness's spec; a record no hypothesis pins ranges over
the read's records; a host law is recorded and not decided; the invariants become boolean predicates; and a
construct the reading does not decide is reported unstated, never guessed. QuickChick itself is not needed here:
demos/todo/task/proof/quickchick/run.sh compiles and runs what this writes. Credential's Read, which carries a
function, is built from its fields (unit `proof: generated checks for Credential`).

    python3 tools/grace/test_rocq_quickchick.py
"""
from __future__ import annotations

import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import rocq_quickchick as RQ  # noqa: E402

PROOF = ROOT / "demos" / "todo" / "task" / "proof"


def main() -> int:
    problems: list[str] = []

    def check(name: str, ok: bool, got) -> None:
        if not ok:
            problems.append(f"{name}: {str(got)[:400]}")

    statements, preds, decls, built = RQ.build("task", PROOF, PROOF / "printed")
    by = {s.name: s for s in statements}
    check("Task: every statement of the five modules is read, none left unstated",
          statements and all(s.test for s in statements), [(s.name, s.why) for s in statements if not s.test])
    check("the five modules each give statements",
          {s.module for s in statements} == {f"task_{f}" for f in RQ.FORMS}, {s.module for s in statements})

    s = by["operation_7_found"]
    check("the addressed record is pinned by every split of the read's tasks, its key by the equation",
          s.generated == ["rt", "reads", "newDescription", "newNote"] and set(s.pinned) == {"before", "task", "after", "taskId"}
          and "qc_splits (grace.task_seam.read_tasks reads)" in s.test, (s.generated, s.pinned))
    check("the runtime is drawn through the harness's spec, not derived",
          "forAllShrink qc_gen_runtime shrink (fun rt_spec : qc_runtime_spec => let rt := qc_runtime rt_spec in" in s.test,
          s.test[:200])
    check("a case no pinned binding meets is a discard; else every binding that meets the hypotheses meets the rule",
          "then Some (List.forallb" in s.test and "else None" in s.test, s.test[-300:])

    s = by["operation_4"]
    check("a member is pinned by In, and a key equal to one of its fields by the equation",
          "that" in s.pinned and "listId" in s.pinned and "that" not in s.generated, (s.generated, s.pinned))

    s = by["operation_46"]
    check("a record no hypothesis pins ranges over the read's records of its type",
          s.pinned == ["t"] and "(grace.task_seam.read_tasks reads)" in s.test, (s.pinned, s.test[:300]))

    s = by["identity_5_kept_by_add"]
    check("an answer read out of the call (= inr out) is pinned by a match, and the invariant called as a boolean",
          "out" in s.pinned and "match grace.task_service.add rt reads listId description note with inr out" in s.test
          and "identity_5_b rt" in s.test, s.test[:400])
    check("the invariants are made boolean predicates",
          all(any(p.startswith(f"Definition {n}_b ") for p in preds)
              for n in ("identity_5", "invariant_6_1", "invariant_7_1", "invariant_7_2", "invariant_7_3")),
          [p[:60] for p in preds])

    s = by["operation_28"]
    check("a host law the statement takes is recorded and not decided", s.laws == ["blank_not_malformed"], s.laws)

    s = by["operation_53"]
    check("exists with no type annotation ranges over the members it names",
          "List.existsb (fun e =>" in s.test, s.test[-600:])

    check("every type the printed modules declare is derived but the runtime",
          "grace.task.Task" in decls and "grace.task_seam.Read" in decls and not any(d.endswith(".Runtime") for d in decls),
          decls)

    # a construct the reading does not decide stops the statement, with why
    with tempfile.TemporaryDirectory() as d:
        dd = Path(d)
        for f in RQ.FORMS:
            (dd / f"task_{f}.v").write_text("")
        (dd / "task_statements.v").write_text(
            "(* Rule 1: a rule. *)\nDefinition rule_1 : Prop :=\n"
            "  forall (rt : grace.task_seam.Runtime) (n : nat),\n    some_unknown_prop n ->\n    n = n.\n\n"
            "(* Rule 2: a rule. *)\nDefinition rule_2 : Prop :=\n"
            "  forall (rt : grace.task_seam.Runtime) (l : list nat),\n    forall k : nat, k = k.\n\n")
        st, _, _, _ = RQ.build("task", dd, PROOF / "printed")
        why = {x.name: x.why for x in st}
        check("an unknown proposition is reported unstated", "does not decide" in why.get("rule_1", ""), why)
        check("a binder with no range inside a proposition is reported unstated", "no range for k" in why.get("rule_2", ""), why)

    # NoDup, StronglySorted and an iff over two lists, read from a small module
    with tempfile.TemporaryDirectory() as d:
        dd = Path(d)
        for f in RQ.FORMS:
            (dd / f"task_{f}.v").write_text("")
        (dd / "task_statements.v").write_text(
            "(* Rule 3: a rule. *)\nDefinition rule_3 : Prop :=\n"
            "  forall (rt : grace.task_seam.Runtime) (l : list nat),\n    NoDup l.\n\n"
            "(* Rule 4: a rule. *)\nDefinition rule_4 : Prop :=\n"
            "  forall (rt : grace.task_seam.Runtime) (l m : list nat),\n"
            "    StronglySorted (fun a b : Z => (a < b)%Z) l.\n\n"
            "(* Rule 5: a rule. *)\nDefinition rule_5 : Prop :=\n"
            "  forall (rt : grace.task_seam.Runtime) (l m : list nat),\n"
            "    forall k : nat, In k l <-> In k m /\\ k = k.\n\n"
            "(* Rule 6: a rule. *)\nDefinition rule_6 : Prop :=\n"
            "  forall (rt : grace.task_seam.Runtime) (l : list nat),\n"
            "    forall k : nat, k = k <-> k = k.\n\n")
        st, _, _, _ = RQ.build("task", dd, PROOF / "printed")
        by3 = {x.name: x for x in st}
        check("NoDup l is read as qc_nodup l", "(qc_nodup l)" in by3["rule_3"].test, (by3["rule_3"].test, by3["rule_3"].why))
        check("StronglySorted (fun a b => P) l is read as qc_strongly_sorted",
              "qc_strongly_sorted (fun a b : Z =>" in by3["rule_4"].test, (by3["rule_4"].test, by3["rule_4"].why))
        check("forall x, In x l <-> In x m /\\ P ranges x over l ++ m",
              "Bool.eqb (qc_mem (k) l)" in by3["rule_5"].test and "(l ++ m)" in by3["rule_5"].test,
              (by3["rule_5"].test, by3["rule_5"].why))
        check("an iff whose side holds no In of the binder is reported unstated: no range for k",
              not by3["rule_6"].test and "no range for k" in by3["rule_6"].why, by3["rule_6"].why)

    # the module text: the derivations, the suite
    text = RQ.module_text("task", statements, preds, decls)
    check("the module derives a generator and a printer for Task and lists every test in qc_suite",
          "QCDerive (Arbitrary, Show) for grace.task.Task." in text and text.count('%string, qc_') == len(statements), text[:200])

    # the parser's precedence: -> below \/ below /\ below ~, and a binder's body runs to the end
    p = RQ.parse("a = b -> ~ c = d /\\ e = f \\/ g = h")
    check("-> is read below \\/, \\/ below /\\", p.kind == "imp" and p.parts[1].kind == "or"
          and p.parts[1].parts[0].kind == "and" and p.parts[1].parts[0].parts[0].kind == "not", p)
    p = RQ.parse("x = y /\\ exists o : T, In o l /\\ o = z")
    check("an exists runs to the end of what holds it", p.kind == "and" and p.parts[1].kind == "exists", p)
    check("=> and <= are not read as =",
          RQ.top_split("f (fun w => w) = g", "=") == ("f (fun w => w)", "g")
          and RQ.cmp_leaf("(Z.of_nat (String.length d) <= (c rt))%Z") == "(Z.leb (Z.of_nat (String.length d)) ((c rt)))",
          RQ.top_split("f (fun w => w) = g", "="))

    # unit `proof: generated checks for Event Log`: an equality in Z's scope (Operation 6, data is empty), and two
    # printed modules declaring one name (Event Log's Event, the record and the journal's event)
    check("= and <> in Z's scope are Z.eqb",
          RQ.cmp_leaf("(f rt data = 0)%Z") == "(Z.eqb (f rt data) (0))"
          and RQ.cmp_leaf("(a <> b)%Z") == "(negb (Z.eqb (a) (b)))"
          and RQ.cmp_leaf("(a <= b)%Z") == "(Z.leb (a) (b))",
          (RQ.cmp_leaf("(f rt data = 0)%Z"), RQ.cmp_leaf("(a <> b)%Z")))
    decls2 = ["grace.event_log.Event", "grace.event_log.EventLogStream", "grace.event_log_seam.Event"]
    check("a name two printed modules declare takes its module's last word",
          [RQ.instance_name(d, decls2) for d in decls2] == ["log_Event", "EventLogStream", "seam_Event"],
          [RQ.instance_name(d, decls2) for d in decls2])

    text2 = RQ.module_text("event-log", [], [], decls2)
    check("where two modules declare one name, each module's derivations follow an Import of it",
          text2.index("Import grace.event_log.") < text2.index("QCDerive (Arbitrary, Show) for grace.event_log.Event.")
          < text2.index("Import grace.event_log_seam.") < text2.index("QCDerive (Arbitrary, Show) for grace.event_log_seam.Event.")
          and "Import grace.task.   (*" not in text and not built, text2[:300])
    EL = PROOF.parents[1] / "event-log" / "proof"
    el_st, _, el_decls, el_built = RQ.build("event-log", EL, EL / "printed")
    el_text = RQ.module_text("event-log", el_st, [], el_decls, el_built)
    check("Event Log's journal event, which carries the record of the same name, is built from its constructor",
          list(el_built) == ["grace.event_log_seam.Event"]
          and "QCDerive (Arbitrary, Show) for grace.event_log_seam.Event." not in el_text
          and "bindGen (@arbitrary grace.event_log.Event _) (fun a1 => returnGen (grace.event_log_seam.Build_Event a0 a1))" in el_text,
          list(el_built))
    check("every statement of Event Log is made a test, each not named with why", el_st and all(x.test for x in el_st),
          [(x.name, x.why) for x in el_st if not x.test])
    el_by = {x.name: x for x in el_st}
    # Invariants 5.1, 5.2 and 5.4 (Event Log): the ids of a read listed once (NoDup), the answer's numbers rising (StronglySorted),
    # and the answer the events of the stream the query keeps (an iff over two lists)
    t = el_by["invariant_5_1_5_2_and_5_4"].test
    check("NoDup is decided by qc_nodup, StronglySorted by qc_strongly_sorted, the iff by Bool.eqb over both lists",
          "event_ids_listed_once_b rt reads" in t and "qc_strongly_sorted" in t and "Bool.eqb (qc_mem" in t,
          t[:600])
    check("a statement over any build of read is tested of the printed read",
          "grace.event_log_service.read rt reads query" in t and " read rt" not in t.replace("service.read rt", ""), t[:600])
    check("the helpers the module text defines for NoDup and StronglySorted",
          "Fixpoint qc_nodup" in el_text and "Fixpoint qc_strongly_sorted" in el_text, el_text[:200])
    # Invariant 4.2 : the next number is a row's (a split of the read's streams) or one (no row names the stream)
    check("a disjunction of an exists over a split of a list and a plain equation is decided",
          all(x.test for n, x in el_by.items() if n.startswith("invariant_4_2")),
          [(n, x.why) for n, x in el_by.items() if n.startswith("invariant_4_2") and not x.test])


    # Credential's Read carries the check function, a function from a verifier to its answer (unit `proof: generated
    # checks for Credential`): built from its fields, the function as a table of answers, and no equality decided
    CR = PROOF.parents[1] / "credential" / "proof"
    cr_st, _, cr_decls, cr_built = RQ.build("credential", CR, CR / "printed")
    cr_text = RQ.module_text("credential", cr_st, [], cr_decls, cr_built)
    check("Credential's Read, which carries a function, is built from its fields; no equality of it is decided",
          list(cr_built) == ["grace.credential_seam.Read"]
          and "#[global] Instance qc_gen_Read : Gen grace.credential_seam.Read" in cr_text
          and "match List.find (fun p_ => qc_eqb (fst p_) k_) a5_t with Some p_ => snd p_ | None => a5_d end" in cr_text
          and "qc_dec_Read :" not in cr_text and "QCDerive (Arbitrary, Show) for grace.credential_seam.Read." not in cr_text,
          list(cr_built))
    check("every statement of Credential is made a test, each not named with why", cr_st and all(x.test for x in cr_st),
          [(x.name, x.why) for x in cr_st if not x.test])

    print(f"{len(problems)} problem(s)")
    for p in problems:
        print("  " + p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
