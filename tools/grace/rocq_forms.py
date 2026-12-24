#!/usr/bin/env python3
"""Try the form's name on every open statement, one statement at a time, and record what Rocq refuses (unit `proof:
the form's name printed for every open statement`; Scott, 2026-12-23: "can this level o proof really be machined?").

    python3 tools/grace/rocq_forms.py <tree> [<atom>...] [--jobs N] [--timeout S] [--json]   (N 2, S 300 unless given)

<tree>  the compile tree a passing run of tools/grace/rocq-check.sh left (<work dir>/tree): every printed module, the
        forms and the five statement modules of each atom compiled there. Run it with ROCQ_FORMS=skip the first time,
        or after a page change, while a folder's module of proofs by the form's name is missing or stale.
<atom>  the atoms whose proof folders (demos/todo/<atom>/proof) are tried; the default is every atom rocq-check.sh
        checks.

For each atom it asks rocq_statements.py --proofs --try-all for the module of proofs by the form's name with every
open statement in it (a statement no other file of the folder proves or shows false), each proved by the same one
line, `by_form` (Task's forms.v: every form, in the order written there, the first that closes the goal), and
compiles each theorem in a file of its own in the tree (the module's head and that one line), N at a time, each given
S seconds; the form that closed it is read from Rocq's output (`by_form: <form>`). Every theorem Rocq refuses, or
that runs past S seconds, is written to the folder's <atom>_form_refused.tsv with Rocq's first line and what the form
written for its shape (refusal_form for a refusal, call_form for an effect or an answer, frame_form, kept_form) leaves
when it is run alone, given 60 seconds at most: the number of goals and the first one's conclusion, by Rocq's Show,
or its own first line;
then the module is printed into the folder (rocq_statements.py --proofs, which names the refused ones in comments), and
compiled in the tree once whole. Nothing is written by hand: the theorems are the printer's, the refusals Rocq's.
Then rocq-check.sh, run again without ROCQ_FORMS=skip, prints the module again, finds it the folder's, and compiles it.
The atoms are tried one after another, and each atom's record and module are written as soon as it is done, so a run
that stops keeps every atom it finished.

No job starts while the memory free for it is under 4 GB (FREE_FLOOR), by the system's own count (macOS: sysctl's
hw.memsize and kern.memorystatus_level, the free percentage memory_pressure prints; Linux: MemAvailable in
/proc/meminfo): a job waits while another of the run's jobs is still running, and the run stops, saying so, when none
is. Scott, 2026-12-24 11:13 AM Central: eight Rocq workers of about 2.5 GB each crashed his Mac; a tool that can take
the machine down is a bottleneck, not speed. Hence 2 jobs unless --jobs says otherwise. A running job is watched
too, every 2 s (WATCH): it is stopped when its Rocq's footprint passes 4 GB (WORKER_CAP; one worker on a statement of
Task's took 14 GB of a 16 GB Mac, 2026-12-24) or the memory free falls under FREE_FLOOR, and the statement is
recorded as refused, with that reason in Rocq's place. The run's last line gives the
most memory one worker took: the largest peak memory footprint of any Rocq it ran, by macOS's /usr/bin/time -l, or
footprint for one stopped at its limit (the resident size reads low there); elsewhere the largest resident size.

It replaces no tool: rocq-check.sh compiles whole files and stops at the first file Rocq refuses, and one theorem Rocq
refuses fails the file it sits in, so the forms are tried here one theorem a file, each under a time limit, and only
what Rocq accepts goes into the folder's module. Which form closes a theorem is Rocq's choice (`first`, in forms.v).
"""
from __future__ import annotations

import json
import re
import os
import resource
import subprocess
import sys
import threading
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ALONE = 60   # the seconds the form written for a refused statement's shape is given alone, to say what it leaves
FREE_FLOOR = 4 * 1024 ** 3   # no Rocq job starts while the memory free for it is under this (Scott, 2026-12-24)
WORKER_CAP = 4 * 1024 ** 3   # a Rocq job whose worker takes more than this is stopped (one of Task's took 14 GB)
WATCH = 2                    # the seconds between two looks at a running job's memory
ATOMS = ("task list event-log ordering permissions session actor-identity profile credential notification assignment "
         "invitation favorite due-date deletion-record").split()


def first_line(out: str) -> str:
    """Rocq's first line of the error: the text after `Error:`, on its line or the next."""
    lines = out.splitlines()
    for i, ln in enumerate(lines):
        if ln.startswith("Error:"):
            rest = ln[len("Error:"):].strip() or next((x.strip() for x in lines[i + 1:] if x.strip()), "")
            return re.sub(r"\s+", " ", rest)[:240]
    return re.sub(r"\s+", " ", (lines[-1] if lines else "no output"))[:240]


def free_memory() -> int | None:
    """The memory free for a new job, in bytes, by the system's own count; None where neither count is found."""
    try:
        meminfo = Path("/proc/meminfo").read_text(encoding="utf-8")
        return int(re.search(r"^MemAvailable:\s+(\d+) kB", meminfo, re.M)[1]) * 1024
    except (OSError, TypeError):
        pass
    try:
        total, level = subprocess.run(["sysctl", "-n", "hw.memsize", "kern.memorystatus_level"], capture_output=True,
                                      text=True, check=True).stdout.split()
        return int(total) * int(level) // 100
    except (OSError, ValueError, subprocess.CalledProcessError):
        return None


class TooLittleMemory(Exception):
    pass


class Gate:
    """A job starts only while the memory free is at least FREE_FLOOR; it waits while another job of the run is running,
    and the run stops when none is (so that nothing frees memory for it)."""

    def __init__(self) -> None:
        self.lock, self.running, self.stopped = threading.Lock(), 0, ""

    def enter(self) -> None:
        while True:
            with self.lock:
                if self.stopped:
                    raise TooLittleMemory(self.stopped)
                free = free_memory()
                if free is None or free >= FREE_FLOOR:
                    self.running += 1
                    return
                if self.running == 0:
                    self.stopped = (f"{free / 1024 ** 3:.1f} GB of memory free, under the {FREE_FLOOR // 1024 ** 3} GB "
                                    f"a Rocq job needs to start, and no job of this run running")
                    raise TooLittleMemory(self.stopped)
            time.sleep(5)

    def leave(self) -> None:
        with self.lock:
            self.running -= 1


GATE = Gate()
TIMED = sys.platform == "darwin" and os.access("/usr/bin/time", os.X_OK)
PEAK = [0]   # the largest peak memory footprint of any Rocq run, in bytes (TIMED only)
LIVE: set[int] = set()   # the process groups of the Rocq jobs running, stopped when the run stops (stop_all)


def stop_all() -> None:
    for pg in list(LIVE):
        try:
            os.killpg(pg, 9)
        except OSError:
            pass
TIME_BLOCK = re.compile(r"^\s*[\d.]+ real\s.*\Z", re.M | re.S)


def footprint(err: str) -> str:
    """Rocq's own stderr, with /usr/bin/time -l's block taken off its end; the peak footprint it gives is kept."""
    m = TIME_BLOCK.search(err)
    if not m:
        return err
    f = re.search(r"^\s*(\d+)\s+peak memory footprint", m[0], re.M)
    if f:
        with GATE.lock:
            PEAK[0] = max(PEAK[0], int(f[1]))
    return err[:m.start()]


def group_footprint(pg: int) -> int:
    """The largest peak footprint of a running job's processes, by macOS's footprint (elsewhere ps's resident size);
    kept in PEAK, since a job stopped before its end prints no /usr/bin/time block."""
    pids = subprocess.run(["pgrep", "-g", str(pg)], capture_output=True, text=True).stdout.split()
    most = 0
    for pid in pids:
        if sys.platform == "darwin":
            out = subprocess.run(["footprint", "-f", "bytes", pid], capture_output=True, text=True).stdout
            f = re.search(r"phys_footprint_peak:\s*(\d+)", out)
            n = int(f[1]) if f else 0
        else:
            out = subprocess.run(["ps", "-o", "rss=", "-p", pid], capture_output=True, text=True).stdout.strip()
            n = int(out) * 1024 if out.isdigit() else 0
        most = max(most, n)
    with GATE.lock:
        PEAK[0] = max(PEAK[0], most)
    return most


def compile_one(tree: Path, name: str, text: str, timeout: int, form: str = "") -> tuple[str, str | None, float, str,
                                                                                         str]:
    """Compile one file. Closed: the form by_form says closed it. Refused: what Rocq says first and what `form`, the
    form written for the statement's shape, leaves when it is run alone in by_form's place (`Show.` in place of `Qed.`):
    the number of goals and the first one's conclusion, or what Rocq says first of it."""
    f = tree / f"{name}.v"

    def run(t: str, limit: int = timeout) -> tuple[int | None, str]:
        f.write_text(t, encoding="utf-8")
        GATE.enter()
        # its own process group, so that a run past the limit stops Rocq itself and not only /usr/bin/time
        r = subprocess.Popen((["/usr/bin/time", "-l"] if TIMED else []) + ["rocq", "compile", "-Q", ".", "", f.name],
                             cwd=tree, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True)
        LIVE.add(r.pid)
        end = time.time() + limit
        try:
            while True:
                try:
                    so, se = r.communicate(timeout=WATCH)
                    return r.returncode, so + "\n" + (footprint(se) if TIMED else se)
                except subprocess.TimeoutExpired:
                    pass
                took, free = group_footprint(r.pid), free_memory()
                over = (f"stopped at {took / 1024 ** 3:.1f} GB, over the {WORKER_CAP // 1024 ** 3} GB a Rocq job "
                        f"may take" if took > WORKER_CAP else
                        f"stopped at {took / 1024 ** 3:.1f} GB: {free / 1024 ** 3:.1f} GB of memory free, under "
                        f"{FREE_FLOOR // 1024 ** 3} GB" if free is not None and free < FREE_FLOOR else "")
                if over or time.time() > end:
                    os.killpg(r.pid, 9)
                    r.communicate()
                    return (None, "") if not over else (-1, "Error: " + over)
        finally:
            LIVE.discard(r.pid)
            GATE.leave()
    t0 = time.time()
    rc, out = run(text)
    why, left, closer = None, "", ""
    if rc is None:
        why = f"no answer in {timeout} s (the run was stopped)"
    elif rc != 0:
        why = first_line(out)
    else:
        closer = next((m[1] for m in re.finditer(r"^by_form: (\w+)", out, re.M)), "")
    secs = time.time() - t0
    if why and form and text.rstrip().endswith("Proof. by_form. Qed."):
        limit = min(timeout, ALONE)
        rc2, shown = run(text.rstrip()[:-len("by_form. Qed.")] + f"{form}. Show. Abort.\n", limit)
        left = (f"{form} alone: " + (goals_left(shown) if rc2 == 0 else
                                     f"no answer in {limit} s" if rc2 is None else first_line(shown)))
    for ext in (".v", ".vo", ".vos", ".vok", ".glob"):
        (tree / f"{name}{ext}").unlink(missing_ok=True)
    (tree / f".{name}.aux").unlink(missing_ok=True)
    return name, why, secs, left, closer


def goals_left(shown: str) -> str:
    """Rocq's Show: `N goals`, the hypotheses, a rule of `=`, the first goal's conclusion."""
    lines = shown.splitlines()
    n = next((m[1] for ln in lines if (m := re.match(r"^(\d+) goals?", ln.strip()))), "1")
    for i, ln in enumerate(lines):
        if re.match(r"^\s*=+\s*$", ln):
            concl = []
            for x in lines[i + 1:]:
                if not x.strip() or re.match(r"^\s*goal \d+ is:", x):
                    break
                concl.append(x.strip())
            return f"{n} goal{'s' if n != '1' else ''} left, the first: " + re.sub(r"\s+", " ", " ".join(concl))[:300]
    return f"{n} goal{'s' if n != '1' else ''} left"


def statements_run(atom: str, folder: Path, *extra: str) -> dict:
    r = subprocess.run([sys.executable, str(HERE / "rocq_statements.py"), str(ROOT / "library/atoms" / f"{atom}.idd"),
                        str(folder / "printed"), "--proofs", str(folder), "--json", *extra],
                       capture_output=True, text=True, cwd=ROOT)
    if r.returncode != 0:
        raise SystemExit(f"rocq_forms: rocq_statements.py stopped on {atom}: {r.stderr.strip()[-400:]}")
    return json.loads(r.stdout)


def prepare(tree: Path, atom: str) -> dict:
    """The trial module of one atom (every open statement), split into one file for each theorem."""
    mod = atom.replace("-", "_")
    folder = ROOT / "demos/todo" / atom / "proof"
    trial = tree / f".{mod}_form_trial.v"
    js = statements_run(atom, folder, "--try-all", "--proofs-out", str(trial))
    text = trial.read_text(encoding="utf-8")
    trial.unlink()
    head, theorems = [], {}
    for ln in text.splitlines():
        m = re.match(r"Theorem (\w+)_by_form :", ln)
        if m:
            theorems[m[1]] = ln
        elif not theorems:
            head.append(ln)
    form = {r["name"]: r["form"] for r in js["form_proofs"]}
    jobs = [(f"{mod}_form_try_{i}", "\n".join(head) + "\n" + ln + "\n", n, form[n])
            for i, (n, ln) in enumerate(theorems.items())]
    return {"atom": atom, "mod": mod, "folder": folder, "rows": js["form_proofs"], "theorems": list(theorems),
            "jobs": jobs}


def finish(tree: Path, p: dict, done: dict, timeout: int) -> dict:
    """The folder's record of what Rocq refused, and its module printed from it, compiled once whole."""
    mod, folder, rows = p["mod"], p["folder"], p["rows"]
    refused = {n: done[n] for n in p["theorems"] if done[n][0]}
    form = {r["name"]: r["form"] for r in rows}
    tsv = folder / f"{mod}_form_refused.tsv"
    if refused:
        tsv.write_text("# statement\tthe form written for its shape\tRocq's first line, of by_form\twhat that form "
                       "leaves run alone (tools/grace/rocq_forms.py)\n"
                       + "".join(f"{n}\t{form[n]}\t{w}\t{left}\n" for n, (w, _, left, _) in refused.items()),
                       encoding="utf-8")
    else:
        tsv.unlink(missing_ok=True)
    out = folder / f"{mod}_form_proofs.v"
    if rows:
        statements_run(p["atom"], folder, "--proofs-out", str(out))
        whole = compile_one(tree, f"{mod}_form_proofs_whole", out.read_text(encoding="utf-8"), timeout * 4)
        if whole[1]:
            raise SystemExit(f"rocq_forms: {p['atom']}: the module printed with the refusals left out does not "
                             f"compile: {whole[1]}")
    else:
        out.unlink(missing_ok=True)
    return {"atom": p["atom"], "open": len(rows), "closed": len(rows) - len(refused),
            "closed_by": {n: done[n][3] for n in p["theorems"] if not done[n][0]},
            "refused": {n: {"why": w, "left": left, "form": form[n]} for n, (w, _, left, _) in refused.items()},
            "seconds": {n: round(done[n][1], 1) for n in p["theorems"]}}


def main(argv: list[str]) -> int:
    args = [a for a in argv[1:]]
    n_jobs = int(args.pop(args.index("--jobs") + 1)) if "--jobs" in args else 2
    if "--jobs" in args:
        args.remove("--jobs")
    timeout = int(args.pop(args.index("--timeout") + 1)) if "--timeout" in args else 300
    if "--timeout" in args:
        args.remove("--timeout")
    as_json = "--json" in args
    args = [a for a in args if a != "--json"]
    if not args:
        print(__doc__)
        return 2
    tree = Path(args[0]).resolve()
    atoms = args[1:] or list(ATOMS)
    res, t0 = [], time.time()
    for atom in atoms:
        p = prepare(tree, atom)
        done: dict[str, tuple] = {}
        with ThreadPoolExecutor(max_workers=n_jobs) as ex:
            futures = {ex.submit(compile_one, tree, name, text, timeout, form): stmt
                       for name, text, stmt, form in p["jobs"]}
            try:
                for fu, stmt in futures.items():
                    _, why, secs, left, closer = fu.result()
                    done[stmt] = (why, secs, left, closer)
            except TooLittleMemory as e:
                ex.shutdown(cancel_futures=True)
                print(f"rocq_forms: stopped at {atom}, before it was finished: {e}; the atoms finished before it, "
                      f"{', '.join(r['atom'] for r in res) or 'none'}, are written", file=sys.stderr)
                return 1
            except BaseException:   # stopped by hand: no queued job starts, and the running ones are stopped
                ex.shutdown(wait=False, cancel_futures=True)
                stop_all()
                raise
        r = finish(tree, p, done, timeout)
        res.append(r)
        if not as_json:
            by = ", ".join(f"{k} {v}" for k, v in Counter(r["closed_by"].values()).most_common())
            print(f"rocq_forms: {r['atom']}: {r['open']} open statements tried, {r['closed']} closed by the form's name"
                  f"{' (' + by + ')' if by else ''}, {len(r['refused'])} refused", flush=True)
    peak = PEAK[0] if TIMED else resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss * 1024
    if as_json:
        print(json.dumps(res, indent=1))
    else:
        print(f"rocq_forms: {sum(r['open'] for r in res)} open statements tried, {sum(r['closed'] for r in res)} closed "
              f"by the form's name, {sum(len(r['refused']) for r in res)} refused; {round(time.time() - t0)} s, "
              f"{n_jobs} at a time; one worker took {peak / 1024 ** 3:.2f} GB at most")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    finally:
        stop_all()
