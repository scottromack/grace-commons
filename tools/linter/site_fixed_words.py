#!/usr/bin/env python3
"""site_fixed_words.py — on the built site, a fixed word's hover text and the key's text are its one line in GRACE lang
(unit `site: a rule's fixed words explain themselves, tried on Task`).

    python3 tools/linter/site_fixed_words.py [_site]     # exit 1 on any mismatch; prints each, and the counts

_plugins/fixed_words.rb reads each fixed word's line from how/GRACE-lang.md (the `Term <WORD>: <line>` declarations under
the heading The fixed words) and writes it twice at the build: in the key, how/how-to-read-a-rule.html, and as the title of
the word in a rule's code block on each page _config.yml's `fixed_words: pages:` names. This check reads the grammar, the
switch and the built HTML, nothing else, and holds:

- the key: one heading for each word, its anchor the word in lower case with hyphens, and under it the word's line, word for word;
- each switched page: every fixed word on a rule line carries a title, and the title is its word's line, so the hover
  text and the key's text are equal for every word; a dressed block is not one the theme's script redraws;
- the words still copy as plain text: each rule's code block's text, the markup taken off, is the source's fenced block as
  written, and a block of no rule is not dressed;
- each bracketed name that links leads to a heading of the page with that name, and the page carries one link to the key.

It runs in the site's workflow after the build and before the deploy, beside site_links.py.
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GRAMMAR = "how/GRACE-lang.md"
HEADING = "The fixed words"
KEY = "how/how-to-read-a-rule.html"
RULE = re.compile(r"^\s*[A-Za-z][A-Za-z' -]*? \d+[a-z]?(?:\.\d+[a-z]?)*: \S")
TAG = re.compile(r"<[^>]+>")


def words(root: Path) -> dict[str, str]:
    """each fixed word to its line, in the grammar's order"""
    out: dict[str, str] = {}
    inside = False
    for line in (root / GRAMMAR).read_text(encoding="utf-8").splitlines():
        h = re.match(r"^(#+) (.*)$", line)
        if h:
            if inside:
                break
            inside = h.group(2).strip() == HEADING
            continue
        m = re.match(r"^Term ([A-Z]+(?: [A-Z]+)*): (.+)$", line) if inside else None
        if m:
            out[m.group(1)] = m.group(2).strip()
    return out


def switched(root: Path) -> list[str]:
    """the pages `fixed_words: pages:` names in _config.yml (read by hand: the workflow's Python has no YAML library)"""
    out: list[str] = []
    state = 0
    for line in (root / "_config.yml").read_text(encoding="utf-8").splitlines():
        if state == 0 and line.rstrip() == "fixed_words:":
            state = 1
        elif state == 1 and line.strip() == "pages:":
            state = 2
        elif state == 2:
            m = re.match(r"^\s+- (\S+)\s*$", line)
            if m:
                out.append(m.group(1))
            elif line.strip() and not line.startswith(" "):
                break
    return out


def tokens(ws: dict[str, str]) -> re.Pattern[str]:
    alts = "|".join(re.escape(w) for w in sorted(ws, key=len, reverse=True))
    return re.compile(r"(?<![A-Za-z0-9_])(%s)(?![A-Za-z0-9_])" % alts)


def text(fragment: str) -> str:
    return html.unescape(TAG.sub("", fragment))


def fenced(source: str) -> list[str]:
    """each fenced code block of a page's Markdown, its lines less the fence's own indentation (a block in a list item)"""
    blocks: list[str] = []
    cur: list[str] | None = None
    indent = 0
    for line in source.splitlines():
        m = re.match(r"^(\s*)```", line)
        if m:
            if cur is None:
                cur, indent = [], len(m.group(1))
            else:
                blocks.append("\n".join(cur).rstrip("\n"))
                cur = None
        elif cur is not None:
            cur.append(line[indent:] if line[:indent].strip() == "" else line.lstrip())
    return blocks


def check_key(site: Path, ws: dict[str, str]) -> list[str]:
    errs: list[str] = []
    page = site / KEY
    if not page.exists():
        return [f"{KEY}: the key was not built"]
    doc = page.read_text(encoding="utf-8")
    for w, line in ws.items():
        anchor = w.lower().replace(" ", "-")
        m = re.search(r'<h3 id="%s">(.*?)</h3>\s*<p class="fixed-word-line">(.*?)</p>' % re.escape(anchor), doc, re.S)
        if not m:
            errs.append(f"{KEY}: no heading #{anchor} with its line for {w}")
            continue
        if text(m.group(1)).strip() != w:
            errs.append(f"{KEY}#{anchor}: the heading reads {text(m.group(1)).strip()!r}, not {w!r}")
        if text(m.group(2)) != line:
            errs.append(f"{KEY}#{anchor}: the key reads {text(m.group(2))!r}; GRACE lang reads {line!r}")
    return errs


def check_page(root: Path, site: Path, rel: str, ws: dict[str, str], tok: re.Pattern[str]) -> tuple[list[str], int, int]:
    errs: list[str] = []
    built = site / re.sub(r"\.(md|idd)$", ".html", rel)
    if not built.exists():
        return [f"{rel}: not built at {built.relative_to(site)}"], 0, 0
    doc = built.read_text(encoding="utf-8")
    heads: dict[str, str] = {}                      # a heading's text to its id, the first heading of a text winning
    for i, t in re.findall(r'<h[1-6] id="([^"]+)"[^>]*>(.*?)</h[1-6]>', doc, re.S):
        heads.setdefault(text(t).strip(), i)
    ids = set(heads.values())
    titled = links = 0
    blocks = re.findall(r"<pre[^>]*><code[^>]*>(.*?)</code></pre>", doc, re.S)
    # the theme's script sets a `language-plaintext` block's HTML from its text, so a dressed block must not be one
    for wrapper in re.findall(r'<div class="language-plaintext[^"]*">(?:(?!</pre>).)*class="fixed-word"', doc, re.S):
        errs.append(f"{rel}: a dressed block is still language-plaintext, which the theme's script would undress")
    sources = fenced((root / rel).read_text(encoding="utf-8"))
    if len(blocks) != len(sources):
        errs.append(f"{rel}: {len(blocks)} code blocks built, {len(sources)} in the source")
    for n, (block, src) in enumerate(zip(blocks, sources), 1):
        plain = text(block).rstrip("\n")
        rule = any(RULE.match(l) for l in plain.splitlines())
        spans = [(t, text(w)) for t, w in re.findall(
            r'<span class="fixed-word" title="([^"]*)">((?:<span[^>]*>[^<]*</span>|[^<])*)</span>', block)]
        if not rule:
            # a block of no rule is not dressed (a signature, the Ledger); jekyll-relative-links may rewrite a link in it
            if spans or "rule-name" in block:
                errs.append(f"{rel}: code block {n} holds no rule and is dressed")
            continue
        if plain != src:
            errs.append(f"{rel}: code block {n} does not copy as written")
        for title, w in spans:
            if w not in ws:
                errs.append(f"{rel}: code block {n}: {w!r} is titled and is no fixed word")
            elif html.unescape(title) != ws[w]:
                errs.append(f"{rel}: code block {n}: {w} reads {html.unescape(title)!r}; the key reads {ws[w]!r}")
        found = sum(len(tok.findall(l)) for l in plain.splitlines() if RULE.match(l))
        if found != len(spans):
            errs.append(f"{rel}: code block {n} holds {found} fixed words and titles {len(spans)}")
        titled += len(spans)
        for href, inner in re.findall(r'<a class="rule-name" href="#([^"]+)">(.*?)</a>', block):
            links += 1
            name = text(inner)
            if href not in ids or heads.get(name[1:-1]) != href:
                errs.append(f"{rel}: code block {n}: {name} links to #{href}, not to its heading")
    key_links = re.findall(r'<a href="[^"]*/%s">How to read a rule</a>' % re.escape(KEY), doc)
    if len(key_links) != 1:
        errs.append(f"{rel}: {len(key_links)} links to the key, not one")
    return errs, titled, links


def main(argv: list[str]) -> int:
    site = Path(argv[1] if len(argv) > 1 else "_site")
    ws = words(ROOT)
    if not ws:
        print(f"{GRAMMAR}: no Term line under {HEADING}")
        return 1
    tok = tokens(ws)
    errs = check_key(site, ws)
    pages = switched(ROOT)
    titled = links = 0
    for rel in pages:
        e, t, l = check_page(ROOT, site, rel, ws, tok)
        errs += e
        titled += t
        links += l
    for e in errs:
        print(e)
    print(f"{len(ws)} fixed words in the key; {len(pages)} page(s) switched on: {titled} words titled, {links} names linked; "
          f"{len(errs)} mismatch(es)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
