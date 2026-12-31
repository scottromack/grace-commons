#!/usr/bin/env python3
"""undo_gap.py names each action of a caller's set whose undo is not in the set (unit `tools: name an action an agent
has without its undo, from the app's page alone`). Run as a script: a small page with one action missing from its
set, the same page with the set whole, an action owed no undo and a read, and Shared Todo's page as it stands."""
import os
import sys
import tempfile
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import undo_gap as U  # noqa: E402

PAGE = """# Tiny

Term guest's actions: {acts}: the actions a guest may call.

## Actions

| Action | Inputs | Atoms' actions it calls |
|---|---|---|
| make list | name | List's Make List |
| delete list | list id | List's Destroy |
| add task | list id | Task's Add |
| delete task | task id | Task's Remove |
| read list | list id | List's Read |
| sign up | none | Profile's Create |

What undoes a write (Execution Contract Undo 4): make list is undone by delete list, add task by delete task, delete task by an add task of the same words, and delete list leaves a record that is final, so no undo is owed; sign up is irreversible, so no undo is owed.
"""

fails = 0


def check(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name)
    if not ok:
        print("     " + str(detail))
        fails += 1


def run(acts):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "page.md"
        p.write_text(PAGE.format(acts=acts))
        return U.gaps(p)


found, notes = run("make list, add task, read list and sign up")
check("a set with make list and add task and neither undo names both",
      sorted((a, u) for _, _, a, u in found) == [("add task", "delete task"), ("make list", "delete list")], (found, notes))
found, notes = run("make list, delete list, add task, delete task and read list")
check("a set that holds each undo names nothing", found == [] and notes == [], (found, notes))
found, notes = run("make list, delete list and read list")
check("an action owed no undo (delete list), one the page gives no undo (read list) and a set apart from the undo (sign up) "
      "are not named, make list's undo being in the set", found == [], (found, notes))
found, notes = run("add task and read list")
check("one action missing from its set is the one named, with the undo it lacks",
      [(k, a, u) for k, _, a, u in found] == [("guest", "add task", "delete task")], (found, notes))

found, notes = U.gaps(U.DEFAULT)
check("Shared Todo's page as it stands names leave list, whose undo invite is a human action, and nothing else: the agent's "
      "set is every action but Term human actions",
      [(k, a, u) for k, _, a, u in found] == [("agent", "leave list", "invite")] and notes == [], (found, notes))

print(f"test_undo_gap: {'all pass' if not fails else str(fails) + ' red'}")
sys.exit(1 if fails else 0)
