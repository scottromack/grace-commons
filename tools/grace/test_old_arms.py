#!/usr/bin/env python3
"""A row of OLD_ARMS (tools/grace/resolve.py) names an arm of its page: the table is written by rounds/side/answers-rest/script/old_arms.py, and
shrinks as the readers of tools/grace go, so a row whose page, action or arm is gone is red, not quiet.

    python3 tools/grace/test_old_arms.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import resolve as R  # noqa: E402


def arms_of(page: Path) -> dict[str, list[str]]:
    """Each action's arms on the page, as resolve.py spells an arm (spaces for underscores where no field list follows)."""
    text = R.above_status(page.read_text(encoding="utf-8"))
    out: dict[str, list[str]] = {}
    for m in re.finditer(r"^### (.+)\n(?:(?!^### ).*\n)*?```\n([a-z_]+)\(([^)]*)\)\n  answers ([^\n]*)\n", text, re.M):
        out[m.group(2)] = [x.strip() if "(" in x else x.strip().replace("_", " ") for x in m.group(4).split("|")]
    return out


def rows_naming_no_arm(table: dict, root: Path = ROOT) -> list[str]:
    bad = []
    for (page, sig, arm), old in table.items():
        f = root / "library" / "atoms" / f"{page}.idd"
        if not f.exists():
            bad.append(f"{page}: no such page ({sig or 'any action'}, `{arm}`)")
            continue
        acts = arms_of(f)
        hit = [a for a, arms in acts.items() if arm in arms and (not sig or a == sig)]
        if not hit:
            bad.append(f"{page}: {('action ' + sig) if sig else 'no action'} answers `{arm}` (its row says it was `{old}`)")
    return bad


def main() -> int:
    problems: list[str] = []
    ran = 0

    def check(ok: bool, what: str) -> None:
        nonlocal ran
        ran += 1
        if not ok:
            problems.append(what)

    gone = [f"{page}: `Term {name}: {body[:60]}...` is no line of the page" for (page, name, body) in R.OLD_DEFS
            if f"\nTerm {name}: {body}.\n" not in (ROOT / "library" / "atoms" / f"{page}.idd").read_text(encoding="utf-8")]
    check(not gone, "; ".join(gone))
    bad = rows_naming_no_arm(R.OLD_ARMS)
    check(not bad, "a row names no arm of its page: " + "; ".join(bad))
    check(len(R.OLD_ARMS) > 0, "the table is empty")
    # the plants: a row of an arm its page does not say, of an action it has not, of a page it has not
    planted = {("task", "", "every nothing"): "x", ("task", "no_such_action", "every task"): "x", ("no-such-page", "", "every task"): "x"}
    for k, v in planted.items():
        check(len(rows_naming_no_arm({k: v})) == 1, f"the plant {k} is not red")
    check(rows_naming_no_arm({("task", "", "every task"): "tasks"}) == [], "a true row is red")
    print(f"test_old_arms: {ran - len(problems)} of {ran} pass")
    for p in problems:
        print("  " + p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
