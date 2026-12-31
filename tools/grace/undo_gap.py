#!/usr/bin/env python3
"""Name each action a kind of caller has without its undo (unit `tools: name an action an agent has without its
undo, from the app's page alone`; Scott, 2026-12-30 1:35 PM Central: a list his agent made, which neither of them
could delete, was "100% useless").

A report, never a gate: it exits 0 whatever it names. It reads an app page's lines and nothing else (no run, no
model). For each Term the page names `<kind>'s actions: a, b and c: ...`, and for Term human actions (the agent's set is every
action but those, Shared Todo's page since the unit `app: Shared Todo reads actor type, and the is-agent grant goes`), it
finds each action of the set that the page's paragraph `What undoes a write` gives an undo, and names those whose
undo is not in the set. An action the paragraph says no undo is owed for (irreversible, final, undone by no
action), and one it says nothing of (a read), is not named.

    python3 tools/grace/undo_gap.py [library/apps/shared-todo/index.md]
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT / "library/apps/shared-todo/index.md"
FILLER = r"(?:(?:a|an|the|another|same|earlier)\s+)*"


def action_names(lines):
    """The first cell of each row of the table under `## Actions` whose header cell is `Action`."""
    names, inside = [], False
    for ln in lines:
        if ln.startswith("## "):
            inside = ln.strip() == "## Actions"
        elif inside and ln.startswith("|"):
            cell = ln.split("|")[1].strip()
            if cell and cell != "Action" and not set(cell) <= set("-: "):
                names.append(cell)
    return names


def paragraph(lines, start):
    """The paragraph that begins at lines[start]: up to the next blank line."""
    out = []
    for ln in lines[start:]:
        if not ln.strip():
            break
        out.append(ln.strip())
    return " ".join(out)


def alternation(names):
    return "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True))


def name_list(text, names):
    """The action names in a list like `accept, decline and sign out`, in order, longest name first at each place."""
    return [m.group(0).lower() for m in re.finditer(alternation(names), text, re.I)]


def undo_table(text, names):
    """action -> its undo (an action name) | None (no undo owed) | "?" (the words after `by` name no action)."""
    alt = alternation(names)
    subj = rf"(?:{alt})(?:(?:, and |, | and )(?:{alt}))*"
    pair = rf"(?:{alt})(?: and (?:{alt}))*"       # a subject of an undo is one action or `a and b`, never `a, b`
    table = {}
    for m in re.finditer(rf"(?<![\w'-])(?<!by )(?<!by a )(?<!by an )(?<!by the )(?<!by another )({pair})(?: (?:is|are))?(?: undone)? by (?=(.{{0,160}}))", text, re.I):
        rest = m.group(2)
        if re.match(r"no action", rest, re.I):
            undo = None
        else:
            n = re.match(FILLER + rf"({alt})\b", rest, re.I)
            undo = n.group(1).lower() if n else "?"
        for a in name_list(m.group(1), names):
            table.setdefault(a, undo)
    for m in re.finditer(rf"(?<![\w'-])({subj})(?: (?:is|are)) irreversible", text, re.I):
        for a in name_list(m.group(1), names):
            table[a] = None
    for m in re.finditer(rf"(?<![\w'-])({subj}) leave a record that is final", text, re.I):
        for a in name_list(m.group(1), names):
            table[a] = None
    return table


def sets(lines, names):
    """(kind, line number, the actions) for each `Term <kind>'s actions: a, b and c: ...` line."""
    out = []
    for i, ln in enumerate(lines, 1):
        m = re.match(r"Term ([\w ]+?)'s actions: (.*)", ln)
        if m:
            head = re.split(r": ", m.group(2), maxsplit=1)[0]
            out.append((m.group(1), i, name_list(head, names)))
        m = re.match(r"Term human actions: (.*)", ln)
        if m:      # the actions a person alone calls (Shared Todo): the agent's set is every other action of the table
            head = re.split(r": ", m.group(1), maxsplit=1)[0]
            humans = set(name_list(head, names))
            out.append(("agent", i, [a for a in names if a not in humans]))
    return out


def gaps(path):
    """A list of (kind, line, action, its undo) for each action of a set whose undo the set lacks, and the page's
    undo paragraph's notes: [(kind, line, action, undo)], [unread entries]."""
    lines = Path(path).read_text().splitlines()
    names = action_names(lines)
    start = next((i for i, ln in enumerate(lines) if ln.startswith("What undoes a write (")), None)
    if start is None:
        return [], ["the page has no paragraph `What undoes a write (...)`"]
    table = undo_table(paragraph(lines, start), names)
    found, notes = [], []
    for kind, line, acts in sets(lines, names):
        for a in acts:
            if a not in table or table[a] is None:
                continue
            if table[a] == "?":
                notes.append(f"{kind}'s actions (line {line}): `{a}`: the words after `by` name no action")
            elif table[a] not in acts:
                found.append((kind, line, a, table[a]))
    return found, notes


def main(argv):
    path = Path(argv[1]) if len(argv) > 1 else DEFAULT
    found, notes = gaps(path)
    for kind, line, a, undo in found:
        print(f"{path.name}:{line}: the {kind}'s actions have `{a}` and not its undo, `{undo}`")
    for n in notes:
        print(f"{path.name}: note: {n}")
    if found:
        print("without their undo: " + "; ".join(f"{a} (undo: {u})" for _, _, a, u in found))
    else:
        print("every action of each set has its undo in the set, or is owed none")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
