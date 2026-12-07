#!/usr/bin/env python3
"""Task's buggy twins, each planted in the code Hydra printed (unit `proof: QuickChick hunts broken cases in Task's
generated statements`). library/atoms/models holds 29 twins of the old models, task-buggy-*.als (18, Alloy) and
task-buggy-*.tla (11, TLA+, each with its TLC .cfg): each one planted fault the models were shown to catch, named in
its header (INJECTED DEFECT, BREAKS). Here each fault is planted in a copy of printed/grace/task_service.v, the one
module the statements are about, as the smallest edit that does what the header says; one twin at a time, never in
the proof folder.

    python3 plants.py list
    python3 plants.py plant <twin> <task_service.v in> <task_service.v out>

An edit names the action's Definition it lands in and text that occurs exactly once there; a plant whose text is not
found stops. A twin whose fault the printed code already does (the page moved since the twin was written) is listed
with no edits and why.
"""
from __future__ import annotations

import re
import sys

NOW = "((fun r_ => (read_now) (r_)) (reads))"
SOME_NOW = f"((Some) {NOW})"
ALLOC = "((fun r_ => (read_allocatedTaskId) (r_)) (reads))"
NORM_D = "(((fun r_ => (runtime_normalize) (r_)) (rt)) (normalizedDescription))"
NORM_T = "(((fun r_ => (runtime_normalize) (r_)) (rt)) ((fun r_ => (task_description) (r_)) (t)))"
DONE_GUARD = ("((hydra.core.lib.logic.ifElse) (((hydra.core.lib.equality.equal) ((fun r_ => (task_state) (r_)) (task)))"
              " ((grace.task.TaskState_Done) (tt))))")
COMPLETE_TAIL = ("((fun r_ => (task_removedAt) (r_)) (task)) ((fun r_ => (task_taskId) (r_)) (task)) "
                 "((fun r_ => (task_listId) (r_)) (task)) ((grace.task.TaskState_Done) (tt))")
EDIT_TAIL = ("((fun r_ => (task_removedAt) (r_)) (task)) ((fun r_ => (task_taskId) (r_)) (task)) "
             "((fun r_ => (task_listId) (r_)) (task)) ((fun r_ => (task_state) (r_)) (task)) in (inr) "
             "((grace.task_seam.Build_EditOutcome) (\"ok\"%string) ((cons) ((grace.task_seam.Write_Record) (changedTask))")
APPEND_COMPLETE = ("((cons) ((grace.task_seam.Write_Append) ((grace.task_seam.Build_Event) (\"Complete\"%string) "
                   "(changedTask))) (nil))")
EDIT_CHANGED = re.compile(r"let changedTask := \(grace\.task\.Build_Task\) \(normalizedNewDescription\) (.*) in \(inr\) "
                          r"\(\(grace\.task_seam\.Build_EditOutcome\)", re.S)

# twin: (what the header says, how it is planted, [(action, old, new)])
PLANTS: dict[str, tuple[str, str, list]] = {
    "add-blank-unguarded": (
        "[Add] skips Description 4: it records a description blank once normalized",
        "Add's blank test on the normalized description reads false",
        [("add", "(((fun r_ => (runtime_isBlank) (r_)) (rt)) (normalizedDescription))", "(false)")]),
    "add-cap-on-normalized": (
        "[Add] measures the description cap on the normalized text (Description 5)",
        "Add's cap test measures the normalized description",
        [("add", "(hydra.core.lib.strings.length) (description)",
          "(hydra.core.lib.strings.length) (((fun r_ => (runtime_normalize) (r_)) (rt)) (description))")]),
    "add-compares-raw": (
        "[Add] compares the description as the call carries it, not its normalized form (Description 7)",
        "Add's duplicate search compares the description as the call carries it",
        [("add", f"((hydra.core.lib.equality.equal) {NORM_D})", "((hydra.core.lib.equality.equal) (description))")]),
    "add-duplicate-unguarded": (
        "[Add] skips Operation 4: it records a duplicate of a task in the active set",
        "Add's duplicate search finds nothing",
        [("add", "(((match_) (matchedTask))", "(((match_) (@None grace.task.Task))")]),
    # Brought up to date in `proof: generated checks for List`. The twin's fault is the active set read with the
    # wrong task states: written when Term active set read "pending and done", it left the done tasks out. The page's
    # Term active set now reads pending only (what the twin did), so the same fault against today's page is the
    # converse: the done tasks kept in. The .als file stays as written, a twin of task.als, whose Invariant 6.1 still
    # reads pending and done (its redraw deferred to Rocq in Task's Ledger, 2026-11-29).
    "add-pending-only": (
        "[Add] looks for a duplicate in an active set read with the wrong task states (Term active set: pending only "
        "since 2026-11-29; the twin, written against pending and done, left the done tasks out)",
        "Add's duplicate search keeps the done tasks in the active set (pending and done, the twin's own page)",
        [("add", "(((hydra.core.lib.equality.equal) ((fun r_ => (task_state) (r_)) (r))) "
                 "((grace.task.TaskState_Pending) (tt)))", "(true)")]),
    "add-reuses-deleted-id": (
        "[Add] names a task by its description (Identity 6): a text a task carried before gets that task's id back",
        "Add takes the id of the first task the read holds carrying the normalized description, removed or not",
        [("add", ALLOC, "(match List.find (fun t => String.eqb (task_description t) normalizedDescription) "
                        "(read_tasks reads) with Some t => task_taskId t | None => read_allocatedTaskId reads end)")]),
    "add-stamps-caller-instant": (
        "[Add] stamps the addition instant from an instant the business caller sent (State 5)",
        "Add stamps the addition instant from the note the call carries, a value the caller sent",
        [("add", NOW, "(note)")]),
    "add-stores-raw": (
        "[Add] records the description as the call carries it, not normalized (Operation 1, Description 1, 2)",
        "Add's new task carries the description as the call carries it",
        [("add", "(grace.task.Build_Task) (normalizedDescription)", "(grace.task.Build_Task) (description)")]),
    "add-takes-caller-id": (
        "[Add] records the id the business caller sent instead of the one the seam allocates (Identity 4)",
        "Add's new task carries the note the call carries as its id, a value the caller sent",
        [("add", ALLOC, "(note)")]),
    "complete-adds-done": (
        "[Complete] stands the task in done beside pending, instead of moving it out of pending (Operation 17)",
        "Complete writes the task done and writes it again as it found it, pending",
        [("complete", APPEND_COMPLETE, f"((cons) ((grace.task_seam.Write_Record) (task)) {APPEND_COMPLETE})")]),
    "complete-stamps-caller-instant": (
        "[Complete] stamps the completion instant from an instant the business caller sent (State 7)",
        "Complete stamps the completion instant from the completer the call carries",
        [("complete", SOME_NOW, "((Some) (completer))")]),
    "complete-unstamped": (
        "[Complete] stands the task in done without stamping the completion instant (State 7)",
        "Complete's task carries no completion instant",
        [("complete", SOME_NOW, "(None)")]),
    "edit-blank-unguarded": (
        "[Edit] skips Operation 32: it writes a new description blank once normalized",
        "Edit's blank test on the normalized new description reads false",
        [("edit", "(((fun r_ => (runtime_isBlank) (r_)) (rt)) (normalizedNewDescription))", "(false)")]),
    "edit-cap-unchecked": (
        "[Edit] skips Operation 33: it writes a new description over the description cap",
        "Edit's cap test reads false",
        [("edit", "(((hydra.core.lib.ordering.gt) ((hydra.core.lib.strings.length) (newDescription))) "
                  "((fun r_ => (runtime_descriptionCap) (r_)) (rt)))", "(false)")]),
    "edit-done-unguarded": (
        "[Edit] skips Operation 8: it edits a done task instead of answering not-editable",
        "Edit's done test reads false",
        [("edit", DONE_GUARD, "((hydra.core.lib.logic.ifElse) (false))")]),
    "edit-duplicate-unguarded": (
        "[Edit] skips Operation 9: it writes a new description another task in the active set carries",
        "Edit's duplicate test reads false",
        [("edit", "(((hydra.core.lib.logic.and) (((hydra.core.lib.equality.equal) ((fun r_ => (task_state) (r_)) (task))) "
                  "((grace.task.TaskState_Pending) (tt)))) ((hydra.core.lib.optionals.isGiven) (matchedTask)))", "(false)")]),
    "edit-fields-dropped": (
        "[Edit] writes a patch, the description and the last edit instant, as the whole record, dropping the id, "
        "the state and the instants it found",
        "Edit's changed task carries the normalized new description and the last edit instant and nothing it found: "
        "no note, no instants, a blank id and list id, the state pending",
        "EDIT_CHANGED"),
    "edit-stamps-caller-instant": (
        "[Edit] stamps the last edit instant from an instant the business caller sent (State 6)",
        "Edit stamps the last edit instant from the new note the call carries",
        [("edit", SOME_NOW, "((Some) (newNote))")]),
    "add-case-folded": (
        "[Add] compares texts ignoring case (Description 6): Milk is refused because the list holds milk",
        "Add's duplicate search compares both sides lower-cased (Hydra's toLower)",
        [("add", f"((hydra.core.lib.equality.equal) {NORM_D})",
          f"((hydra.core.lib.equality.equal) ((hydra.core.lib.strings.toLower) {NORM_D}))"),
         ("add", NORM_T, f"((hydra.core.lib.strings.toLower) {NORM_T})")]),
    "add-remembers-deleted": (
        "[Add] compares against every task ever recorded, the deleted ones included (Re-adding 1, Non-goal 4)",
        "Add's duplicate search keeps removed tasks",
        [("add", "((hydra.core.lib.logic.not) ((hydra.core.lib.optionals.isGiven) ((fun r_ => (task_removedAt) (r_)) (r))))",
          "(true)")]),
    "add-reuses-freed-id": (
        "[Add] allocates the lowest id no task in the list carries, so a deleted task's id comes back (Identity 5)",
        "Add takes the id of a removed task of the list when the read holds one",
        [("add", ALLOC, "(match List.find (fun t => andb (hydra.core.lib.optionals.isGiven (task_removedAt t)) "
                        "(String.eqb (task_listId t) listId)) (read_tasks reads) with Some t => task_taskId t "
                        "| None => read_allocatedTaskId reads end)")]),
    "complete-leaves-pending": (
        "[Complete] answers ok and stamps the completion instant but leaves the task standing in pending (Operation 17)",
        "Complete's task keeps the state it found",
        [("complete", COMPLETE_TAIL, COMPLETE_TAIL.replace("((grace.task.TaskState_Done) (tt))",
                                                           "((fun r_ => (task_state) (r_)) (task))"))]),
    "complete-renumbers": (
        "[Complete] writes the done task under a fresh id (Invariant 8.2)",
        "Complete's task carries the allocated id",
        [("complete", COMPLETE_TAIL, COMPLETE_TAIL.replace("((fun r_ => (task_taskId) (r_)) (task))", ALLOC))]),
    "complete-toggles": (
        "[Complete] of a done task stands it back in pending, as a checkbox would (State 9)",
        "Complete's not-pending test reads false, and a done task goes back to pending",
        [("complete", DONE_GUARD, "((hydra.core.lib.logic.ifElse) (false))"),
         ("complete", COMPLETE_TAIL, COMPLETE_TAIL.replace(
             "((grace.task.TaskState_Done) (tt))",
             "(match task_state task with grace.task.TaskState_Done _ => grace.task.TaskState_Pending tt "
             "| _ => grace.task.TaskState_Done tt end)"))]),
    "delete-done-keeps": (
        "[Delete] of a done task answers ok but keeps it in the list (Operation 20)",
        "Delete stamps no removal instant on a done task",
        [("delete", SOME_NOW, "(match task_state task with grace.task.TaskState_Done _ => task_removedAt task "
                              "| _ => Some (read_now reads) end)")]),
    "edit-always-stamps": (
        "[Edit] resubmitting the task's own text stamps the last edit instant (Operation 12)",
        "Edit's kept task carries the last edit instant now",
        [("edit", "((fun r_ => (task_addedAt) (r_)) (task)) ((fun r_ => (task_lastEditedAt) (r_)) (task))",
          f"((fun r_ => (task_addedAt) (r_)) (task)) {SOME_NOW}")]),
    "edit-renumbers": (
        "[Edit] writes the edited task under a fresh id (Invariant 8.3)",
        "Edit's changed task carries the allocated id",
        [("edit", EDIT_TAIL, EDIT_TAIL.replace("((fun r_ => (task_taskId) (r_)) (task))", ALLOC, 1))]),
    "edit-restamps-addition": (
        "[Edit] stamps the addition instant afresh along with the last edit instant (Invariant 5.2)",
        "Edit's changed task carries the addition instant now",
        [("edit", f"((fun r_ => (task_addedAt) (r_)) (task)) {SOME_NOW}", f"{NOW} {SOME_NOW}")]),
    "read-sweeps-done": (
        "[Read] takes the done tasks out of the list as it answers (Operation 30)",
        "Read writes a take out for every done task of the list",
        [("read", "(nil))).", "(List.map (fun t => grace.task_seam.Write_TakeOut (task_taskId t)) (List.filter "
                              "(fun t => andb (String.eqb (task_listId t) listId) (match task_state t with "
                              "grace.task.TaskState_Done _ => true | _ => false end)) (read_tasks reads))))).")]),
}

TLA = {"add-case-folded", "add-remembers-deleted", "add-reuses-freed-id", "complete-leaves-pending", "complete-renumbers",
       "complete-toggles", "delete-done-keeps", "edit-always-stamps", "edit-renumbers", "edit-restamps-addition",
       "read-sweeps-done"}


def plant(twin: str, text: str) -> str:
    _, _, edits = PLANTS[twin]
    if edits == "EDIT_CHANGED":
        defs = definitions(text)
        body = defs["edit"]
        m = EDIT_CHANGED.search(body)
        assert m, "edit's changed task not found"
        fields = ('(None) (""%string) ((Some) ((fun r_ => (read_now) (r_)) (reads))) (None) (None) (None) '
                  '(""%string) (""%string) ((grace.task.TaskState_Pending) (tt))')
        new = body[:m.start(1)] + fields + body[m.end(1):]
        return text.replace(body, new)
    for action, old, new in edits:
        body = definitions(text)[action]
        n = body.count(old)
        if n != 1:
            raise SystemExit(f"plants: {twin}: the text to replace occurs {n} times in {action}, not once: {old[:80]}")
        text = text.replace(body, body.replace(old, new))
    return text


def definitions(text: str) -> dict[str, str]:
    return {m.group(1): m.group(0) for m in re.finditer(r"^Definition (\w+) :.*$", text, re.M)}


def main(argv: list[str]) -> int:
    if argv[:1] == ["list"]:
        for t, (fault, how, edits) in PLANTS.items():
            kind = "tla" if t in TLA else "als"
            print(f"{t}\t{kind}\t{'planted' if edits else 'not planted'}\t{how}")
        return 0
    if argv[:1] == ["plant"] and len(argv) == 4:
        twin, src, dst = argv[1:]
        text = open(src).read()
        out = plant(twin, text)
        if out == text and PLANTS[twin][2]:
            raise SystemExit(f"plants: {twin}: nothing changed")
        open(dst, "w").write(out)
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
