#!/usr/bin/env python3
"""The statements of one proof folder that no theorem proves and none shows false, and the list the folder keeps of them
(unit `proof: no printed statement is false of the printed code, and four open actions close`, step 3).

    python3 tools/grace/open_statements.py <proof folder> <module prefix>

Prints the open names, one a line, read by shape_measure.proof_status (the one reading the Proof page's count has too), and
compares them with `<prefix>_open_statements.txt` in the folder, one name a line, `#` lines comments (the reason each is
open). Exit 1 where a statement stands open and the list does not keep it: it is added by hand, with its reason, or proved.
A folder that keeps no list is only counted: a list is kept by each folder that has been through this check (exit 0)."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import shape_measure  # noqa: E402


def main(argv: list[str]) -> int:
    folder, mod = Path(argv[1]), argv[2]
    open_ = shape_measure.proof_status(folder, mod)["open"]
    if "--names" in argv:   # the names, for a person who writes the list the folder keeps
        print("\n".join(open_))
        return 0
    kept_f = folder / f"{mod}_open_statements.txt"
    if not kept_f.exists():
        print(f"{len(open_)} open, no list kept")
        return 0
    kept = {l.split("#")[0].strip() for l in kept_f.read_text(encoding="utf-8").splitlines() if l.split("#")[0].strip()}
    new = [n for n in open_ if n not in kept]
    gone = sorted(kept - set(open_))
    print(f"{len(open_)} open, {len(kept)} kept" + (f"; no longer open, take off the list: {', '.join(gone)}" if gone else ""))
    if new:
        print("a statement no theorem proves or shows false, and the list does not keep: " + ", ".join(new), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
