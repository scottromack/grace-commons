#!/usr/bin/env python3
"""Try each action's one-outcome proof and list the branches it leaves open (unit `proof: the statements of four more atoms
hold any build, and their one outcome is tried`, step 4).

    outcome_try.py <compiled tree> <atom>_one_outcome.v [<out>_one_outcome_open.txt]

<atom>_one_outcome.v is the file the printer wrote with every action a theorem (`rocq_statements.py --one-outcome`, no
`--open`); the tree is a compile tree (rocq-check.sh's) whose other files are already compiled. For each action it compiles
the file up to that action's theorem with the proof's last line made `one_outcome <fn>; list_open`, which prints the
conclusion of every goal the one line leaves, and reads them. An action that leaves none stands proved. The open file it
writes names each action with an open branch and, below it, each branch as the printed function's outcome on it, in one
line; the printer reads it back (`--open`) and prints those actions as statements with no proof."""
import re
import subprocess
import sys
from pathlib import Path

LIST_OPEN = 'Ltac list_open := match goal with |- ?g => idtac "@@OPEN"; idtac g; idtac "@@END" end.\n'


def tried(tree: Path, text: str, name: str, fn: str) -> list[str] | str:
    """The branches (one line each) the one-outcome proof of one theorem leaves, or the error Rocq gave."""
    blocks = text.split("\n\n")
    keep = [b for b in blocks if not re.search(r"^Theorem \w+ ", b, re.M)]
    mine = next(b for b in blocks if re.search(rf"^Theorem {re.escape(name)} ", b, re.M))
    mine = mine.split("Print Assumptions")[0].rstrip("\n")
    mine = re.sub(rf"one_outcome {re.escape(fn)}\. Unshelve\. Qed\.\s*$", f"one_outcome {fn}; list_open.\nAbort.", mine)
    src = "\n\n".join(keep).replace("Import ListNotations.", "Import ListNotations.\n" + LIST_OPEN, 1) + "\n\n" + mine + "\n"
    f = tree / "try_outcome.v"
    f.write_text(src, encoding="utf-8")
    r = subprocess.run(["rocq", "compile", "-Q", ".", "", f.name], cwd=tree, capture_output=True, text=True)
    out = r.stdout + r.stderr
    if r.returncode != 0 and "@@OPEN" not in out:
        return "error: " + " ".join(out.split())[-300:]
    branches = []
    for blk in re.findall(r"@@OPEN\n(.*?)@@END", out, re.S):
        one = " ".join(blk.split())
        one = re.sub(r"^\(agree \S+ \S+ \(f [^()]*\) ", "", one).rstrip(")")
        branches.append(one[:600])
    return branches


def main(argv: list[str]) -> int:
    tree, path = Path(argv[1]).resolve(), Path(argv[2])
    text = path.read_text(encoding="utf-8")
    lines, proved, failed = [], 0, 0
    for name, fn in re.findall(r"^Theorem (\w+_one_outcome) .*?one_outcome (\w+)\. Unshelve\. Qed\.$", text, re.M | re.S):
        act = re.search(rf"^\(\* \[([^\]]+)\]: a build that passes answers as the printed one does, on every call\. \*\)\nTheorem {name} ", text, re.M)
        label = act.group(1) if act else name
        r = tried(tree, text, name, fn)
        if isinstance(r, str):
            print(f"outcome_try: {label}: {r}", file=sys.stderr)
            failed += 1
        elif r:
            lines.append(label)
            lines += [f"  {b}" for b in r]
            print(f"outcome_try: {label}: {len(r)} open")
        else:
            proved += 1
            print(f"outcome_try: {label}: proved")
    if len(argv) > 3:
        Path(argv[3]).write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
    print(f"outcome_try: {proved} proved, {len([l for l in lines if not l.startswith(' ')])} open, {failed} refused")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
