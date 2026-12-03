#!/usr/bin/env python3
"""Tests for site_fixed_words.py (unit `site: a rule's fixed words explain themselves, tried on Task`): a small grammar,
a switched page and its built site, each mismatch once.

    python3 tools/linter/test_site_fixed_words.py
"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import site_fixed_words as sfw  # noqa: E402

GRAMMAR = """# GRACE lang

#### The fixed words

What each fixed word of a rule means.

Must and may:

Term MUST: it has to happen. Anything else is a defect.

Term MUST NOT: it is never allowed.

Conditions:

Term IF: starts the condition a rule depends on.

#### Standard sentences
"""

CONFIG = """title: t
fixed_words:
  pages:
    - library/atoms/x.idd
markdown: kramdown
"""

SOURCE = """# X

### Add

```
Operation 1: IF the id is blank THEN [Add] MUST NOT write.
```

```
add(id)
  answers ok
```
"""

MUST = '<span class="fixed-word" title="it has to happen. Anything else is a defect."><span class="text-orange-700">MUST</span></span>'
MUST_NOT = '<span class="fixed-word" title="it is never allowed."><span class="text-orange-700">MUST NOT</span></span>'
IF = '<span class="fixed-word" title="starts the condition a rule depends on."><span class="text-violet-700">IF</span></span>'
KEY_LINK = '<p class="fixed-words-key"><a href="/how/how-to-read-a-rule.html">How to read a rule</a></p>'


def page(rule: str = None, key_link: str = KEY_LINK) -> str:
    rule = rule if rule is not None else (
        f'<span class="opacity-50">Operation 1:</span> {IF} the id is blank THEN '
        f'<a class="rule-name" href="#add"><span class="text-sky-700">[Add]</span></a> {MUST_NOT} write.\n')
    return ('<html><body><h1 id="x">X</h1>\n' + key_link + '\n<h3 id="add">Add</h3>\n'
            '<div class="grace-rules highlighter-rouge"><div class="highlight"><pre class="highlight"><code>'
            + rule + '</code></pre></div></div>\n'
            '<div class="language-plaintext highlighter-rouge"><div class="highlight"><pre class="highlight"><code>'
            'add(id)\n  answers ok\n</code></pre></div></div></body></html>')


def key(lines: dict[str, str] | None = None) -> str:
    lines = lines or {"MUST": "it has to happen. Anything else is a defect.", "MUST NOT": "it is never allowed.",
                      "IF": "starts the condition a rule depends on."}
    body = "".join(f'<h3 id="{w.lower().replace(" ", "-")}">{w}</h3>\n<p class="fixed-word-line">{l}</p>\n'
                   for w, l in lines.items())
    return f"<html><body><h1>How to read a rule</h1>{body}</body></html>"


def build(task_html: str, key_html: str) -> tuple[Path, Path]:
    root = Path(tempfile.mkdtemp(prefix="fixed-words-root-"))
    (root / "how").mkdir()
    (root / "how/GRACE-lang.md").write_text(GRAMMAR, encoding="utf-8")
    (root / "_config.yml").write_text(CONFIG, encoding="utf-8")
    (root / "library/atoms").mkdir(parents=True)
    (root / "library/atoms/x.idd").write_text(SOURCE, encoding="utf-8")
    site = Path(tempfile.mkdtemp(prefix="fixed-words-site-"))
    (site / "how").mkdir()
    (site / "how/how-to-read-a-rule.html").write_text(key_html, encoding="utf-8")
    (site / "library/atoms").mkdir(parents=True)
    (site / "library/atoms/x.html").write_text(task_html, encoding="utf-8")
    return root, site


def run(task_html: str, key_html: str) -> list[str]:
    root, site = build(task_html, key_html)
    ws = sfw.words(root)
    errs = sfw.check_key(site, ws)
    for rel in sfw.switched(root):
        errs += sfw.check_page(root, site, rel, ws, sfw.tokens(ws))[0]
    return errs


class FixedWords(unittest.TestCase):
    def test_reads_the_grammar_and_the_switch(self) -> None:
        root, _ = build(page(), key())
        self.assertEqual(list(sfw.words(root)), ["MUST", "MUST NOT", "IF"])
        self.assertEqual(sfw.switched(root), ["library/atoms/x.idd"])

    def test_a_good_build_passes(self) -> None:
        self.assertEqual(run(page(), key()), [])

    def test_a_title_that_is_not_the_line_fails(self) -> None:
        bad = page().replace("it is never allowed.", "it is not allowed.")
        self.assertTrue(any("MUST NOT reads" in e for e in run(bad, key())))

    def test_a_key_line_that_is_not_the_grammar_fails(self) -> None:
        errs = run(page(), key({"MUST": "it has to happen.", "MUST NOT": "it is never allowed.",
                                "IF": "starts the condition a rule depends on."}))
        self.assertTrue(any("#must: the key reads" in e for e in errs))

    def test_a_word_left_without_a_title_fails(self) -> None:
        bare = page().replace(IF, '<span class="text-violet-700">IF</span>')
        self.assertTrue(any("holds 2 fixed words and titles 1" in e for e in run(bare, key())))

    def test_a_rule_that_no_longer_copies_as_written_fails(self) -> None:
        moved = page().replace(" write.", " write it.")
        self.assertTrue(any("does not copy as written" in e for e in run(moved, key())))

    def test_a_link_to_another_heading_fails(self) -> None:
        wrong = page().replace('href="#add"', 'href="#x"')
        self.assertTrue(any("[Add] links to #x" in e for e in run(wrong, key())))

    def test_no_link_to_the_key_fails(self) -> None:
        self.assertTrue(any("0 links to the key" in e for e in run(page(key_link=""), key())))


if __name__ == "__main__":
    unittest.main()
