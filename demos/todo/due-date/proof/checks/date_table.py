#!/usr/bin/env python3
"""The reference table for Due Date's generated date validator (date-table.sh; unit `proof: generated checks for Due
Date`): for every year from -400 to 10400 and every month from -1 to 14, the first and last day of that month that
lies in the date range (Term date range: the calendar dates from 0001-01-01 through 9999-12-31), or 0 and -1 where
none does. It is drawn from Python's own calendar, not from the page or the generator: datetime.date holds exactly the
proleptic Gregorian calendar's dates of the years 1 through 9999 (the page's Term calendar, run back before 1582, and
its date range), so a month's last day is the last day datetime.date accepts; calendar.monthrange gives the same lengths,
and the table is printed only where the two agree.

    python3 date_table.py [--summary]
"""
from __future__ import annotations

import calendar
import datetime
import sys

YEARS = range(-400, 10401)
MONTHS = range(-1, 15)


def last_day(y: int, m: int) -> int | None:
    if not (datetime.MINYEAR <= y <= datetime.MAXYEAR and 1 <= m <= 12):
        return None
    n = max(d for d in range(28, 32) if _ok(y, m, d))
    if n != calendar.monthrange(y, m)[1]:
        raise SystemExit(f"date_table: datetime and calendar differ on {y}-{m:02d}")
    return n


def _ok(y: int, m: int, d: int) -> bool:
    try:
        datetime.date(y, m, d)
        return True
    except ValueError:
        return False


def main(argv: list[str]) -> int:
    out = []
    leap = 0
    for y in YEARS:
        for m in MONTHS:
            n = last_day(y, m)
            out.append(f"{y} {m} 1 {n}" if n else f"{y} {m} 0 -1")
            leap += n == 29
    if "--summary" in argv:
        held = sum(int(x.split()[3]) for x in out if x.split()[2] == "1")
        print(f"date_table: years {YEARS.start} to {YEARS.stop - 1}, months {MONTHS.start} to {MONTHS.stop - 1}, "
              f"{len(out)} months, {held} dates in the range, {leap} February 29ths")
        return 0
    sys.stdout.write("\n".join(out) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
