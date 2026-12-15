#!/usr/bin/env python3
"""site_reserved_words.py — on the built site, a reserved word's hover text and the key's text are its one line in GRACE lang,
and its colour is its group's (units `site: a rule's fixed words explain themselves, tried on Task` and `site: the fixed
words on every pattern, one colour for each group`).

    python3 tools/linter/site_reserved_words.py [_site]     # exit 1 on any mismatch; prints each, and the counts

_plugins/reserved_words.rb reads each reserved word's line from how/GRACE-lang.md (the `Term <WORD>: <line>` declarations under
the heading Reserved words, each under its group's line) and writes it at the build: in the key, GRACE lang's own first
section, docs/how/GRACE-lang.html#reserved-words (unit `method: GRACE lang is its own overview, each section folded under a
plain summary`), and as the title of the word in a rule's code block on each page _config.yml's `reserved_words:` switches on
(`pages:` less `except:`, paths or globs). The key's old addresses, how/how-to-read-a-rule.html and each switched page's
how/how-to-read-a-rule/<page>.html, redirect to that anchor. The colours are the theme's one table of classes, its
assets/js/grace-words.js, which the build copies into the site. This check reads the grammar, the switch and the built
site, nothing else, and holds:

- the theme's table places every reserved word of the grammar, each once, and no other, so the theme's script and the build
  colour the same words alike (its groups are the grammar's, but for the time words together as Timing);
- the key: open, one entry for each word, its anchor the word in lower case with hyphens, and with it the word's line,
  word for word; each group of the table has its heading, in its group's colour and no other;
- each old address of a key redirects to the key;
- each switched page: every reserved word on a rule line carries a title, and the title is its word's line, so the hover
  text and the key's text are equal for every word, and its colour is its group's class (a group the table gives no
  colour reads as a plain word); a dressed block is not one the theme's script redraws;
- the words still copy as plain text: each rule's code block's text, the markup taken off, is the source's fenced block as
  written, and a block of no rule is not dressed;
- each bracketed name that links leads to a heading of the page with that name, and the page carries one link, to the key.

It runs in the site's workflow after the build and before the deploy, beside site_links.py.
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GRAMMAR = "how/GRACE-lang.md"
HEADING = "Reserved words"


def served(root: Path, rel: str) -> str:
    """where the build writes the page at `rel`: its own path as .html, under the prefix of _data/moves.json's `served` when
    that names the page or a folder above it (unit `site: the front and the docs split, Home first`: the docs under docs/)"""
    out = re.sub(r"\.(md|idd)$", ".html", rel)
    path = root / "_data" / "moves.json"
    if not path.exists():
        return out
    s = json.loads(path.read_text(encoding="utf-8")).get("served", {})
    if s.get("prefix") and any(rel.startswith(p) if p.endswith("/") else rel == p for p in s.get("pages", [])):
        return s["prefix"] + out
    return out


KEY = served(ROOT, GRAMMAR)                      # the key is GRACE lang's first section, under KEY_ID, where the page is served
KEY_ID = "reserved-words"
OLD_ID = "the-fixed-words"                     # the key's anchor before the rename, kept on the key
OLD_KEY = "how/how-to-read-a-rule.html"         # the key's old page, now a redirect to it
OLD_KEYS = "how/how-to-read-a-rule"             # each switched page's old key, OLD_KEYS/<page's name>.html, a redirect too
THEME = "assets/js/grace-words.js"
RULE = re.compile(r"^\s*[A-Za-z][A-Za-z' -]*? \d+[a-z]?(?:\.\d+[a-z]?)*: \S")
TAG = re.compile(r"<[^>]+>")


def grammar(root: Path) -> list[tuple[str, str, str]]:
    """each reserved word, its line and its group, in the grammar's order"""
    out: list[tuple[str, str, str]] = []
    inside = False
    group = ""
    for line in (root / GRAMMAR).read_text(encoding="utf-8").splitlines():
        h = re.match(r"^(#+) (.*)$", line)
        if h:
            if inside:
                break
            inside = h.group(2).strip() == HEADING
            continue
        if not inside:
            continue
        m = re.match(r"^Term ([A-Z]+(?: [A-Z]+)*): (.+)$", line)
        g = re.match(r"^([A-Z][^:]*):$", line)
        if m:
            out.append((m.group(1), m.group(2).strip(), group))
        elif g:
            group = g.group(1)
    return out


def words(root: Path) -> dict[str, str]:
    """each reserved word to its line, in the grammar's order"""
    return {w: l for w, l, _ in grammar(root)}


def config_lists(root: Path) -> dict[str, list[str]]:
    """the lists under `reserved_words:` in _config.yml (read by hand: the workflow's Python has no YAML library)"""
    out: dict[str, list[str]] = {}
    inside = False
    key = None
    for line in (root / "_config.yml").read_text(encoding="utf-8").splitlines():
        if not inside:
            inside = line.rstrip() == "reserved_words:"
            continue
        if line.strip() and not line.startswith(" "):
            break
        k = re.match(r"^\s+(\w+):\s*$", line)
        m = re.match(r"^\s+- (\S+)\s*$", line)
        if k:
            key = k.group(1)
            out[key] = []
        elif m and key:
            out[key].append(m.group(1))
    return out


def switched(root: Path) -> list[str]:
    """the pages `reserved_words:` switches on: each path or glob under `pages:`, less those under `except:`"""
    lists = config_lists(root)

    def expand(globs: list[str]) -> list[str]:
        return [p.relative_to(root).as_posix() for g in globs for p in sorted(root.glob(g)) if p.is_file()]

    gone = set(expand(lists.get("except", [])))
    out: list[str] = []
    for rel in expand(lists.get("pages", [])):
        if rel not in gone and rel not in out:
            out.append(rel)
    return out


def theme(site: Path) -> dict:
    """the theme's table, as the build copied it: {"surface": [...], "groups": [{"name", "words", "class"}], "classes": {...}}"""
    js = (site / THEME).read_text(encoding="utf-8")
    return json.loads(js[js.index("{"):js.rindex("}") + 1])


def check_theme(table: dict, gr: list[tuple[str, str, str]]) -> list[str]:
    """the theme's groups hold the grammar's reserved words, each once, and no other"""
    have = [w for g in table.get("groups", []) for w in g["words"]]
    want = [w for w, _, _ in gr]
    if sorted(have) != sorted(want) or len(set(have)) != len(have):
        return [f"{THEME}: the theme's words {have} are not GRACE lang's reserved words {want}; regenerate it "
                "(npm run grace-words in jtd-inks)"]
    return []


def colours(table: dict, gr: list[tuple[str, str, str]]) -> dict[str, str]:
    """each reserved word to the class it is coloured with on a rule line: its group's, or a plain word's"""
    plain = table["classes"]["plain"]
    return {w: g["class"] or plain for g in table.get("groups", []) for w in g["words"]}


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


def relinked(block: str) -> str:
    """a block with each Markdown link's address taken out: jekyll-relative-links turns `](../atoms/x.idd)` into
    `](/library/atoms/x.html)` even inside a code block, at every build, and so did the site before any block was dressed"""
    return re.sub(r"\]\((?:[^)\s]+\.(?:md|idd)|/[^)\s]*\.html)(#[^)\s]*)?\)", r"](\1)", block)


def key_section(doc: str) -> str | None:
    """the key on GRACE lang's page: its heading through the end of its fold"""
    m = re.search(r'<h3 id="%s">.*?</details>' % re.escape(KEY_ID), doc, re.S)
    return m.group(0) if m else None


def check_key(site: Path, ws: dict[str, str], table: dict | None = None,
              gr: list[tuple[str, str, str]] | None = None) -> list[str]:
    """the key: open, each word's entry and line; with the table, each group's heading in its class"""
    errs: list[str] = []
    page = site / KEY
    if not page.exists():
        return [f"{KEY}: not built"]
    doc = key_section(page.read_text(encoding="utf-8"))
    if doc is None:
        return [f"{KEY}: no key under #{KEY_ID}"]
    if not re.search(r'</h3>\s*<details class="grace-fold" open>', doc):
        errs.append(f"{KEY}#{KEY_ID}: the key is not open")
    if not re.search(r'<h3 id="%s">(?:(?!</h3>).)*id="%s"' % (re.escape(KEY_ID), re.escape(OLD_ID)), doc, re.S):
        errs.append(f"{KEY}#{KEY_ID}: the key's old anchor #{OLD_ID} is gone, so a link to it no longer lands on the key")
    for w, line in ws.items():
        anchor = w.lower().replace(" ", "-")
        m = re.search(r'<dt id="%s"[^>]*>(.*?)</dt>\s*<dd[^>]*>(.*?)</dd>' % re.escape(anchor), doc, re.S)
        if not m:
            errs.append(f"{KEY}#{KEY_ID}: no entry #{anchor} with its line for {w}")
            continue
        if text(m.group(1)).strip() != w:
            errs.append(f"{KEY}#{anchor}: the entry reads {text(m.group(1)).strip()!r}, not {w!r}")
        if text(m.group(2)) != line:
            errs.append(f"{KEY}#{anchor}: the key reads {text(m.group(2))!r}; GRACE lang reads {line!r}")
    if table is not None and gr is not None:
        for g in table.get("groups", []):
            m = next((h for h in re.finditer(r"<h4([^>]*)>(.*?)</h4>", doc, re.S) if text(h.group(2)).strip() == g["name"]), None)
            got = re.search(r'class="([^"]*)"', m.group(1)) if m else None
            tint = [c for c in got.group(1).split() if re.fullmatch(r"text-[a-z]+-\d{2,3}", c)] if got else []  # its colour
            if not m:
                errs.append(f"{KEY}#{KEY_ID}: no heading for the group {g['name']!r}")
            elif tint != ([g["class"]] if g["class"] else []):
                errs.append(f"{KEY}#{KEY_ID}: the group {g['name']!r} is headed in {' '.join(tint) or None!r}, not {g['class']!r}")
    return errs


def check_redirect(site: Path, rel: str) -> list[str]:
    """an old address of a key redirects to the key"""
    page = site / rel
    if not page.exists():
        return [f"{rel}: the key's old address answers nothing"]
    m = re.search(r'<meta http-equiv="refresh" content="0; url=([^"]+)">', page.read_text(encoding="utf-8"))
    if not m or not m.group(1).endswith(f"/{KEY}#{KEY_ID}"):
        return [f"{rel}: does not redirect to {KEY}#{KEY_ID}"]
    return []


def old_key(rel: str) -> str:
    name = re.sub(r"\.(md|idd)$", "", rel.rsplit("/", 1)[-1])
    return f"{OLD_KEYS}/{name}.html"


def check_page(root: Path, site: Path, rel: str, ws: dict[str, str], tok: re.Pattern[str],
               col: dict[str, str] | None = None) -> tuple[list[str], int, int]:
    errs: list[str] = []
    built = site / served(root, rel)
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
    for wrapper in re.findall(r'<div class="language-plaintext[^"]*">(?:(?!</pre>).)*class="reserved-word"', doc, re.S):
        errs.append(f"{rel}: a dressed block is still language-plaintext, which the theme's script would undress")
    sources = fenced((root / rel).read_text(encoding="utf-8"))
    if len(blocks) != len(sources):
        errs.append(f"{rel}: {len(blocks)} code blocks built, {len(sources)} in the source")
    for n, (block, src) in enumerate(zip(blocks, sources), 1):
        plain = text(block).rstrip("\n")
        rule = any(RULE.match(l) for l in plain.splitlines())
        spans = [(t, text(w)) for t, w in re.findall(
            r'<span class="reserved-word" title="([^"]*)">((?:<span[^>]*>[^<]*</span>|[^<])*)</span>', block)]
        if not rule:
            # a block of no rule is not dressed (a signature, the Ledger); jekyll-relative-links may rewrite a link in it
            if spans or "rule-name" in block:
                errs.append(f"{rel}: code block {n} holds no rule and is dressed")
            continue
        if relinked(plain) != relinked(src):
            errs.append(f"{rel}: code block {n} does not copy as written")
        for title, w in spans:
            if w not in ws:
                errs.append(f"{rel}: code block {n}: {w!r} is titled and is no reserved word")
            elif html.unescape(title) != ws[w]:
                errs.append(f"{rel}: code block {n}: {w} reads {html.unescape(title)!r}; the key reads {ws[w]!r}")
        for inner in re.findall(r'<span class="reserved-word" title="[^"]*">(<span[^>]*>[^<]*</span>|[^<]*)</span>', block):
            got = re.match(r'<span class="([^"]*)">([^<]*)</span>', inner)
            w = got.group(2) if got else inner
            if col is not None and w in col and (got.group(1) if got else None) != col[w]:
                errs.append(f"{rel}: code block {n}: {w} is coloured {got.group(1) if got else None!r}, not {col[w]!r}")
        found = sum(len(tok.findall(l)) for l in plain.splitlines() if RULE.match(l))
        if found != len(spans):
            errs.append(f"{rel}: code block {n} holds {found} reserved words and titles {len(spans)}")
        titled += len(spans)
        for href, inner in re.findall(r'<a class="rule-name" href="#([^"]+)">(.*?)</a>', block):
            links += 1
            name = text(inner)
            if href not in ids or heads.get(name[1:-1]) != href:
                errs.append(f"{rel}: code block {n}: {name} links to #{href}, not to its heading")
    key_links = re.findall(r'<a href="([^"]*)">How to read a rule</a>', doc)
    if len(key_links) != 1 or not key_links[0].endswith(f"/{KEY}#{KEY_ID}"):
        errs.append(f"{rel}: {len(key_links)} links to the key, not one to {KEY}#{KEY_ID}")
    return errs, titled, links


def main(argv: list[str]) -> int:
    site = Path(argv[1] if len(argv) > 1 else "_site")
    gr = grammar(ROOT)
    ws = words(ROOT)
    if not ws:
        print(f"{GRAMMAR}: no Term line under {HEADING}")
        return 1
    tok = tokens(ws)
    table = theme(site)
    if "groups" not in table or "classes" not in table:
        print(f"{THEME}: no groups or classes; the theme is older than one colour for each group of reserved words")
        return 1
    col = colours(table, gr)
    errs = check_theme(table, gr)
    errs += check_key(site, ws, table, gr)
    errs += check_redirect(site, OLD_KEY)
    pages = switched(ROOT)
    titled = links = 0
    for rel in pages:
        e, t, l = check_page(ROOT, site, rel, ws, tok, col)
        errs += e
        titled += t
        links += l
        errs += check_redirect(site, old_key(rel))
    for e in errs:
        print(e)
    print(f"{len(ws)} reserved words in {len({g for _, _, g in gr})} groups; {len(pages)} page(s) switched on, each old key a redirect: "
          f"{titled} words titled and coloured, {links} names linked; {len(errs)} mismatch(es)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
