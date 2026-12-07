# Generated Alloy 6 time models: Task's three missed twins

Unit `proof: generated Alloy 6 time models catch Task's three missed twins` (Scott, 2026-12-06 11:55 to 11:56 PM Central: "yes", to a trial of generated Alloy 6 time models). QuickChick on Task (28b82d3f) caught 25 of 29 planted faults; three it missed (task-buggy-add-reuses-deleted-id, task-buggy-add-takes-caller-id, task-buggy-add-reuses-freed-id) break the Identity rules that compare states across time, which a one-state statement cannot say. This trial prints an Alloy 6 model of Task from the page, states those rules over time, and plants each fault.

## What is generated

`tools/grace/alloy_time.py library/atoms/task.idd` prints the model from group.py's grouping, resolve.py's shapes and the page's Term lines; nothing in it is written by hand, and a rule or phrase with no form is reported, not filled (the printer's docstring names every form).

- **The record:** Task, keyed by task id (Identity 1), with a `var` relation for each field a stated rule or a printed condition reads: description, list id, task state, and the removal instant as the set of tasks that carry one (Term removed reads only that). Fields nothing reads (note, the addition, completion and last-edit instants, completer) are left out, and the printer lists each write to them it skips.
- **The seam:** the task ids allocated so far; [Add] takes one the seam never allocated (Identity 2; Execution Contract Logic confinement 16).
- **One step per action that writes,** seven, from their effect shapes: [Add] records one task under its condition (the normalized description matches no task in the list's active set, Term active set read from its Term line), standing it in pending with the call's list id (Operation 1, 2, 38); [Edit] replaces the description (Operation 13); [Complete] and [Reopen] stand the task in done and pending (Operation 17, 65); [Delete] stamps the removal instant and [Restore] blanks it (Operation 19, 73); [Delete List Tasks] takes every task of the list out (Operation 50). A call whose key addresses no task writes nothing. Every other guard is left out, so more calls write than the page lets: an assertion that holds holds of the page's steps too, and a counterexample is read against the page before it counts (each one below was).
- **The rules over time, three forms:** Identity 5 (`The atom MUST NOT reuse a task id`): a task id that enters the store was never carried by a task in it. Identity 4 (`[Add] MUST NOT take a task id from the business caller`): the id of a task [Add] records is the one the seam allocates in that step. Identity 6 (`The atom MUST NOT identify a task by the description`): a task that enters the store does not take the id of a task that carried a matching description in it before.
- **Commands:** each assertion checked for 4 of each signature over 8 steps, and a run (a task enters, the store empties, a task enters again) to show the checks are not vacuous.

`--plant <fault>` prints the model with one fault, written against the rule it breaks; each changes only [Add]'s key:

| Plant | Rule | Twin | What changes |
|---|---|---|---|
| identify-by-description | Identity 6 | task-buggy-add-reuses-deleted-id | where a task in the store carries the description, removed or not, the new task takes its id |
| take-caller-key | Identity 4 | task-buggy-add-takes-caller-id | [Add] takes a task id input from the caller and records under it, allocating nothing |
| reuse-freed-key | Identity 5 | task-buggy-add-reuses-freed-id | the seam allocates an id no task in the store carries, not one it never allocated |

## Results

Alloy 6.2.0 (tools/alloy/alloy.jar), headless through its `exec` command (`run.sh`), SAT4J, Java 17.

| Model | Identity 4 | Identity 5 | Identity 6 | Run (non-vacuous) |
|---|---|---|---|---|
| the page | holds | holds | holds | satisfiable |
| identify-by-description | counterexample | counterexample | counterexample | satisfiable |
| take-caller-key | counterexample | counterexample | counterexample | satisfiable |
| reuse-freed-key | counterexample | counterexample | counterexample | satisfiable |

**All three twins are caught**, each by its own rule and by Identity 5. Each Identity 5 counterexample read state by state:
- take-caller-key: a task enters under the caller's id 0; [Delete List Tasks] takes it out; [Add] records a task under id 0 again.
- reuse-freed-key: the seam allocates id 0; [Delete List Tasks] takes the task out; the seam hands out id 0 again (the twin's own fault).
- identify-by-description: a task enters under id 0; [Add] of the same description in another list, which matches nothing in that list's active set, takes id 0 while the first task still carries it.

**Time** (one machine; `run.sh` runs each command on its own): the page's model, Identity 4 in 3 s, Identity 5 in 63 s, Identity 6 in 129 s and the run in 3 s, the proofs of absence costing the most (all four in one `exec`, 116 s); each planted model 1 to 2 s a command, the counterexample found at once. Printing a model takes about 10 s, nearly all of it resolve.py's grammar pretest of the page.

**Rules stated: 3** (Identity 4, 5, 6), the three the trial asked for. Nothing reported unstated on Task.

## Recommendation

Grow the printer beside QuickChick, not instead of it: QuickChick tests one call against one state and caught 25 of 29; the time model states what spans states, and caught the 3 it could not. With the two, 28 of Task's 29 twins are matched, and the 29th (add-pending-only) is the page's rule today, so a stale twin, not a miss. Next forms, in order of what the rounds have met:

1. **A field a later action never changes** (`[Edit] MUST NOT change the task id`, Invariant 8.3; an edit that restamps the addition instant, Invariant 5.2): the two QuickChick caught only through reads the actions never reach.
2. **Every atom's identity rules**, the three forms above, which recur across the library (an id never reused, never taken from the caller, never derived from content).
3. **Journal rules** (an event appended per write, in order): the history the app keeps as rows.

The bound is the price: 4 records and 8 steps is a small world, and a proof of absence there is not a proof. Where Rocq proves a rule outright, the time model is the fast hunt ahead of it, as QuickChick is; a model checker retires from a page only at parity with its twins, as the QuickChick unit set.

No page changes; no round is owed. The generated models are not committed: `run.sh` prints them into a temporary folder each run, since the harness's audit walks the repository for .als files and a planted fault is no model of the page.

New modelling is paused (budget.toml `formal_new_models = false`, Scott 2026-11-23: "pause throwaway formals"); that pause is on models drawn by hand, and this unit, ruled by Scott at 11:55 PM on 2026-12-06, generates the model from the page and draws none.
