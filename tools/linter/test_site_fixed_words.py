#!/usr/bin/env python3
"""Tests for site_fixed_words.py (units `site: a rule's fixed words explain themselves, tried on Task` and `site: the fixed
words on every pattern, one colour for each group`, and `method: GRACE lang is its own overview, each section folded under a
plain summary`, which made the key GRACE lang's first section): a small grammar, a switched page and its built site, each
mismatch once.

    python3 tools/linter/test_site_fixed_words.py
"""
from __future__ import annotations

import json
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

Term PRECEDES: comes earlier in time.

#### Standard sentences
"""

CONFIG = """title: t
fixed_words:
  pages:
    - library/atoms/*.idd
  except:
    - library/atoms/y.idd
markdown: kramdown
"""

THEME = {"surface": ["WHY", "NOTE"],
         "groups": [{"name": "Must and may", "words": ["MUST", "MUST NOT"], "class": "text-blue-700"},
                    {"name": "Conditions", "words": ["IF"], "class": "text-purple-700"},
                    {"name": "Timing", "words": ["PRECEDES"], "class": "text-green-700"}],
         "classes": {"action": "text-cyan-700", "plain": "text-neutral-600", "label": "text-neutral-400",
                     "surface": "opacity-60"}}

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

MUST = '<span class="fixed-word" title="it has to happen. Anything else is a defect."><span class="text-blue-700">MUST</span></span>'
MUST_NOT = '<span class="fixed-word" title="it is never allowed."><span class="text-blue-700">MUST NOT</span></span>'
IF = '<span class="fixed-word" title="starts the condition a rule depends on."><span class="text-purple-700">IF</span></span>'
KEY_LINK = '<p class="fixed-words-key"><a href="/how/GRACE-lang.html#the-fixed-words">How to read a rule</a></p>'
GRAY = '<span class="text-neutral-600">'


def page(rule: str = None, key_link: str = KEY_LINK) -> str:
    rule = rule if rule is not None else (
        f'<span class="text-neutral-400">Operation 1:</span>{GRAY} </span>{IF}{GRAY} the id is blank THEN </span>'
        f'<a class="rule-name" href="#add"><span class="text-cyan-700">[Add]</span></a>{GRAY} </span>{MUST_NOT}'
        f'{GRAY} write.</span>\n')
    return ('<html><body><h1 id="x">X</h1>\n' + key_link + '\n<h3 id="add">Add</h3>\n'
            '<div class="grace-rules highlighter-rouge"><div class="highlight"><pre class="highlight"><code>'
            + rule + '</code></pre></div></div>\n'
            '<div class="language-plaintext highlighter-rouge"><div class="highlight"><pre class="highlight"><code>'
            'add(id)\n  answers ok\n</code></pre></div></div></body></html>')


def key(lines: dict[str, str] | None = None, heads: dict[str, str] | None = None, regroup: bool = True,
        open_: bool = True) -> str:
    """GRACE lang's page as the build writes it: the key first, open, then a folded section"""
    lines = lines or {"MUST": "it has to happen. Anything else is a defect.", "MUST NOT": "it is never allowed.",
                      "IF": "starts the condition a rule depends on.", "PRECEDES": "comes earlier in time."}
    heads = heads or {"Must and may": "text-blue-700", "Conditions": "text-purple-700", "Timing": "text-green-700"}
    group = {"MUST": "Must and may", "MUST NOT": "Must and may", "IF": "Conditions", "PRECEDES": "Timing"}
    body, at = "", None
    for w, l in lines.items():
        if group[w] != at:
            if at is not None:
                body += "</dl>\n"
            at = group[w]
            body += f'<h4 class="{heads[at]}">{at}</h4>\n'
            if at == "Timing" and regroup:
                body += '<p class="fixed-words-regrouped">GRACE lang lists PRECEDES under Conditions; this key groups them as Timing.</p>\n'
            body += '<dl class="fixed-words-list">\n'
        body += (f'<dt id="{w.lower().replace(" ", "-")}"><span class="fixed-word-name">{w}</span></dt>'
                 f'<dd class="fixed-word-line">{l}</dd>\n')
    body += "</dl>\n"
    opened = " open" if open_ else ""
    return (f'<html><body><h1>GRACE lang</h1><h3 id="the-fixed-words">The fixed words</h3>\n'
            f'<details class="grace-fold"{opened}><summary>The words in capitals.</summary>\n{body}</details>\n<hr />\n'
            '<h3 id="1-core-principles">1. Core Principles</h3>\n<details class="grace-fold"><summary>What.</summary>\n'
            '<p>x</p>\n</details>\n</body></html>')


REDIRECT = '<meta http-equiv="refresh" content="0; url=https://example.org/how/GRACE-lang.html#the-fixed-words">'


def build(task_html: str, key_html: str, theme: dict | None = None, redirect: str = REDIRECT) -> tuple[Path, Path]:
    root = Path(tempfile.mkdtemp(prefix="fixed-words-root-"))
    (root / "how").mkdir()
    (root / "how/GRACE-lang.md").write_text(GRAMMAR, encoding="utf-8")
    (root / "_config.yml").write_text(CONFIG, encoding="utf-8")
    (root / "library/atoms").mkdir(parents=True)
    (root / "library/atoms/x.idd").write_text(SOURCE, encoding="utf-8")
    (root / "library/atoms/y.idd").write_text(SOURCE, encoding="utf-8")
    site = Path(tempfile.mkdtemp(prefix="fixed-words-site-"))
    (site / "how/how-to-read-a-rule").mkdir(parents=True)
    (site / "how/GRACE-lang.html").write_text(key_html, encoding="utf-8")
    (site / "how/how-to-read-a-rule.html").write_text(REDIRECT, encoding="utf-8")
    (site / "how/how-to-read-a-rule/x.html").write_text(redirect, encoding="utf-8")
    (site / "library/atoms").mkdir(parents=True)
    (site / "library/atoms/x.html").write_text(task_html, encoding="utf-8")
    (site / "assets/js").mkdir(parents=True)
    (site / "assets/js/grace-words.js").write_text(
        "window.GRACE_WORDS = " + json.dumps(theme or THEME, indent=2) + ";\n", encoding="utf-8")
    return root, site


def run(task_html: str, key_html: str, theme: dict | None = None, redirect: str = REDIRECT) -> list[str]:
    root, site = build(task_html, key_html, theme, redirect)
    gr = sfw.grammar(root)
    ws = sfw.words(root)
    tok = sfw.tokens(ws)
    table = sfw.theme(site)
    errs = sfw.check_theme(table, gr) + sfw.check_key(site, ws, table, gr) + sfw.check_redirect(site, sfw.OLD_KEY)
    for rel in sfw.switched(root):
        errs += sfw.check_page(root, site, rel, ws, tok, sfw.colours(table, gr))[0]
        errs += sfw.check_redirect(site, sfw.old_key(rel))
    return errs


class FixedWords(unittest.TestCase):
    def test_reads_the_grammar_and_the_switch(self) -> None:
        root, _ = build(page(), key())
        self.assertEqual(list(sfw.words(root)), ["MUST", "MUST NOT", "IF", "PRECEDES"])
        self.assertEqual([g for _, _, g in sfw.grammar(root)], ["Must and may", "Must and may", "Conditions", "Conditions"])
        self.assertEqual(sfw.switched(root), ["library/atoms/x.idd"])  # y.idd matches pages: and is excepted

    def test_a_good_build_passes(self) -> None:
        self.assertEqual(run(page(), key()), [])

    def test_a_title_that_is_not_the_line_fails(self) -> None:
        bad = page().replace("it is never allowed.", "it is not allowed.")
        self.assertTrue(any("MUST NOT reads" in e for e in run(bad, key())))

    def test_a_key_line_that_is_not_the_grammar_fails(self) -> None:
        errs = run(page(), key({"MUST": "it has to happen.", "MUST NOT": "it is never allowed.",
                                "IF": "starts the condition a rule depends on.", "PRECEDES": "comes earlier in time."}))
        self.assertTrue(any("#must: the key reads" in e for e in errs))

    def test_a_word_left_without_a_title_fails(self) -> None:
        bare = page().replace(IF, '<span class="text-purple-700">IF</span>')
        self.assertTrue(any("holds 2 fixed words and titles 1" in e for e in run(bare, key())))

    def test_a_rule_that_no_longer_copies_as_written_fails(self) -> None:
        moved = page().replace(" write.", " write it.")
        self.assertTrue(any("does not copy as written" in e for e in run(moved, key())))

    def test_a_link_to_another_heading_fails(self) -> None:
        wrong = page().replace('href="#add"', 'href="#x"')
        self.assertTrue(any("[Add] links to #x" in e for e in run(wrong, key())))

    def test_no_link_to_the_key_fails(self) -> None:
        self.assertTrue(any("0 links to the key" in e for e in run(page(key_link=""), key())))

    def test_a_link_to_the_old_key_fails(self) -> None:
        other = page(key_link='<p class="fixed-words-key"><a href="/how/how-to-read-a-rule/x.html">How to read a rule</a></p>')
        self.assertTrue(any("not one to how/GRACE-lang.html#the-fixed-words" in e for e in run(other, key())))

    def test_a_word_in_another_group_colour_fails(self) -> None:
        wrong = page().replace('<span class="text-purple-700">IF</span>', '<span class="text-blue-700">IF</span>')
        self.assertTrue(any("IF is coloured 'text-blue-700', not 'text-purple-700'" in e for e in run(wrong, key())))

    def test_a_group_heading_in_another_colour_fails(self) -> None:
        errs = run(page(), key(heads={"Must and may": "text-orange-700", "Conditions": "text-purple-700",
                                      "Timing": "text-green-700"}))
        self.assertTrue(any("'Must and may' is headed in 'text-orange-700'" in e for e in errs))

    def test_a_theme_whose_groups_drift_from_the_grammar_fails(self) -> None:
        drift = json.loads(json.dumps(THEME))
        drift["groups"][1]["words"] = ["IF", "THEN"]  # a word the grammar does not have
        self.assertTrue(any("regenerate it" in e for e in run(page(), key(), theme=drift)))

    def test_a_group_the_key_moved_without_its_line_fails(self) -> None:
        errs = run(page(), key(regroup=False))
        self.assertTrue(any("'Timing' is not GRACE lang's, and no line under it says so" in e for e in errs))

    def test_a_word_left_out_of_the_theme_fails(self) -> None:
        less = json.loads(json.dumps(THEME))
        less["groups"].pop()
        self.assertTrue(any("regenerate it" in e for e in run(page(), key(), theme=less)))

    def test_a_folded_key_fails(self) -> None:
        self.assertTrue(any("the key is not open" in e for e in run(page(), key(open_=False))))

    def test_an_old_key_that_does_not_redirect_to_the_key_fails(self) -> None:
        errs = run(page(), key(), redirect='<meta http-equiv="refresh" content="0; url=https://example.org/how/GRACE-lang.html">')
        self.assertTrue(any("how/how-to-read-a-rule/x.html: does not redirect" in e for e in errs))

    def test_a_link_relative_links_rewrote_in_a_block_still_copies(self) -> None:
        self.assertEqual(sfw.relinked("see [X](../atoms/x.idd#a) now"), sfw.relinked("see [X](/library/atoms/x.html#a) now"))
        self.assertNotEqual(sfw.relinked("see [X](x.idd) now"), sfw.relinked("see [Y](/library/atoms/x.html) now"))


if __name__ == "__main__":
    unittest.main()
