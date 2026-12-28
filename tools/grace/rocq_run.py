#!/usr/bin/env python3
"""Compile a tree of Rocq files on every core but two, for rocq-check.sh (unit `tooling: the proof check runs on every core,
and once a unit`).

    python3 rocq_run.py <tree> <assumptions.txt> [--jobs N, the cores less two] [--chunk 3]

A printed proof file is a list of theorems, each with its `Print Assumptions`, and none names another. Such a file is cut
into files of `chunk` theorems, in the tree of the run alone: the proof folder's files are compared whole before this. A
file starts when the files it requires are done. The first file refused ends the run, with Rocq's words. What each file
answers is written in one order, whatever order they finish in, a cut file's parts under the file's own name.
ROCQ_COMPILE, ROCQ_DEP and ROCQ_MAP name the calls where they are not `rocq compile`, `rocq dep` and `-Q`."""
import argparse, os, re, subprocess, sys
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from pathlib import Path

COMPILE = os.environ.get("ROCQ_COMPILE", "rocq compile").split()
DEP = os.environ.get("ROCQ_DEP", "rocq dep").split()
MAP = [os.environ.get("ROCQ_MAP", "-Q"), ".", ""]
THEOREM = re.compile(r"(?m)^(?=Theorem )")


def cut(f: Path, chunk: int) -> dict[Path, str]:
    """The parts of a printed proof file, each with the file's own head; {} for a file that is not only such theorems."""
    head, *blocks = THEOREM.split(f.read_text())
    if len(blocks) <= chunk or any(not re.search(r"(?m)^Print Assumptions \w+\.", b) for b in blocks):
        return {}
    end = max((m.end() for m in re.finditer(r"(?m)^(?:Require Import|Import|Open Scope)[^\n]*\n", head)), default=0)
    bare = lambda t: re.sub(r"\(\*.*?\*\)", "", t, flags=re.S).strip()
    # a file with a definition or a lemma of its own, before its theorems or between them, is not only such theorems: each part
    # would lose it (list_one_outcome.v is one)
    if bare(head[end:]) or any(bare(b[re.search(r"(?m)^Print Assumptions \w+\.", b).end():]) for b in blocks):
        return {}
    parts = {}
    n = -(-len(blocks) // chunk)
    for i in range(n):   # dealt like cards: the theorems of one long step stand side by side, and each takes seconds
        # what stands after a block's last Print Assumptions is a comment on the next one, and may be cut in two
        body = [re.split(r"(?m)(?<=\.)\n(?=\s*\(\*)", b[: re.search(r"(?m)^Print Assumptions \w+\.", b).end()] + "\n")[0] for b in blocks[i::n]]
        parts[f.with_name(f"{f.stem}__{i:03d}.v")] = head[:end] + "\n" + "\n".join(b.rstrip() + "\n" for b in body)
    return parts


def main() -> int:
    a = argparse.ArgumentParser()
    os.nice(19)  # the council runs on the same machine: a check gives way to it, and leaves it two cores
    a.add_argument("tree"); a.add_argument("assumptions"); a.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 3) - 2)); a.add_argument("--chunk", type=int, default=3)
    a = a.parse_args()
    out = Path(a.assumptions).resolve(); os.chdir(a.tree)
    whole, theorems = {}, 0
    files = sorted(Path(".").rglob("*.v"))
    for f in list(files):
        for p, text in (parts := cut(f, a.chunk)).items():
            p.write_text(text); whole[p] = f
            theorems += len(THEOREM.findall(text))
        if parts:
            assert sum(len(THEOREM.findall(t)) for t in parts.values()) == len(THEOREM.findall(f.read_text())), f
            f.unlink(); files.remove(f); files += parts
    lines = subprocess.run([*DEP, *MAP, *map(str, files)], capture_output=True, text=True, check=True).stdout
    known = {str(f.with_suffix("")) for f in files}
    needs = {k: set() for k in known}
    for line in lines.replace("\\\n", " ").splitlines():
        left, _, right = line.partition(":")
        name = next((x[:-3] for x in left.split() if x.endswith(".vo")), None)
        if name and (name := os.path.normpath(name)) in needs:
            needs[name] |= {os.path.normpath(x[:-3]) for x in right.split() if x.endswith(".vo")} & known - {name}
    said, done, running, left = {}, set(), {}, dict(needs)
    with ThreadPoolExecutor(a.jobs) as pool:
        while left or running:
            for n in sorted(n for n, r in left.items() if r <= done):
                del left[n]
                running[pool.submit(subprocess.run, [*COMPILE, *MAP, n + ".v"], capture_output=True, text=True)] = n
            if not running:
                print("rocq-run: files that wait on each other: " + ", ".join(sorted(left)), file=sys.stderr); return 1
            for r in wait(running, return_when=FIRST_COMPLETED).done:
                n, p = running.pop(r), r.result()
                if p.returncode:
                    print(f"rocq-check: Rocq refused {n}.v\n{p.stdout}{p.stderr}", file=sys.stderr)
                    pool.shutdown(cancel_futures=True); return 1
                done.add(n); said[n] = p.stdout + p.stderr
    with out.open("w") as h:
        last = None
        for n in sorted(said, key=lambda n: (str(whole.get(Path(n + ".v"), n + ".v")), n)):
            f = str(whole.get(Path(n + ".v"), n + ".v"))
            if said[n]:
                h.write(("" if f == last else f"== {f if '/' not in f else './' + f}\n") + said[n].rstrip("\n") + "\n"); last = f   # the names as `rocq dep -sort` wrote them: ./ only below the top
    print(f"{len({*map(str, whole.values())}) + len([n for n in done if Path(n + '.v') not in whole])} files, {theorems} theorems in {len(whole)} parts, {a.jobs} at once")
    return 0


if __name__ == "__main__":
    sys.exit(main())
