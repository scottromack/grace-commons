#!/usr/bin/env python3
"""The typed grammar counted over every atom (unit `spec-first: the typed grammar counted over every atom`; Scott,
2026-12-30 3:42 PM Central: "and getting all ~100 atoms?"). Report only: it changes no page, no lock and no tool.

    python3 tools/grammar/typed_count.py [library/atoms/list.idd ...]     # a markdown report on stdout; every atom by default

For each atom page it runs tools/grammar/typed.py as it stands (`--json`), and counts, by that tool and not by hand:

  - its rules (a `Deleted:` or `PROVISIONAL:` rule is none): how many have one typed tree, none, and two. A rule that is
    two sentences (`[A] and [B] MUST ...`) has one tree where each sentence has one; two where one has two; none where
    one has none. A rule of one tree that does not print back to its words is counted apart;
  - of the rules with none, which are the rule's own and which are its declaration's (step 3a). A rule fails where
    the grammar cannot read the next word. It is called its declaration's where the page has a declaration line with no
    tree AND either the parser stopped at the rule's first or second word (no actor, record or action constant is there
    for any rule to begin with) or the word it stopped at, or the words just after it, are words of such a line. It is
    the rule's own where every declaration line of the page has its tree, or the stop is at a word no such line holds.
    This is a reading of the tool's own error, not a second parse: the one exact test, to parse the rule again with the
    declaration mended, is the unit that mends it;
  - its declaration lines (the entries, the signatures, the need and the offer lines, the Vocabulary's lists): the same
    three counts, and the actions whose signature (the call, the answers and the refuses line) has a tree for each line,
    which is the index of every signature (assets/design/spec-first/wide.md, *The skeleton*) for them;
  - an atom the tool stops on (the lexicon does not compile) has no count: its rules and its lines are not read at all.

Then the rules with none, by the form they lack (the shape of the sentence, its capital-letter words and the verb after
MUST, largest first), and the declaration lines with none by their form and the word the parser stopped at.
"""
from __future__ import annotations

import collections
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TYPED = HERE / "typed.py"
KEYWORD = re.compile(r"^[A-Z]{2,}$")


def run_typed(page: Path) -> dict:
    """typed.py's own report for one page, or {"stops": <its last line>} where it does not run."""
    done = subprocess.run([sys.executable, str(TYPED), str(page), "--json"], capture_output=True, text=True, cwd=ROOT)
    try:
        return json.loads(done.stdout)
    except ValueError:
        lines = [x.strip() for x in (done.stderr or done.stdout).splitlines() if x.strip()]
        why = next((x for x in lines if "failed" in x), lines[-1] if lines else "no output")
        at = re.search(r"linearization of (\w+)", done.stderr or "")
        return {"stops": why + (f" (linearization of {at.group(1)})" if at else ""), "detail": " | ".join(lines[:6])}


def stop_index(error: str | None) -> int | None:
    m = re.search(r"token (\d+)", error or "")
    return int(m.group(1)) if m else None


def words(text: str) -> set[str]:
    return {w.lower() for w in re.findall(r"[A-Za-z][A-Za-z-]*", text)}


def shape(sentence: str) -> str:
    """The form a sentence has: a marker is [A], a code span is c, a number is n, the words in capitals stay, the verb after
    MUST (NOT) stays, every other run of words is `…`."""
    toks = re.findall(r"\[[^\]]+\]|`[^`]*`|[A-Za-z][A-Za-z'-]*|\d[\d,.]*|\S", sentence)
    out, prev_must = [], False
    for t in toks:
        if t.startswith("["):
            t = "[A]"
        elif t.startswith("`"):
            t = "c"
        elif re.match(r"\d", t):
            t = "n"
        elif KEYWORD.match(t):
            prev_must = t in ("MUST", "NOT") or (prev_must and t == "NOT")
            out.append(t)
            continue
        elif prev_must:
            out.append(t.lower())
            prev_must = False
            continue
        else:
            t = "…"
        prev_must = False
        if not (t == "…" and out and out[-1] == "…"):
            out.append(t)
    return " ".join(x for x in out if x not in ("."))


def verdict_of(row: dict) -> str:
    """none, two, or one (a rule with one tree for each of its sentences); `unprinted` is one tree that does not print back."""
    vs = [p["verdict"] for p in row["parts"]]
    if not vs or "failed" in vs:
        return "none"
    if "ambiguous" in vs:
        return "two"
    if not all(p.get("prints back") for p in row["parts"]):
        return "unprinted"
    return "one"


def own_or_declaration(row: dict, failed_lines: list[dict]) -> str:
    """`declaration` or `own`, by the reading in the module's head."""
    if not failed_lines:
        return "own"
    part = next(p for p in row["parts"] if p["verdict"] == "failed")
    at = stop_index(part.get("error"))
    if at is not None and at <= 2:
        return "declaration"
    toks = re.findall(r"\[[^\]]+\]|[A-Za-z][A-Za-z'-]*", part["sentence"])
    near = {t.strip("[]").lower() for t in toks[(at or 1) - 1:(at or 1) + 2]}
    near = {w for t in near for w in words(t)} - {"the", "a", "an", "and", "of", "no", "every", "its", "each"}
    held = set().union(*(words(r["text"]) for r in failed_lines))
    return "declaration" if near & held else "own"


def left_to_others(row: dict) -> bool:
    """A rule left to others (step 7 of the unit `spec-first: every rule of Credential and Task has one tree, or is named`): a Non-goal, a Composition note,
    a Capability requirement that declares a setting (`The deployment MAY declare the string cap ...`), and (unit `spec-first: the effects of Credential and Task are read`,
    step 5) an External check, which speaks of what the atom does not keep. They say what others do, not what the atom does."""
    fam = row.get("family")
    return fam in ("Non-goal", "Composition note", "External check") or (fam == "Capability requirement" and bool(re.search(r"\bdeclare\b", row["text"])))


def signatures(lines: dict) -> tuple[int, int]:
    """(actions whose signature lines each have a tree that prints back, actions with a signature)."""
    by_entry: dict[str, list[dict]] = collections.defaultdict(list)
    for r in lines["rows"]:
        if str(r["form"]).startswith("sig"):
            by_entry[str(r["entry"]) + ":" + str(r["fence"])].append(r)
    ok = sum(1 for rs in by_entry.values() if all(r["trees"] == 1 and r.get("prints back") for r in rs))
    return ok, len(by_entry)


def count(page: Path) -> dict:
    rep = run_typed(page)
    out = {"atom": page.stem}
    if "stops" in rep:
        return {**out, "stops": rep["stops"], "detail": rep.get("detail", "")}
    lines = rep["lines"]
    failed_lines = lines["failed"]
    every = rep["rows"]
    left = [r for r in every if left_to_others(r)]
    rows = [r for r in every if not left_to_others(r)]          # the share is of the rest: what the page says of the atom, not of others
    c = collections.Counter(verdict_of(r) for r in rows)
    none_rows = [r for r in rows if verdict_of(r) == "none"]
    split = collections.Counter(own_or_declaration(r, failed_lines) for r in none_rows)
    lc = collections.Counter("one" if r["trees"] == 1 and r.get("prints back") else ("unprinted" if r["trees"] == 1 else
                                                                                       ("two" if r["trees"] > 1 else "none"))
                             for r in lines["rows"])
    sig_ok, sig_all = signatures(lines)
    return {**out, "rules": len(rows), "left": len(left), "left_typed": sum(1 for r in left if verdict_of(r) in ("one", "unprinted")), "one": c["one"], "none": c["none"], "two": c["two"], "unprinted": c["unprinted"],
            "own": split["own"], "decl": split["declaration"],
            "lines": len(lines["rows"]), "l_one": lc["one"], "l_none": lc["none"], "l_two": lc["two"],
            "l_unprinted": lc["unprinted"], "sig_ok": sig_ok, "sig_all": sig_all,
            "older": lines.get("older spelling", 0), "paragraph": lines.get("paragraph ahead of Kind", 0),
            "none_rows": [{"label": r["label"], "shape": shape(next(p["sentence"] for p in r["parts"] if p["verdict"] == "failed")),
                           "why": own_or_declaration(r, failed_lines)} for r in none_rows],
            "failed_lines": [{"form": r["form"], "entry": r.get("entry"), "at": re.sub(r"^.*failed at token \d+: ", "", r.get("error") or "no tree").strip('"')}
                             for r in failed_lines]}


def table(results: list[dict]) -> list[str]:
    head = ("| atom | rules of the atom | one tree | none | two | none: the rule's own | none: its declaration's | left to others | lines | one tree | none | two "
            "| signatures typed |")
    out = [head, "|" + "---|" * 13]
    tot = collections.Counter()
    for r in results:
        if "stops" in r:
            out.append(f"| {r['atom']} | the tool stops: {r['stops'][:70]} | | | | | | | | | | | |")
            tot["stops"] += 1
            continue
        out.append(f"| {r['atom']} | {r['rules']} | {r['one'] + r['unprinted']} | {r['none']} | {r['two']} | {r['own']} | {r['decl']} "
                   f"| {r['left']} | {r['lines']} | {r['l_one'] + r['l_unprinted']} | {r['l_none']} | {r['l_two']} | {r['sig_ok']} of {r['sig_all']} |")
        for k in ("rules", "left", "one", "unprinted", "none", "two", "own", "decl", "lines", "l_one", "l_unprinted", "l_none", "l_two",
                  "sig_ok", "sig_all", "older", "paragraph"):
            tot[k] += r[k]
        tot["atoms"] += 1
    out.append(f"| **{tot['atoms']} atoms counted** | {tot['rules']} | {tot['one'] + tot['unprinted']} | {tot['none']} | {tot['two']} "
               f"| {tot['own']} | {tot['decl']} | {tot['left']} | {tot['lines']} | {tot['l_one'] + tot['l_unprinted']} | {tot['l_none']} | {tot['l_two']} "
               f"| {tot['sig_ok']} of {tot['sig_all']} |")
    out += ["", f"Read as an older spelling of a form (the same tree, counted apart): {tot['older']} lines or entries. "
                f"Entries whose `Kind:` line follows a paragraph, passed over and not read: {tot['paragraph']}."]
    return out


def groups(results: list[dict]) -> list[str]:
    ok = [r for r in results if "stops" not in r]
    own = collections.Counter(n["shape"] for r in ok for n in r["none_rows"] if n["why"] == "own")
    decl = sum(1 for r in ok for n in r["none_rows"] if n["why"] == "declaration")
    flines = collections.Counter((f["form"], f["at"]) for r in ok for f in r["failed_lines"])
    out = [f"### Rules with none, the rule's own, by the form they lack ({sum(own.values())} rules, {len(own)} forms)", ""]
    for s, n in own.most_common(25):
        out.append(f"- {n}: `{s}`")
    if len(own) > 25:
        out.append(f"- {sum(own.values()) - sum(n for _, n in own.most_common(25))} more rules in {len(own) - 25} other forms")
    out += ["", f"### Rules with none for their declaration's sake: {decl}", ""]
    by_atom = collections.Counter({r["atom"]: sum(1 for n in r["none_rows"] if n["why"] == "declaration") for r in ok})
    out.append("The atoms with most: " + ", ".join(f"{a} {n}" for a, n in by_atom.most_common(12) if n))
    out += ["", f"### Declaration lines with none, by their form and the word the parser stopped at ({sum(flines.values())} lines)", ""]
    for (form, at), n in flines.most_common(25):
        out.append(f"- {n}: {form}, stopped at `{at}`")
    entries = len({(r["atom"], f["entry"]) for r in ok for f in r["failed_lines"] if f["entry"] not in (None, "None")})
    out.append("")
    out.append(f"The lines of one entry fail together (a heading with no tree leaves its Kind, Field of and Projection lines no entry "
               f"above them): these {sum(flines.values())} lines belong to {entries} entries and {sum(1 for r in ok for f in r['failed_lines'] if f['entry'] in (None, 'None'))} "
               f"stand with no entry.")
    stops = [r for r in results if "stops" in r]
    if stops:
        out += ["", f"### Atoms the tool stops on, none of whose rules or lines is read ({len(stops)})", ""]
        why = collections.Counter(re.sub(r"\d+", "N", r["detail"].split("|")[-1].strip()) for r in stops)
        out.append(", ".join(r["atom"] for r in stops))
        for r in stops[:1]:
            out.append("")
            out.append("The tool's own words for the first: " + r["detail"][:400])
    return out


def pages(argv: list[str]) -> list[Path]:
    given = [Path(a) if Path(a).is_absolute() else ROOT / a for a in argv if not a.startswith("--")]
    return given or sorted((ROOT / "library" / "atoms").glob("*.idd"))


def main(argv: list[str]) -> int:
    results = [count(p) for p in pages(argv)]
    print("\n".join(table(results)))
    print()
    print("\n".join(groups(results)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
