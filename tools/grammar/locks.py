"""The grammar's three locks, counted (unit `tooling: the grammar's three locks are counted, and no page's count may rise`,
decided 2026-12-28 after Scott's talk with Gemini, 12:59 PM Central: the structured English "must be 100% locked down").

A rule with two trees fails, a rule that does not parse fails, and tree to text to tree closes: those locks stand in
grammar.py. Three more were open and counted nowhere in one place, and each page's count of them is read here:

  a. print back:     the rules whose sentence, printed from its tree by printer.py, is not the written one (a rule with no one
                     tree prints nothing, and counts);
  b. said or listed: for a page with a printed proof folder (demos/todo/<atom>/proof), the code-bearing rules (resolve.py's
                     kind `code`) the statement printer (rocq_statements.py) leaves out, each with the reason it gives. A
                     code-bearing rule that has neither a statement nor a reason is `silent`, a fault the count lists apart;
  c. closed words:   the words of a page's rules that no page Term, no shared vocabulary and no keyword supplies, so that the
                     English dictionary (DictEng) did; each with its rules, and whether a printed statement or the lowering
                     reads the rule.

grammar.py's pretest prints the three beside the page's counts in tools/grammar/locks.tsv and fails where one rose; a page
with no line there (a new page) has nothing to rise from. A unit that lowers a count writes the file again:

    python3 tools/grammar/locks.py write      # every atom page, into tools/grammar/locks.tsv (about 10 minutes)
    python3 tools/grammar/locks.py totals     # the three totals the file holds, the line measure.py prints

The file is printed, never typed; a raised count is a diff a reader sees.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TSV = HERE / "locks.tsv"
COLUMNS = ["atom", "rules", "print back", "said or listed", "silent", "closed words"]
RISING = ("print back", "said or listed", "silent", "closed words")


def slug_of(label: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", label.lower()).strip("_")


def closed_words(toks: dict[str, list[str]], lex: dict[str, str]) -> dict[str, list[str]]:
    """Each word the English dictionary supplied (no page, no shared vocabulary, no keyword), with the labels of the rules that use it."""
    out: dict[str, list[str]] = {}
    for label, ts in toks.items():
        for w in dict.fromkeys(ts):
            if lex.get(w) == "DictEng":
                out.setdefault(w, []).append(label)
    return dict(sorted(out.items()))


def print_back(rules: list[dict], one: dict[str, str], eng: dict[str, str]) -> list[str]:
    """The labels of the rules whose printed sentence is not the written one (no one tree: no print, and counted)."""
    import printer
    out = []
    for r in rules:
        k = r["label"]
        printed = printer.detokenize(eng[k].split(), printer.act_opened(r["text"])) if k in one and k in eng else None
        if printed != printer.written(r["text"]):
            out.append(k)
    return out


def proof_folder(page: Path, root: Path) -> Path | None:
    """The page's printed proof folder, where it has one: demos/todo/<atom>/proof with its statements module."""
    slug = page.stem
    folder = root / "demos" / "todo" / slug / "proof"
    return folder if page.parent.name == "atoms" and (folder / f"{slug.replace('-', '_')}_statements.v").exists() else None


def stated_labels(js: dict) -> set[str]:
    """The labels (without the [Action] a statement names) the statement printer states something for."""
    have: set[str] = set()
    for k in ("stated", "effects", "answers", "frames"):
        for s in js.get(k, []):
            have.add(re.sub(r"\s*\[[^\]]*\]\s*$", "", s))
    have.update(js.get("also", []))   # a rule another statement says with its own (Assignment Operation 28a, with 28)
    return have


def said_or_listed(page: Path, root: Path, rep: dict) -> dict | None:
    """(b) for a page with a printed proof folder: the code-bearing rules the statement printer leaves out, with its reasons,
    and the code-bearing rules it neither states nor lists."""
    folder = proof_folder(page, root)
    if folder is None:
        return None
    sys.path.insert(0, str(root / "tools" / "grace"))
    import resolve as R
    import shape_measure as S
    code = [r["label"] for r in R.run(page, rep, root) if r.get("kind") == "code"]
    js = S.rocq_refusals(root, page.stem, folder / "printed")
    if "error" in js:
        return {"error": js["error"], "code": code, "listed": [], "silent": [], "stated": []}
    listed = {r["label"]: r["why"] for r in S.refusals_of(js)}
    have = stated_labels(js)
    kept = [slug_of(s) for s in js.get("kept", [])]
    mine = lambda lab: any(k.startswith(slug_of(lab) + "_") for k in kept)  # noqa: E731
    listed_codes = [lab for lab in code if lab in listed]
    stated = [lab for lab in code if lab in have or mine(lab)]
    silent = [lab for lab in code if lab not in listed and lab not in have and not mine(lab)]
    return {"code": code, "stated": stated, "silent": silent,
            "listed": [{"label": lab, "why": listed[lab]} for lab in listed_codes],
            "listed, no reason": [lab for lab in listed_codes if not (listed[lab] or "").strip()]}


def read_by(page: Path, root: Path, said: dict | None, labels: list[str], rep: dict) -> dict[str, dict]:
    """For each rule using a closed word: whether a printed statement reads it (a statement stands for the rule) and whether
    the lowering does (the rule is code-bearing)."""
    code = set((said or {}).get("code", []))
    stated = set((said or {}).get("stated", []))
    return {lab: {"statement": lab in stated, "lowering": lab in code} for lab in labels}


def measure(page: Path, root: Path, rep: dict, rules: list[dict], toks: dict[str, list[str]], lex: dict[str, str],
            one: dict[str, str], eng: dict[str, str]) -> dict:
    """The page's three counts, the words and rules behind them, and where one rose against tools/grammar/locks.tsv."""
    back = print_back(rules, one, eng)
    said = said_or_listed(page, root, rep)
    words = closed_words(toks, lex)
    lk = {"print back": len(back), "print back, the rules": back,
          "said or listed": None if said is None else len(said["listed"]),
          "silent": None if said is None else len(said["silent"]),
          "closed words": len(words),
          "closed words, with their rules": {w: {lab: read_by(page, root, said, [lab], rep)[lab] for lab in labs}
                                             for w, labs in words.items()},
          "said": said}
    base = baseline(root).get(page.stem)
    lk["on main"] = base
    lk["rose"] = rose(lk, base)
    return lk


def rose(now: dict, base: dict | None) -> list[str]:
    """The counts that are higher than the page's on main; a page with no line there (a new page), or a count that is not stated
    on one side (no proof folder), has nothing to rise from."""
    if base is None:
        return []
    return [k for k in RISING if now.get(k) is not None and base.get(k) is not None and now[k] > base[k]]


def baseline(root: Path = ROOT) -> dict[str, dict]:
    """tools/grammar/locks.tsv as {atom: {column: int or None}}; a missing file is no baseline."""
    f = root / "tools" / "grammar" / "locks.tsv"
    if not f.exists():
        return {}
    rows = {}
    lines = f.read_text(encoding="utf-8").splitlines()
    head = lines[0].split("\t")
    for line in lines[1:]:
        cells = line.split("\t")
        if len(cells) != len(head) or cells[0] == "total":
            continue
        rows[cells[0]] = {h: (int(c) if c.strip() != "" else None) for h, c in zip(head[1:], cells[1:])}
    return rows


def line_of(slug: str, lk: dict, nrules: int) -> str:
    cell = lambda v: "" if v is None else str(v)  # noqa: E731
    return "\t".join([slug, str(nrules), str(lk["print back"]), cell(lk["said or listed"]), cell(lk["silent"]), str(lk["closed words"])])


def totals(root: Path = ROOT) -> dict[str, int]:
    rows = baseline(root)
    t = {k: sum(r[k] or 0 for r in rows.values()) for k in ("rules", *RISING)}
    t["atoms"] = len(rows)
    t["atoms with a proof folder"] = sum(1 for r in rows.values() if r["said or listed"] is not None)
    return t


def write(root: Path = ROOT, only: list[str] | None = None) -> int:
    """Every atom page (or those named): the three counts into tools/grammar/locks.tsv, and the words with their rules into
    the folder named by LOCKS_WORDS where the environment sets it."""
    import os
    import grammar
    keep = baseline(root) if only else {}
    out, words = [], []
    for page in grammar.atoms(root):
        if only and page.stem not in only:
            if page.stem in keep:
                out.append("\t".join([page.stem, str(keep[page.stem]["rules"]), *(("" if keep[page.stem][k] is None else str(keep[page.stem][k])) for k in RISING)]))
            continue
        rep = grammar.pretest(page, root)
        lk = rep["locks"]
        out.append(line_of(page.stem, lk, rep["rules"]))
        for w, labs in lk["closed words, with their rules"].items():
            for lab, flags in labs.items():
                words.append("\t".join([w, page.stem, lab, "yes" if flags["statement"] else "no", "yes" if flags["lowering"] else "no"]))
        print(f"{page.stem}: {out[-1]}", file=sys.stderr, flush=True)
    head = "\t".join(COLUMNS)
    body = sorted(out)
    tsv = [head, *body]
    nums = [[int(c) if c != "" else 0 for c in line.split("\t")[1:]] for line in body]
    tsv.append("\t".join(["total", *(str(sum(col)) for col in zip(*nums))]))
    (root / "tools" / "grammar" / "locks.tsv").write_text("\n".join(tsv) + "\n", encoding="utf-8")
    if os.environ.get("LOCKS_WORDS"):
        Path(os.environ["LOCKS_WORDS"]).write_text("word\tatom\trule\ta statement reads it\tthe lowering reads it\n" + "\n".join(sorted(words)) + "\n", encoding="utf-8")
    return 0


def main(argv: list[str]) -> int:
    if len(argv) >= 2 and argv[1] == "write":
        return write(ROOT, argv[2:] or None)
    if len(argv) >= 2 and argv[1] == "totals":
        print(json.dumps(totals(), indent=1))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
