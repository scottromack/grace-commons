"""A spec's pages, read as one text (unit `bonds: one name, eight pages`; the split gate's function, rounds/side/bonds-split-gate/).

The one function every tool reads a spec through. A spec is a page `<dir>/<name>.md`; a page with a folder of its
own beside it (`<dir>/<name>.md` + `<dir>/<name>/*.md`, the sibling form); or a folder with an index page
(`<dir>/<name>/index.md` + the folder's other pages, the folder form). Its text is the first page up to its
`## Status` heading, then each other page in its front matter's nav_order with its page header (front matter and
`# ` title line) cut, then the first page's `## Status` onward: Status stays last, so a reader that stops at
Status still reads every rule. No table maps a name to pages: the folder is the spec.

Read from the working tree (`text(path)`) or from a commit (`text_at(repo, rev, path)`), by the same join.
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path, PurePosixPath

NAV = re.compile(r"^nav_order:\s*(\d+)\s*$", re.M)
HEADER = re.compile(r"\A---\n.*?\n---\n\n?(# [^\n]*\n\n?)?", re.S)
STATUS = re.compile(r"(?m)^## Status\s*$")


class Disk:
    def read(self, p):
        p = Path(p)
        return p.read_text(encoding="utf-8") if p.is_file() else None

    def names(self, d):
        d = Path(d)
        return sorted(x.name for x in d.iterdir()) if d.is_dir() else None


class Git:
    def __init__(self, repo, rev):
        self.repo, self.rev = str(repo), rev

    def read(self, p):
        r = subprocess.run(["git", "-C", self.repo, "show", f"{self.rev}:{p}"], capture_output=True, text=True)
        return r.stdout if r.returncode == 0 else None

    def names(self, d):
        r = subprocess.run(["git", "-C", self.repo, "ls-tree", "--name-only", f"{self.rev}:{d}"],
                           capture_output=True, text=True)
        return sorted(r.stdout.split()) if r.returncode == 0 else None


def _layout(src, spec):
    """(first page, other pages in order) of the spec at `spec` (a page or a folder path)."""
    spec = PurePosixPath(str(spec))
    if spec.suffix == "":                       # the folder form, named by its folder
        first, d = spec / "index.md", spec
    elif spec.suffix != ".md":                  # an atom's page (.idd) or any other file: one page
        return spec, []
    else:
        first, d = spec, spec.with_suffix("")
        if src.names(str(d)) is None:
            return first, []
        if src.read(str(first)) is None:        # named by its old page, held in the folder form
            first = d / "index.md"
    names = src.names(str(d)) or []
    rest = [d / n for n in names if n.endswith(".md") and not n.endswith(".hist.md") and d / n != first]

    def order(p):
        m = NAV.search((src.read(str(p)) or "")[:400])
        return (int(m.group(1)) if m else 10 ** 6, p.name)
    return first, sorted(rest, key=order)


def _pieces(src, spec):
    first, rest = _layout(src, spec)
    head = src.read(str(first))
    if head is None:
        return None
    if not rest:
        return [(Path(str(first)), 1, head)]
    m = STATUS.search(head)
    cut = m.start() if m else len(head)
    out = [(Path(str(first)), 1, head[:cut])]
    for p in rest:
        t = src.read(str(p)) or ""
        h = HEADER.match(t)
        skip = h.end() if h else 0
        out.append((Path(str(p)), t[:skip].count("\n") + 1, t[skip:]))
    out.append((Path(str(first)), head[:cut].count("\n") + 1, head[cut:]))
    return out


def pages(spec) -> list[Path]:
    first, rest = _layout(Disk(), spec)
    return [Path(str(first))] + [Path(str(p)) for p in rest]


def text(spec) -> str:
    """The spec's text from the working tree."""
    return "".join(piece for _, _, piece in _pieces(Disk(), spec))


def text_at(repo, rev, spec) -> str | None:
    """The spec's text at a commit; `spec` is relative to the repository root."""
    pieces = _pieces(Git(repo, rev), spec)
    return None if pieces is None else "".join(piece for _, _, piece in pieces)


def where(spec, line: int) -> tuple[Path, int]:
    """A line of the joined text, as (page, line on that page)."""
    pieces = _pieces(Disk(), spec)
    n = 1
    for i, (page, start, piece) in enumerate(pieces):
        k = piece.count("\n")
        if line < n + k or i == len(pieces) - 1:
            return page, start + (line - n)
        n += k


def find(d: Path, name: str) -> Path:
    """The spec named `name` in folder `d`: its folder if the folder form holds it, else its page."""
    f = Path(d) / name
    return f if (f / "index.md").is_file() else f.with_suffix(".md")


def parts(spec) -> list[Path]:
    """The spec's pages after its first: read through the spec, never alone."""
    return pages(spec)[1:]
