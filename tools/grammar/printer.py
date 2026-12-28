"""The printer: a rule's sentence written back from its tree, in GRACE lang as the pages write it, naming no page
(unit `grammar: one meaning has one wording, on List alone`, Scott 2026-12-27 10:58 PM Central: "can we eliminate style
from specs?"; "Make all things mean one thing").

    python3 tools/grammar/printer.py table library/atoms/list.idd   # every rule whose printed sentence is not its written one

The tree is grammar.py's (one tree for one rule). Its words are the tokens of the rule, in the order GraceCoreEng.gf
writes the tree's shape (IF .. THEN, the modal, the act, the object, the tails, a citation in parentheses); this file
puts the tokens back as a sentence, the inverse of grammar.tokenize, by these laws and no other:

  1. a sentence opens with a capital where its first token is a lowered function word (tokenize lowers one);
  2. no space before `, . ; : ) 's '` and none after `(`; a hyphen that ends a word stands against a digit after it
     (`step-2`); a full stop between two digits stands against both (`1.1`); a `(` written against its word stays so;
  3. a code span and a bracket marker give back their spaces (`[Rename_List]` is `[Rename List]`);
  4. a comma at a phrase's edge separates nothing and is not written (grammar.edge_comma: the tree drops it, as
     normalize.py does), except the one that ends the act where the object opens with a preposition and has a comma of its
     own after it: the pair sets the phrase off (`MUST find, across two versions of a list, the list id`); without the first
     the sentence reads as one phrase and then a stray comma (unit step 4, `clear beats short`). The comma is printed only
     where the act itself opened one: the written sentence's comma after the act is what the tree has dropped, and the
     printer keeps it only in that phrase (unit `atom: List, the trial page keeps ...`, step 5: a comma the page did not
     write is not added, as `MUST stand in EXACTLY ONE OF a, b` takes none);
  5. the sentence ends with a full stop.

A rule whose printed sentence differs from its written one, the tree being the same, is style: the printed one stands.
"""
from __future__ import annotations

import json
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import grammar as G  # noqa: E402

ROOT = G.ROOT
NO_SPACE_BEFORE = {",", ".", ";", ":", ")", "'s", "'"}
PREPOSITIONS = {"across", "in", "on", "within", "under", "between", "over", "at", "by", "with", "from", "through", "for",
                "against", "among", "inside", "outside", "after", "before", "throughout", "beyond", "beside", "along",
                "around", "near", "past", "upon", "into"}
TAILS = {"PER", "ONLY", "WITHIN", "BEFORE", "AFTER", "UNDER"}


ACT_OPENED = re.compile(r"\b(?:MUST|MAY)(?: NOT)? [^\s,]+,")


def act_opened(text: str) -> bool:
    """Whether the written sentence has a comma straight after the act (the word after the modal)."""
    return bool(ACT_OPENED.search(text))


def act_comma(tokens: list[str], opened: bool = False) -> list[str]:
    """Law 4's exception: the comma that ends the act, where the act opened one in the written sentence, the object opens
    with a preposition and a comma of its own follows in the object (before any tail)."""
    at = next((i for i, t in enumerate(tokens) if t in ("MUST", "MAY")), None)
    if at is None or not opened:
        return tokens
    a = at + 2 if tokens[at + 1:at + 2] == ["NOT"] else at + 1
    if a >= len(tokens) - 1 or tokens[a + 1] not in PREPOSITIONS:
        return tokens
    end = next((i for i in range(a + 1, len(tokens)) if tokens[i] in TAILS or tokens[i] in ("(", G.ATTACHED)), len(tokens))
    if "," not in tokens[a + 1:end]:
        return tokens
    return tokens[:a + 1] + [","] + tokens[a + 1:]


def detokenize(tokens: list[str], opened: bool = False) -> str:
    """The tokens of a rule back as the sentence they were read from (laws 1 to 3 and 5; law 4 is the tree's); `opened`
    says the written sentence had a comma after its act."""
    tokens = act_comma(tokens, opened)
    out: list[str] = []
    prev = ""
    for i, t in enumerate(tokens):
        attached = t == G.ATTACHED
        if attached:
            t = "("
        elif t[:1] in "`[":
            t = t.replace("_", " ")
        nxt = tokens[i + 1] if i + 1 < len(tokens) else ""
        stuck = (not out or attached or prev == "(" or t in NO_SPACE_BEFORE
                 or (prev.endswith("-") and len(prev) > 1 and t[:1].isdigit())
                 or (prev == "." and t[:1].isdigit() and len(out) > 1 and out[-2][-1:].isdigit())
                 or (t == "." and nxt[:1].isdigit() and prev[-1:].isdigit()))
        out.append(t if stuck else " " + t)
        prev = t
    s = "".join(out)
    if s and s[0].islower() and re.split(r"[ ']", s, maxsplit=1)[0] in set(G.FUNCTION_WORDS):
        s = s[0].upper() + s[1:]
    return s + "."


def written(text: str) -> str:
    """A rule's sentence as the page wrote it, its whitespace one space."""
    return re.sub(r"\s+", " ", text).strip()


def printed_rows(page: Path, root: Path = ROOT) -> list[dict]:
    """For each rule of the page: its label, its written sentence, its printed sentence (None where the rule has no one tree)."""
    doc = G.ir.parse(page, root)
    rules = [r for r in doc["rules"] if not r["text"].lstrip().startswith(("Deleted:", "PROVISIONAL:"))]
    toks = {r["label"]: G.tokenize(r["text"]) for r in rules}
    need = {t for ts in toks.values() for t in ts}
    cite = {t for ts in toks.values() for t in G.paren_tokens(ts)}
    with tempfile.TemporaryDirectory(prefix="printer-") as d:
        out = Path(d).resolve()
        pgf = G.build(page, root, out, need, cite)
        res = G.parse_many(pgf, list(toks.items()))
        one = {k: v["trees"][0] for k, v in res.items() if len(v["trees"]) == 1}
        eng = G.linearize_many(pgf, "GraceLexEng", one)
    return [{"label": r["label"], "written": written(r["text"]),
             "printed": detokenize(eng[r["label"]].split(), act_opened(r["text"])) if r["label"] in eng else None,
             "tree": one.get(r["label"])} for r in rules]


def table(page: Path, root: Path = ROOT) -> list[dict]:
    """The rules whose printed sentence is not their written one, both sentences."""
    return [r for r in printed_rows(page, root) if r["printed"] != r["written"]]


def main(argv: list[str]) -> int:
    if len(argv) >= 3 and argv[1] == "table":
        rows = printed_rows(ROOT / argv[2])
        diff = [r for r in rows if r["printed"] != r["written"]]
        print(json.dumps({"rules": len(rows), "differ": len(diff), "table": [
            {k: r[k] for k in ("label", "written", "printed")} for r in diff]}, indent=1, ensure_ascii=False))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
