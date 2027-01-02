#!/usr/bin/env python3
"""The resolver: every phrase of every rule's tree, resolved to one of the eight shapes, from the page's
own lines (assets/design/lowering-task.md, *The resolver's eight shapes*; unit `build: Task lowers by
form, the first atom`, step 2).

    python3 tools/grace/resolve.py library/atoms/task.idd [--pretest <json>] [--json]

A phrase that resolves to nothing stops the build at that rule and names it: the rule is reported
`stop` with the phrase and why, and nothing is guessed. The eight shapes:

    input            a name on the action's signature (GRACE-lang Earned vocabulary 27, 28)
    field            a field of the addressed record (Execution Contract, the pipeline: the record a
                     rule names with no other qualifier is the one the call's key names)
    derived          a value a Term line or a policy computes from an input or a field
    constant         a bound, a default, blank or the injected now
    member           a value-set member: a state, an answer or a refusal the page declares
    lookup           a set of records, or one record, found by a key or a filter
    predicate        a test: malformed, omitted (Shared vocabulary), matches (the page's own Term), EXISTS
    effect           a verb from GRACE-lang Term effect verbs, after the modal

An app page (library/apps/<app>/index.md) is read apart, by run_app: its actions are the rows of its Actions table and
each row's atom calls, and its rules resolve to the forms the section titled "an app page" below names (the gate, the
checks, the answers); a rule addressed to the host or the deployment, and a bond instance, is not lowered here.

The trees come from tools/grammar/grammar.py's pretest (`rows[].tree`); the words in them are written as
grammar.py's fun_name writes them, decoded here.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

DETERMINERS = {"the", "a", "an", "that", "this", "its", "one", "every", "exactly", "another", "any", "each"}
QUANTIFIERS = {"EVERY": "every", "EXACTLY": "exactly", "ONE": "one", "no": "none", "another": "another"}


# ---------------------------------------------------------------- trees

def decode(name: str) -> str:
    """grammar.py's fun_name, read back: the prefix off, each _<hex>_ the character it names."""
    name = re.sub(r"^[a-z]_", "", name, count=1)
    return re.sub(r"_([0-9a-f]+)_", lambda m: chr(int(m.group(1), 16)), name)


def parse_tree(s: str):
    """A GF abstract tree as nested lists: [fun, arg, ...]; a bare name is a string."""
    toks = re.findall(r"\(|\)|[^\s()]+", s)
    pos = 0

    def expr():
        nonlocal pos
        items = []
        while pos < len(toks) and toks[pos] != ")":
            t = toks[pos]
            if t == "(":
                pos += 1
                items.append(expr())
                pos += 1  # ")"
            else:
                items.append(t)
                pos += 1
        return items[0] if len(items) == 1 else items

    return expr()


# the page's record name where it is of several words (Deletion Record's `deletion record`), plural first: words_of
# reads each as one token, as every form here compares a phrase's head word with lx.record (set by build_lexicon)
JOINED: list[list[str]] = []


def join_names(ws: list[str]) -> list[str]:
    out, i = [], 0
    while i < len(ws):
        for name in JOINED:
            if ws[i:i + len(name)] == name:
                out.append(" ".join(name))
                i += len(name)
                break
        else:
            out.append(ws[i])
            i += 1
    return out


def words_of(node) -> list[str]:
    """The words of an AWords node (a ConsW / BaseW chain), decoded."""
    out = []

    def walk(n):
        if isinstance(n, str):
            if n.startswith("w_"):
                w = decode(n)
                # a bracketed name of several words is one token, its spaces written as underscores
                out.append(w.replace("_", " ") if w.startswith("[") else w)
            return
        for x in n[1:] if n and isinstance(n[0], str) and n[0] in ("ConsW", "BaseW", "AWords") else n:
            walk(x)
    walk(node)
    return join_names(out) if JOINED else out


def atoms_of(node) -> list[list[str]]:
    """The atoms of an OAnd / OOr object (a BaseAtom / ConsAtom list), each as its words."""
    out: list[list[str]] = []

    def walk(n):
        if isinstance(n, list) and n and n[0] == "AWords":
            out.append(words_of(n))
        elif isinstance(n, list):
            for x in n[1:]:
                walk(x)
    walk(node)
    return out


# ---------------------------------------------------------------- the page's lexicon

@dataclass
class Action:
    name: str                       # Add
    sig: str                        # add
    inputs: list[str]               # ["list id", "description"]
    optional: set[str] = field(default_factory=set)
    answers: list[str] = field(default_factory=list)
    refuses: list[str] = field(default_factory=list)


@dataclass
class Lexicon:
    record: str = ""                # task
    records: str = ""               # tasks
    text: str = ""                  # the page above its Status, for rules a form reads (Verification caching 1)
    actions: dict[str, Action] = field(default_factory=dict)
    fields: dict[str, str] = field(default_factory=dict)        # phrase -> projection
    members: dict[str, str] = field(default_factory=dict)       # projection -> kind of set
    terms: dict[str, str] = field(default_factory=dict)         # name -> definition
    vsets: dict[str, str] = field(default_factory=dict)         # a set's name -> its members `a | b | c`, from `Term value sets`
    bounds: set[str] = field(default_factory=set)
    bound_text: dict[str, str] = field(default_factory=dict)   # a bound's parenthesis in Term bounds (the older form: a page whose Term line has none)

    def listed(self, name: str) -> str:
        """A name's Term line with its members in front (`active | rotated | revoked \u2014 the value a credential stores.`), for a reader that takes a
        set's members from the Term line: the line as it stands where it lists them, else the members of the `Term value sets` line put ahead of what
        the Term line says (a declaration is said once, unit `spec-first: a declaration is said once, first on List, Credential and Task`), or alone
        where the page has no such line. `terms` is unchanged: a set the page gives no Term line is no declared word, and a reader that asks
        `in lx.terms` first asks as it did. A reader that must take such a set for the word it is (a rule's `the stored terminals`, a Check's
        `IS IN the stored terminals`, a Term's set the call tests) asks `lx.vsets` after `lx.terms`, as `derived` shapes do."""
        text = self.terms.get(name, "")
        if name in self.vsets and "|" not in re.split(r" \u2014 ", text)[0]:
            return self.vsets[name] + (" \u2014 " + text if text else "")
        return text

    def bound_words(self, name: str) -> str:
        """A bound's words: its own Term line's (a declaration is said once: unit `spec-first: a declaration is said once, first on List,
        Credential and Task`), or, where the page has no such line, the parenthesis the Term bounds line gives it."""
        return self.terms.get(name, "") or self.bound_text.get(name, "")
    allocated: set[str] = field(default_factory=set)          # what the page's Identity rules have the host allocate
    declared: dict[str, str] = field(default_factory=dict)      # Shared vocabulary: word -> type
    effect_verbs: set[str] = field(default_factory=set)
    record_verbs: set[str] = field(default_factory=set)
    key: str = ""
    keys: list[str] = field(default_factory=list)               # the key's parts (`list id and item id`: two)
    identities: dict[str, str] = field(default_factory=dict)    # another record of the page -> its key
    writing: str = ""                                           # the member a writing action answers (Storage Failure)
    defaults: dict[str, str] = field(default_factory=dict)      # optional input -> the Term it takes when omitted
    field_of: dict[str, str] = field(default_factory=dict)      # a field whose entry says `Field of:` another owner (the first, where it names two)
    fields_of: dict[str, list[str]] = field(default_factory=dict)   # the same field's owners, each of them (a field two records carry: `Field of: A and B`)
    state: str = ""                 # the Term naming the record's state: `task state`, or `status` (Permissions)
    state_proj: str = "state"       # the state field's projection: state, or status
    field_sets: set[str] = field(default_factory=set)           # value sets whose members are the record's fields
    state_adjs: dict[str, list[str]] = field(default_factory=dict)  # `terminal` -> the states whose entry says so
    key_term: str = ""              # a Term naming the key's two fields (Favorite's pair), where the key is that Term


def never_stored(lx: "Lexicon", f: str) -> bool:
    """A field the atom never stores, computed at each read (Term effective status): its Term says so (`never stored`,
    `computed at each read`), or, where the term-entry cut left the Term saying only what the word names (Session,
    b036b31a), a line of the page says `the <field> is derived at each read and never stored` (its NOTE)."""
    return bool(re.search(r"\bnever stored\b|\bcomputed at each read\b", lx.terms.get(f, ""))
                or re.search(rf"\bthe {re.escape(f)} is derived at each read and never stored\b", lx.text))


def pair_list(lx: "Lexicon") -> dict | None:
    """A field the call supplies as a list of pairs (Deletion Record's `Term key values: the key values the call supplies,
    none or more, no two sharing a key word, carried as one structured input of word and value pairs ...`, with `Term key
    value: one key the destroyed record carried — a key word paired with the opaque value the destroyed record carried
    under that word`): {"input": the field, "element": the element's Term, "parts": [its word Term, "value"]}, or None.
    Each element is a pair of strings: its word, the Term the pair names, and its value, `a <element>'s value` (unit
    `proof: generated checks for Deletion Record`)."""
    for f in lx.fields:
        d = lx.terms.get(f, "")
        if not re.search(r"\bcarried as one structured input of [a-z]+ and value pairs and not as a delimited string\b", d):
            continue
        el = f[:-1] if f.endswith("s") else None
        m = re.search(r"— an? ([a-z ]+?) paired with the opaque value\b", lx.terms.get(el or "", ""))
        if el and m and m.group(1) in lx.terms:
            return {"input": f, "element": el, "parts": [m.group(1), "value"]}
    return None


def above_status(text: str) -> str:
    return text.split("\n## Status", 1)[0]


def value_set_members(terms: dict[str, str]) -> dict[str, str]:
    """The members the `Term value sets` line gives a name: `{name: "a | b | c"}` (a set's note after its members is no member); the same
    reading as tools/grace/alloy_time.py's, which keeps it for its own printer."""
    out: dict[str, str] = {}
    for part in re.split(r"(?:;|\.)\s+(?=[a-z][A-Za-z ]+ (?:=|\u2014) )", terms.get("value sets", "").rstrip(".")):
        m = re.match(r"\s*([a-z][a-z ]*?) (?:=|\u2014) (.*)", part)
        if m and "|" in m.group(2).split(" \u2014 ")[0].split(";")[0]:
            out[m.group(1)] = m.group(2).split(" \u2014 ")[0].split(";")[0].strip().rstrip(".")
    return out


# The readers of tools/grace know an answers arm in the words the pages said before the language had one form for each thing (unit `spec-first:
# what an action answers has one form for each thing`, step 5). They are told once, here, where a signature is loaded: the arm of the form is
# given them in the word they know, for the pages that were changed to the form. Nothing is copied into a second reader, and the interpreter
# takes the place of all of them later. A page not in this list says its arms as it always did (four pages already write `every`, and the
# readers know that word on them).
#   (page, action's signature name or "", arm as the signature says it, spaces for underscores) -> the word the readers know
# --- OLD_ARMS: written by rounds/side/answers-rest/script/old_arms.py; a row is kept only where a print of tools/grace moves without it ---
OLD_ARMS = {
    ('assignment', 'reassign', 'assignment id'): 'new assignment id',
    ('assignment', 'reassign_for_task', 'assignment id'): 'new assignment id',
    ('assignment', '', 'every assignment'): 'assignments',
    ('capability', '', 'every capability'): 'the matching capabilities',
    ('category', '', 'every category id'): 'categories(category_id)',
    ('category', '', 'every category(category_id, parent_category_id, category_name, position, status)'): 'categories(category_id, parent_category_id, category_name, position, status)',
    ('category', '', 'every item reference'): 'items(item_reference)',
    ('comment', '', 'every comment(comment_id, parent_comment_id, author_reference, text, added_instant, status)'): 'comments(comment_id, parent_comment_id, author_reference, text, added_instant, status)',
    ('communication', '', 'every communication'): 'communications(communication)',
    ('consent', '', 'every consent record'): 'consent records',
    ('credential', 'rotate', 'credential id'): 'new credential id',
    ('credential', '', 'every credential'): 'the matching credentials',
    ('deletion-record', '', 'every deletion record'): 'the matching deletion records',
    ('favorite', '', 'every favorite(item_reference, first_marked_instant)'): 'favorites(item_reference, first_marked_instant)',
    ('gift-card', '', 'gift_card(balance, currency)'): 'balance(balance, currency)',
    ('invitation', '', 'every invitation'): 'the matching invitations',
    ('medication-order', '', 'every order'): 'the matching orders',
    ('medication-order', 'amend', 'order id'): 'new order id',
    ('moderation', '', 'every standing(visibility, replies, placement)'): 'standings(visibility, replies, placement)',
    ('notification', '', 'every notification id'): 'notification ids',
    ('notification-preference', '', 'every preference record'): 'preference records',
    ('open-time', '', 'every span(span_id, start, end, limit)'): 'spans(span_id, start, end, limit)',
    ('ordering', '', 'every item id'): 'items(item_id)',
    ('parent-link', '', 'every child item'): 'children(child_item)',
    ('permissions', '', 'every grant'): 'the matching grants',
    ('post', '', 'every post(author_reference, title, body, status, published_instant)'): 'posts(author_reference, title, body, status, published_instant)',
    ('post', '', 'every post(post_id, author_reference, title, published_instant)'): 'posts(post_id, author_reference, title, published_instant)',
    ('post', '', 'every post(post_id, title, status)'): 'posts(post_id, title, status)',
    ('product-catalog', '', 'found(name, options, variant_ids)'): 'found(name, options, variant ids)',
    ('product-catalog', '', 'found(product_id, values)'): 'found(product id, values)',
    ('punch-card', '', 'punch_card(stamps, goal)'): 'stamps(stamps, goal)',
    ('restorable-delete', '', 'every deletion(item_reference, deleted_instant, restore_deadline)'): 'items(item_reference, deleted_instant, restore_deadline)',
    ('restorable-delete', '', 'every deletion(item_reference, restore_deadline)'): 'items(item_reference, restore_deadline)',
    ('retention-window', '', 'every retention'): 'every matching retention',
    ('role', '', 'every role name'): 'roles(role_name)',
    ('selective-disclosure', '', 'every disclosure record'): 'the matching disclosure records',
    ('session', '', 'every session'): 'the matching sessions',
    ('shipping-option', '', 'every shipping region'): 'regions(shipping_region)',
    ('shipping-option', '', 'every shipping_option(shipping_option_id, option_name)'): 'options(shipping_option_id, option_name)',
    ('signing-key-ring', '', 'every key id'): 'key ids',
    ('state-machine', '', 'every workflow id'): 'workflow ids',
    ('subscription', '', 'every subscriber ref'): 'subscriber refs',
    ('tag', '', 'every item reference'): 'items(item_reference)',
    ('tag', '', 'every tag(tag_id, tag_name)'): 'tags(tag_id, tag_name)',
    ('task', '', 'every task'): 'tasks',
    ('task', '', 'every task id'): 'task ids',
}
# --- end OLD_ARMS ---


def old_arm(arm: str, sig: str, page: Path) -> str:
    """One arm of a signature's answers line, in the word the readers know."""
    return OLD_ARMS.get((page.stem, sig, arm)) or OLD_ARMS.get((page.stem, "", arm)) or arm


# A Term line that defines its name by a condition has one form too (unit `spec-first: a name a Term line defines by a condition is read as that condition`), and the
# readers of tools/grace know these in the words the pages said before: they are given them once, where a page's Term lines are loaded. The key holds the line as it
# stands, so a definition that changes is no longer covered and its readers stop, where a row by the name alone would keep them on the old one.
#   (page, the name, its definition as the page says it, no closing period) -> the definition the readers know
OLD_DEFS = {
    ('credential', 'effective status', "[Expired] where the credential is a lapsed credential, and the stored status otherwise, computed at each read — a credential's [Effective Status]"):
        "[Expired] where the credential reads lapsed, and the stored status otherwise, computed at each read — a credential's [Effective Status]",
    ('credential', 'live', 'a credential whose expiry instant EQUALS blank OR now PRECEDES its expiry instant'):
        'the window reading of an active credential whose expiry instant EQUALS blank, OR now PRECEDES expiry instant',
    ('credential', 'lapsed', 'a credential whose expiry instant DOES NOT EQUAL blank AND now DOES NOT PRECEDE its expiry instant — the boundary instant, expiry instant equal to now, reads lapsed'):
        'the window reading of an active credential whose expiry instant DOES NOT EQUAL blank and now DOES NOT PRECEDE expiry instant; the boundary instant — expiry instant equal to now — reads lapsed',
    ('credential', 'effective-active credential', 'a credential whose status EQUALS active AND that is live'):
        'a credential whose status EQUALS active that reads live',
    ('credential', 'lapsed credential', 'a credential whose status EQUALS active AND that is lapsed'):
        'a credential whose status EQUALS active that reads lapsed',
    ('task', 'removed', 'a task whose removal instant DOES NOT EQUAL blank'):
        'of a task, carrying a removal instant',
    ('task', 'active set', 'the tasks of one list id whose task state EQUALS pending AND whose removal instant EQUALS blank'):
        "of one list, the tasks that carry the list's list id, whose task state EQUALS pending and that carry no removal instant",
}


def old_definition(name: str, body: str, page: Path) -> str:
    """One name's definition in the words the readers know (no closing period)."""
    return OLD_DEFS.get((page.stem, name, body), body)


def build_lexicon(page: Path, root: Path = ROOT) -> Lexicon:
    text = above_status(page.read_text(encoding="utf-8"))
    lx = Lexicon()
    lx.text = text
    for m in re.finditer(r"^Term ([^:]+): (.*)$", text, re.M):
        # a definition's closing period is the declaration form's (GRACE-lang Term declaration form), no word of it
        lx.terms[m.group(1).strip()] = old_definition(m.group(1).strip(), m.group(2).strip().removesuffix("."), page)
    lx.vsets = value_set_members(lx.terms)
    rec = lx.terms.get("records", "")
    # `grant record — ...` (Permissions): the rules say `grant`, as the entries' `Field of: X record` reads X; a
    # record whose own name ends in record, its Type entry so named (Deletion Record's `deletion record`), keeps it
    name = rec.split("—")[0].split(";")[0].strip().split(",")[0].strip()
    typed = re.search(rf"^#### {re.escape(name)}[ \t]*\n(?:(?!^#{{1,4}} ).)*?^Kind:[ \t]*(\w+)", text, re.M | re.I | re.S)
    lx.record = name if name and typed and typed.group(1) == "Type" else name.removesuffix(" record")
    lx.records = (lx.record[:-1] + "ies" if re.search(r"[^aeiou]y$", lx.record) else lx.record + "s") \
        if lx.record else ""
    JOINED[:] = [n.split() for n in (lx.records, lx.record) if " " in n]
    lx.allocated = set(re.findall(r"^Identity \d+: The host MUST allocate (?:a|an|the) ([a-z ]+?) (?:for \[[^\]]+\] )?"
                                  r"at the", text, re.M))
    # each bound at the list's top level, its parenthesis its definition (Session's `maximum length (the cap ...,
    # 1,024 where a deployment declares none; ...)`: a comma or a semicolon inside the parenthesis splits nothing)
    parts, depth, cur = [], 0, ""
    for ch in lx.terms.get("bounds", "").rstrip("."):
        depth += (ch == "(") - (ch == ")")
        if ch in ",;" and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    parts.append(cur)
    for b in parts:
        name = b.split(" (")[0].strip()
        if name and name != "empty":
            lx.bounds.add(name)
            if " (" in b:
                lx.bound_text[name] = b.strip()[len(name):].strip()[1:-1]
    lx.record_verbs = {v.strip() for v in lx.terms.get("record verbs", "").rstrip(".").split(",") if v.strip()}
    # value sets: "task state = pending | done; action rejection — a | b | c."
    vs = lx.terms.get("value sets", "")
    field_sets_seen: list[tuple[str, list[str]]] = []
    one_word: set[str] = set()
    # entries joined by `;` or, as Actor Identity writes them, by `. ` (`registry answer = material | ... . proof
    # check = held | failed | unavailable.`)
    # a set named for an action splits too (Permissions' `; the Grant rejection — ...`, Profile's `; the Read Profile
    # answer — ...`): before it, the members of the set ahead ran on into it (Permissions' not-active a status, so its
    # printed state union carried a member no grant stands in; unit `proof: generated checks for Permissions`)
    for part in re.split(r"(?:;|\.)\s+(?=[a-z][A-Za-z ]+ (?:=|—))", vs):
        m = re.match(r"\s*([a-z][a-z ]*?) (?:=|—) (.*)", part)
        if not m:
            continue
        for mem in m.group(2).split("|"):
            w = mem.strip().split()[0].strip(".;,") if mem.strip() else ""
            # a member of several words is kept by its first word, which never displaces a one-word member of
            # another set (Credential's `revoked by reference`, of `terminal field`, beside the status `revoked`)
            if w and (len(mem.strip().rstrip(".;,").split()) == 1 or w not in one_word):
                lx.members[w] = m.group(1).strip()
            if w and len(mem.strip().rstrip(".;,").split()) == 1:
                one_word.add(w)
        full = [x.strip().rstrip(".;,") for x in m.group(2).split("|")]
        field_sets_seen.append((m.group(1).strip(), full))
    # term entries: a heading, then Kind: Field / Member, then Projection
    for m in re.finditer(r"^####? (.+)\n\n(?:(?!#).*\n)*?Kind:\s+(\w+)\n(?:(?:Field|Member) of:\s+(.*)\n)?(?:Role:.*\n)?(?:Projection:\s+(\S+))?",
                         text, re.M):
        head, kind, of, proj = m.group(1).strip(), m.group(2), m.group(3), m.group(4)
        if kind == "Field" and proj:
            lx.fields[head.lower()] = proj
            # `Field of: Permissions`, the atom's own name, is its record's field as `Field of: List Record` is, where
            # no Field entry names the record itself (Event Log's `Field of: Event Log` is a stream's, beside `Event`)
            title = (re.search(r"^# (.+)$", text, re.M) or [None, ""])[1].strip().lower()
            owners = {o.strip().lower().removesuffix(" record") for line in re.findall(r"^Field of:\s+(.*)$", text, re.M) for o in re.split(r"\s*,\s*|\s+and\s+", line)}
            own = (lx.record, "") + ((title,) if lx.record not in owners else ())
            # (Deletion Record's `Field of: Deletion Record`: a record named for its record keeps the word)
            # `Field of: A and B` is a field two records carry (the first the one it identifies): the page's record is one of them or it is not
            names = [o.strip() for o in re.split(r"\s*,\s*|\s+and\s+", of)] if of else []
            if names and not any(n.lower() in own or n.lower().removesuffix(" record") in own for n in names):
                lx.field_of[head.lower()] = names[0]
                lx.fields_of[head.lower()] = names
        if kind == "Member" and proj:
            lx.members.setdefault(proj, (of or "").strip())
    # actions: a heading `### X`, Kind: Operation, then a signature block
    for m in re.finditer(r"^### (.+)\n(?:(?!^### ).*\n)*?```\n([a-z_]+)\(([^)]*)\)\n  answers ([^\n]*)\n(?:  refuses ([^\n]*)\n)?",
                         text, re.M):
        name, sig, args, ans, ref = m.groups()
        inputs, optional = [], set()
        for a in [x.strip() for x in args.split(",") if x.strip()]:
            opt = a.startswith("optional ")
            a = a.removeprefix("optional ").replace("_", " ")
            inputs.append(a)
            if opt:
                optional.add(a)
        # a bare arm in the signature's spelling (`answers grant_id`, Permissions' Grant) is the field phrase, as an
        # input is (`grant id`); an arm carrying fields (`items(item_id)`) keeps its projections
        arms = [old_arm(x.strip() if "(" in x else x.strip().replace("_", " "), sig, page) for x in ans.split("|")]
        for arm in arms:
            w = arm.strip().split("(")[0].strip()
            if w and " " not in w:
                lx.members.setdefault(w, f"{name.strip()} answer")
        lx.actions[name.strip()] = Action(name.strip(), sig, inputs, optional,
                                           arms,
                                           [x.strip() for x in (ref or "").split("|") if x.strip()])
    # an answers arm whose member entry's Role is Rejection is a refusal (Notification's Status Of, `answers
    # notification_record | not-known`: #### Not Known, `Role: Rejection`), and an arm naming the record's Type entry is
    # the record (`notification_record`: Term notification, `a [Notification Record]`)
    rejections = set(re.findall(r"^Kind:\s+Member\n(?:Member of:.*\n)?Role:\s+Rejection\n(?:Projection:\s+(\S+))",
                                text, re.M))
    rtype = re.search(r"\ba \[([^\]]+)\]", lx.terms.get(lx.record, ""))
    # a record named for its record (Deletion Record's `deletion record`, its Type entry so named) is answered as the signature spells it,
    # `deletion_record`, and read as `the deletion record` was: the arm that names the record whole, with its guards
    named_for_record = bool(name and typed and typed.group(1) == "Type" and lx.record.endswith(" record"))
    for a in lx.actions.values():
        if named_for_record:
            a.answers = [f"the {x}" if x == lx.record else x for x in a.answers]
        if len(a.answers) > 1 and any(x in rejections for x in a.answers[1:]):
            a.refuses += [x for x in a.answers[1:] if x in rejections and x not in a.refuses]
            a.answers = [x for x in a.answers if x not in rejections]
        if rtype and re.search(rf"^#### {re.escape(rtype.group(1))}\n\n(?:(?!#).*\n)*?Kind:\s+Type\b", text, re.M):
            a.answers = [lx.record if x == rtype.group(1).lower() else x for x in a.answers]
    # the key: "Identity N: The atom MUST identify a task by the task id." or "... a list by the list's list id."
    m = re.search(rf"^Identity \d+: The atom MUST identify an? {re.escape(lx.record)} by the "
                  rf"(?:{re.escape(lx.record)}'s )?([a-z ]+)\.$", text, re.M)
    if m:
        lx.key = m.group(1)
        # a key of two fields (Ordering Identity 2: `an entry by the entry's list id and item id`): each part a field
        lx.keys = lx.key.split(" and ") if " and " in lx.key else [lx.key]
        # (Deletion Record Identity 1: `by the destroyed pattern and the destroyed id`, each part with its article)
        lx.keys = [re.sub(r"^the ", "", k) for k in lx.keys]
        # a key a Term of the page names as two fields the record carries (Favorite Identity 1: `a favorite by the
        # favorite's pair`, Term pair: `the person reference and the item reference a favorite carries, or a call
        # names`): the key is those two fields, and no field of its own (unit `proof: generated checks for Favorite`)
        if len(lx.keys) == 1 and (mp := re.match(rf"the ([a-z ]+?) and the ([a-z ]+?) an? {re.escape(lx.record)} "
                                                 rf"carries\b", lx.terms.get(lx.keys[0], ""))) \
                and all(x in lx.fields for x in mp.groups()):
            lx.key_term, lx.keys = lx.keys[0], list(mp.groups())
        lx.key = " and ".join(lx.keys)
        for k in lx.keys:
            lx.fields.setdefault(k, k.replace(" ", "_"))
    # the page's other records and their keys (Ordering Identity 1: `a sequence by the sequence's list id`)
    for m in re.finditer(r"^Identity \d+: The atom MUST identify an? ([a-z]+) by the (?:\1's )?([a-z ]+)\.$", text, re.M):
        if m.group(1) != lx.record:
            lx.identities[m.group(1)] = m.group(2)
    # a writing action: one whose refuses line names the member the page's entry defines as the refusal `a writing
    # action answers` (Storage Failure, the Execution Contract's Step 3 failure)
    m = re.search(r"^#### .+\n\nThe refusal (?:a|any) writing action (?:answers|returns)\b(?:.*\n)*?Projection:\s+(\S+)",
                  text, re.M)
    if m:
        lx.writing = m.group(1)
    elif re.search(r"^Projection:\s+storage-failure\s*$", text, re.M):
        # a page whose entries carry no prose (the term-entry cut, 2026-12-05): the member projected as
        # `storage-failure`, which Execution Contract Read 4 says a call whose write fails answers
        lx.writing = "storage-failure"
    # carried fields: "State N: EVERY task MUST carry task id, description and addition instant."
    for m in re.finditer(rf"^State \d+: (?:EVERY|A|An) (?:[a-z]+ )?{re.escape(lx.record)} MU?S?T? ?(?:MAY )?(?:MUST )?carry (.+)\.$", text, re.M):
        for f in re.split(r",\s*|\s+(?:and|AND)\s+", m.group(1)):   # Profile's State 1 joins with AND
            # `State 15: EVERY session MUST carry a session id.`: the field is the session id, not "a session id"
            f = re.sub(r"^(?:an?|the) ", "", f.strip())
            if f:
                lx.fields.setdefault(f, f.replace(" ", "_"))
    # a value set whose members are the record's fields (Credential's `property = principal reference | ... | verifier
    # | ...`): a member of it named bare is the field
    lx.field_sets = {n for n, full in field_sets_seen if full and all(x in lx.fields for x in full)}
    # the record's state: a Term whose definition is a value set, named "<record> state"
    st = f"{lx.record} state"
    if st in lx.terms:
        lx.fields.setdefault(st, "state")
        # the members are the Term line's where it lists them (`pending | done — ...`); a Term line that does not (`recorded and
        # unfinished, or finished — a [Task State]`) leaves them to the value set (a declaration is said once)
        if "|" in lx.terms[st].split("—")[0]:
            for mem in lx.terms[st].split("—")[0].split("|"):
                lx.members.setdefault(mem.strip(), st)
    lx.state = st
    # or `status`, a value set of the page with a Field entry (Permissions, Assignment, Session, Credential, Invitation:
    # `Term value sets: status = active | revoked`, the entry #### Status)
    if st not in lx.terms and lx.fields.get("status") and any(of == "status" for of in lx.members.values()):
        lx.state, lx.state_proj = "status", lx.fields["status"]
    # the status set keeps its members where later sets name them again (Credential's `effective status = active |
    # rotated | revoked | expired` and `stored terminal = rotated | revoked`, after `status = active | rotated | revoked`)
    status_set = next((full for n, full in field_sets_seen if n == "status"), None)
    if st not in lx.terms and lx.fields.get("status") and status_set and lx.state != "status":
        lx.state, lx.state_proj = "status", lx.fields["status"]
        for x in status_set:
            if len(x.split()) == 1:
                lx.members[x] = "status"
    # an adjective the state members' own entries give (Notification's `#### Delivered`: `The terminal state of a
    # notification ...`; `#### Pending`: `The non-terminal state of ...`): `a terminal notification` is one standing in
    # any member whose entry says so
    for m in re.finditer(r"^#### (.+)\n\nThe ([a-z-]+) state of\b", text, re.M):
        mem = m.group(1).strip().lower()
        if lx.state and lx.members.get(mem) == lx.state:
            lx.state_adjs.setdefault(m.group(2), []).append(mem)
    # or a Term line naming the members alone, for a page whose entries carry no prose (the term-entry cut,
    # 2026-12-05): `Term terminal: delivered | failed | expired — ...`
    for m in re.finditer(r"^Term ([a-z-]+): ([a-z-]+(?: \| [a-z-]+)+)(?: —|\.|$)", text, re.M):
        mems = [x.strip() for x in m.group(2).split("|")]
        if (lx.state and m.group(1) not in lx.state_adjs and m.group(1) != lx.state and m.group(1) not in lx.fields
                and all(lx.members.get(x) == lx.state for x in mems)):
            lx.state_adjs[m.group(1)] = mems
    # a default an action takes: `IF the call omits the optional X THEN [A] MUST take the X as the Y.`, where
    # take is one of the page's record verbs (GRACE-lang Term effect verbs: the others keep the page's sense)
    # and Y is a Term of the page
    if "take" in lx.record_verbs:
        for m in re.finditer(r"^\w+ \d+: IF the call omits the optional ([a-z ]+) THEN \[([^\]]+)\] MUST take "
                             r"the \1 as the ([a-z ]+)\.$", text, re.M):
            inp, act, term = m.groups()
            a = lx.actions.get(act)
            if a and inp in a.optional and term in lx.terms:
                lx.defaults[inp] = term
    lx.declared.update(shared_words(root))
    gl = (root / "how" / "GRACE-lang.md").read_text(encoding="utf-8")
    m = re.search(r"^Term effect verbs: .*? — (.*?)\. A specification", gl, re.M)
    if m:
        for part in m.group(1).split(";"):
            v = part.strip().split(",")[0].strip()
            if v:
                lx.effect_verbs.add(v)
    return lx


# ---------------------------------------------------------------- resolving a phrase

@dataclass
class Res:
    shape: str
    text: str
    detail: dict = field(default_factory=dict)


class Stop(Exception):
    def __init__(self, phrase: str, why: str):
        super().__init__(f"{phrase!r}: {why}")
        self.phrase, self.why = phrase, why


ASKED = re.compile(r"the value an? .*? call carries as its ([a-z ]+?) to ask\b")


def asked_value(ws: list[str], lx: "Lexicon") -> tuple[str, str] | None:
    """(Term, field) where the phrase, with a leading `the` dropped, names a Term of the page defined as the value a
    call carries as an input to ask for something (Credential's Term no expiry), else None."""
    w = ws[1:] if ws[:1] == ["the"] else ws
    t = " ".join(w)
    m = ASKED.match(lx.terms.get(t, ""))
    return (t, m.group(1)) if m and m.group(1) in lx.fields else None


def strip_det(ws: list[str]) -> tuple[list[str], str | None]:
    q = None
    while ws and (ws[0].lower() in DETERMINERS or ws[0] in QUANTIFIERS):
        q = QUANTIFIERS.get(ws[0], q)
        ws = ws[1:]
    return ws, q


def split_commas(ws: list[str]) -> list[list[str]]:
    """The words cut at each `,` token, the tokens dropped (`a to x , b to y` is two pairs)."""
    out: list[list[str]] = [[]]
    for w in ws:
        if w == ",":
            out.append([])
        else:
            out[-1].append(w)
    return out


def held_field(val: "Res", lx: Lexicon) -> str | None:
    """The record's field a value goes into or is compared with: the field itself, the input of that name, the field
    the value stands for (`the actor id as the profile's owner`), or the field a derived value is held as (Term email:
    `held as the normalized email`; `the trimmed user name` into user name)."""
    d = val.detail
    if d.get("as") in lx.fields:
        return d["as"]
    name = d.get("field") if d.get("field") in lx.fields else d.get("input")
    if name in lx.fields:
        return name
    if val.shape == "derived":
        if isinstance(d.get("of"), dict):
            inner = d["of"]
            return held_field(Res(inner.get("shape"), inner.get("phrase"), inner.get("detail") or {}), lx)
        t = d.get("term") or ""
        hits = [f for f in lx.fields if t.endswith(" " + f) and re.search(rf"\b{re.escape(f)}\b", lx.terms.get(t, ""))]
        if len(hits) == 1:
            return hits[0]
    return name


def role_of(ws: list[str], lx: Lexicon, acts: list[Action]) -> dict | None:
    """`the prior credential`, `the successor`, `a successor` (Credential Operation 35 to 41, 58 to 64): a
    record in a role the page's Term actors names (`a successor; a prior credential`), no state and no Term
    of its own. The role whose `<role> <record> id` is a field of the record (Successor Credential Id) is the new record
    the action records; another role, in an action whose key input addresses a record, is that record."""
    core = strip_det(list(ws))[0]
    if not core or core[1:] not in ([], [lx.record]):
        return None
    r = core[0]
    # `the old assignment`, `the new assignment` (Assignment Operation 18, 19, 30b, 38): in an action that addresses a
    # record by its key and answers `new <key>` (Reassign: `answers new_assignment_id`), the new record is the one the
    # action records, the old the one its key addresses
    if r in ("new", "old") and lx.key and acts and all(f"new {lx.key}" in a.answers and lx.key in a.inputs for a in acts):
        return {"which": "new", "role": r} if r == "new" else {"which": "addressed", "role": r}
    # `the new assignment` (Assignment Operation 60 to 62): in an action that answers `new <key>` and takes no key, the
    # record looked up by another field (Reassign For Task: `reassign_for_task(task_ref, new_assignee_ref)`), the new
    # record is the one the action records all the same, and the old the one looked up
    if r in ("new", "old") and lx.key and acts \
            and all(f"new {lx.key}" in a.answers and lx.key not in a.inputs for a in acts):
        return {"which": "new", "role": r} if r == "new" else {"which": "addressed", "role": r}
    # (a field set's member is only its first word, `successor` of `successor credential id`: no state)
    # a Term of `<role> <record>` of its own is a state or a reading of the record (Credential's `lapsed credential`), no
    # role, unless it says which record it is (`the credential a [Rotate] call names by its credential id`, Credential
    # Term prior credential): that Term is the role's own line
    own = lx.terms.get(f"{r} {lx.record}")
    if (r in lx.members and lx.members[r] not in lx.field_sets) or r == lx.record \
            or (own is not None and not own.startswith(f"the {lx.record} ")) \
            or not (re.search(rf"\ban? {re.escape(r)} {re.escape(lx.record)}\b", lx.terms.get("actors", ""))
                    # or the role named alone in Term actors (`a successor`), with a Term line of its own that says which
                    # record it is (Credential Term successor: `the credential an admitted rotate records ...`)
                    or (re.search(rf"\ban? {re.escape(r)}\b", lx.terms.get("actors", ""))
                        and lx.terms.get(r, "").startswith(f"the {lx.record} "))):
        return None
    if f"{r} {lx.record} id" in lx.fields:
        return {"which": "new", "role": r}
    if acts and all(lx.key in a.inputs for a in acts):
        return {"which": "addressed", "role": r}
    return None


def seam_fn(ws: list[str], lx: Lexicon) -> str | None:
    """`the derivation function`, `the check function` (Credential Term derivation function, Term check function: `the
    deployment's function ..., declared for one credential type`): a function the deployment supplies at the seam."""
    t = " ".join(strip_det(list(ws))[0])
    return t if lx.terms.get(t, "").startswith("the deployment's function") else None


def per_value_setting(ws: list[str], lx: Lexicon) -> str | None:
    """`the default validity` (Credential Term default validity: `the duration the deployment declares for a credential
    type, ...`): a bound of Term bounds the deployment declares one value of for each value of a word, a setting per
    value. Answers the bound, or None."""
    t = " ".join(strip_det(list(ws))[0])
    return t if t in lx.bounds and PER_VALUE.match(lx.terms.get(t, "")) else None


PER_VALUE = re.compile(r"the [a-z ]+? the deployment declares for an? ([a-z ]+?)[,;]")


def as_field(r: Res, lx: Lexicon) -> Res:
    """Where a field is what the place takes (what `retain ... beyond` keeps, what `record` writes), a member of a value
    set whose members are the record's fields (Credential's `property = principal reference | ... | verifier`) is the
    field of the addressed record."""
    m = r.detail.get("member")
    if r.shape == "member" and m in lx.fields and lx.members.get(m) in lx.field_sets:
        return Res("field", r.text, {"record": lx.record, "field": m, "which": "addressed"})
    return r


def as_input(r: Res, lx: Lexicon, acts: list[Action]) -> Res:
    """A member of a value set whose members are the record's fields (Invitation's `property = ... | context | ...`),
    where the action takes an input of that field (its name, or the field's Projection): the value the call carries
    (Invitation Operation 53, `carries the context`)."""
    m = r.detail.get("member")
    if r.shape == "member" and m in lx.fields and lx.members.get(m) in lx.field_sets:
        x = next((i for i in sorted(inputs_of(acts)) if i == m or i.replace(" ", "_") == lx.fields[m]), None)
        if x:
            return Res("input", r.text, {"input": x, "field": m})
    return r


def order_keys(text: str, lx, phrase: str) -> list[dict]:
    """`addition instant , earliest first , then by task id ascending` (Task Operation 51, 53): each key a field of the
    record, rising or falling (Execution Contract Read 5)"""
    order = []
    for part in re.split(r"\s*,\s*then by\s+", text):
        m = re.fullmatch(r"(.+?)(?: , (earliest|latest) first| (ascending|descending))", part)
        if not m or m.group(1) not in lx.fields:
            raise Stop(phrase, f"no reading of {part!r} as a key of the order")
        order.append({"field": m.group(1),
                      "dir": "rising" if (m.group(2) or m.group(3)) in ("earliest", "ascending") else "falling"})
    return order


def resolve(ws: list[str], lx: Lexicon, acts: list[Action]) -> Res:
    """One phrase, as a word list, to one shape. Raises Stop where nothing on the page resolves it."""
    phrase = " ".join(ws)
    inputs = {i for a in acts for i in a.inputs}
    # `expiry instant EQUALS no expiry` (Credential Operation 85, 86): a Term naming the value a call carries as an
    # input to ask for something (Term no expiry: `the value a [Register] or [Rotate] call carries as its expiry instant
    # to ask that ...`), read before the determiners, since its name may open with one
    if (t := asked_value(ws, lx)):
        return Res("constant", phrase, {"constant": "asked value", "term": t[0], "field": t[1]})
    # `EVERY grant the filter matches , active AND revoked alike` (Permissions Operation 26): the last of the members
    # named, `alike` saying the answer holds a record in each of them the same way; a member of the record's state
    if len(ws) > 1 and ws[-1] == "alike":
        r = resolve(ws[:-1], lx, acts)
        if r.shape == "member" and lx.members.get(r.detail.get("member")) == lx.state:
            return Res("member", phrase, {**r.detail, "alike": True})
        raise Stop(phrase, "`alike` after no member of the record's state")
    core, quant = strip_det(list(ws))
    s = " ".join(core)
    if not core:
        raise Stop(phrase, "no words after the determiners")
    if core[:2] == ["call", "'s"] and len(core) > 2 and " ".join(core[2:]) in inputs:
        # `the call's destroyed pattern` (Deletion Record Operation 1): the input of that name
        return Res("input", phrase, {"input": " ".join(core[2:])})
    if (pl := pair_list(lx)) and pl["input"] in inputs:
        # `a key word`, `a key value's value` (Deletion Record Operation 29, 30): a part of any one pair of the list the
        # call supplies (pair_list), each tested on its own (unit `proof: generated checks for Deletion Record`)
        if s == pl["parts"][0] or core == pl["element"].split() + ["'s", pl["parts"][1]]:
            part = pl["parts"][0] if s == pl["parts"][0] else pl["parts"][1]
            return Res("input", phrase, {"input": pl["input"], "each": part})
        # `the count of the call's key values` (Deletion Record Operation 32): how many pairs the call supplies
        if core[:2] == ["count", "of"] and core[2:] in (["the", "call", "'s", *pl["input"].split()],
                                                         ["the", *pl["input"].split()]):
            return Res("derived", phrase, {"count of": pl["input"]})
    if core[:2] == ["record", "of"] and len(core) > 2 and " ".join(strip_det(core[2:])[0]) in inputs:
        # `a record of the destroyed pattern` (Deletion Record Operation 11): a record of the pattern the input
        # names, another pattern's, which this atom keeps none of
        return Res("foreign", phrase, {"record of": " ".join(strip_det(core[2:])[0])})
    # `the matching invitations in initiation instant order , earliest first , then by invitation id ascending`
    # (Invitation Operation 66): the records a Term names `matching <record>` (Term matching invitation: an invitation
    # the read's filter matches), in the same order
    if (m := re.fullmatch(rf"matching {re.escape(lx.records)} in ([a-z ]+?) order , earliest first , then by ([a-z ]+?) "
                          rf"ascending", s)) \
            and f"matching {lx.record}" in lx.terms and m.group(1) in lx.fields and m.group(2) in lx.fields:
        return Res("order", phrase, {"record": lx.record, "by": [m.group(1), m.group(2)], "ascending": True})
    # `the matching grants in grant instant order , earliest first , then by subject reference ascending , then by
    # action scope ascending , then by grant id ascending` (Permissions Operation 40): the records a structured input
    # matches, where the input's Term says when a record matches it (Term filter), as `EVERY matching credential` reads,
    # in the order the page names, each later key breaking the last's ties
    if (m := re.fullmatch(rf"matching {re.escape(lx.records)} in ([a-z ]+?) order , earliest first((?: , then by [a-z ]+? "
                          rf"ascending)+)", s)) \
            and any(f"a {lx.record} matches a {i}" in (lx.terms.get(i) or "") for i in inputs):
        by = [m.group(1)] + re.findall(r" , then by ([a-z ]+?) ascending", m.group(2))
        if all(f in lx.fields for f in by):
            return Res("order", phrase, {"record": lx.record, "by": by, "ascending": True})
    if len(core) > 1 and core[0] == "matching" and core[1] == lx.records and f"matching {lx.record}" in lx.terms:
        # `the matching deletion records with the earliest listing keys , up to the page size` (Deletion Record
        # Operation 15): every record of the page's Term `matching <record>`, the first ones by a Term's key, as many
        # as a bound holds
        d: dict = {"record": lx.record, "term": f"matching {lx.record}", "quant": "every"}
        rest = core[2:]
        m = re.fullmatch(r"with the earliest ([a-z ]+?)s(?: , up to the ([a-z ]+))?", " ".join(rest))
        if rest and not m:
            raise Stop(phrase, f"no reading of {' '.join(rest)!r} after the matching {lx.records}")
        if m:
            if m.group(1) not in lx.terms or (m.group(2) and m.group(2) not in lx.terms):
                raise Stop(phrase, f"no Term {m.group(1)!r} or {m.group(2)!r} on the page")
            d["earliest by"] = m.group(1)
            if m.group(2):
                d["up to"] = m.group(2)
        return Res("lookup", phrase, d)
    if len(lx.keys) > 1 and " and " in phrase:
        # `the destroyed pattern and the destroyed id` (Deletion Record Operation 4, 13): the key's parts named
        # together, each the input of its name (Identity 1), as one key
        sides = [strip_det(x.split())[0] for x in re.split(r"\s+and\s+", phrase)]
        names = [" ".join(x) for x in sides]
        if sorted(names) == sorted(lx.keys) and all(n in inputs for n in names):
            return Res("key", phrase, {"parts": {n: {"shape": "input", "text": n, "detail": {"input": n}} for n in names}})
    if len(lx.keys) > 1 and core == [lx.key_term] and all(n in inputs for n in lx.keys):
        # `for the pair` (Favorite Operation 3 to 5, 11, 14; Term pair names the key's two fields): the key's parts,
        # each the input of its name, as one key (unit `proof: generated checks for Favorite`)
        return Res("key", phrase, {"parts": {n: {"shape": "input", "text": n, "detail": {"input": n}}
                                             for n in lx.keys}})
    # `the actor id as the profile's owner` (Profile Operation 4, 6, 10): a value read as a field of the record under
    # the field's own name, the Term the value fills naming the field (Term owner: `the actor id of the person the
    # profile belongs to`); the value resolves as itself and carries the field it stands for
    if "as" in core[1:] and "'s" in core[len(core) - 1 - core[::-1].index("as"):]:
        i = len(core) - 1 - core[::-1].index("as")
        tail, _ = strip_det(core[i + 1:])
        if len(tail) >= 3 and tail[0] == lx.record and tail[1] == "'s" and " ".join(tail[2:]) in lx.fields:
            val = resolve(core[:i], lx, acts)
            return Res(val.shape, phrase, {**val.detail, "as": " ".join(tail[2:])})
    # `now as registration instant`, `reason as revocation reason` (Credential Operation 14, 43): a value recorded
    # into a field of the record named bare
    if "as" in core[1:-1]:
        i = len(core) - 1 - core[::-1].index("as")
        tail, _ = strip_det(core[i + 1:])
        if " ".join(tail) in lx.fields:
            val = resolve(core[:i], lx, acts)
            return Res(val.shape, phrase, {**val.detail, "as": " ".join(tail)})
        # `now as the prior credential's rotation instant` (Operation 38, 39): into the field of a record in a role
        if "'s" in tail and (rl := role_of(tail[:tail.index("'s")], lx, acts)) \
                and " ".join(tail[tail.index("'s") + 1:]) in lx.fields:
            val = resolve(core[:i], lx, acts)
            return Res(val.shape, phrase, {**val.detail, "as": " ".join(tail[tail.index("'s") + 1:]), "on": rl})
    # `the recorded verifier` (Credential Operation 21): the field as the record the action reads holds it
    if core[0] == "recorded" and " ".join(core[1:]) in lx.fields:
        return Res("field", phrase, {"record": lx.record, "field": " ".join(core[1:]), "which": "checked"})
    # `the credential type 's check function` (Credential Operation 21): the seam's function the deployment declares
    # for the value the call carries
    if "'s" in core and (fn := seam_fn(core[core.index("'s") + 1:], lx)):
        return Res("constant", phrase, {"constant": "seam function", "function": fn,
                                        "for": resolve(core[:core.index("'s")], lx, acts).__dict__})
    # `the credential carrying the latest registration instant among the pair 's credentials effective-active at the
    # verify 's reading , and , where two such credentials share that instant , ... the one whose credential id comes
    # first in ascending order` (Credential Operation 70): one record chosen among those a Term of the page names for
    # the pair, by a field's latest value and a tie-break (Execution Contract Logic confinement 10)
    if (m := re.fullmatch(rf"{re.escape(lx.record)} carrying the latest ([a-z ]+?) among the ([a-z ]+?) 's "
                          rf"{re.escape(lx.records)} ([a-z-]+) at the ([a-z ]+?) 's reading , and , where two such "
                          rf"{re.escape(lx.records)} share that instant , against the one whose ([a-z ]+?) comes first "
                          rf"in ascending order", s)) \
            and m.group(1) in lx.fields and m.group(5) in lx.fields and f"{m.group(3)} {lx.record}" in lx.terms \
            and m.group(2) in lx.terms:
        return Res("lookup", phrase, {"record": lx.record, "which": "checked", "among": f"{m.group(3)} {lx.record}",
                                      "for": m.group(2), "latest": m.group(1), "tie": m.group(5), "ascending": True})
    # a record in a role (role_of), and a field or a Term of it: `the successor 's credential id`, `the prior
    # credential 's pair` (Term pair: `principal reference and credential type together`), `the successor 's derived
    # verifier`
    if (rl := role_of(ws, lx, acts)):
        return Res("lookup", phrase, {"record": lx.record, **rl})
    if "'s" in core and (rl := role_of(core[:core.index("'s")], lx, acts)):
        tail = core[core.index("'s") + 1:]
        t = " ".join(tail)
        if t in lx.fields:
            return Res("field", phrase, {"record": lx.record, "field": t, **rl})
        if t in lx.terms and (m := re.match(r"([a-z ]+?) and ([a-z ]+?) together\b", lx.terms[t])) \
                and m.group(1) in lx.fields and m.group(2) in lx.fields:
            return Res("fields", phrase, {"record": lx.record, "fields": [m.group(1), m.group(2)], "term": t, **rl})
        inner = resolve(tail, lx, acts)
        return Res(inner.shape, phrase, {**inner.detail, "on": rl})
    # `EXACTLY ONE OF permitted , denied` (Permissions Operation 16): the action's answer arms, each a member, which
    # the signature's answers line already gives as the answer's type; no branch of its own
    if ws[:3] == ["EXACTLY", "ONE", "OF"]:
        arms = [w for w in ws[3:] if w not in (",", "AND", "OR", "and", "or")]
        if arms and all(a in lx.members for a in arms) and acts \
                and all(set(arms) <= {x.split("(")[0].strip() for x in a.answers} for a in acts):
            return Res("arms", phrase, {"one of": arms})
        raise Stop(phrase, f"EXACTLY ONE OF: {arms} are not the answer arms of {[a.name for a in acts]}")
    # `denied for a pair no active grant matches` (Permissions Operation 18): an answer member, given where no record
    # the phrase names matches the Term (Term matches of the page compares the record with it)
    if len(core) > 4 and core[0] in lx.members and core[1] == "for" and core[-1] == "matches" and "no" in core:
        k = core.index("no")
        t = " ".join(strip_det(core[2:k])[0])
        if t in lx.terms and "matches" in lx.terms:
            rec = resolve(["an", *core[k + 1:-1]], lx, acts)
            if rec.shape == "lookup":
                return Res("member", phrase, {"member": core[0], "of": lx.members[core[0]],
                                              "where": {"none": rec.detail, "matches": t}})
        raise Stop(phrase, f"no reading of {phrase!r} as an answer where nothing matches")
    # `a string input` (Permissions String 6 and 7): every input of the action that holds a string, each compared on
    # its own (Term string cap: the bound on a string input's length)
    # (`a string input of the call`, Deletion Record Operation 14, 19, 28: the same, of the action the rule names)
    if s in ("string input", "string input of the call"):
        ins = [i for a in acts for i in a.inputs if lx.declared.get(i) in (None, "opaque")]
        # where the page's Term string input lists what it covers (Credential's `a reference, credential type OR reason
        # — every caller-supplied string this atom accepts beside material`), the inputs it names: by their own name,
        # their field's, or a field a listed Term names (Term reference: `credential id, principal reference, ...`)
        if (ts := lx.terms.get("string input")):
            kinds = [re.sub(r"^(?:an?|the) ", "", x.strip()) for x in re.split(r",\s*|\s+OR\s+", ts.split(" — ")[0])]
            def field_of_input(i):
                return next((f for f, pj in lx.fields.items() if f == i or pj == i.replace(" ", "_")), i)
            def covered(i):
                f = field_of_input(i)
                return any(k in (i, f) or (k in lx.terms and re.search(rf"(?:^|, | OR ){re.escape(f)}(?:,| OR | —|$)",
                                                                       lx.terms[k].split(" — ")[0])) for k in kinds)
            narrowed = [i for i in ins if covered(i)]
            if narrowed:
                ins = narrowed
        # (Deletion Record's Term string input also names `a key word` and `a key value's value`: the parts of each pair
        # of the list the call supplies, pair_list, where the action takes it; unit `proof: generated checks for
        # Deletion Record`)
        each = []
        if (ts := lx.terms.get("string input")) and (pl := pair_list(lx)) and any(pl["input"] in a.inputs for a in acts):
            kinds = [re.sub(r"^(?:an?|the) ", "", x.strip()) for x in re.split(r",\s*|\s+OR\s+", ts.split(" — ")[0])]
            each = [{"input": pl["input"], "each": p} for p, k in zip(pl["parts"], (pl["parts"][0], f"{pl['element']}'s value"))
                    if k in kinds]
        if ins:
            return Res("inputs", phrase, {"inputs": list(dict.fromkeys(ins)), "any": True, **({"each": each} if each else {})})
        raise Stop(phrase, "a string input: the action takes none")
    # `none for a task reference with no active assignment` (Assignment Operation 26): an answer member, given where no
    # record the lookup after `with no` names carries the input
    if len(core) > 5 and core[0] in lx.members and core[1] == "for" and "with" in core and "," not in core \
            and core[core.index("with") + 1:core.index("with") + 2] == ["no"]:
        k = core.index("with")
        x = resolve(core[2:k], lx, acts)
        if x.shape == "input":
            rec = resolve(["an", *core[k + 2:], "for", *core[2:k]], lx, acts)
            if rec.shape == "lookup":
                return Res("member", phrase, {"member": core[0], "of": lx.members[core[0]], "where": {"none": rec.detail}})
        raise Stop(phrase, f"no reading of {phrase!r} as an answer where no record carries the input")
    # `EVERY assignment carrying the task reference, none for a blank one` (Assignment Operation 27): the answer, and a
    # case its condition already covers (a blank input matches no record), kept for the tests as `, ... included` is
    if core[-6:] == [",", "none", "for", "a", "blank", "one"] and len(core) > 6:
        head = resolve(ws[:len(ws) - 6], lx, acts)
        return Res(head.shape, phrase, {**head.detail, "included": ["a blank one"]})
    # `<answer>, <cases> included` (Event Log Operation 29, "answer none, a blank or malformed event id and a
    # malformed supplied stream included"): the answer is the head; the tail names cases the rule's condition already
    # covers, kept for the tests and adding no branch to the code
    if core[-1] == "included" and "," in core and core.index(","):
        i = core.index(",")
        head = resolve(ws[:len(ws) - len(core) + i], lx, acts)
        tail = " ".join(core[i + 1:-1])
        cases = [c for c in re.split(r"\s*,\s*|\s+and\s+(?=(?:an?|the)\s)", tail) if c]
        return Res(head.shape, phrase, {**head.detail, "included": cases})
    # `the X the call carries or takes`: the input as carried, or the default it takes where the call omits it
    # (the page's own take rule, Lexicon.defaults)
    if s.endswith(" the call carries or takes"):
        x = " ".join(core[:-5])
        if x in inputs and x in lx.defaults:
            return Res("input", phrase, {"input": x, "defaulted": lx.defaults[x]})
        raise Stop(phrase, f"carries or takes: no rule of the page has the call take a {x!r} where it omits one")
    # GRACE-lang Term effect verbs, give: "a value the host allocates" — "the list id the host allocated for the
    # call", the record's key the host allocates at the seam (the page's own Identity rule allocating it)
    # `the memo id the host supplied for the call` (Idempotency Result Memo Operation 3; Compensating Workflow, Message Delivery and
    # Quorum say it too): the same value, said with the page's other verb for the id the host gives the call
    if s.endswith(" the host allocated for the call") or s.endswith(" the host supplied for the call"):
        x = " ".join(core[:-6])
        if x == lx.key:
            return Res("constant", phrase, {"constant": "allocated", "field": x})
        # a second value the host allocates for the call, named by an Identity rule of the page (Session Identity 13,
        # `The host MUST allocate a session id for [Issue] at the atom's seam`; Operation 62)
        if x in lx.fields and x in lx.allocated:
            return Res("constant", phrase, {"constant": "allocated", "field": x})
        raise Stop(phrase, f"host allocated: {x!r} is not the record's key {lx.key!r}")
    # `the session token digest of the session token the host allocates` (Session Operation 58): the record's key,
    # the digest of a value an Identity rule has the host allocate, supplied at the seam as the key is
    if (m := re.fullmatch(r"(.+?) of the (.+?) the host allocates", s)) and m.group(1) == lx.key \
            and m.group(2) in lx.allocated:
        return Res("constant", phrase, {"constant": "allocated", "field": lx.key, "of": m.group(2)})
    # `an item id a writing action is given` (Ordering Operation 1): the input, named with the action that is given it
    if s.endswith(" a writing action is given") and lx.writing:
        x = " ".join(core[:-5])
        if x in inputs:
            return Res("input", phrase, {"input": x})
        raise Stop(phrase, f"a writing action is given: {x!r} is no input of a writing action")
    # Earned vocabulary 28: "the X the call carries", "a supplied X"
    if s.endswith(" the call carries"):
        # (`another task in the active set of the list id the call carries`, Task Operation 90: `another` kept, so the
        # set leaves out the addressed record, as `of the task's list` keeps it in Operation 9)
        return resolve(ws[:-3] if quant == "another" else core[:-3], lx, acts) if " ".join(core[:-3]) not in inputs else Res("input", phrase, {"input": " ".join(core[:-3])})
    if core[0] == "supplied" and " ".join(core[1:]) in inputs:
        return Res("input", phrase, {"input": " ".join(core[1:])})
    # `a supplied expiry instant` (Credential Operation 5, 12, 80): the field named for the input that fills it (Expiry
    # Instant projects expires_at, the signature's optional input), as the call carries it
    if core[0] == "supplied" and (f := " ".join(core[1:])) in lx.fields \
            and (x := next((i for i in sorted(inputs) if i.replace(" ", "_") == lx.fields[f]), None)):
        return Res("input", phrase, {"input": x, "field": f, "supplied": True,
                                     **({"optional": True} if any(x in a.optional for a in acts) else {})})
    # `unbounded` (Credential Operation 13, 71): the value a bound's Term says it may take in place of a duration
    # (Term default validity: `which EXCEEDS zero OR EQUALS unbounded`)
    if s == "unbounded" and (b := next((b for b in sorted(lx.bounds) if "EQUALS unbounded" in lx.terms.get(b, "")), None)):
        return Res("constant", phrase, {"constant": "unbounded", "of bound": b})
    # `an empty sequence for a well-formed <input> matching nothing` (Event Log Operation 16): the records answer,
    # empty, where no record matches the input; the condition is the input's, well-formed (its malformed guard
    # answers first)
    if (m := re.fullmatch(r"empty sequence(?: for (?:a |the )?well-formed (.+?) matching nothing)?", s)):
        if m.group(1) and m.group(1) not in inputs:
            raise Stop(phrase, f"an empty sequence for {m.group(1)!r}, no input of the action")
        return Res("constant", phrase, {"constant": "empty", **({"unmatched": m.group(1)} if m.group(1) else {})})
    # `answer no session` (Session Operation 53, 61): the empty answer of an action that answers records
    if ws == ["no", lx.record] and any(lx.records in a.answers or any(lx.records in x for x in a.answers) for a in acts):
        return Res("constant", phrase, {"constant": "empty"})
    # `EVERY session the filter matches` (Session Operation 37): the records a structured input matches, where the
    # input's Term says when a record matches it (Term filter: `a session matches a filter when ...`)
    if len(core) == 4 and core[0] == lx.record and core[1] == "the" and core[3] == "matches" \
            and core[2] in inputs and f"a {lx.record} matches a {core[2]}" in (lx.terms.get(core[2]) or ""):
        return Res("lookup", phrase, {"record": lx.record, "every": True, "matches input": core[2]})
    # `the filter's value on principal reference` (Session Operation 61): the value a structured input names on a field
    if len(core) >= 5 and core[1:4] == ["'s", "value", "on"] and core[0] in inputs \
            and " ".join(core[4:]) in lx.fields:
        return Res("input", phrase, {"input": core[0], "on field": " ".join(core[4:])})
    # `a filter names a field whose value` (Session Operation 53, `... EQUALS blank`): the value on any field the
    # structured input names, compared as the rule compares it
    if len(core) == 6 and core[0] in inputs and core[1:] == ["names", "a", "field", "whose", "value"]:
        return Res("input", phrase, {"input": core[0], "on field": "any named"})
    # `the maximum length of principal reference` (Session Operation 61; String 6: the cap of that field's string input)
    if "of" in core and " ".join(core[:core.index("of")]) in lx.bounds and " ".join(core[core.index("of") + 1:]) in lx.fields:
        b, f = " ".join(core[:core.index("of")]), " ".join(core[core.index("of") + 1:])
        return Res("constant", phrase, {"bound": b, "of field": f, "term": lx.bound_words(b)})
    # `the sessions in issuance instant order , earliest first , then by session id ascending` (Session Operation 64):
    # the records the action answers, in the order the page names (Execution Contract Read 5)
    if (m := re.fullmatch(rf"{re.escape(lx.records)} in ([a-z ]+?) order , earliest first , then by ([a-z ]+?) ascending", s)) \
            and m.group(1) in lx.fields and m.group(2) in lx.fields:
        return Res("order", phrase, {"record": lx.record, "by": [m.group(1), m.group(2)], "ascending": True})
    # `favorites by first marked instant , earliest first , then by item reference` (Favorite Operation 25, citing
    # Execution Contract Logic confinement 10 for the string's order): the records the action answers, by the two fields
    # the page names, each rising (unit `proof: generated checks for Favorite`)
    if lx.key_term and (m := re.fullmatch(rf"{re.escape(lx.records)} by ([a-z ]+?) , earliest first , then by "
                                          rf"([a-z ]+?)", s)) and m.group(1) in lx.fields and m.group(2) in lx.fields:
        return Res("order", phrase, {"record": lx.record, "by": [m.group(1), m.group(2)], "ascending": True})
    # `the token digest of the call` (Invitation Operation 15): a Term the page says is computed at the seam (Term token
    # digest: `the digest of an invitation token, computed at the seam`), of the token the call carries: a value the
    # seam supplies for the call (Execution Contract Logic confinement 8)
    if (m := re.fullmatch(r"(.+?) of the call", s)) and m.group(1) in lx.terms and m.group(1) in lx.fields \
            and (d := re.match(r"the digest of an? ([a-z ]+?), computed at the seam\b", lx.terms[m.group(1)])):
        of = next((i for i in sorted(inputs) if lx.fields.get(d.group(1)) == i.replace(" ", "_")), None)
        if of is None:
            raise Stop(phrase, f"the {m.group(1)} of the call: the action takes no {d.group(1)}")
        return Res("constant", phrase, {"constant": "supplied", "term": m.group(1), "field": m.group(1),
                                        "digest of": of})
    # constants the grammar and the Execution Contract name
    if s in ("blank", "now", "injected now", "zero duration"):
        return Res("constant", phrase, {"constant": s})
    if s.startswith("injected now") or s == "the injected now":
        return Res("constant", phrase, {"constant": "now"})
    # `an empty list` (Notification Operation 33): the empty answer of an action answering a list, a Term of the page
    # naming the values of every record it finds (Term notification ids: `the [Notification Id] values of every ...`)
    if s == "empty list" and acts and all(re.match(r"the \[[^\]]+\] values of every\b", lx.terms.get(a.answers[0], ""))
                                          for a in acts if a.answers):
        return Res("constant", phrase, {"constant": "empty"})
    # `an empty list` (Favorite Operation 24): the empty answer of an action answering a list of its own answer's
    # member, carrying fields (`answers favorites(item_reference, first_marked_instant)`, Term value sets: the List
    # answer) (unit `proof: generated checks for Favorite`)
    if s == "empty list" and lx.key_term and acts and all(
            len(a.answers) == 1 and (m := re.fullmatch(r"([a-z]+)\(([a-z_, ]+)\)", a.answers[0]))
            and lx.members.get(m.group(1)) == f"{a.name} answer" for a in acts):
        return Res("constant", phrase, {"constant": "empty"})
    # `an empty list for a person reference no marked favorite carries` (Favorite Operation 18): the records answer,
    # empty, where no record standing in the member carries the input (unit `proof: generated checks for Favorite`)
    if lx.key_term and (m := re.fullmatch(rf"empty list for (?:a |an |the )?([a-z ]+?) no ([a-z]+) "
                                          rf"{re.escape(lx.record)} carries", s)) \
            and m.group(1) in inputs and lx.members.get(m.group(2)) == lx.state:
        return Res("constant", phrase, {"constant": "empty", "unmatched": m.group(1), "state": m.group(2)})
    # `an empty list for a <input> whose <record> holds no <record>` (Ordering Operation 7): the records answer, empty,
    # where no record carries the input; the filter answers none by form
    if (m := re.fullmatch(r"empty list for (?:a |an |the )?([a-z ]+?) whose ([a-z]+) holds no ([a-z]+)", s)):
        if m.group(1) not in inputs or lx.identities.get(m.group(2)) != m.group(1) or m.group(3) != lx.record:
            raise Stop(phrase, f"an empty list for {m.group(1)!r}: no input naming a {m.group(2)!r} of {m.group(3)!r}")
        return Res("constant", phrase, {"constant": "empty", "unmatched": m.group(1)})
    # `the whole numbers from the first place to the last` (Ordering Operation 4): the range between two Terms of the
    # page, the second naming the head noun the first does (`first place`, `last place`)
    if (m := re.fullmatch(r"whole numbers from the (\w+) ([a-z ]+) to the (\w+)", s)):
        a, n, b = m.groups()
        if f"{a} {n}" in lx.terms and f"{b} {n}" in lx.terms:
            return Res("derived", phrase, {"range": {"from": f"{a} {n}", "to": f"{b} {n}"}, "of": "whole numbers"})
        raise Stop(phrase, f"whole numbers: no Terms {a + ' ' + n!r} and {b + ' ' + n!r} on the page")
    # `the item in the sequence` (Ordering Operation 3): the key part the owner names, scoped to the other record
    if "in" in core and (k := key_owner(core[:core.index("in")], lx, inputs)):
        sq = in_sequence(core[core.index("in"):], lx, inputs)
        if sq:
            return Res("input", phrase, {"input": k, "names": k[:-3], "in": sq})
    # `the place of the item's entry` (Ordering Operation 2): a field of the record a key part's owner holds
    if "of" in core and "'s" in core and core.index("of") < core.index("'s"):
        i, j = core.index("of"), core.index("'s")
        f = " ".join(core[:i])
        k = key_owner(core[i + 1:j], lx, inputs)
        if k and core[j + 1:] == [lx.record] and f in lx.fields:
            return Res("field", phrase, {"record": lx.record, "field": f, "which": "addressed", "owner": k})
    # a value-set member: a state, an answer, a refusal (an answer arm spelled as an input or a field of the page,
    # Ordering's `answers place`, reads as the input or the field)
    if len(core) == 1 and core[0] in lx.members and not (lx.members[core[0]].endswith(" answer")
                                                         and (core[0] in inputs or core[0] in lx.fields)):
        return Res("member", phrase, {"member": core[0], "of": lx.members[core[0]]})
    # an optional input named with its mark: "the optional window"
    if core[0] == "optional" and " ".join(core[1:]) in inputs:
        return Res("input", phrase, {"input": " ".join(core[1:]), "optional": True})
    # Earned vocabulary 27: a name on the action's signature
    if s in inputs:
        return Res("input", phrase, {"input": s})
    # a field named bare, where the action's input is the field's Projection (Permissions Operation 4, `subject
    # reference EQUALS blank`: Subject Reference projects subject_ref, the signature's name): the value the call carries
    if s in lx.fields and (x := next((i for i in sorted(inputs) if i.replace(" ", "_") == lx.fields[s]), None)):
        return Res("input", phrase, {"input": x, "field": s})
    # a bound or a default: Term bounds, or a Term whose definition sets a value where none is declared
    if s in lx.bounds or (s in lx.terms and re.search(r"where a deployment declares none|\d", lx.terms[s] or "")
                          and ("cap" in s or "default" in s)):
        return Res("constant", phrase, {"bound": s, "term": lx.bound_words(s)})
    # `the pair's subject reference` (Permissions String 7): a member of a Term the page defines as `one <field> with
    # one <field>` (Term pair), the value the call carries for it: the input that is the field's name, or whose name is
    # the field's Projection (Subject Reference projects subject_ref, the signature's input; Earned vocabulary 27)
    if "'s" in core and (t := " ".join(core[:core.index("'s")])) in lx.terms \
            and not owner_record(core[:core.index("'s")], lx) \
            and (mem := " ".join(core[core.index("'s") + 1:])) \
            in re.findall(r"\bone ([a-z ]+?)(?= with\b|,| —|$)", lx.terms[t] or ""):
        x = next((i for i in sorted(inputs) if mem in lx.fields
                  and (i == mem or i.replace(" ", "_") == lx.fields[mem])), None)
        if x:
            return Res("input", phrase, {"input": x, "member of": t})
        raise Stop(phrase, f"{mem!r}, a member of Term {t}, is no field an input of the action carries")
    # `the item's entry` (Ordering Ordering 4): the record a key part's owner holds, addressed by the call's key parts
    if "'s" in core and core[core.index("'s") + 1:] == [lx.record] and (k := key_owner(core[:core.index("'s")], lx, inputs)):
        return Res("lookup", phrase, addressed(lx, inputs, {"owner": k}))
    # `the task reference's active assignment` (Assignment Operation 59): the record in the state carrying the input's
    # value, as `the active assignment for the task reference` reads
    if "'s" in core and len(core) == core.index("'s") + 3 and lx.members.get(core[-2]) == lx.state \
            and core[-1] == lx.record:
        try:
            v = as_input(resolve(core[:core.index("'s")], lx, acts), lx, acts)
        except Stop:
            v = None
        if v is not None and v.shape == "input" and held_field(v, lx) in lx.fields:
            return Res("lookup", phrase, {"record": lx.record, "filter": {"state": core[-2], "carrying": v.__dict__},
                                          "quant": quant, "for": True})
    # possessive: "the task's description", "that task's task id" (the addressed record, or the named one)
    if "'s" in core and owner_record(core[:core.index("'s")], lx):
        i = core.index("'s")
        owner, tail = core[:i], core[i + 1:]
        o, ostate = owner_record(owner, lx)
        t = " ".join(tail)
        first = ws[0].lower() if ws else ""
        which = first if first in ("that", "another", "a", "an", "every") else "addressed"
        if o == lx.record and (t in lx.fields or t.replace(" ", "_") in lx.fields.values()):
            st = {} if not ostate else {"states": lx.state_adjs[ostate]} if ostate in lx.state_adjs else {"state": ostate}
            return Res("field", phrase, {"record": o, "field": t, "which": which, **st})
        # `the notification's stored fields` (Notification Operation 17): every field the record carries, as it stands
        if o == lx.record and t == "stored fields":
            return Res("fields", phrase, {"record": o, "every": True, "which": which, "stored": True})
        # `the actor's actor id` (Actor Identity Operation 47): a field of the page's other record (an Identity rule
        # names it, and its field entry says `Field of: Actor`)
        if o in lx.identities and t in lx.fields and (lx.field_of.get(t) or "").lower() == o:
            return Res("field", phrase, {"record": o, "field": t, "which": which})
        # `the entry's new place` (Ordering Operation 10): the field as the call leaves it
        if o == lx.record and tail[:1] == ["new"] and " ".join(tail[1:]) in lx.fields:
            return Res("field", phrase, {"record": o, "field": " ".join(tail[1:]), "which": which, "new": True})
        # `EVERY entry's item id, first place to last` (Ordering Operation 6): the field of every record, in the order
        # of the field two Terms of the page bound (`first place`, `last place`), rising
        if o == lx.record and "," in tail and (m := re.fullmatch(r"(.+) , first ([a-z ]+) to last", t)) \
                and m.group(1) in lx.fields and m.group(2) in lx.fields \
                and f"first {m.group(2)}" in lx.terms and f"last {m.group(2)}" in lx.terms:
            return Res("field", phrase, {"record": o, "field": m.group(1), "which": which,
                                         "order": {"field": m.group(2), "dir": "rising"}})
        # "the task's list": the thing the record's "<x> id" field names (Shared vocabulary: "the one value naming a <x>")
        if o == lx.record and f"{t} id" in lx.fields and f"{t} id" in lx.declared:
            return Res("field", phrase, {"record": o, "field": f"{t} id", "which": which, "names": t})
        raise Stop(phrase, f"no field {t!r} of {o!r} on the page")
    # a field of the addressed record, named with no owner (Execution Contract, the pipeline)
    if s in lx.fields:
        return Res("field", phrase, {"record": lx.record, "field": s, "which": "addressed"})
    # a derived value: "normalized X", where the page normalizes (its record verbs) and X resolves
    if core[0] == "normalized" and "normalize" in lx.record_verbs:
        inner = resolve(core[1:], lx, acts)
        return Res("derived", phrase, {"by": "normalize", "of": inner.__dict__})
    # `cached verification result` (Actor Identity Operation 32, 41, Verification caching 5): what a rule of the page
    # says an implementation MAY cache (`Verification caching 1: An implementation MAY cache a verification result
    # ...`), a store the build may keep or not
    # `the cached result without the seam's proof check` (Verification caching 5): the answer the cache holds, the
    # named seam value not taken (the cache a rule of the page says an implementation MAY keep)
    if core[:2] == ["cached", "result"] and (mm := re.search(r"^([A-Za-z ]+ \d+): An implementation MAY cache an? ([a-z ]+?) "
                                                             r"against\b", lx.text, re.M)):
        rest = core[2:]
        if rest and rest[0] != "without":
            raise Stop(phrase, "no reading after the cached result")
        return Res("derived", phrase, {"cache": mm.group(2), "may": mm.group(1), "answer": True,
                                       **({"without": " ".join(w for w in rest[1:] if w not in ("the", "seam", "'s"))}
                                          if rest else {})})
    if core[:1] == ["cached"] and (m := re.search(rf"^([A-Za-z ]+ \d+): An implementation MAY cache an? "
                                                   rf"{re.escape(' '.join(core[1:]))}\b", lx.text, re.M)):
        return Res("derived", phrase, {"cache": " ".join(core[1:]), "may": m.group(1)})
    # a value the app supplies at the seam: a Term defined `the <field> the app supplies at the seam` (Execution
    # Contract Logic confinement 3: the host injects it), naming the record's field it fills
    if s in lx.terms and (m := re.match(r"the ([a-z ]+?) the app supplies at the seam\b", lx.terms[s])) \
            and m.group(1) in lx.fields:
        return Res("constant", phrase, {"constant": "supplied", "term": s, "field": m.group(1)})
    # `the proof the deployment supplies at the seam` (Actor Identity Operation 1): a field of the record named with the
    # seam that supplies it, the rule itself saying so (Execution Contract Logic confinement 3)
    if (m := re.fullmatch(r"([a-z ]+?) the (?:app|deployment|host) supplies at the seam", s)) and m.group(1) in lx.fields:
        return Res("constant", phrase, {"constant": "supplied", "term": m.group(1), "field": m.group(1)})
    # a field of one <owner> per <noun>: `the <term> of <phrase>`, the Term defined `of a <noun>, ...` and its entry a
    # Field of another owner (Event Log's next sequence number, one for each stream); `EVERY <noun> other than X` names
    # every such field but X's
    if "of" in core:
        i = core.index("of")
        x = " ".join(core[:i])
        d = lx.terms.get(x, "")
        m = re.match(r"of an? ([a-z]+),", d)
        if m and x in lx.field_of:
            per = m.group(1)
            rest = core[i + 1:]
            # the record's field the term's value is (`the sequence number the next event ... carries`): the field the
            # definition names first after its `of a <noun>,`, other than the noun itself
            after = d[m.end():]
            hits = [(mm.start(), f) for f in lx.fields if f not in (x, per)
                    for mm in [re.search(rf"\bthe {re.escape(f)}\b", after)] if mm]
            names = min(hits)[1] if hits else None
            base = {"field": x, "owner": lx.field_of[x], "per": per, **({"names": names} if names else {})}
            if rest[:1] == ["EVERY"] and rest[1:2] == [per] and rest[2:4] == ["other", "than"]:
                return Res("field", phrase, {**base, "every": True, "except": resolve(rest[4:], lx, acts).__dict__})
            return Res("field", phrase, {**base, "of": resolve(rest, lx, acts).__dict__})
    # `the grant id of that grant` (Permissions Operation 33): a field of the record the rule names, `that` pointing
    # back to the record its condition found
    if "of" in core and " ".join(core[:core.index("of")]) in lx.fields:
        i = core.index("of")
        rest, _ = strip_det(core[i + 1:])
        det = core[i + 1].lower() if len(core) > i + 1 else ""
        # `the task id of the task the call takes out` (Task Operation 76): the field of each record the action's
        # take-out names
        if rest == [lx.record, "the", "call", "takes", "out"]:
            return Res("field", phrase, {"record": lx.record, "field": " ".join(core[:i]), "which": "taken out"})
        if rest == [lx.record]:
            return Res("field", phrase, {"record": lx.record, "field": " ".join(core[:i]),
                                         "which": det if det in ("that", "another", "a", "an", "every") else "addressed"})
        # `the notification id of EVERY pending notification carrying the recipient reference` (Notification Operation
        # 19): the field of each record a lookup finds, a list
        if det == "every" and (rest[1:2] == [lx.record] or rest[:1] == [lx.record]):
            lk = resolve(core[i + 1:], lx, acts)
            if lk.shape == "lookup" and lk.detail.get("record") == lx.record:
                return Res("lookup", phrase, {**lk.detail, "every": True, "project": " ".join(core[:i])})
    # `new assignee reference` (Assignment Operation 17, 38): a Term whose entry is a Parameter of the action, its
    # Projection the signature's name (`Projection: new_assignee_ref`), is the value the call carries
    if s in lx.terms and (m := re.search(rf"^#### {re.escape(s)}\n\n(?:(?!#).*\n)*?Kind:\s+Parameter\n(?:.*\n)*?"
                                         rf"Projection:\s+(\S+)", lx.text, re.M | re.I)) \
            and (x := m.group(1).replace("_", " ")) in inputs:
        return Res("input", phrase, {"input": x, "parameter": s})
    if s in lx.terms and s not in ("records", "record verbs", "value sets", "bounds", "terms", "actors",
                                   "cadences", "qualifiers", "cited"):
        d = lx.terms[s]
        if re.match(r"(of one |of two |the tasks |an? \[)", d) or "carry" in d or "EQUALS" in d:
            return Res("lookup" if ("tasks" in d or "the tasks" in d) else "derived", phrase, {"term": s, "definition": d})
        return Res("derived", phrase, {"term": s, "definition": d})
    # `the empty materials` (Credential Operation 2, 31): a Term's plural, the set of what the Term defines (Term empty
    # material: `material that is absent OR of size zero ...`), as IS IN compares a value with it
    if s.endswith("s") and s[:-1] in lx.terms and not lx.terms[s[:-1]].startswith(("the ", "of ")):
        return Res("derived", phrase, {"term": s[:-1], "definition": lx.terms[s[:-1]], "set": True})
    # a set whose Term line the declaration said once took away (`Term stored terminal: accepted | declined | revoked.`, its members now on the
    # `Term value sets` line alone) is the Term it was, its definition its members: where no Term of the page names the word, a set of the vocabulary line does
    for w, plural in ((s, False), (s[:-1], True)):
        if w in lx.vsets and w not in lx.terms and (not plural or s.endswith("s")):
            return Res("derived", phrase, {"term": w, "definition": lx.vsets[w], **({"set": True} if plural else {})})
    # `no task ids` (Task Operation 59): an answer of a field's values that holds none
    if quant == "none" and s.endswith("s") and s[:-1] in lx.fields:
        return Res("constant", phrase, {"constant": "empty list", "of": s[:-1]})
    # a set or one record: "a task in the active set of the list id the call carries",
    # "EVERY task carrying the list id", "a pending task", "the tasks"
    if core[0] in (lx.record, lx.records) or (len(core) > 1 and core[1] in (lx.record, lx.records)):
        j = core.index(lx.record) if lx.record in core else core.index(lx.records)
        adj = core[:j]
        rest = core[j + 1:]
        # `EVERY matching credential` (Credential Operation 51): the records a structured input matches, where the
        # input's Term says when a record matches it (Term filter), as Session's `EVERY session the filter matches`
        if adj == ["matching"] and not rest and (x := next((i for i in sorted(inputs) if
                                                            f"a {lx.record} matches a {i}" in (lx.terms.get(i) or "")), None)):
            return Res("lookup", phrase, {"record": lx.record, "every": True, "matches input": x})
        filt: dict = {}
        for a in adj:
            if a in lx.members:
                filt["state"] = a
            elif re.search(rf"\b{re.escape(a)}\b", lx.terms.get("qualifiers", "")) and a in lx.terms:
                # a qualifier the page declares (Term qualifiers; Event Log's `landed`, Term landed)
                filt.setdefault("qualifiers", []).append(a)
            else:
                raise Stop(phrase, f"no member or term {a!r} on the page")
        # `the <records> by <field>, rising` (Event Log Invariant 5.2): the order of an answer
        if rest[:1] == ["by"] and len(rest) > 3 and rest[-2] == "," and rest[-1] in ("rising", "falling") \
                and " ".join(rest[1:-2]) in lx.fields:
            return Res("lookup", phrase, {"record": lx.record, "filter": filt, "quant": quant,
                                          "order": {"field": " ".join(rest[1:-2]), "dir": rest[-1]}})
        # `of a <field> other than <value>` (Event Log Invariant 5.4): the records whose field is not the value
        if rest[:1] == ["of"] and "other" in rest and rest[rest.index("other") + 1:rest.index("other") + 2] == ["than"]:
            i = rest.index("other")
            f = " ".join(strip_det(rest[1:i])[0])
            if f in lx.fields:
                filt["not carrying"] = {"field": f, "value": resolve(rest[i + 2:], lx, acts).__dict__}
                return Res("lookup", phrase, {"record": lx.record, "filter": filt, "quant": quant})
        # `of <value> [the <actor>'s <input> matches]` (Event Log Invariant 5.1): the records carrying a value the
        # app supplies at the seam in its field, and matching the call's input where the tail says so
        if rest[:1] == ["of"]:
            tail_at = next((k for k in range(2, len(rest)) if rest[k] == "the" and rest[-1] == "matches"),
                           len(rest))
            v = resolve(rest[1:tail_at], lx, acts)
            if v.shape == "constant" and v.detail.get("constant") == "supplied":
                filt["carrying"] = {"field": v.detail["field"], "value": v.__dict__}
                tail = rest[tail_at:]
                if tail:
                    every_input = inputs | {i for a in lx.actions.values() for i in a.inputs}
                    if not (len(tail) >= 4 and tail[-1] == "matches" and "'s" in tail and
                            " ".join(tail[tail.index("'s") + 1:-1]) in every_input):
                        raise Stop(phrase, f"no reading of {' '.join(tail)!r} after the supplied value")
                    filt["matches"] = " ".join(tail[tail.index("'s") + 1:-1])
                return Res("lookup", phrase, {"record": lx.record, "filter": filt, "quant": quant})
        # `, in order of addition instant, earliest first, then by task id ascending` (Task Operation 51): the order of
        # an answer, each key a field rising or falling (Execution Contract Read 5)
        order = None
        if "in" in rest and rest[rest.index("in") - 1:rest.index("in") + 3] == [",", "in", "order", "of"]:
            i = rest.index("in")
            order = order_keys(" ".join(rest[i + 3:]), lx, phrase)
            rest = rest[:i - 1]
        # `EVERY task the call takes out` (Task Operation 51, 76): the records the action's own take-out names
        if rest == ["the", "call", "takes", "out"]:
            return Res("lookup", phrase, {"record": lx.record, "filter": filt, "quant": quant, "taken out": True,
                                          **({"order": order} if order else {})})
        if order is not None:
            raise Stop(phrase, f"no reading of {' '.join(rest)!r} before the order")
        if not rest:
            return Res("lookup", phrase, {"record": lx.record, "filter": filt, "quant": quant})
        if rest[0] == "in" and len(rest) > 2:
            k = rest.index("of") if "of" in rest else len(rest)
            setname = " ".join(strip_det(rest[1:k])[0])
            if setname not in lx.terms:
                raise Stop(phrase, f"no Term {setname!r} on the page")
            filt["in"] = setname
            if k < len(rest):
                filt["of"] = resolve(rest[k + 1:], lx, acts).__dict__
            return Res("lookup", phrase, {"record": lx.record, "filter": filt, "quant": quant})
        # `a task outside the active set of the list id the call carries` (Task Operation 94): a record of no set the
        # page's Term defines, the set read as `in` reads it
        if rest[0] == "outside" and len(rest) > 2:
            k = rest.index("of") if "of" in rest else len(rest)
            setname = " ".join(strip_det(rest[1:k])[0])
            if setname not in lx.terms:
                raise Stop(phrase, f"no Term {setname!r} on the page")
            filt["outside"] = setname
            if k < len(rest):
                filt["of"] = resolve(rest[k + 1:], lx, acts).__dict__
            return Res("lookup", phrase, {"record": lx.record, "filter": filt, "quant": quant})
        # `the active assignment for the task reference`, `EXACTLY ONE active assignment for the old assignment's task
        # reference` (Assignment Operation 25, 19): the record carrying the value, as `carrying` reads
        if rest[0] == "for" and len(rest) > 1:
            filt["carrying"] = resolve(rest[1:], lx, acts).__dict__
            return Res("lookup", phrase, {"record": lx.record, "filter": filt, "quant": quant, "for": True})
        # `EVERY pending invitation that carries the context AND reads live` (Invitation Operation 53): a window Term of the
        # page (Term live: `the window reading of a pending invitation where ...`) beside the carried value
        if (rest[0] == "carrying" or rest[:2] == ["that", "carries"]) and len(rest) > 3 \
                and rest[-3:-1] in (["AND", "reads"], [",", "reads"]) \
                and lx.terms.get(rest[-1], "").startswith("the window reading of"):
            filt["window"] = rest[-1]
            rest = rest[:-3]
            rest = rest[1:] if rest[0] == "carrying" else rest[2:]
            filt["carrying"] = as_input(resolve(rest, lx, acts), lx, acts).__dict__
            return Res("lookup", phrase, {"record": lx.record, "filter": filt, "quant": quant})
        if rest[0] == "carrying" or rest[:2] == ["that", "carries"]:
            rest = rest[1:] if rest[0] == "carrying" else rest[2:]
            filt["carrying"] = resolve(rest, lx, acts).__dict__
            return Res("lookup", phrase, {"record": lx.record, "filter": filt, "quant": quant})
        if rest == ["of", "the", lx.records]:
            return Res("lookup", phrase, {"record": lx.record, "filter": filt, "quant": quant})
        if rest[:2] == ["out", "of"]:
            return Res("lookup", phrase, {"record": lx.record, "filter": filt, "out of": " ".join(rest[2:])})
        if rest[-1] in ("identify", "identifies") and len(rest) > 1:
            # `the deletion record the destroyed pattern and the destroyed id identify` (Deletion Record Operation
            # 12): the one record the key's parts name (Identity 1)
            k = resolve(rest[:-1], lx, acts)
            if k.shape == "key":
                return Res("lookup", phrase, {"record": lx.record, "filter": filt, "quant": quant, "key": k.detail["parts"]})
        if rest[:3] == ["that", "is", "not"] and len(rest) > 3:
            # `a deletion record that is not a matching deletion record` (Deletion Record Operation 24): a record
            # the page's Term of a class of its records leaves out
            t = " ".join(strip_det(rest[3:])[0])
            if t in lx.terms and t.endswith(lx.record):
                return Res("lookup", phrase, {"record": lx.record, "filter": filt, "quant": quant, "not": t})
        raise Stop(phrase, f"no reading of {' '.join(rest)!r} after {lx.record!r}")
    # `the credential mechanism` (Actor Identity Verification caching 5, since Final Critique 29): a setting the page
    # names as the deployment's own (`the deployment's credential mechanism`), part of a key and nothing the call carries
    if core[:1] != [lx.record] and re.search(rf"\bthe deployment's {re.escape(s)}\b", lx.text):
        return Res("constant", phrase, {"constant": "deployment", "names": s})
    # a word Shared vocabulary declares (an id type)
    if s in lx.declared:
        return Res("input" if s in inputs else "constant", phrase, {"declared": s, "type": lx.declared[s]})
    raise Stop(phrase, "no input, field, term, member, bound or record on the page reads it")


def key_owner(owner: list[str], lx: Lexicon, inputs: set[str]) -> str | None:
    """`the item` where `item id` is a part of the record's key and an input: the thing the key part names (Shared
    vocabulary: an id is the one value naming a thing). Answers the key part, or None."""
    x = " ".join(strip_det(owner)[0])
    k = f"{x} id"
    return k if x and k in lx.keys and len(lx.keys) > 1 and k in inputs else None


def in_sequence(ws: list[str], lx: Lexicon, inputs: set[str]) -> dict | None:
    """`in the sequence`: another record of the page whose key (Identity) is a key part of this record and an input,
    so the phrase scopes the record to the one the call's input names. Answers {record, field}, or None."""
    if len(ws) >= 2 and ws[0] == "in":
        t = " ".join(strip_det(ws[1:])[0])
        k = lx.identities.get(t)
        if k and k in lx.keys and k in inputs:
            return {"record": t, "field": k}
    return None


def addressed(lx: Lexicon, inputs: set[str], extra: dict | None = None) -> dict:
    """The addressed record by a key of several parts, each the input of its name."""
    return {"record": lx.record, "addressed": True, "by": [k for k in lx.keys if k in inputs], **(extra or {})}


def owner_record(owner: list[str], lx: Lexicon) -> tuple[str, str | None] | None:
    """The owner of a possessive: the record or the atom, with at most one state member before it
    (`a done task`). Answers (owner, state) or None."""
    core = strip_det(owner)[0]
    if " ".join(core) in (lx.record, "atom") or " ".join(core) in lx.identities:
        # the page's own record, the atom, or another record an Identity rule names (Actor Identity's actor)
        return " ".join(core), None
    if len(core) == 2 and core[1] == lx.record and (lx.members.get(core[0]) == lx.state or core[0] in lx.state_adjs):
        return lx.record, core[0]
    return None


def resolve_pred(ws: list[str], lx: Lexicon, acts: list[Action]) -> Res:
    """A condition clause written as a predicate (CPred): malformed, omitted, matches."""
    phrase = " ".join(ws)
    # `[Keep Result] records or re-keeps a memo` (Idempotency Result Memo Operation 6): the action's own writes happened,
    # the condition an answer after them stands under
    if len(ws) == 6 and ws[1:4] == ["records", "or", "re-keeps"] and ws[4] in ("a", "an") and ws[5] == lx.record \
            and ws[0].strip("[]") in lx.actions:
        return Res("predicate", phrase, {"predicate": "writes", "action": ws[0].strip("[]")})
    if ws[-3:] == ["is", "not", "malformed"]:
        return Res("predicate", phrase, {"predicate": "malformed", "negated": True, "of": resolve(ws[:-3], lx, acts).__dict__})
    core, q = strip_det(list(ws))
    # `a revocation status names the credential revoked` (Actor Identity Operation 36): a value of a Term the seam
    # supplies says the named thing stands so, the last word what it says
    if "names" in ws and len(ws) > ws.index("names") + 2:
        i = ws.index("names")
        subj = strip_det(ws[:i])[0]
        if " ".join(subj) in lx.terms and ws[i + 1] not in ("no", "nothing") and ws[-1] not in lx.records.split():
            try:
                return Res("predicate", phrase, {"predicate": "names", "of": resolve(ws[:i], lx, acts).__dict__,
                                                 "object": resolve(ws[i + 1:-1], lx, acts).__dict__, "as": ws[-1]})
            except Stop:
                pass  # another form reads it (Session's `the session token digest names no session`)
    st = None
    if ws[0] in ("a", "an", "no") and len(ws) > 3 and ws[2] == lx.record and ws[3] == "carries" \
            and lx.members.get(ws[1]) == lx.state:
        st, ws = ws[1], [ws[0]] + ws[2:]
    # `the invitation reads lapsed` (Invitation Operation 20): a window Term of the page on the addressed record
    if len(ws) == 4 and ws[:2] == ["the", lx.record] and ws[2] == "reads" \
            and lx.terms.get(ws[3], "").startswith("the window reading of"):
        return Res("predicate", phrase, {"predicate": "window", "term": ws[3], "record": lx.record, "which": "addressed",
                                         "definition": lx.terms[ws[3]]})
    # `a pending invitation that carries the context reads live`, `no pending ...` (Invitation Operation 54, 58, 59): a
    # record in a state carrying the value whose window reads so
    if len(ws) > 7 and ws[0] in ("a", "an", "no") and lx.members.get(ws[1]) == lx.state and ws[2] == lx.record \
            and ws[3:5] == ["that", "carries"] and ws[-2] == "reads" and lx.terms.get(ws[-1], "").startswith("the window reading of"):
        val = as_input(resolve(ws[5:-2], lx, acts), lx, acts)
        name = held_field(val, lx)
        if name not in lx.fields:
            raise Stop(phrase, f"carries: {name!r} is no field of {lx.record!r}")
        return Res("predicate", phrase, {"predicate": "exists", "negated": ws[0] == "no", "record": lx.record,
                                         "where": {name: val.__dict__}, "state": ws[1], "window": ws[-1]})
    # `[Recall For Task] stands an assignment in recalled` (Assignment Operation 50, 53): whether the action's own effect
    # holds, the branch where the rule of the action that stands a record in the member applies
    if len(ws) == 6 and re.fullmatch(r"\[[^\]]+\]", ws[0]) and ws[1] == "stands" and ws[2] in ("a", "an") \
            and ws[3] == lx.record and ws[4] == "in" and lx.members.get(ws[5]) == lx.state:
        a = lx.actions.get(ws[0][1:-1])
        if a and a in acts:
            return Res("predicate", phrase, {"predicate": "stands", "action": a.name, "record": lx.record,
                                             "member": ws[5]})
        raise Stop(phrase, "stands: the condition names another action than the rule's subject")
    # `[A] answers a <record>`: a predicate on the action's own answer, which answers records
    if len(ws) == 4 and re.fullmatch(r"\[[^\]]+\]", ws[0]) and ws[1] == "answers" and ws[2] in ("a", "an") \
            and ws[3] == lx.record:
        a = lx.actions.get(ws[0][1:-1])
        if a and a in acts and lx.records in a.answers:
            return Res("predicate", phrase, {"predicate": "answers", "action": a.name, "record": lx.record})
        raise Stop(phrase, "answers: the action's signature answers no records")
    # `the active assignment of the task reference carries the assignee reference of the call` (Assignment Operation
    # 67): a record in the state carrying the first value and the second, as `an active assignment carries ...` reads;
    # `... carries an assignee reference other than the assignee reference of the call` (Operation 66): one in the state
    # carrying the first value and, in the field named, a value other than the call's. `of the call` names the input.
    if len(ws) > 7 and ws[0] == "the" and lx.members.get(ws[1]) == lx.state and ws[2] == lx.record and ws[3] == "of" \
            and "carries" in ws and ws[-3:] == ["of", "the", "call"]:
        k = ws.index("carries")
        of = as_input(resolve(ws[4:k], lx, acts), lx, acts)
        rest = ws[k + 1:-3]
        other = "other" in rest and rest[rest.index("other") + 1:rest.index("other") + 2] == ["than"]
        i = rest.index("other") if other else None
        val = as_input(resolve(rest[i + 2:] if other else rest, lx, acts), lx, acts)
        f1, f2 = held_field(of, lx), held_field(val, lx)
        named = " ".join(strip_det(rest[:i])[0]) if other else f2
        if f1 not in lx.fields or f2 not in lx.fields or named != f2 or f1 == f2:
            raise Stop(phrase, f"carries: {f1!r} and {f2!r} are not two fields of {lx.record!r}")
        if other:
            return Res("predicate", phrase, {"predicate": "carries other", "record": lx.record, "state": ws[1],
                                             "where": {f1: of.__dict__}, "field": f2, "than": val.__dict__})
        return Res("predicate", phrase, {"predicate": "exists", "negated": False, "record": lx.record, "state": ws[1],
                                         "where": {f1: of.__dict__, f2: val.__dict__}})
    # `the profile carries a user name` / `carries no user name` (Profile Operation 12, 23): whether the addressed
    # record holds a value in an optional field (State 1 names the fields every record carries; the rest are optional)
    if ws[:3] == ["the", lx.record, "carries"] and len(ws) > 4 and ws[3] in ("a", "an", "no") \
            and " ".join(ws[4:]) in lx.fields:
        return Res("predicate", phrase, {"predicate": "present", "negated": ws[3] == "no", "record": lx.record,
                                         "field": " ".join(ws[4:]), "which": "addressed"})
    if ws[0] in ("no", "a", "an") and len(ws) > 2 and ws[1] == lx.record and ws[2] == "carries":
        val = resolve(ws[3:], lx, acts)
        name = held_field(val, lx)
        if name not in lx.fields:
            raise Stop(phrase, f"carries: {name!r} is no field of {lx.record!r}")
        return Res("predicate", phrase, {"predicate": "exists", "negated": ws[0] == "no", "record": lx.record,
                                         "where": {name: val.__dict__}, **({"state": st} if st else {})})
    # `the email the call carries is no string` (Profile Operation 19): the input's declared type does not hold
    # (Execution Contract Input 1), a malformed value the page answers in its own way
    if ws[-3:] == ["is", "no", "string"] and len(ws) > 3:
        return Res("predicate", phrase, {"predicate": "malformed", "by type": "string",
                                         "of": resolve(ws[:-3], lx, acts).__dict__})
    if ws[-2:] == ["is", "malformed"]:
        return Res("predicate", phrase, {"predicate": "malformed", "of": resolve(ws[:-2], lx, acts).__dict__})
    if (pl := pair_list(lx)) and any(pl["input"] in a.inputs for a in acts):
        # `the call's key values are malformed` (Deletion Record Operation 33): the list the call supplies is not one
        # of pairs (Term key values: `malformed where it is not such a list`); `two key values of the call share a key
        # word` (Operation 31): two pairs of it carry one word (unit `proof: generated checks for Deletion Record`)
        if ws[-2:] == ["are", "malformed"] and core[:-2] in (["call", "'s", *pl["input"].split()], pl["input"].split()):
            return Res("predicate", phrase, {"predicate": "malformed", "of": {"shape": "input", "text": " ".join(ws[:-2]),
                                                                             "detail": {"input": pl["input"]}}})
        if phrase == f"two {pl['input']} of the call share a {pl['parts'][0]}":
            return Res("predicate", phrase, {"predicate": "share", "part": pl["parts"][0], "of": {
                "shape": "input", "text": f"{pl['input']} of the call", "detail": {"input": pl["input"]}}})
    # `the session token digest names no session` (Session Operation 14): whether a record carries the key the call
    # carries, as `no session EXISTS for the session token digest` reads
    if "names" in ws and (i := ws.index("names")) and ws[i + 1:] in (["no", lx.record], ["a", lx.record], ["an", lx.record]):
        val = resolve(ws[:i], lx, acts)
        name = val.detail.get("field") if val.detail.get("field") in lx.fields else val.detail.get("input")
        if name != lx.key:
            raise Stop(phrase, f"names: {name!r} is not the record's key {lx.key!r}")
        return Res("predicate", phrase, {"predicate": "exists", "negated": ws[i + 1] == "no", "record": lx.record,
                                         "where": {name: val.__dict__}})
    # `the session is lapsed` (Session Operation 16): a Term of the page that states a condition of the record,
    # read where the lowering reads it (Term lapsed: `the session's status EQUALS active and now is no earlier than
    # the session's expiry instant`)
    if len(ws) == 4 and ws[:2] == ["the", lx.record] and ws[2] == "is" and ws[3] in lx.terms \
            and lx.terms[ws[3]].startswith(f"the {lx.record}'s "):
        return Res("predicate", phrase, {"predicate": "term", "term": ws[3], "record": lx.record,
                                         "which": "addressed", "definition": lx.terms[ws[3]].split(" — ")[0]})
    # `the task is removed` (Task Operation 7, 68, 72): a Term of the page that names a record carrying a value in an
    # optional field (Term removed: `of a task, carrying a removal instant`), read as `the task carries a removal
    # instant` reads
    if len(ws) == 4 and ws[:2] == ["the", lx.record] and ws[2] == "is" and ws[3] in lx.terms \
            and (m := re.match(rf"of an? {re.escape(lx.record)}, carrying an? ([a-z ]+?)(?:;|$)", lx.terms[ws[3]])) \
            and m.group(1) in lx.fields:
        return Res("predicate", phrase, {"predicate": "present", "negated": False, "record": lx.record,
                                         "field": m.group(1), "which": "addressed", "term": ws[3]})
    # Shared vocabulary's `omitted` (absent from the call), and `empty` (holding nothing: GRACE-lang Term blank names
    # an empty value apart from an absent one)
    if ws[-2:] == ["is", "omitted"] and lx.declared.get("omitted") == "predicate":
        return Res("predicate", phrase, {"predicate": "omitted", "of": resolve(ws[:-2], lx, acts).__dict__})
    if ws[-2:] == ["is", "empty"]:
        return Res("predicate", phrase, {"predicate": "empty", "of": resolve(ws[:-2], lx, acts).__dict__})
    # `a landed event of the supplied stream carries X`: the record, a Term qualifier that holds of every stored one
    # (Term landed: `an event a successful [Append] wrote`), the field it is `of`, and the value it carries
    if ws[0] in ("no", "a", "an") and lx.record in ws and "carries" in ws:
        j, k = ws.index(lx.record), ws.index("carries")
        quals = ws[1:j]
        if j < k and all(q in lx.terms and re.match(rf"an? {re.escape(lx.record)} ", lx.terms[q]) for q in quals) \
                and ws[j + 1:j + 2] == ["of"]:
            of = resolve(ws[j + 2:k], lx, acts)
            fld = of.detail.get("field") or of.detail.get("input")
            if fld not in lx.fields:
                raise Stop(phrase, f"of: {fld!r} is no field of {lx.record!r}")
            val = resolve(ws[k + 1:], lx, acts)
            name = val.detail.get("input") or val.detail.get("field")
            if name not in lx.fields:
                raise Stop(phrase, f"carries: {name!r} is no field of {lx.record!r}")
            return Res("predicate", phrase, {"predicate": "exists", "negated": ws[0] == "no", "record": lx.record,
                                             "where": {fld: of.__dict__, name: val.__dict__},
                                             **({"qualifiers": quals} if quals else {})})
    if "omits" in ws and ws[:3] == ["the", "call", "omits"]:
        return Res("predicate", phrase, {"predicate": "omitted", "of": resolve(ws[3:], lx, acts).__dict__})
    if "matches" in ws:
        i = ws.index("matches")
        if "matches" not in lx.terms:
            raise Stop(phrase, "matches, with no Term matches on the page")
        right = ws[i + 1:]
        neg = bool(right) and right[0] == "no"
        return Res("predicate", phrase, {"predicate": "matches", "negated": neg,
                                         "left": resolve(ws[:i], lx, acts).__dict__,
                                         "right": resolve(right, lx, acts).__dict__})
    # `the item holds an entry in the sequence`, `the item holds no entry in the sequence` (Ordering Operation 9, 11):
    # whether the record the key parts name exists, the owner naming one part and the sequence the other
    if "holds" in ws:
        i = ws.index("holds")
        inputs = {x for a in acts for x in a.inputs}
        k = key_owner(ws[:i], lx, inputs)
        rest = ws[i + 1:]
        if k and len(rest) >= 2 and rest[0] in ("a", "an", "no") and rest[1] == lx.record:
            sq = in_sequence(rest[2:], lx, inputs)
            if sq and sq["field"] != k:
                where = {f: {"shape": "input", "text": f"the {f}", "detail": {"input": f}} for f in (sq["field"], k)}
                return Res("predicate", phrase, {"predicate": "exists", "negated": rest[0] == "no",
                                                 "record": lx.record, "where": where})
    # a clause about a structured input whose Term says when a record matches it, decided as the Term decides
    # (Session Operation 53 and 61: Term filter names each case a matching filter excludes)
    inputs = {x for a in acts for x in a.inputs}
    sub = ws[1] if ws[0] in ("a", "the") and len(ws) > 2 else None
    if sub in inputs and f"a {lx.record} matches a {sub}" in (lx.terms.get(sub) or "") \
            and (ws[2] == "names" or ws[2] == "carries"):
        return Res("predicate", phrase, {"predicate": "term clause", "input": sub, "term": sub, "clause": " ".join(ws[2:])})
    # a setting the deployment declares for each value of an input, some values naming none (Credential Operation 87
    # and 88, `the credential type names no default validity`, Term default validity: `the duration the deployment
    # declares for a credential type, ...`): whether the deployment declares one for the value named
    if "names" in ws and ws[ws.index("names") + 1:ws.index("names") + 2] == ["no"] \
            and (b := per_value_setting(ws[ws.index("names") + 2:], lx)):
        return Res("predicate", phrase, {"predicate": "declares", "negated": True, "setting": b,
                                         "for": resolve(ws[:ws.index("names")], lx, acts).__dict__})
    # the seam's functions (Credential Operation 4, 22, 23, 66, 67, 68): whether the deployment declares one for the
    # value the call carries, what it answers, and its refusal
    if "names" in ws and ws[ws.index("names") + 1:ws.index("names") + 2] in (["no"], ["a"], ["an"]) \
            and (fn := seam_fn(ws[ws.index("names") + 2:], lx)):
        # `names no check function` (Credential Operation 4) and `names a derivation function` (Operation 2, 11, State 17)
        return Res("predicate", phrase, {"predicate": "declares", "negated": ws[ws.index("names") + 1] == "no", "function": fn,
                                         "for": resolve(ws[:ws.index("names")], lx, acts).__dict__})
    if "refuses" in ws and (fn := seam_fn(ws[:ws.index("refuses")], lx)):
        return Res("predicate", phrase, {"predicate": "refuses", "function": fn,
                                         "of": resolve(ws[ws.index("refuses") + 1:], lx, acts).__dict__})
    if "answers" in ws and (fn := seam_fn(ws[:ws.index("answers")], lx)) and len(ws) == ws.index("answers") + 3 \
            and ws[-2] in ("a", "an", "no") and re.search(rf"\b{re.escape(ws[-1])}e?s\b", lx.terms[fn]):
        return Res("predicate", phrase, {"predicate": "answers", "function": fn, "answer": ws[-1],
                                         "negated": ws[-2] == "no"})
    # `the renewal test answers outdated` (Credential Operation 89, 92): a seam function whose Term says what it answers as
    # the state it asks after (`whether the verifier is outdated`), the answer one word, no article
    if "answers" in ws and (fn := seam_fn(ws[:ws.index("answers")], lx)) and len(ws) == ws.index("answers") + 2 \
            and re.search(rf"\bwhether [a-z ]+ is {re.escape(ws[-1])}\b", lx.terms[fn]):
        return Res("predicate", phrase, {"predicate": "answers", "function": fn, "answer": ws[-1], "negated": False})
    # `the derivation function takes the presented material` (Credential Operation 89): the function does not refuse it
    if "takes" in ws and (fn := seam_fn(ws[:ws.index("takes")], lx)) and re.search(r"\bfrom [a-z ]+ to an? ", lx.terms[fn]):
        return Res("predicate", phrase, {"predicate": "takes", "function": fn,
                                         "of": resolve(ws[ws.index("takes") + 1:], lx, acts).__dict__})
    # `the pair has no effective-active credential` (Credential Operation 19), as `no effective-active credential
    # EXISTS for the pair` (Operation 18) reads
    if "has" in ws and ws[ws.index("has") + 1:ws.index("has") + 2] in (["no"], ["a"], ["an"]) \
            and " ".join(ws[ws.index("has") + 2:]) in lx.terms and " ".join(strip_det(ws[:ws.index("has")])[0]) in lx.terms:
        i = ws.index("has")
        return Res("predicate", phrase, {"predicate": "exists", "negated": ws[i + 1] == "no",
                                         "term": " ".join(ws[i + 2:]), "for": " ".join(strip_det(ws[:i])[0])})
    # `the database refuses the write` (Notification Operation 7, 15): the commit failure of Execution Contract Read 4
    # (the section titled Step 3 failure), which the runner answers where an action's refuses line names storage-failure;
    # the action's function decides nothing of it
    # (`refuses either write`, Assignment Operation 22: Reassign's two writes commit as one, Execution Contract Database 1)
    if ws in (["the", "database", "refuses", "the", "write"], ["the", "database", "refuses", "either", "write"]) and acts \
            and all("storage-failure" in a.refuses for a in acts):
        return Res("predicate", phrase, {"predicate": "commit refused"})
    # `the database refuses an [Initiate] write for a token digest the database holds` (Invitation Identity 6): the
    # commit failure of a write whose key collides with a stored one (the store's unique key), the runner's arm too
    if len(ws) > 6 and ws[:4] in (["the", "database", "refuses", "an"], ["the", "database", "refuses", "a"]) \
            and re.fullmatch(r"\[[^\]]+\]", ws[4]) and ws[5] == "write" and ws[6] == "for" and acts \
            and all("storage-failure" in a.refuses for a in acts) \
            and " ".join(ws[7:]) in (f"a {lx.key} the database holds", f"an {lx.key} the database holds"):
        return Res("predicate", phrase, {"predicate": "commit refused", "collision": lx.key})
    raise Stop(phrase, "a predicate no declared word reads")


# ---------------------------------------------------------------- an effect's object, by verb

def split_at(ws: list[str], word: str) -> tuple[list[str], list[str]] | None:
    return (ws[:ws.index(word)], ws[ws.index(word) + 1:]) if word in ws else None


def effect_object(v: str, o: list[str], lx: Lexicon, acts: list[Action]) -> list[Res]:
    """The object of an effect verb, read in the form the verb takes (GRACE-lang Term effect verbs)."""
    phrase = " ".join(o)
    if v == "stamp" and (p := split_at(o, "from")):
        core = strip_det(p[0])[0]
        # `stamp the profile's creation instant from the injected now` (Profile 2): the record's own field
        if core[1:2] == ["'s"] and core[0] == lx.record and " ".join(core[2:]) in lx.fields:
            core = core[2:]
        # `stamp the new assignment's assignment instant from the injected now` (Assignment Operation 30b): the field
        # of the record in a role (role_of)
        if "'s" in core and (rl := role_of(core[:core.index("'s")], lx, acts)) \
                and (f := " ".join(core[core.index("'s") + 1:])) in lx.fields:
            return [Res("field", " ".join(p[0]), {"record": lx.record, "field": f, **rl}), resolve(p[1], lx, acts)]
        # `stamp the new assignment's assignment instant AND the old assignment's transfer instant from the injected now`
        # (Assignment Operation 62; an AND between two values is a comma in the tree): the field of the record in each of
        # the two roles. A second field named bare is the addressed record's, as a bare field is everywhere on the page
        # (State 7: `[Reassign] MUST stamp transfer instant ...`)
        if "'s" in core and (k := next((n for n, w in enumerate(core) if w in ("and", ",") and n > core.index("'s")), None)) \
                and (rl := role_of(core[:core.index("'s")], lx, acts)) and rl.get("which") == "new" \
                and (f := " ".join(core[core.index("'s") + 1:k])) in lx.fields:
            rest = strip_det(core[k + 1:])[0]
            to = {"which": "addressed"}
            if "'s" in rest:
                to, rest = role_of(rest[:rest.index("'s")], lx, acts) or {}, rest[rest.index("'s") + 1:]
            if to.get("which") == "addressed" and (g := " ".join(rest)) in lx.fields and g != f:
                return [Res("field", " ".join(core[:k]), {"record": lx.record, "field": f, **rl}),
                        Res("field", " ".join(core[k + 1:]), {"record": lx.record, "field": g, **to}),
                        resolve(p[1], lx, acts)]
        # `stamp the transition's terminal stamp from the injected now` (Notification State 8): a Term of the page
        # naming fields (Term terminal stamp: `delivery instant | failure instant | lapse instant`), the one each action
        # of the subject stamps being the field whose entry says it is stamped at that action (`stamped at [Deliver]`)
        if core[1:2] == ["'s"] and (t := " ".join(core[2:])) in lx.terms and t not in lx.fields and acts:
            fs = [x.strip() for x in lx.listed(t).split(" — ")[0].split("|")]
            if len(fs) > 1 and all(x in lx.fields for x in fs):
                per = {}
                for a in acts:
                    hit = [x for x in fs if re.search(rf"^#### {re.escape(x)}\n\n[^\n]*\bstamped at \[{re.escape(a.name)}\]",
                                                      lx.text, re.M | re.I)]
                    if not hit:
                        # a page whose entries carry no prose (the term-entry cut, 2026-12-05): the field the state
                        # the action stands the record in carries (`[Deliver] MUST stand the notification in
                        # delivered`, Operation 10; `A delivered notification MUST carry delivery instant`, State 3)
                        st = re.search(rf"^\w+ \d+[a-z]?: \[{re.escape(a.name)}\] MUST stand the {re.escape(lx.record)} "
                                       rf"in ([a-z-]+)\.$", lx.text, re.M)
                        if st:
                            hit = [x for x in fs if re.search(rf"^State \d+: An? {re.escape(st.group(1))} "
                                                              rf"{re.escape(lx.record)} MUST carry {re.escape(x)}\.$",
                                                              lx.text, re.M)]
                    if len(hit) != 1:
                        raise Stop(" ".join(p[0]), f"stamp: no one field of Term {t} says it is stamped at [{a.name}]")
                    per[a.name] = hit[0]
                return [Res("field", " ".join(p[0]), {"record": lx.record, "field": t, "which": "addressed",
                                                      "per action": per}), resolve(p[1], lx, acts)]
            raise Stop(" ".join(p[0]), f"stamp: Term {t} names no fields")
        return [Res("field", " ".join(p[0]), {"record": lx.record, "field": " ".join(core),
                                              "which": "addressed"}), resolve(p[1], lx, acts)]
    if v == "stand" and o[:1] == ["in"] and len(o) > 2 and o[1] in lx.members:
        # `stand in revoked EVERY active session that carries the credential id` (Session Operation 68): the member
        # first, then the records it is put on
        return [resolve(o[2:], lx, acts), Res("member", o[1], {"member": o[1], "sets": lx.state})]
    if v == "write" and len(o) >= 8 and o[:2] in (["a", lx.record], ["an", lx.record]) and o[2:5] == ["other", "than", "one"] \
            and o[-3:-1] == ["stands", "in"] and o[-1] in lx.members:
        # `MUST NOT write a session other than one Operation 68 stands in revoked` (Session Operation 72): a frame over
        # the records, those the action's own stand puts in the member excepted (the grammar keeps the rule's name,
        # not its number)
        return [Res("lookup", phrase, {"record": lx.record, "every": True, "except": {"stood in": o[-1]}})]
    if v in ("stand", "leave"):
        ws = [w for w in o if w != "standing"]
        if (p := split_at(ws, "in")) and len(p[1]) == 1 and p[1][0] in lx.members:
            return [resolve(p[0], lx, acts), Res("member", p[1][0], {"member": p[1][0], "sets": lx.state})]
    if v == "leave" and (p := split_at(o, "with")) and p[1][:1] == ["no"]:
        # `leave the assignment's task reference with no active assignment` (Assignment Operation 12): what holds once the
        # call lands, no record of the lookup carrying the field's value
        f = resolve(p[0], lx, acts)
        if f.shape == "field" and f.detail.get("field") in lx.fields:
            rec = resolve(["an", *p[1][1:]], lx, acts)
            if rec.shape == "lookup":
                return [f, Res("lookup", " ".join(p[1]), {**rec.detail, "quant": "none",
                                                          "carrying field": f.detail["field"]})]
        raise Stop(phrase, "leave ... with no: no field and no record lookup")
    if v == "replace" and (p := split_at(o, "with")):
        if "," in p[0]:
            # `replace the completion instant AND the completer with blank` (Task Operation 66): several fields of the
            # addressed record, each set to the one value
            names = []
            for part in " ".join(p[0]).split(" , "):
                r = resolve(part.split(), lx, acts)
                if r.shape != "field" or r.detail.get("record") != lx.record:
                    raise Stop(phrase, f"replace: {part!r} is no field of {lx.record!r}")
                names.append(r.detail["field"])
            return [Res("fields", " ".join(p[0]), {"record": lx.record, "fields": names, "which": "addressed"}),
                    resolve(p[1], lx, acts)]
        return [resolve(p[0], lx, acts), resolve(p[1], lx, acts)]
    if v == "leave" and o[:4] == ["EVERY", "field", "of", "the"] and o[4:5] == [lx.record] and o[5:7] == ["other", "than"]:
        # `leave EVERY field of the task other than completion instant AND completer` (Task Operation 67): a frame over
        # the addressed record's fields, the named ones excepted
        names = [" ".join(strip_det(x.split())[0]) for x in " ".join(o[7:]).split(" , ")]
        if bad := [n for n in names if n not in lx.fields]:
            raise Stop(phrase, f"leave: {bad} are no fields of {lx.record!r}")
        return [Res("fields", phrase, {"record": lx.record, "every": True, "except": names, "which": "addressed"})]
    if v == "leave" and o[:4] == ["EVERY", lx.record, "other", "than"] \
            and o[4:] == ["the", lx.record, "the", *lx.key.split(), "identifies"]:
        # `leave EVERY grant other than the grant the grant id identifies` (Permissions Identity 8): a frame over the
        # records, the one the call's key addresses excepted, so the action writes that record alone
        return [Res("lookup", phrase, {"record": lx.record, "every": True, "except": "addressed",
                                       "by": [lx.key]})]
    if v == "give":
        core, _ = strip_det(o)
        if core and core[0] == lx.record and "as" in core[1:]:
            # `give the session the reason the call carries as the revocation reason` (Session Operation 31): the
            # value, into the field named after `as`
            i = len(core) - 1 - core[::-1].index("as")
            f = " ".join(strip_det(core[i + 1:])[0])
            if f not in lx.fields:
                raise Stop(phrase, f"give ... as: {f!r} is no field of {lx.record!r}")
            return [Res("field", f, {"record": lx.record, "field": f, "which": "addressed"}),
                    resolve(core[1:i], lx, acts)]
        if core and core[0] == lx.record:
            val = resolve(core[1:], lx, acts)
            name = held_field(val, lx)
            if name not in lx.fields:
                # the input the field projects to (Session Operation 50: `principal ref`, Principal Reference's
                # projection principal_ref): the field the call's value goes into
                name = next((f for f, pj in lx.fields.items() if name and pj == name.replace(" ", "_")), name)
            if name not in lx.fields:
                raise Stop(phrase, f"give: {name!r} is no field of {lx.record!r}")
            return [Res("field", name, {"record": lx.record, "field": name, "which": "addressed"}), val]
    if v == "record":
        # "EXACTLY ONE task per successful call, the task carrying the normalized description"
        parts = phrase.split(" , ")
        head = join_names(parts[0].split())
        core, q = strip_det(head)
        if len(head) == 2 and head[0] in ("two", "three") and head[1] == lx.records:
            # `Two concurrent [Issue] calls carrying one principal reference MUST record two sessions` (Session
            # Concurrency 4): one new record for each of the calls together, as Grant concurrency 1's `in all` counts
            return [Res("lookup", parts[0], {"record": lx.record, "new": True, "in all": True,
                                             "count": {"two": 2, "three": 3}[head[0]]})]
        # `EXACTLY ONE attestation per admitted attest`, `EXACTLY ONE actor per admitted call` (Actor Identity
        # Operation 2, 43): an admitted call is a successful one (Execution Contract Read 4), and the record may be
        # the page's other one (an Identity rule names it)
        # `record the profile with no user name` (Profile Operation 8): the record the action records, an optional
        # field of it left without a value
        if core and core[0] == lx.record and core[1:3] == ["with", "no"] and " ".join(core[3:]) in lx.fields \
                and len(parts) == 1:
            f = " ".join(core[3:])
            return [Res("lookup", parts[0], {"record": lx.record, "new": True, "quant": q}),
                    Res("field", f, {"record": lx.record, "field": f, "which": "addressed", "absent": True})]
        # `record EXACTLY ONE active assignment for the old assignment's task reference` (Assignment Operation 19): a new
        # record standing in the member, carrying the value in the field it is; in the role `new` where the action has
        # one (role_of)
        if len(core) > 3 and lx.members.get(core[0]) == lx.state and core[1] == lx.record and core[2] == "for" \
                and len(parts) == 1:
            val = resolve(core[3:], lx, acts)
            if held_field(val, lx) not in lx.fields:
                raise Stop(phrase, f"record ... for: {val.text!r} goes into no field of {lx.record!r}")
            rl = role_of(["new", lx.record], lx, acts) or {}
            return [Res("lookup", " ".join(head), {"record": lx.record, "new": True, "quant": q, **rl}),
                    Res("member", core[0], {"member": core[0], "sets": lx.state}), val]
        if lx.key_term and (m := re.fullmatch(rf"EXACTLY ONE {re.escape(lx.record)} carrying the ([a-z ]+?) , the "
                                              rf"([a-z ]+?) of the call", phrase)) \
                and sorted(m.groups()) == sorted(lx.keys):
            # `record EXACTLY ONE favorite carrying the person reference AND the item reference of the call` (Favorite
            # Operation 3, its AND read as a comma): one new record carrying the call's two inputs, the key's two parts
            # (Term pair) (unit `proof: generated checks for Favorite`)
            return [Res("lookup", f"EXACTLY ONE {lx.record}", {"record": lx.record, "new": True, "quant": "one"})] \
                + [Res("input", f, {"input": f}) for f in m.groups()]
        if not lx.key_term and acts and (m := re.fullmatch(rf"EXACTLY ONE {re.escape(lx.record)} carrying the ([a-z ]+?) , "
                                                       rf"the ([a-z ]+?) the call carries", phrase)) \
                and m.group(1) in lx.keys and m.group(2) not in lx.keys and all(f in lx.fields for f in m.groups()) \
                and all(f in a.inputs for f in m.groups() for a in acts):
            # `record EXACTLY ONE due date carrying the item reference AND the due day the call carries` (Due Date
            # Operation 5, its AND read as a comma): one new record carrying the call's two inputs, the first its key
            # (Identity 1) (unit `proof: generated checks for Due Date`)
            return [Res("lookup", f"EXACTLY ONE {lx.record}", {"record": lx.record, "new": True, "quant": "one"})] \
                + [Res("input", f, {"input": f}) for f in m.groups()]
        # `record EXACTLY ONE memo carrying the memo id the host supplied for the call, the key, the request digest, the
        # result, now as the kept instant and the end bound as the memo end` (Idempotency Result Memo Operation 3): one new
        # record and each value it carries, into the field it is (the value's own field, or the one named after `as`)
        if core and core[0] == lx.record and core[1:2] == ["carrying"] and q == "one":
            items = [parts[0].split(" carrying ", 1)[1]] + parts[1:]
            items = [x for it in items for x in re.split(r"\s+and\s+", it)]
            out = [Res("lookup", f"EXACTLY ONE {lx.record}", {"record": lx.record, "new": True, "quant": q})]
            for it in items:
                ws = strip_det(join_names(it.split()))[0]
                if "as" in ws:
                    i = len(ws) - 1 - ws[::-1].index("as")
                    f = " ".join(strip_det(ws[i + 1:])[0])
                    if f not in lx.fields:
                        raise Stop(it, f"record carrying ... as: {f!r} is no field of {lx.record!r}")
                    out += [Res("field", f, {"record": lx.record, "field": f, "which": "addressed"}), resolve(ws[:i], lx, acts)]
                else:
                    out.append(resolve(ws, lx, acts))
            return out
        admitted = [["per", "admitted", "call"]] + [["per", "admitted"] + a.name.lower().split() for a in acts]
        if core and core[0] in lx.identities and core[0] != lx.record and core[1:] in ([], *admitted):
            return [Res("lookup", parts[0], {"record": core[0], "new": True, "quant": q})]
        if core and core[0] == lx.record and core[1:] in ([], ["per", "successful", "call"], ["in", "all"], *admitted):
            # `EXACTLY ONE grant in all` (Permissions Grant concurrency 1): one record across the calls together
            out = [Res("lookup", parts[0], {"record": lx.record, "new": True, "quant": q,
                                            **({"in all": True} if core[1:] == ["in", "all"] else {})})]
            carrying = False
            for extra in parts[1:]:
                ws = strip_det(join_names(extra.split()))[0]
                if ws[:2] == [lx.record, "carrying"]:
                    out.append(resolve(ws[2:], lx, acts))
                elif ws[:1] == ["carrying"] and " and " not in extra:
                    # `record EXACTLY ONE profile, carrying the actor id as the profile's owner` (Profile Operation 6)
                    out.append(resolve(ws[1:], lx, acts))
                    carrying = True
                elif carrying and ws:
                    # `carrying the call's destroyed pattern, destroyed id, authority kind, authority reference and actor
                    # reference` (Deletion Record Operation 1): the list goes on, its last two joined by and
                    out += [resolve(strip_det(x.split())[0], lx, acts) for x in re.split(r"\s+and\s+", " ".join(ws))]
                else:
                    raise Stop(extra, "record: no reading of this clause")
            return out
    if v == "record" and o[:3] in (["a", "field", "beside"], ["any", "field", "beside"]) and len(o) > 3 \
            and " ".join(strip_det(o[3:])[0]) in lx.fields:
        # `[Verify] MUST NOT record a field beside the verifier` (Credential Operation 26): a frame over every field of
        # every record but the one named: the action writes that field alone, and nothing else
        return [Res("fields", phrase, {"record": lx.record, "every": True, "any": True,
                                       "beside": " ".join(strip_det(o[3:])[0])})]
    if v == "record" and "derived" in o and "as" in o and (m := re.fullmatch(
            rf"the ([a-z ]+?) derived from the ([a-z ]+?) as the {re.escape(lx.record)} 's \1", " ".join(o))) \
            and m.group(1) in lx.fields and "derive" in lx.record_verbs:
        # `[Verify] MUST record the verifier derived from the presented material as the credential's verifier`
        # (Credential Operation 89): the function's derivation of the call's input, into the addressed record's field
        f, inp = m.group(1), m.group(2)
        fn = next((x for x in sorted(lx.terms) if x.startswith("derivation ") and re.search(
            rf"\bto an? {re.escape(f)}\b", lx.terms[x])), None)
        if fn is None or not any(inp in a.inputs for a in acts):
            raise Stop(phrase, f"record: no derivation function to {f!r}, or {inp!r} is no input of the action")
        return [Res("derived", phrase, {"by": "derive", "field": f, "function": fn, "from": inp}),
                Res("field", f, {"record": lx.record, "field": f, "which": "addressed"})]
    if v == "record" and "derived" in o and "as" in o and acts and (m := re.fullmatch(
            r"the ([a-z ]+?) derived from the ([a-z ]+?) as the (?:([a-z ]+?) 's )?\1", " ".join(o))) \
            and m.group(1) in lx.fields and "derive" in lx.record_verbs \
            and (m.group(3) is None or role_of(m.group(3).split(), lx, acts)):
        # `An admitted register MUST record the verifier derived from the credential material as the verifier`, `An
        # admitted rotate MUST record the verifier derived from the new credential material as the successor's verifier`
        # (Credential Operation 11, 59): the function's derivation of the call's own input, into the field of the
        # record the call records, in its role where the rule names one
        f, inp = m.group(1), m.group(2)
        fn = next((x for x in sorted(lx.terms) if x.startswith("derivation ") and re.search(
            rf"\bto an? {re.escape(f)}\b", lx.terms[x])), None)
        if fn is None or not all(inp in a.inputs for a in acts):
            raise Stop(phrase, f"record: no derivation function to {f!r}, or {inp!r} is no input of the action")
        rl = role_of(m.group(3).split(), lx, acts) if m.group(3) else None
        return [Res("derived", phrase, {"by": "derive", "field": f, "function": fn, **({"on": rl} if rl else {})})]
    if v == "record" and o in (["a", "field"], ["any", "field"]):
        # `[Verify] MUST NOT record a field` (Credential Operation 26, 54): a frame over every field of every record, so
        # the action writes nothing
        return [Res("fields", phrase, {"record": lx.record, "every": True, "any": True})]
    if v == "record" and acts and (m := re.fullmatch(rf"(.+) on EVERY {re.escape(lx.record)} the call stands in ([a-z-]+)",
                                                        phrase)) and lx.members.get(m.group(2)) == lx.state:
        # `record now as revocation instant on EVERY invitation the call stands in revoked` (Invitation Operation 54):
        # the values, into each record the action's own stand puts in the member
        out = effect_object("record", m.group(1).split(), lx, acts)
        return [Res(x.shape, x.text, {**x.detail, "on stood": m.group(2)}) for x in out]
    if v == "record" and (m := re.fullmatch(r"an? ([a-z ]+?) but ([a-z ]+)", phrase)) and m.group(1) in lx.terms \
            and m.group(2) in lx.fields:
        # `MUST NOT record a resolution field but revocation instant` (Invitation Operation 55): every field a Term of the
        # page names (Term resolution field: `accepting identity reference | ... | revocation reason`) but one
        fs = [x.strip() for x in lx.listed(m.group(1)).split(" — ")[0].split("|")]
        if not all(x in lx.fields for x in fs) or m.group(2) not in fs:
            raise Stop(phrase, f"record ... but: Term {m.group(1)} names no fields, or not {m.group(2)!r}")
        return [Res("fields", phrase, {"record": lx.record, "fields": [x for x in fs if x != m.group(2)],
                                       "term": m.group(1), "except": [m.group(2)]})]
    if v == "record" and acts:
        # `An admitted register MUST record principal reference and credential type`, `... record revoked by reference,
        # reason as revocation reason and now as revocation instant`, `... record no expiry instant` (Credential
        # Operation 10, 43, 71): where the object does not resolve whole, a list of values, each into the field of the
        # action's record that holds it, or a field left without a value
        on = None
        if "on" in o[1:] and (rl := role_of(o[len(o) - o[::-1].index("on"):], lx, acts)):
            # `record a supplied expiry instant on the successor` (Credential Operation 61, 62, 72): into the record in
            # the role
            on, o = rl, o[:len(o) - 1 - o[::-1].index("on")]
            out = effect_object("record", o, lx, acts)
            return [Res(x.shape, x.text, {**x.detail, "on": on, **({"which": on["which"]} if x.shape == "field" else {})})
                    for x in out]
        if "carrying" in o and (rl := role_of(o[:o.index("carrying")], lx, acts)):
            # `record a successor credential carrying the prior credential's pair` (Credential Operation 35)
            k = o.index("carrying")
            return [Res("lookup", " ".join(o[:k]), {"record": lx.record, "new": True, **rl}),
                    resolve(o[k + 1:], lx, acts)]
        if not (o[:1] == ["no"] and " ".join(o[1:]) in lx.fields):
            try:
                return [resolve(o, lx, acts)]
            except Stop:
                pass
        items = [x.split() for x in re.split(r"\s+(?:,|and|AND)\s+", phrase)]
        vals = []
        for x in items:
            if x[:1] == ["no"] and " ".join(x[1:]) in lx.fields:
                vals.append(Res("field", " ".join(x), {"record": lx.record, "field": " ".join(x[1:]),
                                                       "which": "addressed", "absent": True}))
                continue
            val = as_field(resolve(x, lx, acts), lx)
            if held_field(val, lx) not in lx.fields:
                raise Stop(" ".join(x), f"record: no field of {lx.record!r} holds it")
            vals.append(val)
        return vals
    if v == "take out":
        ws = [w for w in o if w != "out"]
        states = []
        if "," in ws:
            i = ws.index(",")
            states = [w for w in ws[i + 1:] if w not in (",", "AND", "and")]
            # `, removed AND not removed` (Task Operation 50): a Term naming a record that carries an optional field
            # (Term removed), with its negation; both named, so the take-out reads the field neither way
            quals: list[str] = []
            k = 0
            while k < len(states):
                neg = states[k] == "not"
                w = states[k + 1] if neg and k + 1 < len(states) else states[k]
                if w not in lx.members and w in lx.terms \
                        and re.match(rf"of an? {re.escape(lx.record)}, carrying an? ", lx.terms[w]):
                    quals.append(("not " if neg else "") + w)
                    k += 2 if neg else 1
                    continue
                k += 1
            states = [w for w in states if w in lx.members or not quals]
            if not all(x in lx.members for x in states) or \
                    any(q.removeprefix("not ") == q and f"not {q}" not in quals for q in quals):
                raise Stop(phrase, f"take out: {states} are not all members")
            ws = ws[:i]
        else:
            quals = []
        if ws[-3:] == ["of", "the", lx.records]:
            ws = ws[:-3]
        out = [resolve(ws, lx, acts)]
        out += [Res("member", x, {"member": x, "of": lx.members[x]}) for x in states]
        out += [Res("qualifier", q, {"term": q.removeprefix("not "), "negated": q.startswith("not ")}) for q in quals]
        return out
    if v == "append":
        # "one task events record through the atom's journal need [for EVERY admitted call that is no <term>]"
        m3 = re.match(rf"(?:one |an? )?(.+?) record through the atom 's journal need for EVERY {re.escape(lx.record)} the call "
                      rf"stands in ([a-z-]+)$", phrase)
        if m3 and m3.group(1) in lx.declared and lx.members.get(m3.group(2)) == lx.state:
            # (Invitation Operation 59: one for each record the action's own stand puts in the member)
            return [Res("constant", m3.group(1), {"record type": m3.group(1), "journal": "the atom's journal need",
                                                  "per": f"every {lx.record} the call stands in {m3.group(2)}"})]
        m2 = re.match(rf"(?:one |an? )?(.+?) record through the atom 's journal need for EVERY {re.escape(lx.record)} the call takes out"
                      rf"(?: , in order of (.+))?$", phrase)
        if m2 and m2.group(1) in lx.declared:
            # `..., in order of addition instant, earliest first, then by task id ascending` (Task Operation 53, Final
            # Critique 30): one record for each taken-out record, appended in the order Operation 51's answer takes
            order = order_keys(m2.group(2), lx, phrase) if m2.group(2) else None
            return [Res("constant", m2.group(1), {"record type": m2.group(1), "journal": "the atom's journal need",
                                                  "per": f"every {lx.record} the call takes out",
                                                  **({"order": order} if order else {})})]
        m = re.match(r"(?:one |an? )?(.+?) record through the atom 's journal need(?: for EVERY admitted call(?: that is no (.+))?)?$", phrase)
        if m:
            rtype = m.group(1)
            if rtype not in lx.declared:
                raise Stop(phrase, f"append: the record type {rtype!r} is no word Shared vocabulary declares")
            out = [Res("constant", rtype, {"record type": rtype, "journal": "the atom's journal need"})]
            if m.group(2):
                t = m.group(2)
                if t not in lx.terms:
                    raise Stop(phrase, f"append: no Term {t!r} on the page")
                out.append(Res("predicate", t, {"predicate": "term", "term": t, "negated": True}))
            return out
    if v == "answer" and len(o) == 1 and o[0] in lx.members:
        return [Res("member", o[0], {"member": o[0]})]
    if v == "answer" and len(o) > 3 and o[0] in lx.members and o[1:3] == [",", "carrying"]:
        # `answer found, carrying the profile's email, user name, display name AND creation instant` (Profile
        # Operation 15, 18), `answer destroyed, carrying the actor id` (Operation 21): the member and what it carries,
        # each named value resolved on its own (a bare field is the addressed record's)
        items = [x.split() for x in re.split(r"\s+(?:,|and|AND)\s+", " ".join(o[3:]))]
        return [Res("member", o[0], {"member": o[0], "carries": [resolve(x, lx, acts).__dict__ for x in items]})]
    if v == "answer" and len(o) > 2 and o[0] in lx.members and o[1] == "carrying":
        # `answer kept carrying the memo's result` (Idempotency Result Memo Operation 10): the member and the one value it
        # carries, as the comma's form above and Invitation's AND form name them, resolved on its own
        return [Res("member", o[0], {"member": o[0], "carries": [resolve(o[2:], lx, acts).__dict__]})]
    return [resolve(o, lx, acts)]


# ---------------------------------------------------------------- a rule

def phrase_of(ws: list[str]) -> str:
    return " ".join(ws)


def inputs_of(acts: list[Action]) -> set[str]:
    return {i for a in acts for i in a.inputs}


def carry_object(o: list[str], lx: Lexicon) -> Res | None:
    """`<fields> in a <member> answer` or `<fields> on EVERY answered <record>`: the fields the answer holds."""
    for prep in ("in", "on"):
        if prep in o:
            i = len(o) - 1 - o[::-1].index(prep)
            where = strip_det([w for w in o[i + 1:] if w != "EVERY"])[0]
            names = [" ".join(strip_det(x.split())[0]) for x in
                     re.split(r"\s+(?:,|and|AND)\s+", " ".join(o[:i]))]
            if not names or any(n not in lx.fields for n in names):
                continue   # the other preposition may be the place (`... stood in revoked` holds an `in`)
            if len(where) == 2 and where[1] == "answer" and where[0] in lx.members:
                return Res("fields", " ".join(o), {"record": lx.record, "fields": names, "in member": where[0]})
            if where == ["answered", lx.record]:
                return Res("fields", " ".join(o), {"record": lx.record, "fields": names, "each answered": True})
            # `EVERY answered revoked session`: each answered record in a state
            if len(where) == 3 and where[0] == "answered" and where[2] == lx.record and lx.members.get(where[1]) == lx.state:
                return Res("fields", " ".join(o), {"record": lx.record, "fields": names, "each answered": True,
                                                   "state": where[1]})
            # `EVERY answered session [Revoke] stood in revoked`: each answered record an action put in a state
            if len(where) == 6 and where[:2] == ["answered", lx.record] and re.fullmatch(r"\[[^\]]+\]", where[2]) \
                    and where[3:5] == ["stood", "in"] and lx.members.get(where[5]) == lx.state:
                return Res("fields", " ".join(o), {"record": lx.record, "fields": names, "each answered": True,
                                                   "stood by": where[2][1:-1], "state": where[5]})
    return None


def subject_actions(ws: list[str], lx: Lexicon) -> list[Action]:
    names = re.findall(r"\[([^\]]+)\]", " ".join(ws))
    # a qualifier set off by a comma names a circumstance, not a subject (Permissions Grant concurrency 1, `the
    # admitted concurrent [Grant] calls on the pair, with no [Revoke] of the pair's grant between the calls' commits`)
    # (a comma before another bracketed name or `and` continues a list of subjects: Task Operation 48)
    cut = next((i for i, w in enumerate(ws[:-1]) if w == "," and not ws[i + 1].startswith("[")
                and ws[i + 1] not in ("and", "or", "AND", "OR")), None)
    if cut is not None and (head := re.findall(r"\[([^\]]+)\]", " ".join(ws[:cut]))):
        names = head
    # `the writing action` (Ordering Operation 1): every action whose refuses line names the refusal the page's own
    # entry says a writing action answers (Storage Failure)
    if not names and strip_det(ws)[0] == ["writing", "action"] and lx.writing:
        return [a for a in lx.actions.values() if lx.writing in a.refuses]
    # `An admitted register MUST record ...` (Credential Operation 9 to 16, 35 to 41, 58 to 62): the action named by its
    # signature, an admitted call being a successful one (Execution Contract Read 4; the bracket marker is a reader's shorthand,
    # GRACE-lang Term locked forms)
    if not names and len(ws) >= 3 and ws[0].lower() in ("a", "an") and ws[1] == "admitted":
        sig = "_".join(ws[2:])
        hit = [a for a in lx.actions.values() if a.sig == sig]
        if len(hit) == 1:
            return hit
    # `A proceeding verify`, `a transitioning write` (Credential Operation 21, 27): a Term of the page that names the
    # actions it covers (Term proceeding verify: `a [Verify] call whose pair ...`; Term transitioning write: `[Rotate] |
    # [Revoke] — ...`)
    if not names and (t := " ".join(strip_det(ws)[0])) in lx.terms and t not in ("records", "record verbs"):
        names = [n for n in re.findall(r"\[([^\]]+)\]", lx.terms[t].split(" — ")[0]) if n in lx.actions]
    return [lx.actions[n] for n in names if n in lx.actions]


def exists_by_key(n, lx: Lexicon, acts: list[Action]) -> "Res | None":
    """`a <record> EXISTS for the <key>`: the page's own record word, its one key, and the action takes that key as the
    input of its name. It resolves to the condition `a <record> carries the <key>` resolves to (`resolve_pred`, the
    form on the record and its key), so no reader of a condition has a form of its own to learn. It is read only where
    it is the rule's whole condition (`clause.sole`): joined by AND or OR to another, the lookup the readers of that rule
    take stays as it was (Due Date Operation 6 and 7, Actor Identity Operation 16). Nothing wider is read
    here: a record in a state, a pair, a class of records, a second part of the key and `no <record>` (the absence form,
    read by its own readers) answer None and go the way they went."""
    if n[0] != "CExistsFor" or len(n) != 3:
        return None
    head, key = words_of(n[1]), words_of(n[2])
    if len(head) != 2 or head[0] not in ("a", "an") or head[1] != lx.record or key[:1] != ["the"]:
        return None
    try:
        val = resolve(key, lx, acts)
    except Stop:
        return None
    if val.shape != "input" or val.detail.get("input") != lx.key or held_field(val, lx) != lx.key:
        return None
    return Res("predicate", f"{' '.join(head)} EXISTS for {' '.join(key)}", {
        "predicate": "exists", "negated": False, "record": lx.record, "where": {lx.key: val.__dict__}})


def exists_another(n, lx: Lexicon) -> "Res | None":
    """`another effective-active credential EXISTS for the pair` (Credential Operation 65, read as Operation 6 and 18 read
    `no effective-active credential EXISTS for the pair`): another record than the one the key addresses, holding a Term of
    the page for the pair. Any other form of `another` answers None and goes the way it went."""
    if n[0] != "CExistsFor" or len(n) != 3:
        return None
    head, key = words_of(n[1]), words_of(n[2])
    if len(head) < 3 or head[0] != "another" or head[-1] != lx.record or key[:1] != ["the"]:
        return None
    term, pair = " ".join(head[1:]), " ".join(key[1:])
    if term not in lx.terms or pair not in lx.terms:
        return None
    return Res("predicate", f"another {term} EXISTS for the {pair}", {
        "predicate": "exists", "record": lx.record, "term": term, "for": pair, "except": "addressed"})


def resolve_rule(tree, lx: Lexicon) -> dict:
    """Every phrase of one tree. Returns {"shapes": [...]} or raises Stop at the first phrase that fails."""
    shapes: list[Res] = []
    acts: list[Action] = []

    answering: list[str] = []
    subject: list[str] = []

    def subj(n):
        nonlocal acts
        if n[0] == "SAtom":
            ws = words_of(n[1])
            subject[:] = ws
            acts = subject_actions(ws, lx)
            # `A [Verify] answering verified` (Credential Operation 84): the answer the rule speaks of
            if "answering" in ws and ws[ws.index("answering") + 1:] and ws[-1] in lx.members:
                answering.append(ws[-1])
            if not acts:
                shapes.append(Res("actor", " ".join(ws)))
        else:
            raise Stop(str(n)[:60], "a subject form the resolver does not read yet")

    def clause(n) -> dict:
        # each clause also answers its structure, so the lowering reads the operator the shapes drop
        f = n[0]
        if f == "CCmp":
            left = resolve(words_of(n[1]), lx, acts)
            right = resolve(words_of(n[3]), lx, acts)
            shapes.extend([left, right])
            return {"cmp": decode(n[2]) if isinstance(n[2], str) else str(n[2]),
                    "left": left.__dict__, "right": right.__dict__}
        elif f == "CPred":
            ws = words_of(n[1])
            try:
                p = resolve_pred(ws, lx, acts)
            except Stop:
                # a bare noun phrase joined by OR or AND to a comparison (Operation 1 above): an input, the comparison's
                p = resolve(ws, lx, acts) if clause.joined else None
                if p is None or p.shape != "input":
                    raise
            shapes.append(p)
            return {"pred": p.__dict__}
        elif f in ("CExists", "CExistsFor"):
            # `a list EXISTS for the list id` (List Operation 10): existence said as Operation 11 says it, one meaning
            # with one wording, is the condition `a list carries the list id` is (unit `spec-first: Operation 10 of
            # List says existence as Operation 11 does, once the tools read it`)
            if clause.sole and (p := exists_by_key(n, lx, acts)) is not None:
                shapes.append(p)
                return {"pred": p.__dict__}
            if (p := exists_another(n, lx)) is not None:
                shapes.append(p)
                return {"pred": p.__dict__}
            shapes.append(Res("predicate", "EXISTS", {"predicate": "exists"}))
            args = [resolve(words_of(a), lx, acts) for a in n[1:2]]
            for a in n[2:]:
                ws = words_of(a)
                # `a cached verification result EXISTS for the attestation id, the registry view and the credential
                # mechanism` (Actor Identity Verification caching 5, since Final Critique 29): a cache's key of several
                # parts, each resolved
                if args and args[0].detail.get("cache") and "and" in ws:
                    items = [x.split() for x in re.split(r"\s+(?:,|and|AND)\s+", " ".join(ws))]
                    parts = [resolve(x, lx, acts).__dict__ for x in items]
                    args.append(Res("key", " ".join(ws), {"parts": parts}))
                else:
                    args.append(resolve(ws, lx, acts))
            shapes.extend(args)
            return {"exists": [a.__dict__ for a in args]}
        else:
            raise Stop(f, "a clause form the resolver does not read yet")
    clause.joined = False
    clause.sole = False   # the clause is the rule's whole condition: no AND or OR joins another to it

    def cond(n) -> dict | None:
        if n[0] == "COne":
            clause.sole = True
            try:
                return clause(n[1])
            finally:
                clause.sole = False
        elif n[0] in ("CAnd", "COr"):
            parts: list[dict] = []

            def walk(x):
                if isinstance(x, list) and x and x[0] in ("BaseClause", "ConsClause"):
                    for y in x[1:]:
                        walk(y)
                elif isinstance(x, list):
                    parts.append(clause(x))
            clause.joined = True
            try:
                walk(n[1])
            finally:
                clause.joined = False
            # `IF a list id OR an item id ... EQUALS blank` (Ordering Operation 1): the grammar's tree joins a bare noun
            # phrase to the comparison after it; the comparison's operator and right side are the phrase's too
            for k, part in enumerate(parts):
                p = part.get("pred")
                if p and p.get("shape") == "input":
                    nxt = parts[k + 1] if k + 1 < len(parts) else {}
                    if "cmp" not in nxt:
                        raise Stop(p["text"], "a bare noun phrase with no comparison after it to share")
                    parts[k] = {"cmp": nxt["cmp"], "left": p, "right": nxt["right"], "shared": True}
            return {"and" if n[0] == "CAnd" else "or": parts}
        return None

    only_if: list[dict] = []
    implied: list[dict] = []  # a condition the obligation's own words state (`read X as matching nothing`)

    def obl(n):
        _, modal, verb, obj, *rest = n
        v = decode(verb)
        # `... ONLY IF <condition>` (Permissions Operation 17): the tail's condition, which the answer needs
        tl = rest[0] if rest else None
        before: list[list[str]] = []
        while isinstance(tl, list) and tl[0] == "ConsTail":
            if isinstance(tl[1], list) and tl[1][0] == "TOnlyIf":
                only_if.append(cond(tl[1][1]))
            if isinstance(tl[1], list) and tl[1][0] == "TBefore":
                before.append(words_of(tl[1][1]))
            tl = tl[2]
        if isinstance(obj, list) and obj[0] in ("OAnd", "OOr") and v == "answer":
            shapes.append(Res("effect", v, {"modal": modal, "verb": v}))
            items: list[list[str]] = []
            for a in atoms_of(obj):
                cur: list[str] = []
                for w in a + [","]:
                    if w == ",":
                        if cur:
                            items.append(cur)
                        cur = []
                    else:
                        cur.append(w)
            if len(items) > 1 and len(items[0]) > 2 and items[0][0] in lx.members and items[0][1] == "carrying":
                # `answer accepted carrying the accepting identity reference the accept records AND the invitation's
                # offered scope` (Invitation Operation 61): one member and the values it carries, the first after
                # `carrying`, the rest the items the AND joins; `<field> the <action> records` is the field as the call
                # records it
                vals = [items[0][2:]] + items[1:]
                out = []
                for x in vals:
                    if len(x) > 3 and x[-1] == "records" and x[-3] == "the" and any(a.sig == x[-2] for a in acts):
                        x = x[:-3]
                    out.append(resolve(x, lx, acts).__dict__)
                shapes.append(Res("member", items[0][0], {"member": items[0][0], "carries": out}))
                return
            if len(items) > 1 and items[0] and len(items[0]) == 1 and items[0][0] in lx.members \
                    and items[1][:1] == ["carrying"]:
                # `answer found, carrying the profile's email, user name, display name AND creation instant`
                # (Profile Operation 15, 18): one member and the values it carries
                items[1] = items[1][1:]
                shapes.append(Res("member", items[0][0], {"member": items[0][0], "carries": [
                    resolve(x, lx, acts).__dict__ for x in items[1:]]}))
                return
            for ws in items:
                ws = [w for w in ws if w.lower() != "every"]
                if len(ws) > 3 and ws[-3:] == ["the", lx.record, "carries"]:
                    ws = ws[:-3]
                # `EVERY pending task that carries the list id the call carries AND carries no removal instant` (Task
                # Operation 28): a second relative clause of the record the item before it found, a field it holds none of
                if ws[:2] == ["carries", "no"] and " ".join(ws[2:]) in lx.fields and shapes \
                        and shapes[-1].shape == "lookup" and shapes[-1].detail.get("record") == lx.record:
                    prev = shapes[-1]
                    filt = {**prev.detail.get("filter", {}), "absent": " ".join(ws[2:])}
                    shapes[-1] = Res("lookup", f"{prev.text} AND {' '.join(ws)}", {**prev.detail, "filter": filt})
                    continue
                shapes.append(resolve(ws, lx, acts))
            return
        if isinstance(obj, list) and obj[0] in ("OAnd", "OOr"):
            o = [w for a in atoms_of(obj) for w in a + [","]][:-1]
        else:
            o = words_of(obj) if obj != "ONone" else []
        if v == "take" and "out" in o:
            v = "take out"
        if v == "take" and modal == "Must" and (p := split_at(o, "as")):
            # `take the X as the Y`, the page's default (Lexicon.defaults): a binding, no effect
            x, y = " ".join(strip_det(p[0])[0]), " ".join(strip_det(p[1])[0])
            if lx.defaults.get(x) == y:
                shapes.append(Res("binding", v, {"verb": v, "input": x, "default": y}))
                shapes.append(resolve(p[1], lx, acts))
                return
        if v == "apply" and modal == "Must" and o and (t := " ".join(strip_det(o)[0])).startswith("default ") \
                and t in lx.bounds and (x := t[len("default "):]) in inputs_of(acts):
            # `apply the default session duration` (Session Operation 6, beside `IF session duration EQUALS blank`):
            # the page's default for the input, a binding as `take the X as the Y` is (Term bounds names it)
            shapes.append(Res("binding", v, {"verb": v, "input": x, "default": t}))
            shapes.append(resolve(o, lx, acts))
            return
        if v == "read" and modal == "Must" and (p := split_at(o, "as")) and (t := " ".join(strip_det(p[0])[0])) in lx.bounds \
                and t.startswith("default ") and " ".join(strip_det(p[1])[0]) == t[len("default "):] \
                and t[len("default "):] in inputs_of(acts):
            # `IF lifespan EQUALS blank THEN [Initiate] MUST read the default lifespan as the lifespan` (Invitation
            # Operation 4): the page's default for the input, a binding as Session's `apply the default ...` is
            shapes.append(Res("binding", v, {"verb": v, "input": t[len("default "):], "default": t}))
            shapes.append(resolve(p[0], lx, acts))
            return
        if v == "accept" and modal == "MustNot" and v in lx.record_verbs and o \
                and (t := " ".join(strip_det(o)[0])) in lx.terms \
                and (fs := [x.strip() for x in re.split(r",\s*|\s+OR\s+", lx.terms[t].split(" — ")[0])]) \
                and all(x in lx.fields for x in fs):
            # `[Decline] MUST NOT accept an acting reference` (Invitation Operation 27): the page's own verb, a frame: the
            # signature takes none of the fields the Term names (Term acting reference: `accepting identity reference OR
            # revoked by reference`)
            shapes.append(Res("effect", v, {"modal": modal, "verb": v, "frame": True}))
            shapes.append(Res("fields", phrase_of(o), {"record": lx.record, "fields": fs, "term": t, "as inputs": True}))
            return
        if v == "name" and modal == "MustNot" and v in lx.record_verbs and (p := split_at(o, "as")) \
                and len(strip_det(p[0])[0]) == 1 and (t := " ".join(strip_det(p[1])[0])) in {*lx.terms, *lx.vsets}:
            # `A resolving write MUST NOT name expired as a stored terminal` (Invitation Operation 18): the page's own
            # verb, a frame: the member is none of the set a Term of the page lists (Term stored terminal)
            mem = strip_det(p[0])[0][0]
            shapes.append(Res("effect", v, {"modal": modal, "verb": v, "frame": True}))
            shapes.append(Res("member", mem, {"member": mem, "of": lx.members.get(mem), "not in": t,
                                              "set": [x.strip() for x in lx.listed(t).split(" — ")[0].rstrip(".").split("|")]}))
            return
        if v == "refuse" and modal == "MustNot" and v in lx.record_verbs and o \
                and " ".join(strip_det(o)[0]) in inputs_of(acts):
            # `[Read] MUST NOT refuse a filter` (Invitation Operation 44): the page's own verb, a frame: no guard of the
            # action refuses on the input (its signature names no refusal)
            shapes.append(Res("effect", v, {"modal": modal, "verb": v, "frame": True}))
            shapes.append(Res("input", phrase_of(o), {"input": " ".join(strip_det(o)[0])}))
            return
        if v == "accept" and modal == "Must" and o:
            # accept keeps the sense the page gives it (the note to Closed vocabulary 35): the action admits the case,
            # refusing it by no guard (Session Operation 27, `accept a lapsed session`; Operation 36, `accept the
            # session token digest as the whole authorization`)
            core, _ = strip_det(o)
            if len(core) == 2 and core[1] == lx.record and core[0] in lx.terms \
                    and lx.terms[core[0]].startswith(f"the {lx.record}'s "):
                obj = Res("predicate", phrase_of(o), {"predicate": "term", "term": core[0], "record": lx.record,
                                                      "which": "addressed"})
            elif (p := split_at(o, "as")):
                obj = resolve(p[0], lx, acts)
                obj = Res(obj.shape, obj.text, {**obj.detail, "as": " ".join(strip_det(p[1])[0])})
            elif core[:1] == ["empty"] and " ".join(core[1:]) in inputs_of(acts):
                # `[Create] MUST accept an empty payload` (Notification Operation 5): the input holding nothing, a case
                # no guard of the action refuses
                obj = Res("input", phrase_of(o), {"input": " ".join(core[1:]), "case": "empty"})
            else:
                raise Stop(phrase_of(o), "accept: no reading of what the action admits")
            shapes.append(Res("effect", v, {"modal": modal, "verb": v}))
            shapes.append(obj)
            return
        if v == "accept" and modal == "MustNot" and v in lx.record_verbs and o \
                and (c := strip_det(o)[0]) and c[0] == "caller-supplied" and " ".join(c[1:]) in lx.fields:
            # `[Record Destruction] MUST NOT accept a caller-supplied destruction instant` (Deletion Record Clock
            # dependence 2): the page's own verb, a frame: no input of the action carries the field
            shapes.append(Res("effect", v, {"modal": modal, "verb": v, "frame": True}))
            shapes.append(Res("field", phrase_of(o), {"record": lx.record, "field": " ".join(c[1:]), "which": "new",
                                                      "from": "caller"}))
            return
        if v == "accept" and modal == "MustNot" and v in lx.record_verbs and (p := split_at(o, "from")) \
                and " ".join(strip_det(p[0])[0]) == lx.key and lx.key in lx.allocated \
                and " ".join(strip_det(p[1])[0]) in lx.terms:
            # `[Create] MUST NOT accept a notification id from the business caller` (Notification Identity 4): the
            # page's own verb, a frame: the record's key is the host's to allocate at the seam (an Identity rule of the
            # page), so no input of the action carries it
            shapes.append(Res("effect", v, {"modal": modal, "verb": v, "frame": True}))
            shapes.append(Res("field", phrase_of(p[0]), {"record": lx.record, "field": lx.key, "which": "new",
                                                         "from": " ".join(strip_det(p[1])[0])}))
            return
        if v == "require" and modal == "MustNot" and v in lx.record_verbs and v not in lx.effect_verbs and o:
            # `[Expire] MUST NOT require a delivery attempt` (Notification Operation 13): the page's own verb, a frame on
            # what the call needs before it proceeds: a thing a Term of the page says is another pattern's own (Term
            # delivery outcome: `a delivery attempt — the composing pattern's own`), which no input and no field carries
            t = " ".join(strip_det(o)[0])
            owner = next(((n, m.group(1)) for n, d in sorted(lx.terms.items())
                          for m in [re.search(rf"\ban? {re.escape(t)} — the ([a-z ]+?)'s own\b", d)] if m), None)
            if not owner:
                raise Stop(phrase_of(o), "require: no Term of the page says whose the thing is")
            shapes.append(Res("effect", v, {"modal": modal, "verb": v, "frame": True}))
            shapes.append(Res("derived", phrase_of(o), {"names": t, "term": owner[0], "owned by": owner[1]}))
            return
        if v == "recompute" and modal == "MustNot" and (p := split_at(o, "from")):
            # `MUST NOT recompute expiry instant from a later clock reading` (Session Operation 11): a frame on the
            # field the action stamps once, from the injected now (Execution Contract Logic confinement 11)
            f = " ".join(strip_det(p[0])[0])
            if f not in lx.fields:
                raise Stop(phrase_of(o), f"recompute: {f!r} is no field of {lx.record!r}")
            shapes.append(Res("effect", v, {"modal": modal, "verb": v}))
            shapes.append(Res("field", f, {"record": lx.record, "field": f, "which": "addressed",
                                           "from": " ".join(p[1])}))
            return
        if v == "carry" and "," in o and o[o.index(",") + 1:o.index(",") + 2] == ["and"]:
            # `carry A on EVERY answered revoked session , and B on EVERY answered session [Revoke] stood in revoked`
            # (Session Operation 60): one verb, two objects each with its place
            i = o.index(",")
            parts = [carry_object(o[:i], lx), carry_object(o[i + 2:], lx)]
            if None not in parts:
                shapes.append(Res("effect", v, {"modal": modal, "verb": v}))
                shapes.extend(parts)
                return
        if v == "carry" and (rc := carry_object(o, lx)) is not None:
            # carry keeps the sense the page gives it (GRACE-lang, the note to Closed vocabulary 35): what an
            # answer holds, the fields of the record the action answers (Session Operation 19, 38, 52, 59, 63)
            shapes.append(Res("effect", v, {"modal": modal, "verb": v}))
            shapes.append(rc)
            return
        if v == "read" and modal == "Must" and o[-3:] == ["as", "matching", "nothing"] and acts:
            # `[Pending For] MUST read an over-length recipient reference as matching nothing`, `... a blank recipient
            # reference ...` (Notification String 8, 9; Execution Contract Query 5, whose answer the page states in its
            # place): where the input is so, the read matches no record, so it answers the empty answer. Over-length is
            # the input EXCEEDS the bound whose Term names the input's field (Term string cap: `the bound on the
            # recipient reference's length`)
            core = strip_det(o[:-3])[0]
            x = resolve(core[1:], lx, acts) if core[:1] in (["over-length"], ["blank"]) else None
            if x is None or x.shape != "input":
                raise Stop(phrase_of(o), "read as matching nothing: no input of the action in a case the page names")
            f = x.detail.get("field") or x.detail["input"]
            if core[0] == "blank":
                right = Res("constant", "blank", {"constant": "blank"})
                implied.append({"cmp": "Equals", "left": x.__dict__, "right": right.__dict__})
            else:
                b = next((b for b in sorted(lx.bounds) if re.search(rf"\bthe {re.escape(f)}'s length\b",
                                                                     lx.terms.get(b, "") + lx.bound_text.get(b, ""))), None)
                if not b:
                    raise Stop(phrase_of(o), f"over-length: no bound of the page names the {f}'s length")
                right = Res("constant", b, {"bound": b, "term": lx.bound_words(b)})
                implied.append({"cmp": "Exceeds", "left": x.__dict__, "right": right.__dict__})
            shapes.extend([x, right])
            shapes.append(Res("effect", "answer", {"modal": modal, "verb": "answer", "read as": "matching nothing"}))
            shapes.append(Res("constant", "matching nothing", {"constant": "empty"}))
            return
        if v in ("consume", "read", "consult") and v in lx.record_verbs and v not in lx.effect_verbs and o:
            # a record verb the page declares (Actor Identity's consume, read, consult) keeps the page's sense
            # (GRACE-lang, the note to Closed vocabulary 35): what the call takes in at the seam, or a frame on what it
            # never reads. Its object resolves as any phrase does, with `as of <field>` (Operation 42), `<X> the <Y>
            # at the seam carries` (Operation 21) and `, for <phrase>` (Operation 21) read off it
            ws, extra = list(o), {}
            if "," in ws and ws[ws.index(",") + 1:ws.index(",") + 2] == ["for"]:
                i = ws.index(",")
                extra["for"] = resolve(ws[i + 2:], lx, acts).__dict__
                ws = ws[:i]
            if (p := split_at(ws, "as")) and p[1][:1] == ["of"]:
                extra["as of"] = resolve(p[1][1:], lx, acts).__dict__
                ws = p[0]
            m = re.fullmatch(r"(.+?) (the [a-z ]+?) at the seam carries", " ".join(ws))
            if m:
                extra["carried by"] = resolve(m.group(2).split(), lx, acts).__dict__
                ws = m.group(1).split()
            obj = resolve(ws, lx, acts)
            shapes.append(Res("effect", v, {"modal": modal, "verb": v, "seam": True}))
            shapes.append(Res(obj.shape, obj.text, {**obj.detail, **extra}))
            return
        own = v in lx.record_verbs and v not in lx.effect_verbs
        if own and v == "retain" and modal == "MustNot" and o:
            # `[Register] MUST NOT retain credential material beyond the verifier` (Credential Operation 17, 25, 64): the
            # page's own verb in its sense (the note to Closed vocabulary 35), a frame: the input lands in no field,
            # the value named after `beyond` (what the page derives from it) alone being kept
            ws, extra = list(o), {}
            if "beyond" in ws:
                i = ws.index("beyond")
                extra["beyond"] = as_field(resolve(ws[i + 1:], lx, acts), lx).__dict__
                ws = ws[:i]
            obj = resolve(ws, lx, acts)
            if obj.shape != "input":
                raise Stop(phrase_of(o), "retain: the frame's object is no input of the action")
            shapes.append(Res("effect", v, {"modal": modal, "verb": v, "frame": True}))
            shapes.append(Res(obj.shape, obj.text, {**obj.detail, **extra}))
            return
        per = []
        tl2 = rest[0] if rest else None
        while isinstance(tl2, list) and tl2[0] == "ConsTail":
            if isinstance(tl2[1], list) and tl2[1][0] == "TPer":
                per.append(words_of(tl2[1][1]))
            tl2 = tl2[2]
        if own and v == "check" and modal == "Must" and "against" in o:
            # `A proceeding verify MUST check the presented material against the recorded verifier PER the credential
            # type's check function` (Credential Operation 21), `... check against the credential carrying the latest
            # ...` (Operation 70): the page's own verb, a call to the seam's function, what is checked, against what,
            # and by which function
            i = o.index("against")
            shapes.append(Res("effect", v, {"modal": modal, "verb": v, "seam": True}))
            if o[:i]:
                shapes.append(resolve(o[:i], lx, acts))
            target = resolve(o[i + 1:], lx, acts)
            shapes.append(Res(target.shape, target.text, {**target.detail, "against": True}))
            if per:
                shapes.append(resolve(per[0], lx, acts))
            return
        if own and v == "check" and modal == "Must" and "against" not in o and per and o:
            # `IF the credential carries no verifier THEN a proceeding verify MUST check the presented material PER the
            # credential type's check function` (Credential Operation 95): the same call to the seam's function with
            # nothing recorded to check against, the function's own answer for a type that records no verifier
            shapes.append(Res("effect", v, {"modal": modal, "verb": v, "seam": True}))
            shapes.append(resolve(o, lx, acts))
            shapes.append(resolve(per[0], lx, acts))
            return
        if own and v == "distinguish" and modal == "MustNot" and o[:4] == ["the", "reasons", "for", "which"]:
            # `[Verify] MUST NOT distinguish the reasons for which the pair has no effective-active credential`
            # (Credential Operation 19): the page's own verb, a frame: one answer, whatever makes the clause hold
            shapes.append(Res("effect", v, {"modal": modal, "verb": v, "frame": True}))
            shapes.append(resolve_pred(o[4:], lx, acts))
            return
        if v == "carry" and answering and modal == "Must":
            # `A [Verify] answering verified MUST carry the principal reference AND then the credential id of the
            # credential Operation 70 checks against` (Credential Operation 84): the values the answer carries, in order
            items = [x.split() for x in re.split(r"\s*,\s*", " ".join(o)) if x.strip()]
            vals = []
            for x in items:
                x = x[1:] if x[:1] == ["then"] else x
                # (the grammar keeps a cited rule's name, not its number: the page's own sentence gives the number)
                if (m := re.fullmatch(rf"the ([a-z ]+?) of the {re.escape(lx.record)} ([A-Z][A-Za-z ]*?) checks against",
                                      " ".join(x))) and m.group(1) in lx.fields \
                        and (n := re.search(rf"of the {re.escape(lx.record)} ({re.escape(m.group(2))} \d+) checks against",
                                            lx.text)):
                    vals.append(Res("field", " ".join(x), {"record": lx.record, "field": m.group(1), "which": "checked",
                                                           "by rule": n.group(1)}).__dict__)
                else:
                    vals.append(resolve(x, lx, acts).__dict__)
            shapes.append(Res("effect", v, {"modal": modal, "verb": v}))
            shapes.append(Res("member", answering[0], {"member": answering[0], "carries": vals}))
            return
        if own and v == "check" and modal == "MustNot" and o and before:
            # `[Verify] MUST NOT check presented material BEFORE the window reading` (Credential Operation 20): the page's
            # own verb, a frame on the order of the action's steps (GRACE-lang forbidden-before): the input goes to the
            # seam's check only once the named reading is taken
            obj = resolve(o, lx, acts)
            shapes.append(Res("effect", v, {"modal": modal, "verb": v, "seam": True, "frame": True}))
            shapes.append(Res(obj.shape, obj.text, {**obj.detail, "before": resolve(before[0], lx, acts).__dict__}))
            return
        if own and v == "order" and modal == "Must" and (m := re.fullmatch(
                rf"the answer by ([a-z ]+?) , earliest first , and two {re.escape(lx.records)} sharing an? \1 by "
                rf"([a-z ]+?) ascending", phrase_of(o))) and m.group(1) in lx.fields and m.group(2) in lx.fields:
            # `[Read] MUST order the answer by registration instant, earliest first, and two credentials sharing a
            # registration instant by credential id ascending` (Credential Operation 69): the page's own verb, the order
            # of the records the action answers, as Session Operation 64's `in ... order` (Execution Contract Read 5)
            shapes.append(Res("effect", v, {"modal": modal, "verb": v}))
            shapes.append(Res("order", phrase_of(o), {"record": lx.record, "by": [m.group(1), m.group(2)],
                                                      "ascending": True}))
            return
        if own and v == "order" and modal == "Must" and (m := re.fullmatch(
                r"the answer by ([a-z ]+?) , then by ([a-z ]+?)", phrase_of(o))) and m.group(1) in lx.fields \
                and m.group(2) in lx.fields:
            # `[List Destroyed] MUST order the answer by destruction instant, then by destroyed id` (Deletion Record
            # Operation 16, Execution Contract Read 5): the order of the records the action answers, rising
            shapes.append(Res("effect", v, {"modal": modal, "verb": v}))
            shapes.append(Res("order", phrase_of(o), {"record": lx.record, "by": [m.group(1), m.group(2)],
                                                      "ascending": True}))
            return
        if own and v == "set" and modal == "Must" and (p := split_at(o, "to")):
            # `[Reassign] MUST set the new assignment's assignee reference to the new assignee reference` (Assignment
            # Operation 38): the page's own verb, a field of a record given a value
            f = resolve(p[0], lx, acts)
            if f.shape != "field" or f.detail.get("field") not in lx.fields:
                raise Stop(phrase_of(o), "set: no field of the record before `to`")
            shapes.append(Res("effect", v, {"modal": modal, "verb": v}))
            # `set the memo's request digest to the request digest the call carries , the memo 's result to the result the
            # call carries , ...` (Idempotency Result Memo Operation 4): each pair after a comma is one more field given a
            # value, in the order the rule says
            vals = split_commas(p[1])
            shapes.extend([f, resolve(vals[0], lx, acts)])
            for seg in vals[1:]:
                q = split_at(seg, "to")
                f2 = resolve(q[0], lx, acts) if q else None
                if not q or f2.shape != "field" or f2.detail.get("field") not in lx.fields:
                    raise Stop(phrase_of(o), "set: no field of the record before `to`, after a comma")
                shapes.extend([f2, resolve(q[1], lx, acts)])
            return
        if own and v == "order" and modal == "Must" and (m := re.fullmatch(
                r"the answer by ([a-z ]+?) , (earliest|latest) first", phrase_of(o))) and m.group(1) in lx.fields:
            # `[History For] MUST order the answer by assignment instant, earliest first` (Assignment Operation 28)
            shapes.append(Res("effect", v, {"modal": modal, "verb": v}))
            shapes.append(Res("order", phrase_of(o), {"record": lx.record, "by": [m.group(1)],
                                                      "ascending": m.group(2) == "earliest"}))
            return
        if own and v == "order" and modal == "Must" and (m := re.fullmatch(
                rf"two {re.escape(lx.records)} sharing an? ([a-z ]+?) by ([a-z ]+?) , earliest first", phrase_of(o))) \
                and m.group(1) in lx.fields and "Order 1" in lx.terms.get(m.group(2), ""):
            # `[History For] MUST order two assignments sharing an assignment instant by recording commit, earliest
            # first` (Assignment Operation 28a): the tie, by a Term naming the commit's position in Execution Contract
            # Order 1's single order (Term recording commit)
            shapes.append(Res("effect", v, {"modal": modal, "verb": v}))
            shapes.append(Res("order", phrase_of(o), {"record": lx.record, "tie of": m.group(1),
                                                      "by commit": m.group(2), "ascending": True}))
            return
        if own and v == "assign" and modal == "Must" and o and (m := re.fullmatch(
                rf"an? fresh ([a-z ]+?) , one whose {re.escape(lx.key)} no {re.escape(lx.record)} of the database instance holds",
                phrase_of(o))) and m.group(1) in lx.fields \
                and re.match(rf"the digest of an? {re.escape(m.group(1))}\b", lx.terms.get(lx.key, "")):
            # `An admitted initiate MUST assign a fresh invitation token, one whose token digest no invitation of the
            # database instance holds` (Invitation Operation 8): the value the seam supplies (Identity 2, the token
            # material), whose digest the seam computes as the record's key (Term token digest), unique by the
            # database's refusal of a colliding write (Identity 5, 6)
            shapes.append(Res("effect", v, {"modal": modal, "verb": v}))
            shapes.append(Res("constant", phrase_of(o), {"constant": "allocated", "field": m.group(1), "as": lx.key,
                                                         "digest": lx.key, "fresh": True}))
            return
        if own and v == "assign" and modal == "Must" and o:
            # `An admitted register MUST assign a fresh credential id` (Credential Operation 9): the page's own verb, the
            # record's key given the value a Term of the page names (Term fresh credential id: the id material the
            # seam supplies, Identity 2)
            extra = {}
            k = next((k for k in range(1, len(o)) if role_of(o[:k], lx, acts) and not role_of(o[:k + 1], lx, acts)), None)
            if k:
                # `assign the successor a fresh credential id` (Credential Operation 58): the record in the role first
                extra, o = {"on": role_of(o[:k], lx, acts)}, o[k:]
            obj = resolve(o, lx, acts)
            obj = Res(obj.shape, obj.text, {**obj.detail, **extra})
            if held_field(obj, lx) != lx.key and not (obj.detail.get("term") or "").endswith(lx.key):
                raise Stop(phrase_of(o), f"assign: {obj.text!r} is not the record's key {lx.key!r}")
            shapes.append(Res("effect", v, {"modal": modal, "verb": v}))
            shapes.append(Res(obj.shape, obj.text, {**obj.detail, "as": lx.key}))
            return
        if v == "carry" and v in lx.record_verbs and v not in lx.effect_verbs and acts \
                and (jm := re.match(r"(?:an? )?(.+?) record (?:an admitted |the )?.*\bappends$", " ".join(subject))) \
                and jm.group(1) in lx.declared:
            # `A task events record an admitted [Add], ... [Restore] appends MUST carry the action AND the task as the
            # call leaves the task` (Task Operation 75, 76): what the journal record each action appends holds, the
            # append itself being Operation 48's and 53's
            shapes.append(Res("effect", v, {"modal": modal, "verb": v, "record type": jm.group(1)}))
            for x in re.split(r"\s+(?:,|and|AND)\s+", " ".join(o)):
                w = x.split()
                if w == ["the", "action"]:
                    shapes.append(Res("constant", x, {"constant": "action name"}))
                elif w == ["the", lx.record, "as", "the", "call", "leaves", "the", lx.record]:
                    if lx.key and any(f"new {lx.key}" in a.answers for a in acts):
                        # the append hands over the record the call addresses; where the action also makes a new record
                        # beside it (Assignment's [Reassign], which answers `new <key>`), a rule naming neither would lower
                        # as the addressed one, unsaid (unit `tooling: [Reassign] and [List Destroyed] lower again, and a
                        # function a page stops lowering is a red`)
                        raise Stop(x, f"the call makes a new {lx.record} beside the {lx.record} it addresses, and the rule "
                                      f"names neither: the old {lx.record} or the new {lx.record}")
                    shapes.append(Res("lookup", x, {"record": lx.record, "which": "left"}))
                elif w == ["the", "old", lx.record, "as", "the", "call", "leaves", "the", "old", lx.record]:
                    # `[Reassign] ... the old assignment as the call leaves the old assignment` (Assignment Operation 73)
                    shapes.append(Res("lookup", x, {"record": lx.record, "which": "left", "role": "old"}))
                else:
                    shapes.append(resolve(w, lx, acts))
            return
        if v == "erase" and v in lx.record_verbs and v not in lx.effect_verbs \
                and o[:4] == ["EVERY", "version", "of", "the"] and o[4:] == [lx.record]:
            # `[Destroy] MUST erase EVERY version of the profile` (Profile 6): the page's own verb in its sense, the
            # record and every earlier version of it gone (Execution Contract Database 5, Undo 1; the store's erase)
            shapes.append(Res("effect", v, {"modal": modal, "verb": v}))
            shapes.append(Res("lookup", phrase_of(o), {"record": lx.record, "which": "addressed", "versions": "every"}))
            return
        if v == "clear" and v in lx.record_verbs and v not in lx.effect_verbs and o:
            # `[Set User Name] MUST clear the profile's user name` (Profile Operation 12): the page's own verb in its
            # sense, an optional field of the addressed record left without a value
            f = resolve(o, lx, acts)
            if f.shape == "field" and f.detail.get("field") in lx.fields:
                shapes.append(Res("effect", v, {"modal": modal, "verb": v}))
                shapes.append(Res("field", f.text, {**f.detail, "absent": True}))
                return
        if v == "identify" and v in lx.record_verbs and v not in lx.effect_verbs and "by" in o:
            # `[Find By Email] MUST identify a profile by the profile's email` (Profile Identity 2): the page's own verb
            # in its sense, the action finding the record by a field other than its key (Invariant 1.2 keeps it unique)
            i = o.index("by")
            rec, _ = strip_det(o[:i])
            f = resolve(o[i + 1:], lx, acts)
            if rec == [lx.record] and f.detail.get("field") in lx.fields:
                shapes.append(Res("effect", v, {"modal": modal, "verb": v}))
                shapes.append(Res("lookup", phrase_of(o), {"record": lx.record, "by": [f.detail["field"]]}))
                return
        if v in lx.effect_verbs:
            shapes.append(Res("effect", v, {"modal": modal, "verb": v}))
        else:
            raise Stop(v, f"the verb {v!r} is no effect verb (GRACE-lang Term effect verbs)")
        if o:
            shapes.extend(effect_object(v, o, lx, acts))

    f = tree[0]
    c = None
    if f == "RPlain":
        subj(tree[1]); obl(tree[2])
        c = implied[0] if implied else None
    elif f == "RIf":
        subj(tree[2]); c = cond(tree[1]); obl(tree[3])
    else:
        raise Stop(f, "a rule form the resolver does not read yet")
    return {"shapes": [r.__dict__ for r in shapes], "cond": c, **({"only if": only_if[0]} if only_if else {})}


TEST_KINDS = ("Check", "Invariant")


def rule_kind(label: str, tree, lx: Lexicon) -> str:
    """code: the rule's subject names one of the page's actions, so it lowers into that action's function;
    test: a Check or an Invariant, which becomes a property test; contract: every other rule (a Non-goal, a
    Capability requirement, a Composition note, a rule addressed to the host or the deployment), which
    becomes a `Must` line of the module's .sdd and bears no code (assets/design/lowering-task.md)."""
    if label.rsplit(" ", 1)[0] in TEST_KINDS:
        return "test"
    subj = tree[2] if tree[0] == "RIf" else tree[1] if tree[0] == "RPlain" else None
    # a State rule about the record itself, an action named only in its relative clause (Session State 4, `A session
    # [Revoke] stood in revoked MUST carry revocation instant, ...`): what a record holds, as Permissions State 3's
    # `A revoked grant MUST carry revocation instant`, the effects that write it being the actions' own rules
    if subj and subj[0] == "SAtom" and label.rsplit(" ", 1)[0] == "State" \
            and strip_det([w for w in words_of(subj[1]) if w != "EVERY"])[0][:1] == [lx.record]:
        return "contract"
    # a rule addressed to the deployment or the host, an action named only in what follows (Credential External check
    # 12, `A deployment needing [Read] confirmed to an authorized caller MUST read ...`): contract, as the docstring says
    if subj and subj[0] == "SAtom" and strip_det(words_of(subj[1]))[0][:1] in (["deployment"], ["host"]):
        return "contract"
    if subj and subj[0] == "SAtom" and subject_actions(words_of(subj[1]), lx):
        return "code"
    return "contract"


# ---------------------------------------------------------------- an action's one answer (GRACE-lang Closed vocabulary 36)
#
# An action whose answers line carries one arm answers that arm for every call it admits (GRACE-lang Closed vocabulary 36;
# unit `tooling: an action's one answer is read from its signature`). Where the page
# writes no rule `[Action] MUST answer <arm>`, the parser (ir.py) reads that rule as if the page wrote it, after the
# action's last rule, labelled `<Action> signature 1`; the grammar's pretest reads the IR's rules, so the resolver, the
# lowering, the tests and the statements read it as every other rule, and the action reads, lowers, prints and is stated
# as it is with the rule, but for the label. The arm is a member (`ok`, or one of the page's value sets), never the record, a field or a Type, which an
# answer carries and no member names (Task's `answers tasks`).

ONE_ANSWER = "GRACE-lang Closed vocabulary 36"


def one_arm(lx: Lexicon, act: Action) -> str | None:
    """The action's one arm where it is a member; None where its answers line carries more, or a record, a field or a Type,
    or where the name the lexicon read is not the signature's (a page in the section shape, whose `### Operations` heading
    stands over several signatures)."""
    if re.sub(r"[^a-z0-9]+", "_", act.name.lower()).strip("_") != act.sig:
        return None
    if len(act.answers) != 1 or not re.fullmatch(r"[a-z]+(?:-[a-z]+)*", arm := act.answers[0]):
        return None
    # a member the page declares: in a value set of a Term line (`Term value sets: ... status — granted | revoked`), or a
    # Member term entry's Projection; not the members the lexicon takes from the answers lines themselves (`<Action> answer`)
    declared = re.search(rf"^Term [^:\n]+:.*?(?:—|=|\|)[ \t]*{re.escape(arm)}[ \t]*(?:\||;|\.|$)", lx.text, re.M) or \
        re.search(rf"^Kind:[ \t]+Member\n(?:.*\n){{0,3}}?Projection:[ \t]+{re.escape(arm)}[ \t]*$", lx.text, re.M)
    if not (arm == "ok" or declared) or arm in (lx.record, lx.records) or arm in lx.fields:
        return None
    if re.search(rf"^#{{3,4}} {re.escape(arm)}[ \t]*\n(?:(?!^#).*\n)*?^Kind:[ \t]*Type\b", lx.text, re.M | re.I):
        return None
    return arm


ANSWER_RULE = re.compile(r"^[A-Z][\w ]*? \d+[a-z]?: (?:IF .* THEN )?(.+?) MUST answer ([a-z]+(?:-[a-z]+)*)\.$", re.M)


def answered_by_rules(lx: Lexicon) -> set[tuple[str, str]]:
    """(action, arm) for each rule of the page `<who> MUST answer <arm>.`, alone or under its IF (Task's Operation 10, `IF ... THEN
    [Edit] MUST answer ok`), by whom the rule is addressed to: the action itself, several (`[Agree] and [Decline]`), a name a Term
    line gives several actions (`A changing action`), or the action's admitted call (`An admitted revoke`). The reading of
    who a rule is addressed to is `subject_actions`', the one the resolver reads every rule by; no text is searched."""
    return {(a.name, m.group(2)) for m in ANSWER_RULE.finditer(lx.text) for a in subject_actions(m.group(1).split(), lx)}


def one_answers(lx: Lexicon) -> list[dict]:
    """The rules Closed vocabulary 36 reads that the page does not write: label, text, action, and the line it stands
    before (the heading after the action's signature, or the page's end)."""
    lines = lx.text.split("\n")
    out, said = [], answered_by_rules(lx)
    for act in lx.actions.values():
        arm = one_arm(lx, act)
        if arm is None or (act.name, arm) in said:
            continue
        at = next((i for i, ln in enumerate(lines) if ln.startswith(f"{act.sig}(")), None)
        if at is None:
            continue
        end = next((i for i in range(at + 1, len(lines)) if re.match(r"#{1,3} ", lines[i])), len(lines))
        out.append({"label": f"{act.name} signature 1", "text": f"[{act.name}] MUST answer {arm}.", "before": end + 1,
                    "action": act.name})
    return out


def run(page: Path, pretest: dict, root: Path = ROOT) -> list[dict]:
    if is_app_page(page.read_text(encoding="utf-8")):
        return run_app(page, pretest, root)
    lx = build_lexicon(page, root)
    out = []
    for row in pretest["rows"]:
        if not row.get("tree"):
            out.append({"label": row["label"], "kind": "?", "verdict": "no tree"})
            continue
        tree = parse_tree(row["tree"])
        kind = rule_kind(row["label"], tree, lx)
        if kind != "code":
            out.append({"label": row["label"], "kind": kind, "verdict": "not lowered here"})
            continue
        try:
            r = resolve_rule(tree, lx)
            out.append({"label": row["label"], "kind": kind, "verdict": "resolved", **r})
        except Stop as e:
            out.append({"label": row["label"], "kind": kind, "verdict": "stop", "phrase": e.phrase, "why": e.why})
            subj = tree[2] if tree[0] == "RIf" else tree[1]
            if subj[0] == "SAtom" and (acts := name_list(strip_det(app_words(subj[1]))[0], lx.actions)):
                lx.stopped_subjects = {**getattr(lx, "stopped_subjects", {}), row["label"]: acts}
    return out


# ---------------------------------------------------------------- an app page
#
# An app page (library/apps/<app>/index.md) names no action by a `### <Name>` heading and no rule's actions by bracket
# markers: its actions are the rows of its Actions table, by the names in the table's first column, and each row names
# the atom calls it makes, in its own order, as `<Atom>'s <Action>` (unit `tooling: the resolver reads an app page's
# actions and gates`, 2026-12-02). The atoms are the pages its `## Atoms` section links, and an atom's actions are the
# ones its own page's lexicon reads; nothing of one app is written here.

@dataclass
class Call:
    atom: str                       # Task
    action: str                     # Add
    at: int                         # where the row names it
    when: tuple | None = None       # (index of the call whose answer admits it, the answer): `where it answers none, ...`


@dataclass
class AppAction:
    name: str                       # add task
    row: str                        # the row's second cell, as written
    calls: list[Call] = field(default_factory=list)
    unread: list[str] = field(default_factory=list)    # `<Atom>'s <words>` that name no action of the atom
    inputs: list[dict] | None = None    # the Inputs column: [{"name": "list id", "optional": False}], None with no column


@dataclass
class AppLexicon:
    title: str = ""
    actions: dict[str, AppAction] = field(default_factory=dict)
    atoms: dict[str, Lexicon] = field(default_factory=dict)     # an atom's name on the page -> its page's lexicon
    terms: dict[str, str] = field(default_factory=dict)
    declared: dict[str, str] = field(default_factory=dict)
    scopes: dict[str, str] = field(default_factory=dict)        # a standing -> the scope's bytes (`<list id>:author`)
    need: dict = field(default_factory=dict)                    # the page's permission need line, by its fields
    # the need's per-action field (bonds.md Term per-action field): action -> its gates, each {"scope": `<list id>:author`,
    # "of": `list id`, "standing": `author`}; None where the need names its actions as a plain list
    gates: dict | None = None


def is_app_page(text: str) -> bool:
    """An app page: an `## Actions` section whose table's first column is `Action`. No atom page carries one."""
    return bool(re.search(r"^## Actions\n(?:(?!^## ).*\n)*?\| Action \|", text, re.M))


def app_rows(text: str) -> list[tuple[str, str, str | None]]:
    """Each row of the Actions table: the action, its calls cell and its Inputs cell (None where the table has no
    Inputs column). The columns are found by the header's names (`Action`, `Inputs`, `Atoms' actions it calls`)."""
    m = re.search(r"^## Actions\n((?:(?!^## ).*\n)*)", text, re.M)
    rows, head = [], None
    for line in (m.group(1) if m else "").splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells[0] == "Action":
            head = cells
            continue
        if len(cells) < 2 or cells[0] == "" or set(cells[0]) <= set("-: "):
            continue
        if head and "Inputs" in head:
            i = head.index("Inputs")
            calls = "|".join(c for k, c in enumerate(cells[1:], 1) if k != i)
            rows.append((cells[0], calls, cells[i]))
        else:
            rows.append((cells[0], "|".join(cells[1:]), None))
    return rows


def row_inputs(cell: str | None) -> list[dict] | None:
    """`actor id, link token, email, password, user name (optional)`: each input by name, in the order the call carries
    them, `(optional)` marking one the call may omit; `none` names no input."""
    if cell is None:
        return None
    if cell.strip() == "none":
        return []
    out = []
    for part in [x.strip() for x in cell.split(",")]:
        opt = part.endswith("(optional)")
        name = part.removesuffix("(optional)").strip()
        if not re.fullmatch(r"[a-z][a-z ]*", name):
            raise SystemExit(f"stop: the Inputs cell {cell!r} names {part!r}, which is no input name")
        out.append({"name": name, "optional": opt})
    return out


def possessive(name: str) -> str:
    """`Task's`, and `Permissions'` for a name ending in s."""
    return name + ("'" if name.endswith("s") else "'s")


def row_calls(row: str, atoms: dict[str, Lexicon]) -> tuple[list[Call], list[str]]:
    """The atom calls a row names, in the row's order: `<Atom>'s <Action>`, the action the longest of the atom's own
    action names that the words after the possessive begin with. A call opens the row or one of its clauses (after `;`,
    `,`, `:`, `(`, `then`, `and` or `or`); a name after a noun is that noun's relative clause, naming the answer of a call
    the row already makes (`the sequence Ordering's Read Order gives`), and no call."""
    calls, unread = [], []
    for a in atoms:
        for m in re.finditer(rf"(?<![\w-]){re.escape(possessive(a))} ", row):
            before = row[:m.start()].rstrip()
            if before and before[-1] not in ";,:(" and before.split()[-1] not in ("then", "and", "or", "where"):
                continue
            rest = row[m.end():]
            act = next((x for x in sorted(atoms[a].actions, key=len, reverse=True)
                        if re.match(rf"{re.escape(x)}\b", rest)), None)
            if act and re.match(rf"{re.escape(act)} (?:answers|answering)\b", rest):
                continue   # `Credential's Read answering its effective status`: the answer of a call, and no call
            if act and re.match(rf"{re.escape(act)}'s answer\b", rest):
                continue   # `the action answers ok, Task's Move's answer` (move to list): the answer of a call the
                #            row already makes, and no call
            if act:
                calls.append(Call(a, act, m.start()))
            else:
                unread.append(f"{possessive(a)} {' '.join(rest.split()[:3])}")
    calls.sort(key=lambda c: c.at)
    # A branch on a call's answer (the to-do app's request sign up and request reset): `; where it answers <answer>,`
    # puts the calls after it, up to the next such clause or the row's end, under the answer of the last call named
    # before the clause; `where it answers <answer>, no further call` admits none.
    # A branch ends at the clause's `;` (Shared Todo's invite: `; where it answers none, Actor Identity's Mint Actor Id;
    # Invitation's Initiate ...`), or at the next branch; `or, where it answers <answer>,` inside a call's own words names
    # that call's argument (`as invitee the actor id Find By Email answers or, where it answers none, the actor id Mint
    # Actor Id answers`), and opens no branch. `; where the <noun> was minted,` puts the calls of its clause under the
    # branch the row's Mint Actor Id stands under.
    # The same branch said in the other words a row has (unit `build: the join prints a branch on what an answer holds`):
    # `where it answers an assignment,` (the arm, its article dropped); `where <Action> does not answer <arm>,` (the arm
    # denied: `not <arm>`); `where <Action> answers <arm>,` and `where <Atom's> <Action> of ... answers <arm>,` (the call
    # the clause names: the last call of that action up to the clause's end, so the call the clause itself opens); and
    # `answers a <noun> of one or more <names>,`, an answer that is a list holding one (`holds <the words>`), which the
    # step checks against the call's own answers. A clause ahead of `or none` or `one at most` is no branch of this form.
    arm_w = r"(?:an? |the )?([a-z][a-z-]*)"
    list_w = r"(an? [a-z]+ of one or more [a-z]+(?: [a-z]+)?)"
    # (`where that answers found,`, Shared Todo's sign in with a provider: `that` is the call the words before it name last)
    clauses = [(m.start(), None, m.group(1)) for m in re.finditer(rf"\bwhere (?:it|that) answers {arm_w},", row)
               if not row[:m.start()].rstrip().endswith("or,")]
    # a branch on a field of the answer, the actor type an actor carries (Shared Todo's make list: `where it answers an
    # actor of the actor type ai,`): the branch word is `of the actor type ai`, which the step reads against the call's
    # answer (lower_app.py branch_test) and tests as the field's value
    clauses += [(m.start(), None, f"of the {m.group(1)} {m.group(2)}")
                for m in re.finditer(r"\bwhere (?:it|that) answers an? [a-z]+ of the ([a-z ]+?) (ai|human),", row)]
    names = sorted({c.action for c in calls}, key=len, reverse=True)
    if names:
        for m in re.finditer(rf"\bwhere (?:[A-Za-z]+'s? )?({'|'.join(re.escape(n) for n in names)})(?: of [^,;()]*?)? "
                             rf"(does not answer|answers) (?:{list_w}|{arm_w}),(?! one at most)", row):
            if row[:m.start()].rstrip().endswith(("or none", "or,")):
                continue
            ref = [k for k, c in enumerate(calls) if c.action == m.group(1) and c.at < m.end()]
            if not ref:
                continue
            word = f"holds {m.group(3)}" if m.group(3) else m.group(4)
            clauses.append((m.start(), ref[-1], f"not {word}" if m.group(2) == "does not answer" else word))
    clauses.sort(key=lambda t: t[0])
    semis, depth = [], 0          # a `;` inside a parenthesis ends no clause
    for k, ch in enumerate(row):
        depth += (ch == "(") - (ch == ")")
        if ch == ";" and depth == 0:
            semis.append(k)
    for i, (at, named, answer) in enumerate(clauses):
        end = min([clauses[i + 1][0] if i + 1 < len(clauses) else len(row)] + [x for x in semis if x > at])
        before = [k for k, c in enumerate(calls) if c.at < at]
        if named is None and not before:
            raise SystemExit(f"stop: {row[:40]!r}: `where it answers {answer}` follows no call")
        # a second clause after a branch (`where it answers found, ...; where it answers none, ...`) speaks of the same
        # call as the branch before it: `it` is the call that branch hangs on, never a call made inside that branch
        # (Shared Todo's sign in with a provider: the Register inside the found branch answers no `none`)
        if named is not None:
            ref = named
        else:
            ref = before[-1]
            inner = getattr(calls[ref], "when", None)
            if i > 0 and inner is not None and inner[0] < ref and inner[0] in before:
                ref = inner[0]
        for k, c in enumerate(calls):
            if at < c.at < end and k != ref:      # the call the clause names is made ahead of the branch it opens
                c.when = (ref, answer)
    for m in re.finditer(r"\bwhere the [a-z ]+? was minted,", row):
        mint = [c for c in calls if c.at < m.start() and c.action == "Mint Actor Id"]
        if not mint or not getattr(mint[-1], "when", None):
            raise SystemExit(f"stop: {row[:40]!r}: `{m.group(0)}` follows no Mint Actor Id under a branch")
        end = min([len(row)] + [x for x in semis if x > m.start()])
        for c in calls:
            if m.start() < c.at < end:
                c.when = mint[-1].when
    return calls, unread


def row_calls_of_rows(lx) -> None:
    """`<action>'s calls but its last <Atom>'s <Action> and the <Atom>'s <Action> following it` (Shared Todo's accept and
    sign up: finish sign up's calls but its last Verify and the Issue following it): the named row's calls, but the last
    call of the first name and the call of the second that follows it, stand in the row at the words' place. Each call
    keeps its branch, counted again in the row it stands in."""
    pat = re.compile(r"\b([a-z][a-z ]+?)'s calls but its last (.+?) and the (.+?) following it\b")
    for name, a in lx.actions.items():
        m = pat.search(a.row)
        if not m or m.group(1) not in lx.actions:
            continue
        src = lx.actions[m.group(1)].calls
        drop1 = next((i for i in range(len(src) - 1, -1, -1)
                      if f"{possessive(src[i].atom)} {src[i].action}" == m.group(2)), None)
        drop2 = next((i for i in range(drop1 + 1 if drop1 is not None else 0, len(src))
                      if f"{possessive(src[i].atom)} {src[i].action}" == m.group(3)), None)
        if drop1 is None or drop2 is None:
            raise SystemExit(f"stop: {name}: `{m.group(0)}` names no such calls of {m.group(1)}'s row")
        kept = [c for i, c in enumerate(src) if i not in (drop1, drop2)]
        before = [c for c in a.calls if c.at < m.start()]
        after = [c for c in a.calls if c.at >= m.start()]
        moved = [Call(c.atom, c.action, m.start()) for c in kept]
        for old_c, new_c in zip(kept, moved):
            if getattr(old_c, "when", None):
                new_c.when = (old_c.when[0] + len(before), old_c.when[1])
        for c in after:
            if getattr(c, "when", None) and c.when[0] >= len(before):
                c.when = (c.when[0] + len(moved), c.when[1])
        a.calls[:] = before + moved + after


def build_app_lexicon(page: Path, root: Path = ROOT) -> AppLexicon:
    text = above_status(page.read_text(encoding="utf-8"))
    lx = AppLexicon()
    lx.title = (re.search(r"^# (.+)$", text, re.M) or [None, ""])[1].strip()
    for m in re.finditer(r"^Term ([^:]+): (.*)$", text, re.M):
        lx.terms[m.group(1).strip()] = m.group(2).strip()
    atoms_sec = re.search(r"^## Atoms\n((?:(?!^## ).*\n)*)", text, re.M)
    for m in re.finditer(r"^- \*\*\[([^\]]+)\]\(([^)]+)\)\*\*", atoms_sec.group(1) if atoms_sec else "", re.M):
        lx.atoms[m.group(1)] = build_lexicon((page.parent / m.group(2)).resolve(), root)
    for name, row, inputs in app_rows(text):
        calls, unread = row_calls(row, lx.atoms)
        lx.actions[name] = AppAction(name, row, calls, unread, row_inputs(inputs))
    row_calls_of_rows(lx)
    # the scope's bytes: a Term that writes `the scope `<standing>` of a <noun> (`<bytes>`` (Term scope length)
    for d in lx.terms.values():
        for m in re.finditer(r"the scope `([^`]+)` of (?:a|the) [a-z ]+? \(`([^`]+)`", d):
            lx.scopes.setdefault(m.group(1), m.group(2))
    # the permission need: `Term need permission: subject <type>; scope <type>; actions <names>; calls <c>; arms <a>`,
    # its actions a per-action field, `<action>: <scope>, <scope> / ...` (bonds.md Term per-action field, Term permission
    # need fields), each scope `<input>:<standing>` in the page's own form; or, on a page not yet in that form, a list
    need = lx.terms.get("need permission", "")
    for part in need.rstrip(".").split(";"):
        k, _, v = part.strip().partition(" ")
        if k == "actions" and ":" in v:
            lx.gates = {}
            for entry in v.split("/"):
                name, _, scopes = entry.partition(":")
                lx.gates[name.strip()] = [
                    {"scope": s.strip(), **({"of": m.group(1), "standing": m.group(2)} if
                                            (m := re.fullmatch(r"<([a-z ]+)>:([a-z-]+)", s.strip())) else {})}
                    for s in scopes.split(",") if s.strip()]
            lx.need[k] = list(lx.gates)
        elif k:
            lx.need[k] = [x.strip() for x in re.split(r",\s*", v)] if k in ("actions", "arms", "calls") else v.strip()
    lx.declared.update(shared_words(root))
    return lx



def shared_words(root: Path) -> dict[str, str]:
    """Shared vocabulary's words, word -> type. A word of a kind type (`Term kind type: item | party — ...`) is read as
    a word of opaque, the type the kind narrows (unit `vocabulary: every reference gets a kind — item and party`), so
    the reader treats a task id as it did before the kind."""
    decl = (root / "library" / "shared-vocabulary.md").read_text(encoding="utf-8")
    k = re.search(r"^Term kind type:\s*(.*?) — ", decl, re.M)
    kinds = [x.strip() for x in k.group(1).split("|")] if k else []
    out: dict[str, str] = {}
    for m in re.finditer(r"^Term ([^:]+): (\w+) —", decl, re.M):
        if m.group(2) in ("opaque", "duration", "adverb", "predicate"):
            out[m.group(1).strip()] = m.group(2)
        elif m.group(2) in kinds:
            out[m.group(1).strip()] = "opaque"
    return out


def app_words(node) -> list[str]:
    """The words of a phrase with its numbers kept (`App check 1`, which words_of drops), decoded."""
    out: list[str] = []

    def walk(n):
        if isinstance(n, str):
            if n.startswith("w_"):
                out.append(decode(n))
            return
        if n and n[0] == "WInt":
            out.append(str(n[1]))
            return
        for x in n[1:] if n and isinstance(n[0], str) else n:
            walk(x)
    walk(node)
    return out


def name_list(ws: list[str], names) -> list[str] | None:
    """`edit task , delete task , move task , complete and reopen task`: every item one of the names, or None. A name
    may hold `and` itself (`accept and sign up`): the list is read as names separated by `,`, `and` or `, and`, the
    longest name first where two readings start alike."""
    names = set(names)

    def parse(i: int) -> list[str] | None:
        if i == len(ws):
            return []
        for j in range(len(ws), i, -1):
            cand = " ".join(ws[i:j])
            if cand not in names:
                continue
            if j == len(ws):
                return [cand]
            k = j
            if ws[k] == ",":
                k += 1
                if k < len(ws) and ws[k] == "and":
                    k += 1
            elif ws[k] == "and":
                k += 1
            else:
                continue
            if k == j or k == len(ws):
                continue
            rest = parse(k)
            if rest is not None:
                return [cand] + rest
        return None

    items = parse(0) if ws else None
    return items or None


def atom_call(ws: list[str], lx: AppLexicon) -> tuple[Call, list[str]] | None:
    """`Task 's Read ...` (or `Permissions ' Grant`): the call, and the words after the action's name."""
    for a in sorted(lx.atoms, key=lambda x: -len(x.split())):
        n = len(a.split())
        if ws[:n] == a.split() and ws[n:n + 1] in (["'s"], ["'"]):
            rest = ws[n + 1:]
            for x in sorted(lx.atoms[a].actions, key=lambda x: -len(x.split())):
                k = len(x.split())
                if rest[:k] == x.split():
                    return Call(a, x, 0), rest[k:]
    return None


def call_args(call: Call, ws: list[str], lx: AppLexicon, rec: str | None = None) -> dict:
    """`of the list id the call carries with a window of one week`: each part bound to an input of the atom's action.
    `the <input> the call carries` is the app call's own value; `a <input> of <Term>` is the page's Term; and, in a
    carry over the records an action answers (rec), `the <rec>'s <input>` is that record's own field of the input's
    name (App check 19: `Task's Read of the list's list id`)."""
    act = lx.atoms[call.atom].actions[call.action]
    if ws[:1] != ["of"]:
        raise Stop(" ".join(ws), f"{possessive(call.atom)} {call.action}: no `of` before its inputs")
    parts, cur = [], []
    for w in ws[1:] + ["with"]:
        if w == "with":
            parts.append(cur)
            cur = []
        else:
            cur.append(w)
    args = {}
    for p in parts:
        core, _ = strip_det(p)
        s = " ".join(core)
        # `of the list id the call carries as the sequence key` (unit `app: lists keep the person's order, a new list at
        # the bottom`, 2026-12-08: task Ordering's Read Order, whose one input is Ordering's sequence key): the call's
        # own value, named by the app's word, bound to the input `as` names
        if (m := re.fullmatch(r"(.+?) the call carries as the (.+)", s)) and m.group(2) in act.inputs:
            args[m.group(2)] = {"from": "the call", "value": m.group(1)}
            continue
        if s.endswith(" the call carries") and s[:-len(" the call carries")] in act.inputs:
            args[s[:-len(" the call carries")]] = {"from": "the call"}
        elif s == "caller" and "actor id" in act.inputs:
            # `of the caller`: the actor id Session's Validate answers for the call's session (the page's own sentence:
            # the subject of every check is the caller, that actor id), never a value the call carries
            args["actor id"] = {"from": "the caller"}
        elif rec and core[:2] == [rec, "'s"] and " ".join(core[2:]) in act.inputs:
            args[" ".join(core[2:])] = {"from": "the record", "record": rec, "field": " ".join(core[2:])}
        elif "of" in core and " ".join(core[:core.index("of")]) in act.inputs \
                and (t := " ".join(core[core.index("of") + 1:]).removeprefix("the ").removeprefix("a ")) in lx.terms:
            args[" ".join(core[:core.index("of")])] = {"term": t, "definition": lx.terms[t]}
        else:
            raise Stop(" ".join(p), f"no input of {possessive(call.atom)} {call.action} ({', '.join(act.inputs) or 'none'}) "
                                    "reads it: neither `the <input> the call carries` nor `a <input> of <a Term of the page>`")
    if missing := [i for i in act.inputs if i not in args and i not in act.optional]:
        raise Stop(" ".join(ws), f"{possessive(call.atom)} {call.action} takes {missing}, which the rule does not give")
    return args


def call_answer(call: Call, ws: list[str], lx: AppLexicon, negated: bool = False) -> dict:
    """What a confirm reads in the call's answer: `the <field>` of the records it answers (the call's own value of it),
    `the <record>` (its found arm), or `none`."""
    alx = lx.atoms[call.atom]
    arms = alx.actions[call.action].answers
    core, _ = strip_det(ws)
    s = " ".join(core)
    if s == "none" and "none" in arms:
        return {"arm": "none"}
    if s == alx.record and (found := [a for a in arms if a.split("(")[0] != "none"]):
        return {"arm": found[0].split("(")[0], "record": alx.record}
    # `the task id` (App check 1) or `the list id the call carries` (App check 17): the call's own value of the field
    f = s.removesuffix(" the call carries")
    if f in alx.fields and arms in ([alx.records], [f"{alx.record}s"], [alx.record]):
        return {"record carrying": f, "value": "the call's", "of": alx.record}
    # `the task id, a declared read of Task, and the referential integrity check of the task id where ...` (Shared Todo App check 1 at
    # 6b9fc534): a comma after the answered value sets off words that say what the read is, not what it answers; the
    # answer is the value before the comma
    if "," in core and core.index(",") > 0:
        try:
            return call_answer(call, core[:core.index(",")], lx, negated)
        except Stop:
            pass
    raise Stop(" ".join(ws), f"{possessive(call.atom)} {call.action} answers {arms}; nothing of it reads {s!r}")


def writes_records(lx: AppLexicon, c: Call) -> bool:
    """An atom action writes where its refuses line names `storage-failure`, the refusal of a write that fails
    (Execution Contract, the pipeline's Step 3); a read never answers it."""
    return "storage-failure" in lx.atoms[c.atom].actions[c.action].refuses


def app_subject(ws: list[str], lx: AppLexicon) -> list[str] | None:
    return name_list(ws, lx.actions)


def app_record(lx: AppLexicon, word: str) -> tuple[str, Lexicon] | None:
    """`list` or `lists`: the atom of the app whose record it is."""
    return next(((a, alx) for a, alx in lx.atoms.items() if word in (alx.record, alx.records)), None)


def call_of(ws: list[str], lx: AppLexicon, rec: str | None = None) -> dict | None:
    """`Ordering 's Read Order of the list id the call carries`: the call and its inputs, or None where the words open
    no call of the app's atoms. A call that takes no input carries no `of`."""
    c = atom_call(ws, lx)
    if not c:
        return None
    call, rest = c
    out = {"call": {"atom": call.atom, "action": call.action}}
    if rest:
        out["inputs"] = call_args(call, rest, lx, rec)
    elif [i for i in lx.atoms[call.atom].actions[call.action].inputs if i not in lx.atoms[call.atom].actions[call.action].optional]:
        raise Stop(" ".join(ws), f"{possessive(call.atom)} {call.action} takes inputs the words do not give")
    return out


def term_calls(lx: AppLexicon, term: str) -> list[dict]:
    """The atom calls a Term of the page names in its definition (`the display name Profile's Read Profile answers`),
    each once: a Term defines a value by the call that gives it, so every `<Atom>'s <Action>` in it is that call."""
    out = []
    for a, alx in lx.atoms.items():
        for m in re.finditer(rf"(?<![\w-]){re.escape(possessive(a))} ", lx.terms[term]):
            rest = lx.terms[term][m.end():]
            act = next((x for x in sorted(alx.actions, key=len, reverse=True) if re.match(rf"{re.escape(x)}\b", rest)), None)
            if act and {"atom": a, "action": act} not in out:
                out.append({"atom": a, "action": act})
    return out


def field_prefix(ws: list[str], alx: Lexicon) -> tuple[str, list[str]] | None:
    """The longest field of the record the words open with, and the words after it."""
    for k in range(len(ws), 0, -1):
        if " ".join(ws[:k]) in alx.fields:
            return " ".join(ws[:k]), ws[k:]
    return None


def join_clause(ws: list[str], rec: str, alx: Lexicon, lx: AppLexicon) -> dict:
    """One clause of `EVERY <record> whose ... AND whose ...` or `EVERY <record> that <call> answers`."""
    head, body = ws[0], ws[1:]
    if head == "that":
        if body[-1:] != ["answers"] or not (c := call_of(body[:-1], lx)):
            raise Stop(" ".join(ws), "EVERY <record> that ...: no `<call> answers`")
        if lx.atoms[c["call"]["atom"]] is not alx:
            raise Stop(" ".join(ws), f"EVERY {rec} that ...: the call answers no {rec}")
        return {"source": c}
    # `whose <Atom>'s <Action> answers <arm>`: the call of the record's own key
    if (c := atom_call(body, lx)) and c[1][:1] == ["answers"]:
        call, rest = c
        act = lx.atoms[call.atom].actions[call.action]
        if len(act.inputs) != 1 or act.inputs[0] not in alx.fields:
            raise Stop(" ".join(ws), f"whose {possessive(call.atom)} {call.action}: it takes {act.inputs}, not one key of the {rec}")
        arms = [x.split("(")[0] for x in act.answers]
        ans = {"arm": rest[1]} if len(rest) == 2 and rest[1] in arms else call_answer(call, rest[1:], lx)
        return {"call": {"atom": call.atom, "action": call.action}, "of": act.inputs[0],
                "projection": alx.fields[act.inputs[0]], "answers": ans}
    fp = field_prefix(body, alx)
    if not fp:
        raise Stop(" ".join(ws), f"whose ...: no field of the {rec} after `whose`")
    key, rest = fp
    # `whose <field> <call> answers`: the field's value among the values the call answers
    if rest[-1:] == ["answers"] and (c := call_of(rest[:-1], lx)):
        return {"key": key, "projection": alx.fields[key], "in answer of": c}
    # `whose <field> an active grant of the caller on the scope `<standing>` of the <record> names`
    m = re.fullmatch(r"an? ([a-z-]+) ([a-z]+) of the caller on the scope `([^`]+)` of the ([a-z]+) names", " ".join(rest))
    parts = m.groups() if m else None
    # the same, said of the atom's own set: `a grant of the caller in Permissions' active grant set on the scope
    # `member` of the list names` (Permissions Term active grant set: the grants of the grant set whose status is active)
    m2 = re.fullmatch(r"an? ([a-z]+) of the caller in (.+?) '?s? ([a-z-]+) \1 set on the scope `([^`]+)` of the ([a-z]+) names",
                      " ".join(rest))
    if not parts and m2 and m2.group(2) in lx.atoms:
        grec2, _atom, state2, standing2, back2 = m2.groups()
        parts = (state2, grec2, standing2, back2)
    if parts:
        state, grec, standing, back = parts
        g = app_record(lx, grec)
        if not g or back != rec:
            raise Stop(" ".join(rest), f"whose {key} ... names: {grec!r} is no record of the app's atoms, or {back!r} is not the {rec}")
        ga, galx = g
        if galx.members.get(state) != galx.state:
            raise Stop(state, f"{state!r} is no {galx.state!r} of {ga}'s {grec}")
        if standing not in lx.scopes:
            raise Stop(standing, f"no Term of the page writes the bytes of the scope {standing!r}")
        reads = [x for x, a in galx.actions.items() if a.answers == [f"every {galx.record}"]]
        subj = [f for f in galx.fields if "subject" in f]
        scope = [f for f in galx.fields if "scope" in f]
        if len(reads) != 1 or len(subj) != 1 or len(scope) != 1:
            raise Stop(" ".join(rest), f"{ga}: no one read of every {grec}, or no one subject and scope field ({reads}, {subj}, {scope})")
        return {"key": key, "projection": alx.fields[key],
                "named by": {"atom": ga, "read": reads[0], "record": grec,
                             "state": {"field": galx.state, "projection": galx.state_proj, "member": state},
                             "subject": {"field": subj[0], "projection": galx.fields[subj[0]], "is": "the caller"},
                             "scope": {"field": scope[0], "projection": galx.fields[scope[0]], "standing": standing,
                                       "bytes": lx.scopes[standing]}}}
    raise Stop(" ".join(rest), f"whose {key} ...: neither `<call> answers` nor `an <state> <record> of the caller on the scope ... names`")


def done_every(done: dict, acts: list[str]) -> dict | None:
    """The `answer every` rule resolved so far for these actions."""
    return next((r for r in done.values() if r.get("form") == "answer every" and r["actions"] == acts), None)


def resolve_app_read(acts: list[str], modal: str, ow: list[str], lx: AppLexicon, done: dict) -> dict | None:
    """A read action's answer, said as a join (unit `app: Todo names each action's inputs and answers`): which records
    (`EVERY <record> whose ... AND whose ...`, and none outside them), in what order, and what each carries. None
    where the words are none of these."""
    o = " ".join(ow)
    # one field of the one record a call answers in its found arm (`the email that Profile's Read Profile of the caller
    # answers`), and the call's none arm answered as none (`none where <the same call> answers none`), the forms of a
    # page that left the library (no app page holds them now); unit `app: the you menu shows your email, and a password is at least 15 characters`
    if modal == "Must" and (m := re.fullmatch(r"the ([a-z ]+?) that (.+) answers", o)) and (c := call_of(m.group(2).split(), lx)):
        alx = lx.atoms[c["call"]["atom"]]
        arms = alx.actions[c["call"]["action"]].answers
        found = [a for a in arms if a.split("(")[0] != "none" and m.group(1).replace(" ", "_") in a]
        if m.group(1) not in alx.fields or len(found) != 1:
            raise Stop(m.group(1), f"answer a field: {possessive(c['call']['atom'])} {c['call']['action']} answers {arms}, "
                                   f"no one arm carrying the {alx.record}'s {m.group(1)!r}")
        return {"form": "answer a field", "actions": acts, "record": alx.record, "field": m.group(1),
                "projection": alx.fields[m.group(1)], "arm": found[0].split("(")[0], **c}
    if modal == "Must" and (m := re.fullmatch(r"none where (.+) answers none", o)) and (c := call_of(m.group(1).split(), lx)):
        if "none" not in lx.atoms[c["call"]["atom"]].actions[c["call"]["action"]].answers:
            raise Stop(m.group(1), "answer none where: the call answers no none")
        return {"form": "answer none where", "actions": acts, "answers": {"arm": "none"}, **c}
    if modal == "MustNot":
        m = re.fullmatch(r"an? ([a-z]+) outside the ([a-z]+) (App check \d+) names", o)
        if not m:
            return None
        rec, recs, ref = m.groups()
        r = done.get(ref)
        if not r or r.get("form") != "answer every" or r["record"] != rec or set(acts) - set(r["actions"]):
            raise Stop(ref, f"none outside: {ref} is no `EVERY {rec}` this page resolved for {acts}")
        return {"form": "none outside", "actions": acts, "record": rec, "of": ref}
    if (m := re.fullmatch(r"in the action 's one transaction , EVERY ([a-z]+) ((?:whose|that) .+)", o)):
        rec = m.group(1)
        if not (r := app_record(lx, rec)):
            raise Stop(rec, f"EVERY {rec}: no atom of the app keeps a {rec}")
        cl, cur = [], []
        for w in m.group(2).split():
            if w in ("whose", "that") and cur:
                cl.append(cur)
                cur = []
            cur.append(w)
        cl.append(cur)
        return {"form": "answer every", "actions": acts, "record": rec, "atom": r[0], "in": "the action's one transaction",
                "where": [join_clause(c, rec, r[1], lx) for c in cl]}
    if (m := re.fullmatch(r"the ([a-z]+) in the order of (.+)", o)):
        recs, rest = m.groups()
        if not (r := app_record(lx, recs)):
            raise Stop(recs, f"order: no atom of the app keeps {recs}")
        if (mm := re.fullmatch(rf"the {recs} ' (.+?)s , (ascending|descending)", rest)):
            if mm.group(1) not in r[1].fields:
                raise Stop(mm.group(1), f"order: no field {mm.group(1)!r} of the {r[1].record}")
            return {"form": "order", "actions": acts, "record": r[1].record,
                    "by": {"field": mm.group(1), "projection": r[1].fields[mm.group(1)], "direction": mm.group(2)}}
        if (c := call_of(rest.split(), lx)):
            # the records in the order of the values the call answers: the record's field the join matched to them
            k = next((w["key"] for w in (done_every(done, acts) or {}).get("where", []) if w.get("in answer of") == c), None)
            if not k:
                raise Stop(rest, "order by a call's answer: no `whose <field> <the same call> answers` in the action's EVERY rule")
            return {"form": "order", "actions": acts, "record": r[1].record,
                    "by": {"answer of": c, "field": k, "projection": r[1].fields[k]}}
        raise Stop(rest, "order: neither `the <records>' <field>s, ascending` nor an atom call's answer")
    # `the <records> in the <Term>` (App check 11: `the lists in the caller's order of lists`): an order a Term of the
    # page defines; the Term's own words say the order, and its evaluation is the interpreter's (a Term's lowering)
    if (m := re.fullmatch(r"the ([a-z]+) in the (.+)", o)) and (r := app_record(lx, m.group(1))):
        term = m.group(2).replace(" 's ", "'s ")
        if term not in lx.terms:
            raise Stop(m.group(2), "order: `the <records> in the <...>` names no Term of the page")
        return {"form": "order", "actions": acts, "record": r[1].record, "by": {"term": term}}
    if (m := re.fullmatch(r"with EVERY ([a-z]+) ([a-z ]+?) answers , (.+)", o)):
        rec, who = m.group(1), m.group(2)
        if name_list(who.split(), lx.actions) != acts:
            raise Stop(who, f"carry: `with EVERY {rec} <actions> answers` names {who!r}, not the rule's own actions {acts}")
        if not (r := app_record(lx, rec)):
            raise Stop(rec, f"carry: no atom of the app keeps a {rec}")
        items, cur = [], []
        for w in m.group(3).split() + [","]:
            if w in (",", "and"):
                if cur:
                    items.append(cur)
                cur = []
            else:
                cur.append(w)
        carry = []
        for it in items:
            s_ = " ".join(it)
            if (mm := re.fullmatch(rf"the {rec} 's (.+)", s_)) and mm.group(1) in r[1].fields:
                carry.append({"field": mm.group(1), "projection": r[1].fields[mm.group(1)]})
            # `the list's author that List's Read List answers` (Shared Todo App check 12 at 6b9fc534): the record's
            # field, named with the call of the record's own atom that answers it, the read the join already makes
            elif (mm := re.fullmatch(rf"the {rec} 's (.+?) that (.+) answers", s_)) and mm.group(1) in r[1].fields \
                    and (ac := atom_call(mm.group(2).split(), lx)) and ac[0].atom == r[0] and not ac[1]:
                carry.append({"field": mm.group(1), "projection": r[1].fields[mm.group(1)]})
            # `the shown name of that author` (App check 12 at 6b9fc534): a Term of a field an earlier item carries
            elif (mm := re.fullmatch(r"the ([a-z ]+?) of that (.+)", s_)) and mm.group(1) in lx.terms \
                    and any(c.get("field") == mm.group(2) for c in carry):
                carry.append({"term": mm.group(1), "of field": mm.group(2), "projection": r[1].fields[mm.group(2)],
                              "calls": term_calls(lx, mm.group(1))})
            elif (mm := re.fullmatch(rf"the ([a-z ]+?) of the {rec} 's (.+)", s_)) and mm.group(1) in lx.terms \
                    and mm.group(2) in r[1].fields:
                carry.append({"term": mm.group(1), "of field": mm.group(2), "projection": r[1].fields[mm.group(2)],
                              "calls": term_calls(lx, mm.group(1))})
            elif (mm := re.fullmatch(rf"the {rec} 's ([a-z]+) in (.+)", s_)) and (c := call_of(mm.group(2).split(), lx)) \
                    and mm.group(1) in lx.atoms[c["call"]["atom"]].fields:
                k = next((w for w in (done_every(done, acts) or {}).get("where", []) if w.get("in answer of") == c), None)
                if not k:
                    raise Stop(s_, "carry: a <field> in a call that no `whose <field> <the same call> answers` matches")
                carry.append({"field of the call": mm.group(1), "in": c, "by": k["key"], "projection": k["projection"]})
            elif (mm := re.fullmatch(r"the count of the (.+?) that (.+) answers", s_)):
                # a count of the records an atom call answers, read for each record the action answers, in one state
                # of the call's record where the words name one (App check 19: `the count of the pending tasks that
                # Task's Read of the list's list id with a window of one week answers`)
                c = call_of(mm.group(2).split(), lx, rec)
                if not c:
                    raise Stop(s_, "carry a count: no `<Atom>'s <Action> ... answers` after `that`")
                alx = lx.atoms[c["call"]["atom"]]
                ws_ = mm.group(1).split()
                # `the tasks carrying no Completion Instant` (Todo and Shared Todo App check 19 since Final Critique 25
                # and 13): the one member of a two-member state that a State rule `A <record> carrying <field> MUST
                # stand in <member>` leaves, read as `the <member> <records>` (Task State 4, State 14: pending)
                if (cn := re.fullmatch(rf"{re.escape(alx.records)} carrying no (.+)", " ".join(ws_), re.I)) \
                        and (f := cn.group(1).lower()) in alx.fields:
                    held = re.findall(rf"^State \d+: An? {re.escape(alx.record)} carrying {re.escape(f)} MUST stand "
                                      rf"in ([a-z]+)\.$", alx.text, re.M)
                    rest = [x for x, of in alx.members.items() if of == alx.state and x not in held]
                    if len(held) != 1 or len(rest) != 1:
                        raise Stop(s_, f"carry a count: no State rule makes carrying no {f} one member of the {alx.state}")
                    ws_ = [rest[0], alx.records]
                if ws_[-1:] != [alx.records]:
                    raise Stop(s_, f"carry a count: {possessive(c['call']['atom'])} {c['call']['action']} answers {alx.records}, not {ws_[-1]}")
                state = " ".join(ws_[:-1])
                if state and alx.members.get(state) != alx.state:
                    raise Stop(s_, f"carry a count: {state!r} is no member of the {alx.state}")
                carry.append({"count of": alx.record, **({"state": state, "state field": alx.state_proj} if state else {}),
                              "in": c, "projection": "_".join([*state.split(), alx.record, "count"])})
            else:
                raise Stop(s_, f"carry: neither a field of the {rec}, a Term of the page of one, nor its <field> in an atom call")
        return {"form": "carry", "actions": acts, "record": rec, "carries": carry}
    return None


def resolve_app_rule(label: str, tree, lx: AppLexicon, done: dict) -> dict:
    """One rule of an app page in one of the forms below, or Stop. `done` holds the rules resolved so far by label."""
    if tree[0] == "RPlain":
        cond, subj, obl = None, tree[1], tree[2]
    else:
        cond, subj, obl = tree[1], tree[2], tree[3]
    sw = app_words(subj[1]) if subj[0] == "SAtom" else []
    _, modal, verb, obj, *_ = obl
    v = decode(verb)
    ow = app_words(obj)
    # the gate: `The app MUST gate <actions> on the scope <standing> of the <noun> the action is on`, and
    # `The app MUST NOT gate <actions>` (Term app page need; Bonds permission)
    if v == "gate" and strip_det(sw)[0] == ["app"]:
        if modal == "MustNot":
            acts = name_list(ow, lx.actions)
            if not acts:
                raise Stop(" ".join(ow), "MUST NOT gate: not every item is an action of the Actions table")
            return {"form": "ungated", "actions": acts}
        if "scope" not in ow or ow[ow.index("scope") - 2:ow.index("scope")] != ["on", "the"]:
            raise Stop(" ".join(ow), "gate: no `on the scope <standing>` after the actions")
        i = ow.index("scope") - 2
        acts = name_list(ow[:i], lx.actions)
        if not acts:
            raise Stop(" ".join(ow[:i]), "gate: not every item is an action of the Actions table")
        rest = ow[i + 3:]
        standing = rest[0].strip("`") if rest and rest[0].startswith("`") else None
        m = re.fullmatch(r"of the ([a-z ]+?) the action is on", " ".join(rest[1:]))
        if not standing or not m:
            raise Stop(" ".join(rest), "gate: no `<standing> of the <noun> the action is on` after the scope")
        noun = m.group(1)
        if f"{noun} id" not in lx.declared:
            raise Stop(" ".join(rest), f"gate: no declared {noun + ' id'!r} names the {noun} the action is on")
        if standing not in lx.scopes:
            raise Stop(rest[0], f"gate: no Term of the page writes the bytes of the scope {standing!r}")
        if outside := [a for a in acts if a not in lx.need.get("actions", [])]:
            raise Stop(" ".join(ow[:i]), f"gate: {outside} are not among the actions of the page's permission need line")
        calls = [(a, x) for c in lx.need.get("calls", []) for a, alx in lx.atoms.items()
                 for x in alx.actions if x.lower() == c.lower()]
        if len(calls) != 1:
            raise Stop("calls " + ", ".join(lx.need.get("calls", [])), f"gate: the need's calls name {len(calls)} atom actions, not one")
        return {"form": "gate", "actions": acts, "standing": standing, "scope": lx.scopes[standing],
                "on": {"noun": noun, "by": f"{noun} id", "from": "the call"},
                "asks": {"atom": calls[0][0], "action": calls[0][1], "subject": lx.need.get("subject", ""),
                         "arms": lx.need.get("arms", [])}}
    acts = app_subject(sw, lx)
    # a check: `<actions> MUST confirm[, in the action's one transaction][ and before ...], that <Atom>'s <Action> of
    # <inputs> answers <x>`
    if acts and v == "confirm" and modal == "Must":
        # the `that` the call follows: the first one after a comma, or the object's first word
        k = next((i for i, w in enumerate(ow) if w == "that" and (i == 0 or ow[i - 1] == ",")), None)
        if k is None:
            raise Stop(" ".join(ow), "confirm: no `that` before the call it confirms")
        when = " ".join(ow[:k]).strip(" ,")
        before = None
        if m := re.fullmatch(r"in the action 's one transaction(?: and before (.+))?", when):
            if m.group(1):
                before = m.group(1)
                b = atom_call(before.split()[1:], lx) if before.startswith("each ") else None
                if not b or b[1][:1] != ["that"]:
                    raise Stop(before, "confirm: `before` names no atom call of the app")
                f = atom_call(b[1][3:], lx) if b[1][:3] == ["that", "follows", "a"] else None
                if not f or f[1]:
                    raise Stop(before, "confirm: `before each <call> that follows a <call>` reads no second call")
                before = {"call": [b[0].atom, b[0].action], "follows": [f[0].atom, f[0].action]}
        elif when:
            raise Stop(when, "confirm: words before `that` other than `in the action's one transaction`")
        # `that the read of <Atom> the action's row names answers <x>` (Shared Todo App check 1 since the unit `app: the
        # designs' moves that need no ruling`, cross.md: its read is a call of the row, Task's Read with the window the
        # row's words give or Task's Read Active): the call is each action's own, the one read of the atom its row names
        # (a call that does not write, the form writes_records reads), and its inputs are the row's words, read where
        # the step is printed (lower_app.py)
        if (m := re.fullmatch(r"the read of (.+?) the action 's row names answers (.+)", " ".join(ow[k + 1:]))) \
                and m.group(1) in lx.atoms:
            atom = m.group(1)
            per, answers = {}, None
            for a in acts:
                reads = [c for c in lx.actions[a].calls if c.atom == atom and not writes_records(lx, c)]
                if len(reads) != 1:
                    raise Stop(" ".join(ow[k + 1:]), f"confirm: the {a} row names {len(reads)} reads of {atom}, not one")
                got = call_answer(reads[0], m.group(2).split(), lx)
                if answers is not None and got != answers:
                    raise Stop(m.group(2), f"confirm: the {a} row's read of {atom} answers {got}, the others' {answers}")
                per[a], answers = {"action": reads[0].action}, got
            return {"form": "confirm", "actions": acts, "call": {"atom": atom, "action": "the read the row names"},
                    "per action": per, "answers": answers, "in": "the action's one transaction",
                    **({"before": before} if before else {})}
        c = atom_call(ow[k + 1:], lx)
        if not c:
            raise Stop(" ".join(ow[k + 1:]), "confirm: no `<Atom>'s <Action>` of the app's atoms after `that`")
        call, rest = c
        if "answers" not in rest:
            raise Stop(" ".join(rest), "confirm: no `answers` after the call")
        j = len(rest) - 1 - rest[::-1].index("answers")
        return {"form": "confirm", "actions": acts, "call": {"atom": call.atom, "action": call.action},
                "inputs": call_args(call, rest[:j], lx), "answers": call_answer(call, rest[j + 1:], lx),
                "in": "the action's one transaction", **({"before": before} if before else {})}
    # a check's refusal: `<actions> MUST answer `<refusal>` where <...>, after the refusal a malformed input of the call
    # answers`
    if acts and v == "answer" and modal == "Must" and ow[:1] and ow[0].startswith("`") and "where" in ow:
        refusal = ow[0].strip("`")
        # `..., after the refusal a malformed input of the call answers`, or `... a malformed input or a blank id of
        # the call answers` (Execution Contract Refusal 3 as amended at d6ec8843: a blank id an atom refuses answers
        # ahead of the referential integrity check; Shared Todo Final Critique 26, Todo's port of it)
        tail, after = [], ""
        for words in ("after the refusal a malformed input or a blank id of the call answers",
                      "after the refusal a malformed input of the call answers"):
            tw = words.split()
            if ow[-len(tw):] == tw and ow[-len(tw) - 1] == ",":
                tail, after = tw, " ".join(tw[1:])
                break
        body = ow[2:len(ow) - len(tail) - 1] if after else ow[2:]
        if refusal not in {r for alx in lx.atoms.values() for a in alx.actions.values() for r in a.refuses}:
            raise Stop(ow[0], f"answer: {refusal!r} is no refusal any atom of the app answers")
        where: dict
        if c := atom_call(body, lx):
            call, rest = c
            if "answer" in rest and rest[rest.index("answer") - 2:rest.index("answer")] == ["does", "not"]:
                j = rest.index("answer") - 2
                where = {"call": {"atom": call.atom, "action": call.action}, "inputs": call_args(call, rest[:j], lx),
                         "answers not": call_answer(call, rest[j + 3:], lx)}
            elif "answers" in rest:
                j = len(rest) - 1 - rest[::-1].index("answers")
                where = {"call": {"atom": call.atom, "action": call.action}, "inputs": call_args(call, rest[:j], lx),
                         "answers": call_answer(call, rest[j + 1:], lx)}
            else:
                raise Stop(" ".join(rest), "answer ... where: no `answers` or `does not answer` after the call")
        elif (m := re.fullmatch(r"the ([a-z]+) (App check \d+) 's read answers is an? ([a-z]+) \1", " ".join(body))):
            rec, ref, state = m.groups()
            r = done.get(ref)
            if not r or r.get("form") != "confirm":
                raise Stop(ref, f"answer ... where: {ref} is no confirm this page resolved")
            alx = lx.atoms[r["call"]["atom"]]
            if rec != alx.record or alx.members.get(state) != alx.state:
                raise Stop(" ".join(body), f"answer ... where: {state!r} is no {alx.state!r} of {r['call']['atom']}'s {alx.record!r}")
            where = {"read of": ref, "record": rec, "state": state}
        else:
            raise Stop(" ".join(body), "answer ... where: neither an atom call nor `the <record> <check>'s read answers is a <state> <record>`")
        return {"form": "refuse where", "actions": acts, "refusal": refusal, "where": where,
                **({"after": after} if after else {})}
    # a read's answer as a join: which records, none outside them, their order, what each carries
    if acts and v == "answer" and not cond and (r := resolve_app_read(acts, modal, ow, lx, done)):
        return r
    # the answers: `an action that writes, but the actions <rules> name, MUST answer the answer of the first atom action
    # the action's row names that writes[, or, in <action>, the answer of <call> whether or not <Action> wrote]`; or,
    # `but the actions whose row names the action's answer[ and the action(s) <rules> name(s)]`: a row that names its
    # action's answer says `the action answers ...` in its calls cell (unit `app: the designs' moves that need no
    # ruling`, chain.md: App answer 4 and App answer 15 deleted, their answers written into the rows)
    if (m := re.fullmatch(r"an action that writes , but the actions ((?:App answer \d+(?: and | , )?)+) name", " ".join(sw))
            or re.fullmatch(r"an action that writes , but the actions whose row names the action 's answer"
                            r"(?: and the actions? ((?:App answer \d+(?: and | , )?)+) names?)?", " ".join(sw))):
        by_row = "whose row names" in m.group(0)
        but = re.findall(r"App answer \d+", m.group(1) or "")
        # a rule named that stopped on its object still names its actions where its subject is a list of them
        # (App answer 28: `issue agent key MUST answer the bearer key ...`): those actions are excluded all the same
        named = {b: (done[b].get("actions", []) if b in done else getattr(lx, "stopped_subjects", {}).get(b)) for b in but}
        if missing := [b for b in but if named[b] is None]:
            raise Stop(", ".join(missing), "an action that writes, but ...: the rules named are not resolved, so their actions are not known")
        excluded = {a for b in but for a in named[b]}
        if by_row:
            excluded |= {n for n, a in lx.actions.items() if re.search(r"\bthe action answers\b", a.row)}
        writes = {n: [c for c in a.calls if writes_records(lx, c)] for n, a in lx.actions.items()}
        acts = [n for n, w in writes.items() if w and n not in excluded]
        o = " ".join(ow)
        if v == "answer" and modal == "Must":
            head = "the answer of the first atom action the action 's row names that writes"
            clause = r" , or , in ([a-z ]+) , the answer of (.+?) whether or not (.+?) wrote(?= , or , in |$)"
            tail = o[len(head):] if o.startswith(head) else None
            found = list(re.finditer(clause, tail)) if tail is not None else []
            if tail is None or "".join(x.group(0) for x in found) != tail:
                raise Stop(o, "an action that writes MUST answer: no reading of the answer")
            per = {n: {"answer of": [writes[n][0].atom, writes[n][0].action]} for n in acts}
            for x in found:
                name, said, whether = x.groups()
                if name not in acts:
                    raise Stop(name, "the action the `or, in` clause names is not one this rule covers")
                c = atom_call(said.split(), lx)
                if not c or c[1] or (c[0].atom, c[0].action) not in [(k.atom, k.action) for k in lx.actions[name].calls]:
                    raise Stop(said, f"the `or, in` clause names no call of {name}'s row")
                if whether != c[0].action:
                    raise Stop(whether, "`whether or not <Action> wrote` names another action than the clause's call")
                per[name] = {"answer of": [c[0].atom, c[0].action], "whether or not it writes": True}
            return {"form": "answer of a call", "actions": acts, "but": sorted(excluded), "per action": per}
        if v == "carry" and modal == "Must" and (mm := re.fullmatch(
                r"no answer of an atom action the action 's row names other than the answer (App answer \d+) names", o)):
            if mm.group(1) not in done:
                raise Stop(mm.group(1), "the rule named is not resolved")
            return {"form": "no other answer", "actions": acts, "but": sorted(excluded), "answer": mm.group(1)}
        raise Stop(o, "an action that writes: a verb or an object no form reads")
    # `<actions> MUST answer ok on success`, `<actions> MUST answer the issued answer of the <call> that follows the
    # row's last <call>`
    if acts and v == "answer" and modal == "Must" and not cond:
        o = " ".join(ow)
        if len(ow) == 3 and ow[1:] == ["on", "success"]:
                # the app's own success answer, a member its atoms answer by the same word (Execution Contract: ok)
            if any(ow[0] in [x.split("(")[0] for x in a.answers] for alx in lx.atoms.values() for a in alx.actions.values()):
                return {"form": "answer on success", "actions": acts, "answer": ow[0]}
            raise Stop(ow[0], "answer on success: no atom of the app answers this member")
        if (mm := re.fullmatch(r"the ([a-z-]+) answer of the (.+?) that follows the row 's last (.+)", o)):
            arm, a1, a2 = mm.groups()
            c1, c2 = atom_call(a1.split(), lx), atom_call(a2.split(), lx)
            if not c1 or c1[1] or not c2 or c2[1]:
                raise Stop(o, "answer of the call that follows: a call the app's atoms do not name")
            per = {}
            for a in acts:
                cs = lx.actions[a].calls
                last = max((i for i, c in enumerate(cs) if (c.atom, c.action) == (c2[0].atom, c2[0].action)), default=None)
                nxt = next((i for i, c in enumerate(cs) if last is not None and i > last
                            and (c.atom, c.action) == (c1[0].atom, c1[0].action)), None)
                if nxt is None:
                    raise Stop(o, f"{a}'s row names no {c1[0].atom}'s {c1[0].action} after its last {c2[0].atom}'s {c2[0].action}")
                per[a] = {"call": nxt}
            if arm not in [x.split("(")[0] for x in lx.atoms[c1[0].atom].actions[c1[0].action].answers]:
                raise Stop(arm, f"{c1[0].atom}'s {c1[0].action} answers no arm {arm!r}")
            return {"form": "answer of a call", "actions": acts, "arm": arm,
                    "call": [c1[0].atom, c1[0].action], "per action": per}
    # `where a malformed input of the call reaches an atom call whose rule for the input answers a refusal, the action
    # MUST answer the refusal the atom's rule gives` (Execution Contract Input 1, 3): the atom's own refusal, passed through
    if " ".join(sw) == "where a malformed input of the call reaches an atom call whose rule for the input answers a refusal , the action" \
            and v == "answer" and ow == ["the", "refusal", "the", "atom", "'s", "rule", "gives"]:
        return {"form": "pass the atom's refusal", "actions": list(lx.actions),
                "where": "a malformed input of the call reaches an atom call whose rule for the input answers a refusal"}
    if " ".join(sw).startswith("where a malformed input of the call reaches no atom rule"):
        if any(a.inputs is None for a in lx.actions.values()):
            raise Stop(" ".join(sw), "which inputs of an app action reach no atom rule needs the action's inputs, and the Actions "
                                     "table has no Inputs column")
        raise Stop(" ".join(sw), "which inputs of an app action reach no atom rule needs each input matched to the atom input "
                                 "it feeds, and the Inputs column names the action's inputs, not the atom inputs they feed")
    if strip_det(sw)[0] == ["action"] and cond:
        raise Stop(" ".join(sw), "`the action` under a condition on `the session an action is called with`: which actions are "
                                 "called with a session the page says in the Actions section's prose (`Every action but ... is "
                                 "called with a session`), in no row, rule or Term")
    if acts:
        raise Stop(" ".join(ow), f"{v!r}: no form for an action's rule with this verb and object yet")
    raise Stop(" ".join(sw), "a subject that is no action of the Actions table, nor the app, nor an action that writes")


def app_rule_kind(label: str, tree, lx: AppLexicon) -> str:
    """code: the rule's subject is the app (its gate), actions of the Actions table, or an action of the app; contract:
    the host or the deployment (a `Must` line of the .sdd), and a bond instance (the bonds' wiring, read by the bond
    checks)."""
    subj = tree[2] if tree[0] == "RIf" else tree[1]
    sw = strip_det(app_words(subj[1]) if subj[0] == "SAtom" else [])[0]
    if label.startswith("Bond instance") or sw in (["host"], ["deployment"]):
        return "contract"
    return "code"


def run_app(page: Path, pretest: dict, root: Path = ROOT) -> list[dict]:
    lx = build_app_lexicon(page, root)
    out, done = [], {}
    for row in pretest["rows"]:
        if not row.get("tree"):
            out.append({"label": row["label"], "kind": "?", "verdict": "no tree"})
            continue
        tree = parse_tree(row["tree"])
        kind = app_rule_kind(row["label"], tree, lx)
        if kind != "code":
            out.append({"label": row["label"], "kind": kind, "verdict": "not lowered here"})
            continue
        try:
            r = resolve_app_rule(row["label"], tree, lx, done)
            done[row["label"]] = r
            out.append({"label": row["label"], "kind": kind, "verdict": "resolved", **r})
        except Stop as e:
            out.append({"label": row["label"], "kind": kind, "verdict": "stop", "phrase": e.phrase, "why": e.why})
            subj = tree[2] if tree[0] == "RIf" else tree[1]
            if subj[0] == "SAtom" and (acts := name_list(strip_det(app_words(subj[1]))[0], lx.actions)):
                lx.stopped_subjects = {**getattr(lx, "stopped_subjects", {}), row["label"]: acts}
    # a rule that names another resolved later (App answer 3 names App answer 15, written below it) is read again
    for o in out:
        if o["verdict"] == "stop" and o["kind"] == "code":
            tree = parse_tree(next(r["tree"] for r in pretest["rows"] if r["label"] == o["label"]))
            try:
                r = resolve_app_rule(o["label"], tree, lx, done)
            except Stop:
                continue
            done[o["label"]] = r
            label = o["label"]
            o.clear()
            o.update({"label": label, "kind": "code", "verdict": "resolved", **r})
    return out


def gate_cover(lx: AppLexicon, res: list[dict]) -> dict:
    """Every action of the Actions table gated or ungated exactly once: the ones that are not. Where the need line names
    each action's scopes (lx.gates; bonds.md Term per-action field), the need gates the actions it names and every
    action outside it is ungated (Bonds Bond 22 (b)), so none is left out; an action the need gates and a rule gates or
    ungates as well is named twice. `need`: each gated action's scopes; `faults`: a need entry naming no action of the
    Actions table, a scope not in the form `<input>:<standing>`, or an input the action's row does not carry (`<caller>`
    is Term caller's)."""
    by: dict[str, list[str]] = {a: [] for a in lx.actions}
    for r in res:
        if r.get("form") in ("gate", "ungated"):
            for a in r["actions"]:
                by.setdefault(a, []).append(r["label"])
    if lx.gates is None:
        return {"by rule": by, "none": [a for a, ls in by.items() if not ls],
                "twice": [a for a, ls in by.items() if len(ls) > 1]}
    faults = []
    for a, gs in lx.gates.items():
        by.setdefault(a, []).append("Term need permission")
        if a not in lx.actions:
            faults.append(f"{a}: no action of the Actions table")
            continue
        names = [i["name"] for i in (lx.actions[a].inputs or [])]
        for g in gs:
            if "of" not in g:
                faults.append(f"{a}: {g['scope']} is not of the form `<input>:<standing>`")
            elif g["of"] != "caller" and g["of"] not in names:
                faults.append(f"{a}: {g['scope']} names no input of the {a} row")
    return {"by rule": by, "none": [], "twice": [a for a, ls in by.items() if len(ls) > 1],
            "need": {a: [g["scope"] for g in gs] for a, gs in lx.gates.items()},
            "ungated": [a for a in lx.actions if a not in lx.gates], "faults": faults}


def main(argv: list[str]) -> int:
    page = Path(argv[1])
    if "--pretest" in argv:
        pre = json.loads(Path(argv[argv.index("--pretest") + 1]).read_text())
    else:
        p = subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(page)],
                           capture_output=True, text=True, check=True)
        pre = json.loads(p.stdout)
    res = run(page, pre)
    if is_app_page(page.read_text(encoding="utf-8")):
        alx = build_app_lexicon(page)
        cover = gate_cover(alx, res)
        acts = {a.name: {"calls": [f"{possessive(c.atom)} {c.action}" for c in a.calls], "unread": a.unread,
                         **({"when": [list(c.when) if c.when else None for c in a.calls]}
                            if any(c.when for c in a.calls) else {}),
                         **({"inputs": a.inputs} if a.inputs is not None else {})}
                for a in alx.actions.values()}
        if "--json" in argv:
            print(json.dumps({"actions": acts, "rules": res, "gates": cover}, indent=1, ensure_ascii=False))
            return 0
        for n, a in acts.items():
            print(f"{n}: {' ; '.join(a['calls']) or '(no atom call)'}" + (f"  [unread: {a['unread']}]" if a["unread"] else ""))
        for r in res:
            if r["verdict"] == "stop":
                print(f"{r['label']}: stop at {r['phrase']!r} — {r['why']}")
        for k in ("none", "twice", "faults"):
            if cover.get(k):
                print(f"gates: {k}: {', '.join(cover[k])}")
        code = [r for r in res if r["kind"] == "code"]
        n = sum(r["verdict"] == "resolved" for r in res)
        print(f"resolve: {n} of {len(res)} rules resolved, {len(code)} of them for the app's actions "
              f"({len(res) - len(code)} for the host, the deployment or a bond instance, not lowered here); "
              f"{len(acts)} actions from the Actions table")
        return 0
    if "--json" in argv:
        print(json.dumps(res, indent=1, ensure_ascii=False))
    else:
        for r in res:
            if r["verdict"] == "stop":
                print(f"{r['label']}: stop at {r['phrase']!r} — {r['why']}")
        code = [r for r in res if r["kind"] == "code"]
        n = sum(r["verdict"] == "resolved" for r in code)
        kinds = {k: sum(r["kind"] == k for r in res) for k in ("code", "test", "contract")}
        print(f"resolve: {n} of {len(code)} code-bearing rules resolve every phrase; rules by kind {kinds}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
