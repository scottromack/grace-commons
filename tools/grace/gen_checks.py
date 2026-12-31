#!/usr/bin/env python3
"""A property test for each Check of an atom's page, with no AI (unit `build: Task lowers by form`, step 4;
assets/design/lowering-task.md: "after any sequence of calls, every done task has a completion instant. Sequences
are generated."). gen_tests.py calls `gen_checks` and writes the tests into <atom>.test.ts after the case rows.

Each Check is read by form (FORMS below) from its own text and the page's lexicon, into a predicate over a history:
the store as the applied writes leave it, each record's committed versions in order, the keys taken out, and each
admitted [Edit]-like call's record before and after. A Check in no form stops the generation at its label.

The history comes from seeded call sequences (a small PRNG in the test, so a failure names its seed and step):
SEEDS sequences of STEPS calls, each call an action of the page with inputs drawn from pools built from the same
witnesses as the guard tests (gen_tests' forms: valid, blank, malformed, over the cap; the keys in the store, an
unknown key; another stored record's text, padded, for a match). The clock moves forward a minute a call, and the
host allocates a fresh key for each [Add]-like call. The runtime applies an answered call's writes: a record
stands as given and is a new committed version, a take out removes the key, an append is the journal's.
"""
from __future__ import annotations

import json
import re

import gen_tests as GT
import lower_types as T
import resolve as R

SEEDS, STEPS = 200, 40
Stop = GT.Stop


def checks(text: str) -> list[tuple[str, str]]:
    return re.findall(r"^(Check \d+\.\d+): (.+)$", text, re.M)


def cf(lx: R.Lexicon, phrase: str) -> str:
    return T.lower_camel(lx.fields[phrase])


def alt(names) -> str:
    return "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True))


def run_predicate(lx: R.Lexicon, body: str, run: dict) -> str | None:
    """The run's Checks (Ordering 1, 2, Invariant 2.1, 2.2), read in the page's own nouns: h.seqs holds each group's
    sequence of item keys after every call that changed it, h.firsts each record's first version with the count of
    the other records of its group at that version."""
    rec, grp, fld = re.escape(lx.record), re.escape(run["grp"]), re.escape(run["fld"])
    gk, f, first = run["gk"], run["f"], run["first"]
    # (`each list's entries` until Final Critique 9 named a sequence by its sequence key: `each sequence's entries`)
    if re.match(rf"^the {fld}s of each (?:list|{grp})'s {rec[:-1]}ies running from the first {fld} to the last with none "
                rf"missing$", body):
        return (f"firstBad([...new Set(h.records().map((t) => t.{gk}))], (g) => h.records().filter((t) => t.{gk} === g)"
                f".sort((a, b) => a.{f} - b.{f}).some((t, i) => t.{f} !== {first} + i))")
    if re.match(rf"^each {rec}'s first version at the bottom of the list's other {rec[:-1]}ies at that version$", body):
        return f"firstBad(h.firsts, (x) => x.rec.{f} !== {first} + x.others)"
    if re.match(rf"^across two successive versions of a {grp} that hold the same items, one {rec} whose removal "
                rf"leaves the other {rec[:-1]}ies in the same relative order in both versions$", body):
        return ("firstBad(h.seqPairs().filter(([a, b]) => a.length === b.length && a.every((x) => b.includes(x))), "
                "([a, b]) => !a.some((x) => JSON.stringify(a.filter((y) => y !== x)) === JSON.stringify(b.filter((y) => y !== x))))")
    if re.match(rf"^across two successive versions of a {grp} of which the later holds one {rec} fewer, the "
                rf"{rec[:-1]}ies both versions hold in the same relative order$", body):
        return ("firstBad(h.seqPairs().filter(([a, b]) => b.length === a.length - 1), "
                "([a, b]) => JSON.stringify(a.filter((x) => b.includes(x))) !== JSON.stringify(b))")
    if re.match(rf"^no two {rec[:-1]}ies sharing a {re.escape(run['gkey'])} and an {re.escape(run['item'])}$", body):
        return "LISTED"
    return None


def predicate(lx: R.Lexicon, body: str, edit_action: str | None, run: dict | None = None) -> str:
    """A JS expression over h (the history) that is a violation message or null."""
    rec, F = re.escape(lx.record), alt(lx.fields)
    M = alt(m for m, of in lx.members.items() if of == f"{lx.record} state")
    if run:
        b = re.sub(r"\s*\((?:[A-Z][\w ]+ \d[\d.]*(?:; |, )?)+\)\.?$", "", body).rstrip(".")
        b = re.sub(r"^An auditor MUST find,? ", "", b)
        if (rp := run_predicate(lx, b, run)) is not None:
            return rp
    key = cf(lx, lx.key) if lx.key in lx.fields else None
    body = re.sub(r"\s*\((?:[A-Z][\w ]+ \d[\d.]*(?:; |, )?)+\)\.?$", "", body).rstrip(".")
    body = re.sub(r"^An auditor MUST find,? ", "", body)
    cond = None
    # (ahead of the shared forms: `EVERY <record> carrying ...` below reads no committed versions)
    if (np_ := notification_predicate(lx, body)) is not None:
        return np_
    if (ap := assignment_predicate(lx, body)) is not None:
        return ap
    if m := re.match(rf"^IF a committed version's {rec} state EQUALS (?P<a>{M}) THEN an auditor MUST find no later "
                     rf"committed version of the {rec} whose {rec} state EQUALS (?P<b>{M})$", body):
        return (f'firstBad(h.versionsByKey(), (vs) => {{ const i = vs.findIndex((v) => v.state.tag === {json.dumps(m["a"])}); '
                f'return i >= 0 && vs.slice(i + 1).some((v) => v.state.tag === {json.dumps(m["b"])}); }})')
    # (`whose task events hold`, Task Check 2.6 and 2.7 since Final Critique 25: the journal, as before)
    if m := re.match(rf"^no {rec} standing in (?P<m>{M}) whose (?:committed versions|{rec} events) hold a "
                     rf"\[(?P<a>[A-Z][A-Za-z ]+)\] for "
                     rf"the {rec} that no later \[(?P<b>[A-Z][A-Za-z ]+)\] for the {rec} follows$", body):
        # Task Check 2.6 (Invariant 2.1's reopen clause): the journal holds each admitted call's action and the record
        # as the call left it, so a record standing in the member whose last [A] comes after its last [B] is the fault
        ev = T.lower_camel(lx.record)
        return (f'firstBad(h.records().filter((t) => t.state.tag === {json.dumps(m["m"])}), (t) => {{ '
                f'const acts = h.journal.filter((e: any) => e.{ev} && e.{ev}.{key} === t.{key}).map((e: any) => e.action); '
                f'return acts.lastIndexOf({json.dumps(m["a"])}) > acts.lastIndexOf({json.dumps(m["b"])}); }})')
    if m := re.match(rf"^EVERY known {rec} standing in EXACTLY ONE OF (?P<ms>.+)$", body):
        ms = [x.strip() for x in m["ms"].split(",")]
        if not all(x in lx.members for x in ms):
            raise Stop(f"members {ms} not all of the page")
        return f"firstBad(h.records(), (t) => !{json.dumps(ms)}.includes(t.state.tag))"
    if m := re.match(rf"^EVERY {rec} carrying (?P<f>{F}) standing in (?P<m>{M})$", body):
        # Task Check 1.6 and 1.7 (State 14, 15): a record holding the field stands in the member
        return f"firstBad(h.records(), (t) => present(t.{cf(lx, m['f'])}) && t.state.tag !== {json.dumps(m['m'])})"
    if m := re.match(rf"^EVERY (?:(?P<m>{M}) )?{rec} carrying (?P<fs>.+)$", body):
        fs = [x.strip() for x in re.split(r",\s*|\s+AND\s+", m["fs"]) if x.strip()]
        for f in fs:
            if f not in lx.fields:
                raise Stop(f"{f!r} is no field of the page")
        state = f't.state.tag === {json.dumps(m["m"])} && ' if m["m"] else ""
        return (f"firstBad(h.records(), (t) => {state}!(" +
                " && ".join(f"present(t.{cf(lx, f)})" for f in fs) + "))")
    # (`no task [Delete List Tasks] took out whose ...`, Task Check 2.1 since Restore: the keys taken out, as before)
    if m := re.match(rf"^no (?:deleted {rec}|{rec} \[[A-Z][A-Za-z ]+\] took out) whose (?P<k>{F}) IS IN the {rec}s$", body):
        return f"firstBad(h.records(), (t) => h.deleted.has(t.{cf(lx, m['k'])}))"
    if m := re.match(rf"^no two {rec}s sharing a (?P<k>{F}) across the {rec}s' committed versions$", body):
        # two tasks: two records under one key that are not versions of one record (another addition instant)
        add = next((p for p in lx.fields if "addition" in p), None)
        if add is None:
            raise Stop("no addition field to tell one record's versions from another record")
        return f"firstBad(h.versionsByKey(), (vs) => new Set(vs.map((v) => JSON.stringify(v.{cf(lx, add)}))).size > 1)"
    if m := re.match(rf"^no two {rec} records sharing an? (?P<k>{F}) across the committed versions$", body):
        # one key minted twice: the creating action (Identity's `allocate the <key> for [X]`) writing a key that
        # an earlier call already wrote or took out
        if m["k"] != lx.key:
            raise Stop(f"{m['k']!r} is not the record's key")
        return "firstBad([...h.creates.entries()], ([, n]) => n > 1)"
    if m := re.match(rf"^every {rec}'s (?P<f>{F}) the same in every version of the {rec}$", body):
        return f"firstBad(h.versionsByKey(), (vs) => new Set(vs.map((v) => JSON.stringify(v.{cf(lx, m['f'])}))).size > 1)"
    if m := re.match(rf"^across two successive versions of an? {rec} whose (?P<d>{F})s differ, "
                     rf"the (?P<a>{F}) and the (?P<b>{F}) unchanged$", body):
        d, fs = cf(lx, m["d"]), [cf(lx, m["a"]), cf(lx, m["b"])]
        return (f"firstBad(h.versionsByKey(), (vs) => vs.some((v, i) => i > 0 && JSON.stringify(vs[i - 1].{d}) !== "
                f"JSON.stringify(v.{d}) && {json.dumps(fs)}.some((f) => JSON.stringify(vs[i - 1][f]) !== JSON.stringify(v[f]))))")
    if m := re.match(rf"^no {rec} record in a version that follows a version that deleted the {rec}$", body):
        # read at every step: a record written under a key taken out stands in the store at that step
        return f"firstBad(h.records(), (t) => h.deleted.has(t.{key}))"
    if m := re.match(rf"^no two successive versions of an? {rec} that carry one (?P<f>{F}), neither of which "
                     rf"deleted the {rec}$", body):
        f = cf(lx, m["f"])
        return (f"firstBad(h.versionsByKey(), (vs) => vs.some((v, i) => i > 0 && "
                f"JSON.stringify(vs[i - 1].{f}) === JSON.stringify(v.{f})))")
    if m := re.match(rf"^an? {rec}'s (?P<f>{F}) unchanged across an? (?P<a>edit)$", body):
        return (f"firstBad(h.edits, (e) => e.after && e.after.{cf(lx, m['f'])} !== e.before.{cf(lx, m['f'])})")
    if m := re.match(rf"^an? {rec}'s (?P<f>{F}) unchanged across the {rec}'s committed versions$", body):
        return f"firstBad(h.versionsByKey(), (vs) => new Set(vs.map((v) => JSON.stringify(v.{cf(lx, m['f'])}))).size > 1)"
    if m := re.match(rf"^no two {rec}s in one list's active set sharing a normalized (?P<f>{F})$", body):
        g = next((p for p in lx.fields if p.endswith(" id") and p != lx.key), None)
        first = next(mm for mm, of in lx.members.items() if of == f"{lx.record} state")
        # Term active set's `that carry no <field>` (Task's removal instant, since Restore): such a record is in none
        na = re.search(r"\bthat carry no ([a-z ]+?)(?= —|$)", lx.terms.get("active set", ""))
        absent = f" && !present(t.{cf(lx, na.group(1))})" if na and na.group(1) in lx.fields else ""
        return (f"firstBad([h.records().filter((t) => t.state.tag === {json.dumps(first)}{absent})], (act) => "
                f"new Set(act.map((t) => t.{cf(lx, g)} + '\\u0000' + rt.normalize(t.{cf(lx, m['f'])}))).size !== act.length)")
    if m := re.match(rf"^no {rec} whose (?P<f>{F}) changes between two committed versions of the {rec} where the commit "
                     rf"that wrote the later version appends no \[(?P<a>[A-Z][A-Za-z ]+)\] for the {rec}$", body):
        # Check 2.5 since Move (Task Final Critique 34): every change of the field across a record's versions is a
        # version the named action wrote, its journal record, appended in the same commit, carrying that very version
        f, ev = cf(lx, m["f"]), T.lower_camel(lx.record)
        return (f"firstBad(h.versionsByKey(), (vs) => vs.some((v, i) => i > 0 && JSON.stringify(vs[i - 1].{f}) !== "
                f"JSON.stringify(v.{f}) && !h.journal.some((e: any) => e.action === {json.dumps(m['a'])} && "
                f"JSON.stringify(e.{ev}) === JSON.stringify(v))))")
    if m := re.match(rf"^(?:an edit changing no field beside|no edit changing a field other than) "
                     rf"(?P<fs>(?:{F})(?:, (?:{F}))*) AND (?P<b>{F})$", body):
        # (`no edit changing a field other than ...`, Task since bc38febb: the same Check, reworded)
        # Check 3.3, two fields or a list (`description, note AND last edit instant`, since Task's note)
        ok = json.dumps(sorted([cf(lx, x) for x in m["fs"].split(", ")] + [cf(lx, m["b"])]))
        return f"firstBad(h.edits, (e) => e.after && changed(e.before, e.after).some((f) => !{ok}.includes(f)))"
    if m := re.match(rf"^no (?P<f>{F}) stamped for an edit answering ok on an unchanged (?P<d>{F})$", body):
        f, d = cf(lx, m["f"]), cf(lx, m["d"])
        return (f"firstBad(h.edits, (e) => e.answer === 'ok' && rt.normalize(e.input) === e.before.{d} && "
                f"e.after && JSON.stringify(e.after.{f}) !== JSON.stringify(e.before.{f}))")
    if m := re.match(rf"^no {rec} whose (?P<a>{F}) PRECEDES the {rec}'s (?P<b>{F})$", body):
        a, b = cf(lx, m["a"]), cf(lx, m["b"])
        return (f"firstBad(h.records(), (t) => present(t.{a}) && present(t.{b}) && "
                f"rt.instantKey(val(t.{a})) < rt.instantKey(val(t.{b})))")
    if (dp := derived_predicate(lx, body)) is not None:
        return dp
    if (pp := grant_predicate(lx, body)) is not None:
        return pp
    if (sp := session_predicate(lx, body)) is not None:
        return sp
    if (cp := credential_predicate(lx, body)) is not None:
        return cp
    if (ip := invitation_predicate(lx, body)) is not None:
        return ip
    if (tp := tombstone_predicate(lx, body)) is not None:
        return tp
    del cond, edit_action
    raise Stop(f"a Check in no form: {body!r}")


def derived_predicate(lx: R.Lexicon, body: str) -> str | None:
    """Profile's checks: fields no two records share at any commit (Invariant 1.1, 1.2), a field trimmed and held with
    no A to Z (the page's own normalization), fields unchanged across successive versions, a field in a set a Term
    defines (the runtime's membership piece, as the lowering's)."""
    rec, F = re.escape(lx.record), alt(lx.fields)
    if m := re.match(rf"^no two {rec}s sharing an? (?P<a>{F})(?P<more>(?:,? AND no two sharing an? (?:{F}))*), at any "
                     r"commit$", body):
        fs = [m["a"]] + re.findall(rf"no two sharing an? ({F})", m["more"] or "")
        return (f"firstBad([h.records()], (rs) => {json.dumps([cf(lx, f) for f in fs])}.some((f) => "
                f"new Set(rs.map((t: any) => JSON.stringify(t[f]))).size !== rs.length))")
    if m := re.match(rf"^EVERY {rec}'s (?P<f>{F}) trimmed AND written with no uppercase letter A to Z$", body):
        f = cf(lx, m["f"])
        return f"firstBad(h.records(), (t) => t.{f} !== rt.trim(t.{f}) || /[A-Z]/.test(t.{f}))"
    if m := re.match(rf"^across two successive versions of an? {rec}, the (?P<fs>(?:{F})(?:, the (?:{F}))*,? AND the "
                     rf"(?:{F})) unchanged$", body):
        fs = [cf(lx, f) for f in re.split(r",? AND the |, the ", m["fs"])]
        return (f"firstBad(h.versionsByKey(), (vs) => vs.some((v, i) => i > 0 && {json.dumps(fs)}.some((f) => "
                f"JSON.stringify(vs[i - 1][f]) !== JSON.stringify(v[f]))))")
    if (m := re.match(rf"^EVERY {rec} standing in EXACTLY ONE OF (?P<ms>.+)$", body)) and lx.state_proj:
        # Favorite Check 1.2: the record's state field holds one member of the listed ones
        ms = [x.strip() for x in m["ms"].split(",")]
        if not all(x in lx.members for x in ms):
            raise Stop(f"members {ms} not all of the page")
        return f"firstBad(h.records(), (t) => !{json.dumps(ms)}.includes(t.{T.lower_camel(lx.state_proj)}?.tag))"
    if (m := re.match(rf"^no two {rec}s sharing an? (?P<t>[a-z ]+)$", body)) and m["t"] in lx.terms \
            and len(lx.keys) > 1 and all(k in lx.terms[m["t"]] for k in lx.keys):
        # Favorite Check 2.1: a Term naming the key's parts (Term pair: the person reference and the item reference),
        # a key no call creates twice
        return "firstBad([...h.creates.entries()], ([, n]) => n > 1)"
    if m := re.match(rf"^EVERY version of an? {rec} carrying the (?P<f>{F}) of the {rec}'s first version$", body):
        # a field no version changes (Due Date Check 3.1, Favorite Check 3.1 to 3.3): every version of a record holds
        # its first version's value
        f = cf(lx, m["f"])
        return (f"firstBad(h.versionsByKey(), (vs) => vs.some((v) => JSON.stringify(v.{f}) !== "
                f"JSON.stringify(vs[0].{f})))")
    if (m := re.match(rf"^EVERY {rec}'s (?P<f>{F}) in the (?P<t>[a-z ]+)$", body)) and m["t"] in lx.terms:
        return f"firstBad(h.records(), (t) => !rt.in{T.camel(m['t'])}(t.{cf(lx, m['f'])}))"
    return None


def session_predicate(lx: R.Lexicon, body: str) -> str | None:
    """Session's Checks (unit `build: Session lowers by form`, sitting 9), in the harness's idioms: a field on every
    record (of a state), two instants in order, a value its state never stores, a state never left, a field no two
    records share, fields one value across a record's versions, one version in a state."""
    rec, recs, F = re.escape(lx.record), re.escape(lx.records), alt(lx.fields)
    M = alt(m for m, of in lx.members.items() if of == lx.state)
    sf = T.lower_camel(lx.state_proj)
    fields = lambda s: [x.strip() for x in re.split(r",\s*|\s+and\s+|\s+AND\s+", s) if x.strip()]  # noqa: E731

    def known(fs):
        for f in fs:
            if f not in lx.fields:
                raise Stop(f"{f!r} is no field of the page")
        return [cf(lx, f) for f in fs]
    if m := re.match(rf"^an? (?P<f>{F}) on EVERY (?:(?P<m>{M}) )?{rec}$", body):
        st = f"t.{sf}.tag === {json.dumps(m['m'])} && " if m["m"] else ""
        return f"firstBad(h.records(), (t) => {st}!present(t.{known([m['f']])[0]}))"
    if m := re.match(rf"^no {rec} whose (?P<a>{F}) DOES NOT PRECEDE the {rec}'s (?P<b>{F})$", body):
        a, b = known([m["a"], m["b"]])
        return (f"firstBad(h.records(), (t) => present(t.{a}) && present(t.{b}) && "
                f"!(rt.instantKey(val(t.{a})) < rt.instantKey(val(t.{b}))))")
    if (m := re.match(rf"^no stored (?P<x>[a-z-]+) {re.escape(lx.state_proj)} on any {rec}$", body)) \
            and lx.members.get(m["x"]) != lx.state:
        return f"firstBad(h.records(), (t) => t.{sf}.tag === {json.dumps(m['x'])})"
    if m := re.match(rf"^no {rec} leaving (?P<m>{M}) across two committed versions of the {rec}$", body):
        return (f"firstBad(h.versionsByKey(), (vs) => {{ const i = vs.findIndex((v) => v.{sf}.tag === {json.dumps(m['m'])}); "
                f"return i >= 0 && vs.slice(i + 1).some((v) => v.{sf}.tag !== {json.dumps(m['m'])}); }})")
    if m := re.match(rf"^no two {recs} sharing an? (?P<f>{F})$", body):
        f = known([m["f"]])[0]
        return f"firstBad(h.records(), (t) => h.records().filter((o) => JSON.stringify(o.{f}) === JSON.stringify(t.{f})).length > 1)"
    if re.match(rf"^one set of field values per {rec} across the {rec}'s whole life$", body):
        # (Deletion Record Check 1.2: every field, the record whole)
        return "firstBad(h.versionsByKey(), (vs) => new Set(vs.map((v) => JSON.stringify(v))).size > 1)"
    if m := re.match(rf"^one (?P<fs>.+) per {rec} across the {rec}'s whole life$", body):
        fs = json.dumps(known(fields(m["fs"])))
        return (f"firstBad(h.versionsByKey(), (vs) => {fs}.some((f) => "
                f"new Set(vs.map((v) => JSON.stringify(v[f]))).size > 1))")
    if m := re.match(rf"^no {rec} with two committed versions whose {re.escape(lx.state_proj)} EQUALS (?P<m>{M})$", body):
        return f"firstBad(h.versionsByKey(), (vs) => vs.filter((v) => v.{sf}.tag === {json.dumps(m['m'])}).length > 1)"
    return None


def term_fields(lx: R.Lexicon, term: str) -> list[str]:
    """A Term whose definition is a value set of the record's fields (Invitation's `Term resolution instant: acceptance
    instant | declination instant | revocation instant.`), as JS field names."""
    d = re.split(r" — |\.$", lx.listed(term))[0].strip().rstrip(".")
    fs = [x.strip() for x in d.split("|")] if "|" in d else []
    if not fs or any(f not in lx.fields for f in fs):
        raise Stop(f"Term {term}: no value set of the record's fields")
    return [cf(lx, f) for f in fs]


def invitation_predicate(lx: R.Lexicon, body: str) -> str | None:
    """Invitation's Checks (unit `build: Invitation lowers by form`, sitting 2), in the harness's idioms: fields a Term
    names (resolution instants, resolution fields) counted on a record, by its state or across states; a field that
    DOES NOT EQUAL blank on every record of a state carrying another; a field unchanged across versions; a key no
    creating call writes twice (h.creates); Read's derived field against its Term at a clock the auditor supplies;
    every record of one field's value reconstructed by Read's filter on it."""
    rec, F = re.escape(lx.record), alt(lx.fields)
    M = alt(m for m, of in lx.members.items() if of == lx.state)
    sf = T.lower_camel(lx.state_proj)
    terms = alt(dict.fromkeys([*lx.terms, *lx.vsets]))  # (a set said once, on the vocabulary line alone, is a Term still)
    count = lambda fs: f"{json.dumps(fs)}.filter((f: string) => present(t[f])).length"  # noqa: E731
    if (m := re.match(rf"^no {rec} carrying two (?P<t>{terms})s$", body)):
        return f"firstBad(h.records(), (t) => {count(term_fields(lx, m['t']))} > 1)"
    if (m := re.match(rf"^EXACTLY ONE (?P<t>{terms}) on EVERY {rec} whose {re.escape(lx.state_proj)} IS IN the "
                      rf"(?P<s>{terms})s$", body)) and (ms := GT.state_set(m["s"], lx)):
        return (f"firstBad(h.records(), (t) => {json.dumps(ms)}.includes(t.{sf}.tag) && "
                f"{count(term_fields(lx, m['t']))} !== 1)")
    # (since Invitation Final Critique 30: `no two invitations standing in two different stored terminals carrying one
    # resolution field pattern`, the same check said of the records)
    if (m := re.match(rf"^no two (?:{rec}s standing in two different )?(?P<s>{terms})s carrying one (?P<t>{terms}) pattern$", body)) \
            and (ms := GT.state_set(m["s"], lx)):
        fs = json.dumps(term_fields(lx, m["t"]))
        return (f"firstBad([h.records()], (rs) => {{ const by = new Map<string, Set<string>>(); for (const t of rs) {{ "
                f"if (!{json.dumps(ms)}.includes(t.{sf}.tag)) continue; "
                f"const pat = {fs}.filter((f: string) => present(t[f])).join(\",\"); "
                f"by.set(pat, (by.get(pat) ?? new Set()).add(t.{sf}.tag)); }} "
                f"return [...by.values()].some((ss) => ss.size > 1); }})")
    if m := re.match(rf"^an? (?P<f>{F}) that DOES NOT EQUAL blank on EVERY (?P<m>{M}) {rec} carrying an? (?P<g>{F})$", body):
        f, g = cf(lx, m["f"]), cf(lx, m["g"])
        return (f"firstBad(h.records(), (t) => t.{sf}.tag === {json.dumps(m['m'])} && present(t.{g}) && "
                f"!(present(t.{f}) && String(val(t.{f})).trim() !== \"\"))")
    if m := re.match(rf"^EVERY {rec}'s (?P<f>{F}) unchanged across EVERY committed version of the {rec}$", body):
        return f"firstBad(h.versionsByKey(), (vs) => new Set(vs.map((v) => JSON.stringify(v.{cf(lx, m['f'])}))).size > 1)"
    if m := re.match(rf"^EVERY {rec}'s (?P<f>{F}) and (?P<g>{F}) unchanged across EVERY committed version of the {rec}$", body):
        # two fields, each unchanged (Invitation Check 7.4: its invitation id and its token digest)
        return (f"firstBad(h.versionsByKey(), (vs) => [{json.dumps(cf(lx, m['f']))}, {json.dumps(cf(lx, m['g']))}]"
                f".some((f: string) => new Set(vs.map((v: any) => JSON.stringify(v[f]))).size > 1))")
    if m := re.match(rf"^no (?P<k>{F}) on two {rec}s$", body):
        if m["k"] != lx.key:
            # a field no two records share that is no key (Invitation's invitation id, Identity 16, beside its key, the
            # token digest): no value of it on two records the store holds
            if not re.search(rf"^\s*(?:Identity|Invariant) [\d.]+: Two {rec}s MUST NOT share an? {re.escape(m['k'])}\.$", lx.text, re.M):
                raise Stop(f"{m['k']!r} is not the record's key")
            k = cf(lx, m["k"])
            return f"firstBad(h.records().filter((t, i, rs) => rs.findIndex((u) => u.{k} === t.{k}) !== i), () => true)"
        return "firstBad([...h.creates.entries()], ([, n]) => n > 1)"
    if (m := re.match(rf"^An auditor MUST reproduce an admitted read's (?P<f>{F}) from the {rec}'s {re.escape(lx.state_proj)}, "
                      rf"the {rec}'s (?P<x>{F}) and a clock reading the auditor supplies as that read's now$", body)) \
            and "Read" in lx.actions \
            and (tm := re.match(r"([a-z-]+) where an? (?:[a-z-]+ )?[a-z]+ reads ([a-z]+), and the stored ([a-z ]+) otherwise",
                                lx.terms.get(m["f"], ""))) \
            and (w := re.match(rf"the window reading of an? ([a-z-]+) {rec} where now DOES NOT PRECEDE the {rec}'s "
                               rf"{re.escape(m['x'])}\b", lx.terms.get(tm.group(2), ""))):
        # Check 2.3: Read's effective status against the Term's, from the stored record and the auditor's clock (one
        # inside the sequences' span, so some windows read lapsed and some live)
        fn, fld, ex, key = T.lower_camel(lx.actions["Read"].sig), cf(lx, m["f"]), cf(lx, m["x"]), cf(lx, lx.key)
        return (f"(async () => {{ const now = \"2026-11-20T15:00:00Z\"; const r: any = await FNS[{json.dumps(fn)}](rt, {{ now, "
                f"{T.lower_camel(lx.records)}: h.records() }}, {{}}); if (r.tag !== \"right\") return \"the read refused\"; "
                f"return firstBad(r.value.answer, (x: any) => {{ const t = h.store.get(x.{key}); "
                f"const lapsed = t.{sf}.tag === {json.dumps(w.group(1))} && !(rt.instantKey(now) < rt.instantKey(t.{ex})); "
                f"return x.{fld} !== (lapsed ? {json.dumps(tm.group(1))} : t.{sf}.tag); }}); }})()")
    if (m := re.match(rf"^An auditor MUST reconstruct EVERY {rec} of one (?P<f>{F}) from the database$", body)) \
            and "Read" in lx.actions and re.search(rf"\bnaming [^—;]*\b{re.escape(m['f'])}\b", lx.terms.get("filter", "")):
        # Check 9.1: for each value of the field the store holds, Read's filter on it answers exactly the records
        # carrying it
        fn, f, key = T.lower_camel(lx.actions["Read"].sig), cf(lx, m["f"]), cf(lx, lx.key)
        return (f"(async () => {{ for (const v of new Set(h.records().map((t: any) => t.{f}))) {{ "
                f"const r: any = await FNS[{json.dumps(fn)}](rt, {{ now: \"2026-11-30T12:00:00Z\", "
                f"{T.lower_camel(lx.records)}: h.records() }}, {{ {f}: v }}); if (r.tag !== \"right\") return \"the read refused\"; "
                f"const want = h.records().filter((t: any) => t.{f} === v).map((t: any) => t.{key}).sort(); "
                f"const got = r.value.answer.map((x: any) => x.{key}).sort(); "
                f"if (JSON.stringify(want) !== JSON.stringify(got)) return `${{v}}: ${{JSON.stringify(got)}}`; }} return null; }})()")
    return None


def tombstone_predicate(lx: R.Lexicon, body: str) -> str | None:
    """Deletion Record's Checks (unit `build: Deletion Record lowers by form`, sitting 4), for a record keyed by
    several parts, whose store the harness keys by KEY(v): fields on every record, one set of values across a record's
    life, no two records under one key, no field beside State 1's, a value a Term lists, no blank field, and a listing
    the same twice over one state."""
    rec, recs = re.escape(lx.record), re.escape(lx.records)
    fields = lambda x: [y.strip() for y in re.split(r",\s*|\s+and\s+|\s+OR\s+|\s+or\s+", x) if y.strip()]  # noqa: E731

    def known(fs):
        for f in fs:
            if f not in lx.fields:
                raise Stop(f"{f!r} is no field of the page")
        return [cf(lx, f) for f in fs]
    if m := re.match(rf"^(?P<fs>.+) on EVERY {rec}$", body):
        fs = json.dumps(known(fields(m["fs"])))
        return f"firstBad(h.records(), (t) => !{fs}.every((f: string) => present(t[f])))"
    if re.match(rf"^one set of field values per {rec} across the {rec}'s whole life$", body):
        return "firstBad(h.versionsByKey(), (vs) => new Set(vs.map((v) => JSON.stringify(v))).size > 1)"
    if (m := re.match(rf"^no two {recs} sharing an? (?P<a>[a-z ]+) and an? (?P<b>[a-z ]+)$", body)) \
            and sorted([m["a"], m["b"]]) == sorted(lx.keys):
        # a second admitted write of one pair: a record under the key has two versions, where none ever changes
        return "firstBad(h.versionsByKey(), (vs) => vs.length > 1)"
    if (m := re.match(rf"^no field on any {rec} beside the (?P<n>[a-z]+) State (?P<s>\d+) names$", body)):
        sm = re.search(rf"^State {m['s']}: EVERY {rec} MUST carry (.+)\.$", lx.text, re.M)
        if not sm:
            raise Stop(f"State {m['s']}: no rule naming the fields")
        fs = json.dumps(known(fields(re.sub(r"\b(?:an?|the) ", "", sm.group(1)))))
        return f"firstBad(h.records(), (t) => Object.keys(t).some((k) => !{fs}.includes(k)))"
    if (m := re.match(rf"^no {rec} whose (?P<f>[a-z ]+) IS NOT IN the (?P<t>[a-z ]+)$", body)) and m["t"] == "date range" \
            and GT.date_input(lx, m["f"]):
        # Term date range over a calendar date as written (Due Date Check 4.1): the generator's own membership
        lo, hi = GT.date_range_of(lx)
        inr = GT.DATE_IN_TS.replace("LO", json.dumps(lo)).replace("HI", json.dumps(hi))
        return f"firstBad(h.records(), (t) => !{inr}(t.{known([m['f']])[0]}))"
    if (m := re.match(rf"^no {rec} whose (?P<f>[a-z ]+) IS NOT IN the (?P<t>[a-z ]+)$", body)) and m["t"] in lx.terms:
        return f"firstBad(h.records(), (t) => !rt.in{T.camel(m['t'])}(t.{known([m['f']])[0]}))"
    if m := re.match(rf"^no {rec} whose (?P<fs>.+) EQUALS blank$", body):
        fs = json.dumps(known(fields(m["fs"])))
        return f"firstBad(h.records(), (t) => {fs}.some((f: string) => rt.isBlank(val(t[f]))))"
    if (m := re.match(r"^two \[(?P<a>[A-Z][A-Za-z ]+)\] calls with one (?P<fs>.+) answering one sequence over one database "
                      r"state$", body)) and m["a"] in lx.actions:
        # the listing twice, for each pattern the store holds, over one state: one answer
        act = lx.actions[m["a"]]
        fn = T.lower_camel(act.sig)
        by = next((i for i in act.inputs if i in lx.fields), None)
        if by is None:
            raise Stop(f"[{m['a']}] takes no field of the record")
        args = ", ".join("v" if i == by else json.dumps(GT.T0) if GT.instant_term(lx, i) and i.endswith("start")
                         else json.dumps(GT.LATER) if GT.instant_term(lx, i) else "null" for i in act.inputs)
        return (f"(async () => {{ for (const v of new Set(h.records().map((t: any) => t.{cf(lx, by)}))) {{ "
                f"const inj = {{ now: \"2026-11-30T12:00:00Z\", {T.lower_camel(lx.records)}: h.records() }}; "
                f"const a: any = await FNS[{json.dumps(fn)}](rt, inj, {args}); "
                f"const b: any = await FNS[{json.dumps(fn)}](rt, inj, {args}); "
                f"if (JSON.stringify(a) !== JSON.stringify(b)) return `${{v}}`; "
                f"if (a.tag !== \"right\") return `${{v}}: refused`; }} return null; }})()")
    return None


def set_fields(lx: R.Lexicon, term: str) -> list[str]:
    """A Term's value set whose members are the record's fields (Credential's `terminal field = rotation instant | ...`,
    `property = principal reference | ...`), as JS field names."""
    # (the last set ends the Term, whose closing period the lexicon drops: Credential's `terminal field = ...`)
    m = re.search(rf"(?:^|[.;] ){re.escape(term)} = ([^.;]+)(?:[.;]|$)", lx.terms.get("value sets", ""))
    fs = [x.strip() for x in m.group(1).split("|")] if m else []
    if not fs or any(f not in lx.fields for f in fs):
        raise Stop(f"Term {term}: no value set of the record's fields")
    return [cf(lx, f) for f in fs]


def credential_predicate(lx: R.Lexicon, body: str) -> str | None:
    """Credential's Checks (unit `build: Credential lowers by form`, sitting 9), in the harness's idioms. A Check no
    call sequence can break answers `LISTED: <why>`: a rule on how an auditor reads, or one the record's or the
    answer's type holds (no field carries the thing)."""
    rec, recs, F = re.escape(lx.record), re.escape(lx.records), alt(lx.fields)
    M = alt(m for m, of in lx.members.items() if of == lx.state)
    sf = T.lower_camel(lx.state_proj)
    key = cf(lx, lx.key) if lx.key in lx.fields else None
    if re.match(rf"^An auditor MUST read [a-z-]+ from the [a-z ]+ rather than from the stored {re.escape(lx.state_proj)}$", body):
        return "LISTED: a rule on how an auditor reads"   # Check 1.2: which value the auditor reads, no state of the store
    if (m := re.match(rf"^An auditor MUST reconstruct EVERY {rec} of one (?P<t>[a-z]+) from the database$", body)) \
            and m["t"] in lx.terms and re.search(rf"^Identity \d+: The atom MUST NOT identify an? {rec} by the "
                                                 rf"{re.escape(m['t'])}\.$", lx.text, re.M):
        # Check 9.1: each credential of a pair is its own record (the atom identifies none by the pair), so the database
        # holds every one; no call sequence can merge two
        return f"LISTED: held by the key, each {lx.record} its own record, none identified by the {m['t']}"
    # the clock as the page has said it: `a clock the auditor supplies` (7432192b), or `the now the auditor injects at
    # that read's seam (Invariant 12.2, Term seam, Term now)` (17a48b06), whose Term cites the strip leaves
    if (m := re.match(rf"^An auditor MUST reproduce an? \[(?P<a>[^\]]+)\] answer's (?P<f>[a-z ]+) from the {rec} and "
                      rf"(?:a clock the auditor supplies|the now the auditor injects at that read's seam"
                      rf"(?: \([A-Z][^()]*\))?)$", body)) and m["a"] in lx.actions \
            and (tm := re.match(r"\[?([a-z-]+)\]? where the [a-z]+ reads ([a-z]+), and the stored ([a-z ]+) otherwise",
                                lx.terms.get(m["f"], ""), re.I)) \
            and (w := re.match(rf"the window reading of an? ([a-z-]+) {rec} whose ([a-z ]+?) DOES NOT EQUAL blank and now "
                               rf"DOES NOT PRECEDE \2\b", lx.terms.get(tm.group(2), ""))):
        # Check 2.3: Read's effective status against the Term's, from the stored record and the auditor's clock
        fn, fld, ex = T.lower_camel(lx.actions[m["a"]].sig), cf(lx, m["f"]), cf(lx, w.group(2))
        return (f"(async () => {{ const now = \"2026-12-25T12:00:00Z\"; const r: any = await FNS[{json.dumps(fn)}](rt, {{ now, "
                f"{T.lower_camel(lx.records)}: h.records() }}, {{}}); if (r.tag !== \"right\") return \"the read refused\"; "
                f"return firstBad(r.value.answer, (x: any) => {{ const t = h.store.get(x.{key}); "
                f"const lapsed = t.{sf}.tag === {json.dumps(w.group(1))} && present(t.{ex}) && "
                f"!(rt.instantKey(now) < rt.instantKey(val(t.{ex}))); "
                f"return x.{fld} !== (lapsed ? {json.dumps(tm.group(1).lower())} : t.{sf}.tag); }}); }})()")
    if (m := re.match(rf"^no {rec} carrying an? (?P<f>[a-z ]+)$", body)) and m["f"] not in lx.fields:
        return f"LISTED: held by the type, no field of the {lx.record} carries a {m['f']}"
    if (m := re.match(rf"^no (?P<f>[a-z ]+?)(?: beyond the (?P<k>{F}))? in an? {rec}$", body)) and m["f"] not in lx.fields:
        return f"LISTED: held by the type, no field of the {lx.record} carries {m['f']}"
    if (m := re.match(r"^no (?P<f>[a-z ]+) in an? \[(?P<a>[^\]]+)\] answer$", body)) and m["a"] in lx.actions:
        return f"LISTED: held by the type, [{m['a']}]'s answer type holds no {m['f']}"
    if m := re.match(rf"^no {rec} storing (?P<x>[a-z-]+) as an? {re.escape(lx.state_proj)}$", body):
        return f"firstBad(h.records(), (t) => t.{sf}.tag === {json.dumps(m['x'])})"
    if m := re.match(rf"^an? (?P<f>{F}) that DOES NOT EQUAL blank on EVERY (?P<m>{M}) {rec}$", body):
        f = cf(lx, m["f"])
        return (f"firstBad(h.records(), (t) => t.{sf}.tag === {json.dumps(m['m'])} && "
                f"!(present(t.{f}) && String(val(t.{f})).trim() !== \"\"))")
    if m := re.match(rf"^an? (?P<f>{F}) naming an? {rec} on EVERY (?P<m>{M}) {rec}$", body):
        f = cf(lx, m["f"])
        return (f"firstBad(h.records(), (t) => t.{sf}.tag === {json.dumps(m['m'])} && "
                f"!(present(t.{f}) && h.store.has(val(t.{f}))))")
    if (m := re.match(rf"^EVERY (?P<m>{M}) {rec}'s successor carrying the (?P=m) {rec}'s (?P<t>[a-z ]+)$", body)) \
            and (pm := re.match(r"([a-z ]+?) and ([a-z ]+?) together\b", lx.terms.get(m["t"], ""))):
        succ = cf(lx, f"successor {lx.record} id")
        fs = json.dumps([cf(lx, f) for f in pm.groups()])
        return (f"firstBad(h.records(), (t) => {{ if (t.{sf}.tag !== {json.dumps(m['m'])}) return false; "
                f"const n = present(t.{succ}) ? h.store.get(val(t.{succ})) : undefined; "
                f"return !n || {fs}.some((f: string) => JSON.stringify(n[f]) !== JSON.stringify(t[f])); }})")
    if m := re.match(rf"^no {rec} leaving an? (?P<t>[a-z ]+) across two committed versions of the {rec}$", body):
        vs_ = [x.strip() for x in re.split(r"\|", (re.search(rf"(?:^|\. ){re.escape(m['t'])} = ([^.]+)\.",
                                                           lx.terms.get("value sets", "")) or [None, ""])[1]) if x.strip()]
        if not vs_ or any(lx.members.get(x) != lx.state for x in vs_):
            raise Stop(f"Term {m['t']}: no set of the state's members")
        return (f"firstBad(h.versionsByKey(), (vs) => {{ const i = vs.findIndex((v) => {json.dumps(vs_)}.includes(v.{sf}.tag)); "
                f"return i >= 0 && vs.slice(i + 1).some((v) => v.{sf}.tag !== vs[i].{sf}.tag); }})")
    if m := re.match(rf"^no (?P<t>[a-z ]+) on an? (?P<m>{M}) {rec}$", body):
        fs = json.dumps(set_fields(lx, m["t"]))
        return (f"firstBad(h.records(), (t) => t.{sf}.tag === {json.dumps(m['m'])} && "
                f"{fs}.some((f: string) => present(t[f])))")
    if m := re.match(rf"^EVERY {rec}'s (?P<t>[a-z]+?)(?P<pl>ies|s) unchanged across EVERY committed version of the {rec}$",
                     body):
        fs = json.dumps(set_fields(lx, m["t"] + ("y" if m["pl"] == "ies" else "")))
        return (f"firstBad(h.versionsByKey(), (vs) => {fs}.some((f: string) => "
                f"new Set(vs.map((v) => JSON.stringify(v[f]))).size > 1))")
    if m := re.match(rf"^EVERY (?P<t>[a-z ]+) an? {rec} carries unchanged across EVERY committed version of the {rec} "
                     rf"carrying the field$", body):
        fs = json.dumps(set_fields(lx, m["t"]))
        return (f"firstBad(h.versionsByKey(), (vs) => {fs}.some((f: string) => "
                f"new Set(vs.filter((v) => present(v[f])).map((v) => JSON.stringify(v[f]))).size > 1))")
    if m := re.match(rf"^EVERY (?P<m>{M}) {rec}'s fields beside (?P<fs>.+) unchanged across EVERY committed version of "
                     rf"the {rec}$", body):
        keep = [x.strip() for x in re.split(r",\s*|\s+and\s+|\s+AND\s+", m["fs"]) if x.strip()]
        if any(f not in lx.fields for f in keep):
            raise Stop(f"{keep}: not all fields of the page")
        others = json.dumps([cf(lx, f) for f in lx.fields if f not in keep and f not in lx.field_of])
        return (f"firstBad(h.versionsByKey(), (vs) => vs[vs.length - 1].{sf}.tag === {json.dumps(m['m'])} && "
                f"{others}.some((f: string) => new Set(vs.map((v) => JSON.stringify(v[f]))).size > 1))")
    if (m := re.match(rf"^a read with no filter answering EVERY {rec} with a committed version$", body)) \
            and "Read" in lx.actions:
        fn = T.lower_camel(lx.actions["Read"].sig)
        return (f"(async () => {{ const r: any = await FNS[{json.dumps(fn)}](rt, {{ now: \"2026-11-30T12:00:00Z\", "
                f"{T.lower_camel(lx.records)}: h.records() }}, {{}}); if (r.tag !== \"right\") return \"the read refused\"; "
                f"return firstBad(h.records(), (t) => !r.value.answer.some((x: any) => x.{key} === t.{key})); }})()")
    if (m := re.match(rf"^no two (?P<c>[a-z-]+ {rec})s sharing a (?P<t>[a-z]+), at a settled reading the auditor supplies$",
                      body)) and (cm := GT.class_term(lx, m["c"])) \
            and (pm := re.match(r"([a-z ]+?) and ([a-z ]+?) together\b", lx.terms.get(m["t"], ""))):
        win = re.search(r"whose ([a-z ]+?) EQUALS blank, OR now PRECEDES \1\.?$", lx.terms.get(cm.group(3), ""))
        ex = cf(lx, win.group(1))
        fs = json.dumps([cf(lx, f) for f in pm.groups()])
        return (f"firstBad(h.snaps, (s) => {{ const at = rt.instantKey(s.now); const live = s.records.filter((t: any) => "
                f"t.{sf}.tag === {json.dumps(cm.group(2))} && (!present(t.{ex}) || at < rt.instantKey(val(t.{ex})))); "
                f"const ks = live.map((t: any) => JSON.stringify({fs}.map((f: string) => t[f]))); "
                f"return new Set(ks).size !== ks.length; }})")
    return None


def notification_predicate(lx: R.Lexicon, body: str) -> str | None:
    """Notification's Checks (build: Notification lowers by form): a Term naming the terminal stamp's fields (Term
    terminal stamp: `delivery instant | failure instant | lapse instant`), each state member's entry naming the stamp it
    carries (`Carries [Delivery Instant]`), Term pending at an instant read over the stored fields at each step's
    reading (h.snaps), and the committed versions (h.versionsByKey). A rule on how an auditor reads, or one the store
    holds by the key, is listed (`LISTED: <why>`)."""
    rec, F = re.escape(lx.record), alt(lx.fields)
    sf = T.lower_camel(lx.state_proj)
    key = cf(lx, lx.key) if lx.key in lx.fields else None
    ts = [x.strip() for x in lx.listed("terminal stamp").split(" — ")[0].split("|") if x.strip()]
    if not ts or not all(x in lx.fields for x in ts) or not key:
        return None
    tsj = json.dumps([cf(lx, x) for x in ts])
    # each state member and the stamp its entry says it carries
    carries = {}
    for m, of in lx.members.items():
        if of != lx.state:
            continue
        e = re.search(rf"^#### {re.escape(m)}\n\n[^\n]*?\bCarries \[([^\]]+)\]", lx.text, re.M | re.I)
        # where the term-entry cut took the member's prose (Notification, 435368d3), the State rule saying what the
        # member carries (`State 3: A delivered notification MUST carry delivery instant.`)
        e = e or re.search(rf"^State [\d.]+: An? {re.escape(m)} {rec} MUST carry ([a-z ]+)\.$", lx.text, re.M)
        if e and e.group(1).lower() in lx.fields:
            carries[cf(lx, e.group(1).lower())] = m
    first = next(m for m, of in lx.members.items() if of == lx.state)
    stamps = f"{tsj}.filter((f: string) => present(t[f]))"
    if re.match(rf"^An auditor MUST read the reconstruction(?:'s [a-z -]+)? as [a-z -]+(?: \(.*\))?$", body):
        return "LISTED: a rule on how an auditor reads"   # Check 2.2, 2.3: how the auditor holds a reading
    if m := re.match(rf"^An auditor MUST reconstruct whether an? {rec} is (?P<t>pending at an instant) from "
                     rf"(?P<a>{F}) and the terminal stamp$", body):
        # Term pending at an instant: the instant DOES NOT PRECEDE creation instant, and the record carries no terminal
        # stamp or the instant PRECEDES the one it carries; read at each step's now over the records as they end, it
        # names the records the store held standing in the first state at that step
        if not re.match(rf"the instant DOES NOT PRECEDE {re.escape(m['a'])}, and either the {rec} carries no terminal "
                        rf"stamp or the instant PRECEDES the terminal stamp", lx.terms.get(m["t"], "")):
            raise Stop(f"Term {m['t']} in no form the reconstruction reads")
        a = cf(lx, m["a"])
        return (f"firstBad(h.snaps, (s) => {{ const at = rt.instantKey(s.now); "
                f"const want = h.records().filter((t: any) => rt.instantKey(val(t.{a})) <= at && "
                f"{tsj}.every((f: string) => !present(t[f]) || at < rt.instantKey(val(t[f])))).map((t: any) => t.{key}).sort(); "
                f"const got = s.records.filter((t: any) => t.{sf}.tag === {json.dumps(first)}).map((t: any) => t.{key}).sort(); "
                f"return JSON.stringify(want) !== JSON.stringify(got); }})")
    if re.match(rf"^EVERY {rec} whose {re.escape(lx.state_proj)} DOES NOT EQUAL {re.escape(first)} carrying EXACTLY ONE "
                rf"terminal stamp$", body):
        return f"firstBad(h.records(), (t: any) => t.{sf}.tag !== {json.dumps(first)} && {stamps}.length !== 1)"
    if re.match(rf"^no {re.escape(first)} {rec} carrying a terminal stamp$", body):
        return f"firstBad(h.records(), (t: any) => t.{sf}.tag === {json.dumps(first)} && {stamps}.length > 0)"
    if re.match(rf"^EVERY terminal stamp matching the {rec}'s {re.escape(lx.state_proj)}$", body):
        if set(carries) != {cf(lx, x) for x in ts}:
            raise Stop("a terminal stamp whose state member's entry does not say it carries it")
        return (f"firstBad(h.records(), (t: any) => {stamps}.some((f: string) => "
                f"({json.dumps(carries)} as any)[f] !== t.{sf}.tag))")
    if re.match(rf"^the {rec} set never shrinking across the {rec}s' committed versions$", body):
        return (f"firstBad(h.snaps.slice(1).map((b, i) => [h.snaps[i], b]), ([a, b]) => "
                f"a.records.some((t: any) => !b.records.some((u: any) => u.{key} === t.{key})))")
    if m := re.match(rf"^EVERY {rec} carrying (?P<fs>.+) in each of the {rec}'s committed versions$", body):
        fs = [x.strip() for x in re.split(r",\s*|\s+and\s+|\s+AND\s+", m["fs"]) if x.strip()]
        if not all(f in lx.fields for f in fs):
            raise Stop(f"{[f for f in fs if f not in lx.fields]} no fields of the page")
        return ("firstBad(h.versionsByKey(), (vs) => vs.some((v: any) => !(" +
                " && ".join(f"present(v.{cf(lx, f)})" for f in fs) + ")))")
    if re.match(rf"^EVERY {rec} carrying one {re.escape(lx.key)} across the {rec}'s committed versions$", body):
        return (f"LISTED: held by the key, the store keeping each {lx.record}'s versions under its {lx.key} "
                "(Identity 1), so no call sequence can give one record two")
    return None


def assignment_predicate(lx: R.Lexicon, body: str) -> str | None:
    """Assignment's Checks (build: Assignment lowers by form). `The task` is the field an invariant keeps two records in
    a state from sharing (Invariant 1.1, the task reference). The history's records are in recording-commit order (the
    store Map keeps each key where it was first written), so the chain an auditor reconstructs, by assignment instant and
    then by recording commit, is a stable sort of them; each admitted call is kept with the records before it (h.calls),
    so a Check can name the holders the calls gave a task, a recall's task and a transfer's two records."""
    text = lx.text
    m0 = re.search(rf"^\s*Invariant [\d.]+: Two ([a-z-]+) {re.escape(lx.records)} MUST NOT share an? ([a-z ]+)\.$", text, re.M)
    if not (m0 and m0[2] in lx.fields and lx.key in lx.fields and lx.members.get(m0[1]) == lx.state):
        return None
    st, fld = m0[1], m0[2]
    rec, F = re.escape(lx.record), alt(lx.fields)
    key, tf, sf = cf(lx, lx.key), cf(lx, fld), T.lower_camel(lx.state_proj)
    task_word = "task"   # the page's own noun for the thing the field names (`a task's chain`, `no task reference`)
    inst = next((f for f in lx.fields if f.endswith(" instant") and re.search(
        rf"^State \d+: \[[^\]]+\] MUST stamp {re.escape(f)} from the injected now\.$", text, re.M)
        and re.search(rf"^State \d+: EVERY {rec} MUST carry .*\b{re.escape(f)}\b", text, re.M)), None)
    if inst is None:
        return None
    ia = cf(lx, inst)
    others = [f for f in lx.fields if f.endswith(" instant") and f != inst]
    terminal = [x.strip() for x in re.split(r"\s+or\s+|,\s*", lx.terms.get("terminal status", "").split(" — ")[0])
                if x.strip() in lx.members]
    # the actions by what they do: those recording a new record (Assign, Reassign), the one answering `new <key>`
    # (Reassign), those standing a record in a terminal member with no successor (Recall, Recall For Task)
    acts = lx.actions
    by_key = [a for a in acts.values() if lx.key in a.inputs]
    task_in = {a.name: a.inputs.index(i) for a in acts.values() for i in a.inputs if i.replace(" ", "_") == lx.fields[fld]}
    moves = [a for a in acts.values() if f"new {lx.key}" in a.answers and lx.key in a.inputs]
    creates = [a for a in acts.values() if a.name in task_in and lx.key not in a.inputs
               and any(x == lx.key for x in a.answers)]
    # a move looked up by the task, not the key (Assignment's Reassign For Task: answers `new <key>`, takes the task
    # reference and the new holder): it hands the task on as the move does
    by_task = [a for a in acts.values() if f"new {lx.key}" in a.answers and lx.key not in a.inputs and a.name in task_in
               and len(a.inputs) == 2]
    # the input naming the holder: the one beside the key and the task (assign's assignee ref, reassign's new one)
    holder = {a.name: next((j for j, i in enumerate(a.inputs) if i != lx.key
                            and (a.name not in task_in or j != task_in[a.name])), None) for a in creates + moves + by_task}
    if len(moves) != 1 or not creates or any(v is None for v in holder.values()):
        return None
    mv = moves[0]
    ki = mv.inputs.index(lx.key)

    def task_of(a) -> str:
        # the task a call names: its input, or the task of the record its key addresses, as it stood before the call
        if a.name in task_in:
            return f"c.args[{task_in[a.name]}]"
        return f"c.before.find((b: any) => b.{key} === c.args[{a.inputs.index(lx.key)}])?.{tf}"
    ok = "c.out.tag === \"right\""
    if re.match(rf"^no {re.escape(fld)} carrying two {re.escape(st)} {re.escape(lx.records)}$", body):
        return (f"firstBad([...new Set(h.records().map((t: any) => t.{tf}))], (v) => h.records().filter((t: any) => "
                f"t.{tf} === v && t.{sf}.tag === {json.dumps(st)}).length > 1)")
    if re.match(rf"^An auditor MUST reconstruct an? {task_word}'s chain of responsibility from the {re.escape(lx.records)} "
                rf"carrying the {re.escape(fld)}, ordered by {re.escape(inst)}, earliest first, and then by recording "
                rf"commit$", body):
        # every holder the admitted calls gave the task, in order, is the chain's assignees (Invariant 9.1, 9.2); only
        # the last link stands in the state, each earlier one ended; each ended link carries its instant (State 3, 4)
        calls = " || ".join(f"(c.name === {json.dumps(a.name)} && {task_of(a)} === v)" for a in creates + moves + by_task)
        hj = "{ " + ", ".join(f"{json.dumps(n)}: {j}" for n, j in holder.items()) + " }"
        af = cf(lx, next(f for f, p in lx.fields.items() if p.replace("_", " ") in
                         [x for a in creates for x in [a.inputs[holder[a.name]]]]))
        carries = {m: cf(lx, f) for m in terminal for f in others
                   if re.search(rf"^State \d+: An? {re.escape(m)} {rec} MUST carry {re.escape(f)}\.$", text, re.M)}
        return (f"firstBad([...new Set(h.records().map((t: any) => t.{tf}))], (v) => {{ "
                f"const chain = h.records().filter((t: any) => t.{tf} === v).sort((a: any, b: any) => "
                f"rt.instantKey(a.{ia}) < rt.instantKey(b.{ia}) ? -1 : rt.instantKey(a.{ia}) > rt.instantKey(b.{ia}) ? 1 : 0); "
                f"const held = h.calls.filter((c: any) => {ok} && ({calls})).map((c: any) => c.args[({hj} as any)[c.name]]); "
                f"return JSON.stringify(held) !== JSON.stringify(chain.map((t: any) => t.{af})) "
                f"|| chain.slice(0, -1).some((t: any) => t.{sf}.tag === {json.dumps(st)}) "
                f"|| chain.some((t: any) => !present(t.{ia}) || (({json.dumps(carries)} as any)[t.{sf}.tag] && "
                f"!present(t[({json.dumps(carries)} as any)[t.{sf}.tag]]))); }})")
    if m := re.match(rf"^An auditor MUST read an? (?P<m>{alt(terminal)}) {rec} as the (?P<v>[a-z]+) call leaving the "
                     rf"{re.escape(fld)} with no (?P<s>[a-z-]+) {rec}$", body):
        # each admitted call that stands a record in the member with no successor: once it lands, no record in the state
        # carries its task (Operation 12)
        def stands_in(a) -> bool:
            return bool(re.search(rf"^Operation \d+: (?:IF .* THEN )?\[{re.escape(a.name)}\] MUST stand the {rec} in "
                                  rf"{re.escape(m['m'])}\b", text, re.M))
        rs = [a for a in acts.values() if stands_in(a) and a not in moves]
        if not rs or m["s"] != st:
            return None
        calls = " || ".join(f"c.name === {json.dumps(a.name)}" for a in rs)
        task = " : ".join(f"c.name === {json.dumps(a.name)} ? {task_of(a)}" for a in rs[:-1]) + \
            (" : " if len(rs) > 1 else "") + task_of(rs[-1])
        return (f"firstBad(h.calls.slice(-1).filter((c: any) => {ok} && ({calls})), (c: any) => {{ const v = {task}; "
                f"return h.records().some((t: any) => t.{tf} === v && t.{sf}.tag === {json.dumps(st)}); }})")
    if m := re.match(rf"^An auditor MUST read an? (?P<m>{alt(terminal)}) {rec} as handed on to the {rec} the transferring "
                     rf"call recorded for the same {re.escape(fld)}$", body):
        # each admitted transfer: the addressed record in the member, and one other record in its writes, in the state,
        # for the same task, recorded at the call's one reading, the call's answer naming it (Operation 18, 19, Inv 7.2)
        tr = next((cf(lx, f) for f in others if re.search(
            rf"^State \d+: An? {re.escape(m['m'])} {rec} MUST carry {re.escape(f)}\.$", text, re.M)), None)
        if tr is None:
            return None
        return (f"firstBad(h.calls.filter((c: any) => c.name === {json.dumps(mv.name)} && {ok}), (c: any) => {{ "
                f"const ws = c.out.value.writes.filter((w: any) => w.tag === \"record\").map((w: any) => w.value); "
                f"const old = ws.find((x: any) => x.{key} === c.args[{ki}]); "
                f"const nw = ws.filter((x: any) => x.{key} !== c.args[{ki}]); "
                f"return !old || old.{sf}.tag !== {json.dumps(m['m'])} || nw.length !== 1 || nw[0].{tf} !== old.{tf} "
                f"|| nw[0].{sf}.tag !== {json.dumps(st)} || JSON.stringify(val(old.{tr})) !== JSON.stringify(nw[0].{ia}) "
                f"|| c.out.value.answer !== nw[0].{key}; }})")
    if re.match(rf"^no {rec} whose {re.escape(lx.state_proj)} moved out of a terminal {re.escape(lx.state_proj)}$", body) \
            and terminal:
        return (f"firstBad(h.versionsByKey(), (vs) => vs.some((v: any, i: number) => i > 0 && "
                f"{json.dumps(terminal)}.includes(vs[i - 1].{sf}.tag) && v.{sf}.tag !== vs[i - 1].{sf}.tag))")
    if re.match(rf"^no {rec} carrying an instant that PRECEDES the {rec}'s {re.escape(inst)}$", body):
        oj = json.dumps([cf(lx, f) for f in others])
        return (f"firstBad(h.records(), (t: any) => {oj}.some((f: string) => present(t[f]) && "
                f"rt.instantKey(val(t[f])) < rt.instantKey(val(t.{ia}))))")
    if re.match(rf"^no {re.escape(lx.key)} carried by two {re.escape(lx.records)}$", body):
        # each admitted call that records a new record (Assign; Reassign beside the record its key addresses): no record
        # it writes as new carries a key a record carried before the call (the host's allocation alone is always fresh,
        # so the calls' own writes are what can break it)
        names = json.dumps([a.name for a in creates + moves])
        addressed = " : ".join([f"c.name === {json.dumps(a.name)} ? c.args[{a.inputs.index(lx.key)}]" for a in moves] +
                               ["undefined"])
        return (f"firstBad(h.calls.filter((c: any) => {ok} && {names}.includes(c.name)), (c: any) => {{ "
                f"const a = {addressed}; "
                f"return c.out.value.writes.some((w: any) => w.tag === \"record\" && w.value.{key} !== a && "
                f"c.before.some((b: any) => b.{key} === w.value.{key})); }})")
    return None


def grant_predicate(lx: R.Lexicon, body: str) -> str | None:
    """Permissions' Checks (build: Permissions, sitting 6): its status field, its pair (Term matches), the outcome of
    [Permitted] read against the store the call read (h.calls), and the store after each step (h.snaps)."""
    rec, F = re.escape(lx.record), alt(lx.fields)
    M = alt(m for m, of in lx.members.items() if of == lx.state)
    sf = T.lower_camel(lx.state_proj)
    key = cf(lx, lx.key) if lx.key in lx.fields else None
    fields = lambda s: [x.strip() for x in re.split(r",\s*|\s+and\s+|\s+AND\s+", s) if x.strip()]  # noqa: E731

    def known(fs):
        for f in fs:
            if f not in lx.fields:
                raise Stop(f"{f!r} is no field of the page")
        return [cf(lx, f) for f in fs]
    if m := re.match(rf"^An auditor MUST read EVERY {rec}'s (?P<fs>.+) from the database$", body):
        # every field the auditor reads, present on every record (State 2)
        return "firstBad(h.records(), (t) => !(" + " && ".join(f"present(t.{f})" for f in known(fields(m["fs"]))) + "))"
    if m := re.match(rf"^An auditor MUST read (?P<fs>.+) on EVERY (?P<m>{M}) {rec}$", body):
        return (f"firstBad(h.records(), (t) => t.{sf}.tag === {json.dumps(m['m'])} && !(" +
                " && ".join(f"present(t.{f})" for f in known(fields(m["fs"]))) + "))")
    # Permissions Final Critique 27 to 31: the checks read committed versions (Execution Contract Generation acceptance 1)
    if m := re.match(rf"^EVERY {rec}'s (?P<fs>[^,]+(?:, [^,]+)+,? and [^,]+) unchanged across EVERY committed version of "
                     rf"the {rec}$", body):
        # Check 1.3: each field of a list of three or more the same in every committed version of the record (one or
        # two fields: the forms below)
        fs = json.dumps(known(fields(m["fs"])))
        return (f"firstBad(h.versionsByKey(), (vs) => {fs}.some((f) => "
                f"new Set(vs.map((v) => JSON.stringify(v[f]))).size > 1))")
    if m := re.match(rf"^EVERY (?P<m>{M}) {rec}'s (?P<f>{F}) unchanged across EVERY committed version of the {rec} that "
                     rf"carries (?P=f)$", body):
        # Check 1.7 (Invariant 1.3): of the versions that carry the field, one value
        f = cf(lx, m["f"])
        return (f"firstBad(h.versionsByKey(), (vs) => vs[vs.length - 1].{sf}.tag === {json.dumps(m['m'])} && "
                f"new Set(vs.filter((v) => present(v.{f})).map((v) => JSON.stringify(v.{f}))).size > 1)")
    if (m := re.match(rf"^a read answering EVERY {rec} with a committed version$", body)) and "Read" in lx.actions \
            and key and (not lx.actions["Read"].inputs or (
                len(lx.actions["Read"].inputs) == 1
                and re.search(rf"\ban? {re.escape(lx.actions['Read'].inputs[0])} naming no field matches EVERY {rec}\b",
                              lx.terms.get(lx.actions["Read"].inputs[0], "")))):
        # Check 5.1 (Invariant 10.1): [Read], which takes no filter, answers every record any commit wrote; where it
        # takes one (Permissions since its Read took a filter), a filter naming no field, which its Term says matches
        # every record
        fn = T.lower_camel(lx.actions["Read"].sig)
        arg = ", {}" if lx.actions["Read"].inputs else ""
        return (f"(async () => {{ const r: any = await FNS[{json.dumps(fn)}](rt, {{ now: \"2026-11-30T12:00:00Z\", "
                f"{T.lower_camel(lx.records)}: h.records() }}{arg}); if (r.tag !== \"right\") return \"the read refused\"; "
                f"return firstBad(h.versionsByKey(), (vs) => !r.value.answer.some((x: any) => x.{key} === vs[0].{key})); }})()")
    if m := re.match(rf"^An auditor MUST reconstruct the {rec}s live at an instant from (?P<a>{F}) and (?P<b>{F}), each "
                     rf"read in the committed version the read answered from(?: \(.*\))?$", body):
        # Check 2.1 (Term live at an instant, since Final Critique 28): the start field at or before the instant, the
        # end field absent or at or after it, each read in the version a read at that instant answered. At each step's
        # reading: every record standing in the first state is live at the reading's instant; one live and not in it
        # was ended at that very instant; and a later reading's versions reconstruct the same records live then
        live = lx.terms.get("live at an instant", "")
        if not (f"{m['a']} at or before the instant" in live
                and f"{m['b']} either absent or at or after the instant" in live):
            raise Stop("no Term live at an instant reads the two fields as a start and an absent, at or later end")
        a, b = cf(lx, m["a"]), cf(lx, m["b"])
        first = json.dumps(next(mm for mm, o in lx.members.items() if o == lx.state))
        lv = (f"((at: string, t: any) => rt.instantKey(val(t.{a})) <= at && "
              f"!(present(t.{b}) && rt.instantKey(val(t.{b})) < at))")
        return (f"firstBad(h.snaps.map((s, i) => [s, i] as const), ([s, i]) => {{ const at = rt.instantKey(s.now); "
                f"const live = {lv}; "
                f"if (s.records.some((t: any) => t.{sf}.tag === {first} && !live(at, t))) return true; "
                f"if (s.records.some((t: any) => t.{sf}.tag !== {first} && live(at, t) && "
                f"rt.instantKey(val(t.{b})) !== at)) return true; "
                f"const was = s.records.filter((t: any) => live(at, t)).map((t: any) => t.{key}).sort(); "
                f"return h.snaps.slice(i + 1).some((s2: any) => JSON.stringify(s2.records.filter((t: any) => "
                f"s.records.some((u: any) => u.{key} === t.{key}) && live(at, t)).map((t: any) => t.{key}).sort()) "
                f"!== JSON.stringify(was)); }})")
    if m := re.match(rf"^EVERY {rec}'s (?P<fs>.+) unchanged across two readings$", body):
        fs = json.dumps(known(fields(m["fs"])))
        return (f"firstBad(h.versionsByKey(), (vs) => {fs}.some((f) => "
                f"new Set(vs.map((v) => JSON.stringify(v[f]))).size > 1))")
    if (m := re.match(rf"^no two {rec}s sharing an? (?P<k>{F})$", body)) and m["k"] == lx.key:
        return "firstBad([...h.creates.entries()], ([, n]) => n > 1)"
    if m := re.match(rf"^no (?P<m>{M}) {rec} carrying (?P<f>{F})$", body):
        return f"firstBad(h.records(), (t) => t.{sf}.tag === {json.dumps(m['m'])} && present(t.{cf(lx, m['f'])}))"
    if m := re.match(rf"^no {rec} whose {re.escape(lx.state_proj)} moved out of (?P<m>{M})$", body):
        return (f"firstBad(h.versionsByKey(), (vs) => {{ const i = vs.findIndex((v) => v.{sf}.tag === {json.dumps(m['m'])}); "
                f"return i >= 0 && vs.slice(i + 1).some((v) => v.{sf}.tag !== {json.dumps(m['m'])}); }})")
    if re.match(rf"^the {rec} set never shrinking across two readings$", body) and key:
        return (f"firstBad(h.snaps.slice(1).map((b, i) => [h.snaps[i], b]), ([a, b]) => "
                f"a.records.some((t: any) => !b.records.some((u: any) => u.{key} === t.{key})))")
    if m := re.match(rf"^An auditor MUST reconstruct the {rec}s standing in (?P<m>{M}) at a past instant from "
                     rf"(?P<a>{F}) and (?P<b>{F})$", body):
        # Term live at an instant: the start field at or before the instant, the end field absent or after it
        live = lx.terms.get("live at an instant", "")
        if not (f"{m['a']} at or before the instant" in live and f"{m['b']} either absent or after the instant" in live):
            raise Stop("no Term live at an instant reads the two fields as a start and an absent-or-later end")
        a, b = cf(lx, m["a"]), cf(lx, m["b"])
        return (f"firstBad(h.snaps, (s) => {{ const at = rt.instantKey(s.now); "
                f"const want = h.records().filter((t) => rt.instantKey(val(t.{a})) <= at && "
                f"!(present(t.{b}) && rt.instantKey(val(t.{b})) <= at)).map((t) => t.{key}).sort(); "
                f"const got = s.records.filter((t: any) => t.{sf}.tag === {json.dumps(m['m'])}).map((t: any) => t.{key}).sort(); "
                f"return JSON.stringify(want) !== JSON.stringify(got); }})")
    pair = [f for f in GT.matched_fields(lx)]
    if m := re.match(rf"^no two (?P<m>{M}) {rec}s sharing a pair$", body):
        if not pair or "pair" not in lx.terms:
            raise Stop("a pair with no Term pair and no Term matches over the record's fields")
        pk = " + '\\u0000' + ".join(f"t.{cf(lx, f)}" for f in pair)
        return (f"firstBad([h.records().filter((t) => t.{sf}.tag === {json.dumps(m['m'])})], (act) => "
                f"new Set(act.map((t) => {pk})).size !== act.length)")

    def outcome_act(member):
        of = lx.members.get(member, "")
        a = next((a for n, a in lx.actions.items() if of == f"the {n} outcome"), None)
        if a is None:
            raise Stop(f"{member} is no member of an action's outcome")
        ins = [GT.matched_input(lx, a, f) for f in pair]
        if not pair or None in ins:
            raise Stop(f"[{a.name}] takes no pair Term matches compares")
        # the call's pair against an active record of the store the call read; the window of the Check's proviso
        # holds of every call, since the harness reads the store at the call and no call comes between
        match = " && ".join(f"t.{cf(lx, f)} === c.args[{a.inputs.index(i)}]" for f, i in zip(pair, ins))
        first = next(mm for mm, o in lx.members.items() if o == lx.state)
        hit = f"c.before.some((t: any) => t.{sf}.tag === {json.dumps(first)} && {match})"
        return f"h.calls.filter((c: any) => c.name === {json.dumps(a.name)} && c.out.tag === \"right\")", hit
    if m := re.match(rf"^(?P<o>[a-z-]+) for a pair (?P<n>no|an) active {rec} matches, with no \[[^\]]+\].* between .+$", body):
        calls, hit = outcome_act(m["o"])
        neg = "!" if m["n"] == "no" else ""
        return f"firstBad({calls}, (c: any) => {neg}{hit} && c.out.value.answer !== {json.dumps(m['o'])})"
    if m := re.match(rf"^a matching active {rec} for EVERY (?P<o>[a-z-]+) answer the auditor's \[[^\]]+\] call "
                     rf"returns with no \[[^\]]+\].* between .+$", body):
        calls, hit = outcome_act(m["o"])
        return f"firstBad({calls}, (c: any) => c.out.value.answer === {json.dumps(m['o'])} && !{hit})"
    return None


def seam_predicate(lx: R.Lexicon, body: str, sv: str, sf: str) -> str | None:
    """Checks over an atom with a value the app supplies at the seam (Event Log): the forms read the recorded
    calls (h.calls: each call's name, arguments, supplied values, the store before it, and its answer) and the
    records in the order they landed (h.order). sv: the supplied value's name in the call; sf: the record's field
    it fills. None where no form here reads the Check."""
    rec, F = re.escape(lx.record), alt(lx.fields)
    acts = {a.name: GT.fn_name(a.sig) for a in lx.actions.values()}
    query_act = next((a for a in lx.actions.values() if lx.records in a.answers), None)
    by_key = next((a for a in lx.actions.values() if a.answers[:1] == [lx.record] and len(a.answers) == 2), None)
    q = json.dumps(query_act.name) if query_act else None
    seq = next((f for f in lx.fields if f.endswith("sequence number") and f in lx.fields), None)
    key, sfc = cf(lx, lx.key), cf(lx, sf)
    eqs = f"(a: any, b: any) => JSON.stringify(a) === JSON.stringify(b)"
    calls = lambda name: f"h.calls.filter((c: any) => c.name === {json.dumps(name)})"  # noqa: E731
    reads_ok = (f"{calls(query_act.name)}.filter((c: any) => c.out.tag === 'right')") if query_act else None
    sq = cf(lx, seq) if seq else None
    if m := re.match(rf"^EVERY {rec} with a committed version answered by EVERY read of the {rec}'s {re.escape(sf)} "
                     rf"whose query the {rec} matches$", body):
        if not query_act:
            return None
        return (f"firstBad({reads_ok}, (c: any) => c.before.some((e: any) => ({eqs})(e.{sfc}, c.seam.{sv}) && "
                f"rt.queryMatches(c.args[0], e) && !c.out.value.answer.some((x: any) => x.{key} === e.{key})))")
    if re.match(rf"^EVERY {rec} field of EVERY {rec} unchanged across EVERY committed version of the {rec}$", body):
        return "firstBad(h.versionsByKey(), (vs) => new Set(vs.map((v: any) => JSON.stringify(v))).size > 1)"
    if m := re.match(rf"^no two landed {rec}s of one {re.escape(sf)} sharing an? (?P<f>{F})$", body):
        f = cf(lx, m["f"])
        return (f"firstBad(h.order, (e: any) => h.order.filter((o: any) => ({eqs})(o.{sfc}, e.{sfc}) && "
                f"o.{f} === e.{f} && o.{key} !== e.{key}).length > 0)")
    if m := re.match(rf"^no two {rec}s sharing an? (?P<f>{F})$", body):
        f = cf(lx, m["f"])
        return f"firstBad(h.order, (e: any) => h.order.filter((o: any) => o.{f} === e.{f}).length > 1)"
    if m := re.match(rf"^a landed {rec}'s (?P<f>{F}) above EVERY (?P=f) an earlier landed {rec} of the {rec}'s "
                     rf"{re.escape(sf)} carries$", body):
        f = cf(lx, m["f"])
        return (f"firstBad(h.order.map((e: any, i: number) => [e, h.order.slice(0, i)]), ([e, before]: any) => "
                f"before.some((o: any) => ({eqs})(o.{sfc}, e.{sfc}) && o.{f} >= e.{f}))")
    if (m := re.match(rf"^a read answering the {rec}s by (?P<f>{F}), rising$", body)) and query_act:
        f = cf(lx, m["f"])
        return (f"firstBad({reads_ok}, (c: any) => c.out.value.answer.some((e: any, i: number, xs: any[]) => "
                f"i > 0 && xs[i - 1].{f} >= e.{f}))")
    if re.match(r"^IF no event landing in the stream EXISTS between the two commits at which two reads of one stream "
                r"and one query answer THEN an auditor MUST find the two reads, each as of the commit the read answers "
                r"at, answering alike$", body) and query_act and lx.record == "event" and sf == "stream":
        return (f"firstBad({reads_ok}.map((c: any, i: number, xs: any[]) => [c, xs.slice(0, i)]), ([c, before]: any) => "
                f"before.some((b: any) => ({eqs})(b.seam.{sv}, c.seam.{sv}) && ({eqs})(b.args[0], c.args[0]) && "
                f"!c.before.some((e: any) => ({eqs})(e.{sfc}, c.seam.{sv}) && !b.before.some((o: any) => o.{key} === e.{key})) "
                f"&& !({eqs})(b.out.value.answer, c.out.value.answer)))")
    if re.match(rf"^a read answering an empty sequence for a well-formed query matching nothing$", body) and query_act:
        return (f"firstBad({calls(query_act.name)}, (c: any) => !rt.isMalformed{T.camel(sv)}(c.seam.{sv}) && "
                f"!rt.isMalformedQuery(c.args[0]) && !c.before.some((e: any) => ({eqs})(e.{sfc}, c.seam.{sv}) && "
                f"rt.queryMatches(c.args[0], e)) && !(c.out.tag === 'right' && c.out.value.answer.length === 0))")
    if (m := re.match(r"^a read answering (?P<m>[a-z-]+) for a malformed query$", body)) and query_act:
        return (f"firstBad({calls(query_act.name)}, (c: any) => !rt.isMalformed{T.camel(sv)}(c.seam.{sv}) && "
                f"rt.isMalformedQuery(c.args[0]) && !(c.out.tag === 'left' && c.out.value.tag === "
                f"{json.dumps(T.lower_camel(m['m']))}))")
    if re.match(rf"^no read answering an? {rec} of an? {re.escape(sf)} other than the {re.escape(sv_phrase(lx, sv))}$",
                body) and query_act:
        return (f"firstBad({reads_ok}, (c: any) => c.out.value.answer.some((e: any) => !({eqs})(e.{sfc}, c.seam.{sv})))")
    if m := re.match(rf"^\[(?P<a>[^\]]+)\] answering (?P<m>[a-z-]+) for a malformed {re.escape(sv_phrase(lx, sv))}$", body):
        if m["a"] not in acts:
            return None
        return (f"firstBad({calls(m['a'])}, (c: any) => rt.isMalformed{T.camel(sv)}(c.seam.{sv}) && "
                f"!(c.out.tag === 'left' && c.out.value.tag === {json.dumps(T.lower_camel(m['m']))}))")
    if by_key and re.match(rf"^\[{re.escape(by_key.name)}\] answering the landed {rec} of the "
                           rf"{re.escape(sv_phrase(lx, sv))} that carries the {re.escape(lx.key)} the call carries, "
                           rf"none where no landed {rec} of the {re.escape(sv_phrase(lx, sv))} carries the "
                           rf"{re.escape(lx.key)} the call carries, and no change to the log$", body):
        return (f"firstBad({calls(by_key.name)}, (c: any) => {{ const e = c.before.find((o: any) => o.{key} === c.args[0] "
                f"&& ({eqs})(o.{sfc}, c.seam.{sv})); return c.out.tag !== 'right' || c.out.value.writes.length > 0 || "
                f"!({eqs})(c.out.value.answer, e ? {{ tag: {json.dumps(T.lower_camel(lx.record))}, value: e }} : "
                f"{{ tag: {json.dumps(T.lower_camel(by_key.answers[1]))} }}); }})")
    if m := re.match(rf"^the first landed {rec} of EVERY {re.escape(sf)} carrying (?P<f>{F}) (?P<n>one)$", body):
        f = cf(lx, m["f"])
        return (f"firstBad(h.order.filter((e: any, i: number) => !h.order.slice(0, i).some((o: any) => "
                f"({eqs})(o.{sfc}, e.{sfc}))), (e: any) => e.{f} !== 1)")
    return None


def sv_phrase(lx: R.Lexicon, sv: str) -> str:
    """The Term phrase of a supplied value from its camel name (suppliedStream -> supplied stream)."""
    return next((t for t in lx.terms if T.lower_camel(t) == sv), sv)


def asked_vals(lx: R.Lexicon, inp: str) -> list:
    """The values a call carries as the input to ask for something, each a Term of the page (Credential's Term no
    expiry, Operation 85, 86), spelled as the test runtime spells them (testdata/test-runtime.ts.txt, rt.<term>)."""
    shared = (GT.HERE / "testdata" / "test-runtime.ts.txt").read_text(encoding="utf-8")
    out = []
    for t, d in sorted(lx.terms.items()):
        m = R.ASKED.match(d)
        if m and lx.fields.get(m.group(1)) == inp.replace(" ", "_"):
            v = re.search(rf"^\s*{T.lower_camel(t)}: (\"[^\"]*\"),", shared, re.M)
            if not v:
                raise SystemExit(f"gen_checks: Term {t}: the test runtime spells no rt.{T.lower_camel(t)}")
            out.append(json.loads(v.group(1)))
    return out


def pools(lx: R.Lexicon, text: str, grp: dict, res: dict, run: dict | None = None) -> dict:
    """Per action, per input: the witness values (JSON) and the runtime kinds ('key', 'text-of-store')."""
    out = {}
    sk = seam_key(lx)
    for name, act in lx.actions.items():
        guards = [(g, g if g.get("seam") else res[g["label"]]) for g in grp[name]["guard"]]
        per = {}
        structured = GT.structured_examples(lx, text, act)
        for i in act.inputs:
            vals, kinds = [], []
            fs = set()
            if sk and i == sk[1]:
                # the token whose digest the seam supplies (Invitation's resolving writes): the tokens of the records
                # the calls made (kind token: `tok <key>`, built in the run), one no record carries, blank, malformed
                # and one over the cap
                caps = [GT.bound_value(a["right"]) for _, r in guards for conj in GT.disjuncts(r["cond"]) for a in conj
                        if "cmp" in a and GT.form(a) == "exceeds" and GT.side_input(a["left"]) == i]
                per[i] = {"vals": ["tok t99", GT.BLANK, GT.MALFORMED] + ["x" * (caps[0] + 1)] * bool(caps),
                          "kinds": ["token"]}
                continue
            if (ks := GT.kinds_of(lx, text, i)):
                # a value a Term lists (Term recognized kinds): each listed one, twice, and one it does not list
                per[i] = {"vals": ks + ks + ["cleanup", GT.BLANK, GT.MALFORMED], "kinds": []}
                continue
            if GT.date_input(lx, i):
                # a calendar date the call carries (Due Date's due day): dates of the range, a leap day, one the
                # calendar holds no day for, one below the range, and the edge cases
                per[i] = {"vals": [GT.DATE_OK, GT.DATE_OK, "2026-12-10", "2028-02-29", GT.DATE_NOT, GT.DATE_BELOW,
                                   "not a date", GT.BLANK, GT.MALFORMED], "kinds": []}
                continue
            if GT.instant_term(lx, i):
                # an instant the call carries (Term window start, window end): the sequences' span, now, and the edge cases
                per[i] = {"vals": [GT.T0, GT.T0, "2026-11-20T12:00:00Z", GT.LATER, GT.LATER, GT.BLANK, "not an instant"],
                          "kinds": []}
                continue
            if GT.paired_term(lx, i):
                # a structured pair the call may leave out (Term continuation key): none, a well-formed one, a malformed one
                per[i] = {"vals": [None, None, GT.PAIR_GOOD, GT.PAIR_BAD], "kinds": []}
                continue
            rg = next((GT.range_default(t, lx) for t, d in lx.terms.items()
                       if re.match(rf"the deployment's admitted range for an? {re.escape(i)}\b", d)), None)
            if rg:
                # a whole number in a range the deployment admits (Invitation's lifespan): none (the default takes
                # its place), each end, a value inside, one past each end, zero
                per[i] = {"vals": [None, None, rg[0], rg[0], rg[0] * 3, rg[1], rg[0] - 1, rg[1] + 1, 0], "kinds": []}
                continue
            if i in lx.fields and T.field_type(lx, i) == {"literal": "binary"}:
                # bytes: a few, none, omitted, no bytes at all, and one over the cap (built in the test: {$bytes: n})
                cap = next((GT.bound_value({"text": b, "detail": {"term": lx.terms.get(b, "")}})
                            for b in lx.terms if b.endswith("cap") and "bytes where a deployment declares none"
                            in lx.terms.get(b, "")), None)
                per[i] = {"vals": [[97, 98, 99], [], [120], None, 42] + ([{"$bytes": cap + 1}] if cap else []),
                          "kinds": []}
                continue
            if i in structured:
                # a structured input: the page's own two examples, an open range and a second range
                good, bad = structured[i]
                k = next(iter(good))
                per[i] = {"vals": [good, bad, {k: [1]}, {k: [2, 3]}], "kinds": []}
                continue
            if i in act.optional and any(f.endswith(" instant") and pj == i.replace(" ", "_") for f, pj in lx.fields.items()):
                # an optional instant the call may supply (Credential's expiry): a later instant, none (the default
                # takes its place), a past one (refused), and a malformed one
                per[i] = {"vals": [GT.LATER, GT.LATER, "  ", GT.T0, GT.MALFORMED] + asked_vals(lx, i), "kinds": []}
                continue
            for _, r in guards:
                try:
                    for a in (a for conj in GT.disjuncts(r["cond"]) for a in conj):
                        f = GT.form(a)
                        src = a["pred"]["detail"]["of"]["detail"]["input"] if f == "malformed" else \
                            GT.side_input(a["pred"]["detail"]["left"]) if f == "matches-another" else \
                            a["exists"][1]["detail"]["input"] if f == "absent" else \
                            GT.side_input(a.get("left", {})) if "cmp" in a else None
                        if src == i:
                            fs.add(f)
                            if f == "exceeds":
                                vals.append("x" * (GT.bound_value(a["right"]) + 1))
                                vals.append("y" * GT.bound_value(a["right"]))
                except GT.Stop:
                    pass
            if run and i == run["item"]:
                vals += ["a", "b", "c", "z"]   # the items a run orders, and one no entry carries
            elif run and run["to"] == i:
                per[i] = {"vals": [run["first"] - 1, run["first"], run["first"] + 1, run["first"] + 2, run["first"] + 4,
                                   GT.MALFORMED], "kinds": []}
                continue
            elif i == lx.key:
                kinds.append("key")
                vals.append("t99")
            elif lx.key not in lx.fields and i in lx.keys and not run:
                # a part of a key of several parts (Deletion Record's destroyed pattern, destroyed id): two values,
                # and the parts the store's records carry
                vals += [f"{i} one", f"{i} two"]
                kinds.append("text-of-store")
            elif i.endswith(" id"):
                vals += ["l1", "l2"]
            elif "a duration" in lx.terms.get(i, ""):
                vals += [None, "P6D", "PT1M", "a week or so"]
            elif (t := next((t for t in GT.EXAMPLES if t in lx.terms and re.search(
                    rf"\bthe normalized {re.escape(i)} IS NOT IN the {re.escape(t)}\b", text)), None)):
                # an input a set an outside standard defines must hold (Profile's email): two members, the first padded
                # and in capitals as a person types it (the page's own example, `"  Ana@Example.com "`), a non-member,
                # and a member over the cap
                a, b = GT.EXAMPLES[t][0]("ana"), GT.EXAMPLES[t][0]("bo")
                vals = [x for x in vals if not x.startswith("y")] + [a, b, f"  {a.title()} ", GT.EXAMPLES[t][1]]
                caps = [GT.bound_value(a2["right"]) for _, r in guards for conj in GT.disjuncts(r["cond"]) for a2 in conj
                        if "cmp" in a2 and GT.form(a2) == "exceeds" and GT.side_input(a2["left"]) == i]
                if caps:
                    tail = GT.EXAMPLES[t][0]("")
                    vals.append("x" * (caps[0] + 1 - len(tail)) + tail)
                kinds.append("text-of-store")
            else:
                vals += [f"{i} one", f"{i} two", f"  {i} one "]
                kinds.append("text-of-store")
            if "blank" in fs or i not in (lx.key,) and not i.endswith(" id"):
                vals.append(GT.BLANK)
            vals.append(GT.MALFORMED)
            per[i] = {"vals": vals, "kinds": kinds}
        out[name] = {"fn": GT.fn_name(act.sig), "inputs": act.inputs, "pools": per}
    return out


def seam_key(lx: R.Lexicon) -> tuple[str, str] | None:
    """(the key, the input it is the digest of) where the key is computed at the seam from an input no record stores
    (Invitation's `Term token digest: the digest of an invitation token, computed at the seam`), else None."""
    if len(lx.keys) != 1 or any(lx.keys[0] in a.inputs for a in lx.actions.values()):
        return None
    m = re.match(r"the digest of an? ([a-z ]+?), computed at the seam\b", lx.terms.get(lx.keys[0], ""))
    return (lx.keys[0], m.group(1)) if m and any(m.group(1) in a.inputs for a in lx.actions.values()) else None


def harness(lx: R.Lexicon, ps: dict, edit_action: str | None, desc_field: str | None,
            creator: str | None = None, seam: dict | None = None, rows: list | None = None,
            run: dict | None = None, calls: bool = False, snaps: bool = False, awaits: bool = False) -> str:
    if run:
        return run_harness(lx, ps, run)
    # a key of several parts (Deletion Record's destroyed pattern and destroyed id): the store keyed by their JSON
    multi = lx.key not in lx.fields and len(lx.keys) > 1
    key = cf(lx, lx.key) if not multi else None
    kx = (lambda v: f"{v}.{key}") if not multi else (lambda v: f"KEY({v})")
    key_fn = ("const KEY = (v: any) => JSON.stringify([" + ", ".join(f"v.{cf(lx, k)}" for k in lx.keys) + "]);\n"
              if multi else "")
    sk = seam_key(lx)
    # the store's value a text input draws: the description, the key, or for a key of several parts each input's own
    store_of = f"t.{cf(lx, desc_field) if desc_field else key}" if not multi else \
        "t[" + json.dumps({k: cf(lx, k) for k in lx.keys}) + "[i] ?? " + json.dumps(cf(lx, lx.keys[0])) + "]"
    alloc = f"allocated{T.camel(lx.record)}Id"
    tok_pool, tok_inj, step_ms = "", "", 60000
    if sk:
        # the seam's digest of the call's token (the token `tok <key>` digests to <key>; any other to `d <token>`), and
        # on a call that records one, the token and its digest the seam allocates; the store keyed by the digest
        alloc = f"allocated{T.camel(sk[0])}"
        tok = T.lower_camel(sk[1])
        tok_pool = ', ...(p.kinds.includes("token") ? [...keys, ...keys].map((k) => `tok ${k}`) : [])'
        tok_inj = (f', {T.lower_camel(sk[0])}: ((t: any) => typeof t === "string" && t.startsWith("tok ") ? t.slice(4) : '
                   f'`d ${{t}}`)(args[a.inputs.indexOf({json.dumps(sk[1])})]), allocated{T.camel(sk[1])}: `tok n${{next}}`')
        if f"{lx.record} id" in lx.fields and f"{lx.record} id" != sk[0]:
            # the record's id the host allocates beside the digest it is keyed by (Invitation's invitation id, Identity
            # 15), as the runner draws each allocated value for a call
            tok_inj += f', allocated{T.camel(lx.record)}Id: `i${{next}}`'
        if any(re.match(r"the window reading of ", d) for d in lx.terms.values()):
            step_ms = 1800000   # half an hour a step, so a window of an hour or more opens and lapses within a sequence
    # an atom with a value the app supplies at the seam, or an owner's rows (Event Log): each call picks a supplied
    # value from SEAM, the rows the calls wrote are injected and kept, and every call is recorded with the store as
    # it stood (h.calls) so the Checks that read a read's answer can; none of this is written for an atom without
    x = bool(seam or rows or calls)
    seam = seam or {}
    rows = rows or []
    x_fields = " calls: any[] = []; order: any[] = []; writes = 0; rows = new Map<string, Map<string, any>>();" if x else ""
    x_consts = (f"const SEAM: any = {json.dumps(seam)};\nconst ROWS: any = {json.dumps({t: n for t, _, n in rows})};\n"
                "const bytesOf = (v: any) => (v && typeof v === \"object\" && \"$bytes\" in v ? Array(v.$bytes).fill(97) : v);\n"
                if x else "")
    x_pick = "".join(f"\n    const {k} = pick(SEAM.{k});" for k in seam)
    x_inj = "".join(f", {k}" for k in seam) + "".join(f", {lst}: [...(h.rows.get({json.dumps(t)})?.values() ?? [])]"
                                                      for t, lst, _ in rows)
    x_arg = "bytesOf(pick(pool))" if x else "pick(pool)"
    x_call = ("\n    h.calls.push({ name, args, seam: { " + ", ".join(seam) + " }, before: h.records(), writes: h.writes, out: r });"
              if x else "")
    x_rows = ("""
      else if (ROWS[w.tag]) { const m = h.rows.get(w.tag) ?? new Map<string, any>(); m.set(JSON.stringify(w.value[ROWS[w.tag]]), w.value); h.rows.set(w.tag, m); }"""
              if x else "")
    x_rec = " h.order.push(w.value); h.writes++;" if x else ""
    # the creating action's writes, counted by key, where a Check reads them (h.creates)
    creates_field = " creates = new Map<string, number>();" if creator else ""
    # a take-out of the record itself, keyed by a value the call names (Due Date's `[Clear] MUST take out the due date
    # carrying the item reference`): its key read from it; otherwise the write carries the key
    take = kx("w.value") if re.search(rf"MUST take out the {re.escape(lx.record)} carrying the ", lx.text) else "w.value"
    # the store after each step, with the step's instant, where a Check reads past readings (h.snaps)
    snaps_field = " snaps: any[] = [];" if snaps else ""
    snaps_step = "\n    h.snaps.push({ now: inj.now, records: h.records() });" if snaps else ""
    is_creator = f"{json.dumps(creator)}.includes(name)" if isinstance(creator, list) else f"name === {json.dumps(creator)}"
    # where several actions create (Credential's Register and Rotate, whose write list also holds the prior credential),
    # a create is a record written under the key the host allocated for the call
    new_only = f" && {kx('w.value')} === inj.{alloc}" if isinstance(creator, list) else ""
    # the deployment's functions the host runs at the seam (Credential's derivation and check functions): mostly the
    # admitting answer, with each other answer drawn now and then, so the sequences reach both arms
    fn_inj = ""
    for t, (k, f) in sorted(GT.seam_fns(lx).items()):
        if k == "derive":
            fn_inj += (f", {T.lower_camel(t)}: {{ tag: pick([\"derived\", \"derived\", \"derived\", \"refused\", "
                       f"\"noFunction\"]) }}, {T.lower_camel('derived ' + f)}: `v${{next}}`")
        else:
            fn_inj += (f", {T.lower_camel(t)}: (_v: unknown) => ({{ tag: pick([\"match\", \"match\", \"noMatch\", "
                       f"\"refused\"]) }})")
    creates_step = (f"""
    if ({is_creator}) for (const w of r.value.writes) if (w.tag === "record"{new_only}) {{
      const k = {kx('w.value')}; h.creates.set(k, (h.creates.get(k) ?? 0) + 1 + (h.versions.has(k) || h.deleted.has(k) ? 1 : 0)); }}""" if creator else "")
    return f"""
// -- the property harness: seeded call sequences over an applied store (gen_checks.py) --
const present = (v: any) => v !== undefined && v !== null && !(typeof v === "object" && v.tag === "none");
const val = (v: any) => (v && typeof v === "object" && "tag" in v ? v.value : v);
const firstBad = (xs: any[], bad: (x: any) => boolean) => {{ const x = xs.find(bad); return x === undefined ? null : JSON.stringify(x).slice(0, 300); }};
const mulberry32 = (a: number) => () => {{ a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }};
{x_consts}{key_fn}const ACTIONS: any = {json.dumps(ps)};
const FNS: any = {{ {", ".join(f"{json.dumps(v['fn'])}: {v['fn']}" for v in ps.values())} }};
class History {{
  store = new Map<string, any>(); versions = new Map<string, any[]>(); deleted = new Set<string>();
  edits: any[] = []; journal: any[] = [];{creates_field}{snaps_field}{x_fields}
  records() {{ return [...this.store.values()]; }}
  versionsByKey() {{ return [...this.versions.values()]; }}
}}
async function run(seed: number, steps: number, checks: ((h: History) => string | null)[]) {{
  const bads: (string | null)[] = checks.map(() => null);
  const rnd = mulberry32(seed); const h = new History(); let next = 1;
  const pick = (xs: any[]) => xs[Math.floor(rnd() * xs.length)];
  const t0 = Date.parse("2026-11-20T09:00:00Z");
  for (let s = 0; s < steps; s++) {{
    const name = pick(Object.keys(ACTIONS)); const a = ACTIONS[name];{x_pick}
    const args = a.inputs.map((i: string) => {{
      const p = a.pools[i]; const keys = [...h.store.keys()];
      const fromStore = p.kinds.includes("text-of-store") ? h.records().map((t: any) => {store_of}) : [];
      const pool = [...p.vals, ...(p.kinds.includes("key") ? [...keys, ...keys, ...h.deleted] : []){tok_pool}, ...fromStore, ...fromStore];
      return {x_arg};
    }});
    const inj = {{ now: new Date(t0 + s * {step_ms}).toISOString().replace(".000Z", "Z"), {alloc}: `n${{next}}`,
      {T.lower_camel(lx.records)}: h.records(){x_inj}{fn_inj}{tok_inj} }};
    const r: any = await FNS[a.fn](rt, inj, ...args);{x_call}
    if (r.tag !== "right") continue;{creates_step}
    if (r.value.writes.some((w: any) => w.tag === "record" && {kx('w.value')} === inj.{alloc})) next++;
    if (name === {json.dumps(edit_action)}) {{
      const before = h.store.get(args[0]);
      const w = r.value.writes.find((w: any) => w.tag === "record");
      h.edits.push({{ before, after: w ? w.value : undefined, answer: r.value.answer, input: args[1] }});
    }}
    for (const w of r.value.writes) {{
      if (w.tag === "record") {{ h.store.set({kx('w.value')}, w.value);
        h.versions.set({kx('w.value')}, [...(h.versions.get({kx('w.value')}) ?? []), w.value]);{x_rec} }}
      else if (w.tag === "takeOut") {{ h.store.delete({take}); h.deleted.add({take}); }}{x_rows}
      else h.journal.push(w.value);
    }}{snaps_step}
    for (const [i, check] of checks.entries()) {{
      if (bads[i] !== null) continue;
      const bad = {"await " if awaits else ""}check(h);
      if (bad) bads[i] = `seed ${{seed}} step ${{s}} ([${{name}}] ${{JSON.stringify(args).slice(0, 120)}}): ${{bad}}`;
    }}
    if (bads.every((b) => b !== null)) break;
  }}
  return bads;
}}
// No check moves a call, so each sequence runs once and every check is read at every step of it; a check's answer
// is its first failure in seed order, as a run of its own would find. Sequences run eight at a time.
const CHECKS: ((h: History) => string | null)[] = [];
let answers: Promise<(string | null)[]> | null = null;
const property = async (i: number) => {{
  answers ??= (async () => {{
    const out: (string | null)[] = CHECKS.map(() => null);
    for (let seed = 1; seed <= {SEEDS}; seed += 8) {{
      const runs = await Promise.all(Array.from({{ length: Math.min(8, {SEEDS} - seed + 1) }}, (_, k) => run(seed + k, {STEPS}, CHECKS)));
      for (const bads of runs) bads.forEach((b, j) => {{ out[j] ??= b; }});
    }}
    return out;
  }})();
  return (await answers)[i];
}};
"""


def run_harness(lx: R.Lexicon, ps: dict, run: dict) -> str:
    """The harness for an atom keyed by several fields with a run (Ordering): the store keyed by every key field, a
    take out carrying the record, no allocated key; and two views the run's Checks read: each record's first version
    with the count of its group's others at that version (h.firsts), and each group's sequence of item keys after
    every call that changed it (h.seqs, h.seqPairs)."""
    keys = [cf(lx, k) for k in lx.keys]
    K = "JSON.stringify([" + ", ".join(f"r.{k}" for k in keys) + "])"
    gk, ik, f = run["gk"], run["ik"], run["f"]
    return f"""
// -- the property harness: seeded call sequences over an applied store (gen_checks.py, a key of several fields) --
const present = (v: any) => v !== undefined && v !== null && !(typeof v === "object" && v.tag === "none");
const firstBad = (xs: any[], bad: (x: any) => boolean) => {{ const x = xs.find(bad); return x === undefined ? null : JSON.stringify(x).slice(0, 300); }};
const mulberry32 = (a: number) => () => {{ a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }};
const ACTIONS: any = {json.dumps(ps)};
const FNS: any = {{ {", ".join(f"{json.dumps(v['fn'])}: {v['fn']}" for v in ps.values())} }};
const K = (r: any) => {K};
class History {{
  store = new Map<string, any>(); firsts: any[] = []; seqs = new Map<string, string[][]>();
  records() {{ return [...this.store.values()]; }}
  seqOf(g: string) {{ return this.records().filter((t) => t.{gk} === g).sort((a, b) => a.{f} - b.{f}).map((t) => t.{ik}); }}
  seqPairs() {{ return [...this.seqs.values()].flatMap((vs) => vs.slice(1).map((v, i) => [vs[i], v])); }}
}}
async function run(seed: number, steps: number, checks: ((h: History) => string | null)[]) {{
  const bads: (string | null)[] = checks.map(() => null);
  const rnd = mulberry32(seed); const h = new History();
  const pick = (xs: any[]) => xs[Math.floor(rnd() * xs.length)];
  const t0 = Date.parse("2026-11-20T09:00:00Z");
  for (let s = 0; s < steps; s++) {{
    const name = pick(Object.keys(ACTIONS)); const a = ACTIONS[name];
    const args = a.inputs.map((i: string) => pick(a.pools[i].vals));
    const inj = {{ now: new Date(t0 + s * 60000).toISOString().replace(".000Z", "Z"), {T.lower_camel(lx.records)}: h.records() }};
    const r: any = await FNS[a.fn](rt, inj, ...args);
    if (r.tag !== "right") continue;
    const touched = new Set<string>();
    for (const w of r.value.writes) {{
      const k = K(w.value);
      if (w.tag === "record") {{
        if (!h.store.has(k)) h.firsts.push({{ rec: w.value, others: h.records().filter((t) => t.{gk} === w.value.{gk}).length }});
        h.store.set(k, w.value); touched.add(w.value.{gk});
      }} else if (w.tag === "takeOut") {{ h.store.delete(k); touched.add(w.value.{gk}); }}
    }}
    for (const g of touched) {{
      const vs = h.seqs.get(g) ?? []; const now = h.seqOf(g);
      if (!vs.length || JSON.stringify(vs[vs.length - 1]) !== JSON.stringify(now)) h.seqs.set(g, [...vs, now]);
    }}
    for (const [i, check] of checks.entries()) {{
      if (bads[i] !== null) continue;
      const bad = check(h);
      if (bad) bads[i] = `seed ${{seed}} step ${{s}} ([${{name}}] ${{JSON.stringify(args).slice(0, 120)}}): ${{bad}}`;
    }}
    if (bads.every((b) => b !== null)) break;
  }}
  return bads;
}}
const CHECKS: ((h: History) => string | null)[] = [];
let answers: Promise<(string | null)[]> | null = null;
const property = async (i: number) => {{
  answers ??= (async () => {{
    const out: (string | null)[] = CHECKS.map(() => null);
    for (let seed = 1; seed <= {SEEDS}; seed += 8) {{
      const runs = await Promise.all(Array.from({{ length: Math.min(8, {SEEDS} - seed + 1) }}, (_, k) => run(seed + k, {STEPS}, CHECKS)));
      for (const bads of runs) bads.forEach((b, j) => {{ out[j] ??= b; }});
    }}
    return out;
  }})();
  return (await answers)[i];
}};
"""


def run_names(lx: R.Lexicon, text: str) -> dict | None:
    r = GT.read_run(text, lx)
    if not r or lx.key in lx.fields:
        return None
    item = next(k for k in lx.keys if k != r["group"])
    grp = next((g for g, k in lx.identities.items() if k == r["group"]), None)
    to = next((i for a in lx.actions.values() for i in a.inputs if i not in lx.fields
               and re.search(rf"— an? \[{re.escape(r['field'].title())}\]", lx.terms.get(i, ""))), None)
    return {"grp": grp, "gkey": r["group"], "item": item, "fld": r["field"], "first": r["first"], "to": to,
            "gk": cf(lx, r["group"]), "ik": cf(lx, item), "f": cf(lx, r["field"])}


def gen_checks(lx: R.Lexicon, text: str, res: dict, grp: dict) -> tuple[str, list[str], int]:
    """(the harness and tests, stops, the number of tests)."""
    # the edit-like action: the one whose guard compares an input with the addressed record's field (differs)
    edit_action, desc_field = None, None
    for name in lx.actions:
        for g in grp[name]["guard"]:
            try:
                for a in GT.atoms((g if g.get("seam") else res[g["label"]])["cond"]):
                    if GT.form(a) == "differs":
                        edit_action, desc_field = name, a["right"]["detail"]["field"]
            except GT.Stop:
                pass
    run = run_names(lx, text)
    ps = pools(lx, text, grp, res, run)
    m = re.search(rf"allocate the {re.escape(lx.key)} for \[(?P<a>[^\]]+)\]", text) or \
        re.search(rf"MUST NOT supply an? {re.escape(lx.key)} to \[(?P<a>[^\]]+)\]", text)   # Permissions Identity 4
    creator = m["a"] if m else None
    if creator is None:
        # `An admitted register MUST assign a fresh credential id`, `... rotate MUST assign the successor a fresh
        # credential id` (Credential Operation 9, 58): every action whose rules assign the key creates a record
        made = [a for a in lx.actions if any(
            sh and sh[0]["shape"] == "effect" and sh[0]["detail"].get("verb") == "assign"
            and any((x.get("detail") or {}).get("as") == lx.key for x in sh[1:])
            for e in grp[a]["effect"] for sh in [(res.get(e["label"]) or {}).get("shapes") or []])]
        creator = made or None
    if creator is None:
        # `[Create] MUST record EXACTLY ONE notification per successful call` (Notification Operation 1), the key the
        # host allocates at the seam with no action named (Identity 2): every action whose rules record a new record
        made = [a for a in lx.actions if any(
            sh and sh[0]["shape"] == "effect" and sh[0]["detail"].get("verb") == "record"
            and any(x["shape"] == "lookup" and (x.get("detail") or {}).get("new")
                    and (x.get("detail") or {}).get("record") == lx.record for x in sh[1:])
            for e in grp[a]["effect"] for sh in [(res.get(e["label"]) or {}).get("shapes") or []])]
        creator = (made[0] if len(made) == 1 else made) or None
    tests, stops = [], []
    # the harness calls with text inputs and injects no value the app supplies at the seam and no owner's rows: on an
    # atom that takes either (Event Log's supplied stream, its bytes), every call would refuse and a Check would hold
    # of an empty log. It stops each Check instead, until the harness takes them.
    seam = [t for t, d in lx.terms.items() if re.match(r"the ([a-z ]+?) the app supplies at the seam\b", d)]
    bins = [i for a in lx.actions.values() for i in a.inputs
            if i in lx.fields and GT.T.field_type(lx, i) == {"literal": "binary"}]
    # the supplied values a call picks from (a well-formed one of the page's examples, a second, and a malformed
    # empty one), and the owners' rows the calls write
    sup = {T.lower_camel(t): [list(GT.LEDGER), list(b"fees"), []] for t in seam}
    rows = [(T.lower_camel(f"{o} {n}"), T.lower_camel(f"{o} {n}") + "s", cf(lx, n)) for (o, n) in T.per_rows(lx)]
    sv = next(iter(sup), None)
    sf = next((m.group(1) for t, d in lx.terms.items() if (m := re.match(r"the ([a-z ]+?) the app supplies at the seam\b", d))), None)
    # an atom keeping a record of its own beside the main one (lower_types.other_records: Actor Identity's actor) reads
    # it, and its registry and mechanism answers, at the seam; the harness injects neither, so every call reading them
    # would throw: each Check it would run over call sequences stops, until the harness takes them
    others = sorted(T.other_records(lx))
    for label, body in checks(text):
        try:
            if others and not sv:
                pred = predicate(lx, body, edit_action, run)
                if not (isinstance(pred, str) and pred.startswith("LISTED")) and pred != "LISTED":
                    raise Stop(f"a seeded Check on an atom keeping {', '.join(others)} beside its {lx.record}: the "
                               f"harness injects no {', '.join(o.lower() for o in others)} and no value the seam supplies")
            if sv:
                b = re.sub(r"\s*\((?:[A-Z][\w ]+ \d[\d.]*(?:; |, )?)+\)\.?$", "", body).rstrip(".")
                b = re.sub(r"\s*\([^()]*(?:Invariant|Operation|State|Execution Contract)[^()]*\)\.?$", "", b).rstrip(".")
                b = re.sub(r"^An auditor MUST find,? ", "", b)
                if re.match(r"^An auditor MUST NOT read ", b):
                    # a rule on how an auditor reads, which no call sequence can break: listed in the test file,
                    # as a row the runtime owns is, and no stop
                    tests.append(f"// no test of its own: {label}, a rule on how an auditor reads ({body})\n")
                    continue
                pred = seam_predicate(lx, b, sv, sf) or predicate(lx, body, edit_action)
            else:
                pred = predicate(lx, body, edit_action, run)
            if isinstance(pred, str) and "h.creates" in pred and creator is None and lx.keys:
                # no action allocates or assigns the key (Due Date's item reference, Favorite's pair): a call names the
                # key, and the store keeps one record for each, so a second record under one key is no write a call
                # sequence can make; a replace of the record's own fields is no create
                pred = (f"LISTED: held by the key: the store keeps one {lx.record} for each "
                        f"{' and '.join(lx.keys)} (Identity 1), so a call sequence cannot break it")
            if isinstance(pred, str) and pred.startswith("LISTED: "):
                tests.append(f"// no test of its own: {label}, {pred[len('LISTED: '):]} ({body})\n")
                continue
            if pred == "LISTED":
                tests.append(f"// no test of its own: {label}, held by the key: the store keeps one record for each "
                             f"{run['gkey']} and {run['item']} (Identity of the {lx.record}), so a call sequence cannot "
                             f"break it ({body})\n")
                continue
            i = sum(x.startswith("CHECKS.push") for x in tests)   # the Check's index in CHECKS, comments aside
            tests.append(f"CHECKS.push((h) => {pred});\n"
                         f"test({json.dumps((f'given {STEPS} calls at a time in {SEEDS} seeded sequences, then an auditor finds ' + re.sub(r'(?<![A-Za-z])[A-Z]{2,}(?![A-Za-z])', lambda m: m[0].lower(), re.sub(r'^An auditor MUST find,? ', '', re.sub(r'\s*\((?:[A-Z][\w ]+ \d[\d.]*(?:; |, )?)+\)\.?$', '', body)).rstrip('.'))) if GT.PLAIN_ON else label + ' holds over ' + str(SEEDS) + ' seeded sequences of ' + str(STEPS) + ' calls')}, async () => {{\n"
                         f"  // {label}: {body}\n"
                         f"  assert.equal(await property({i}), null);\n}});\n")
        except Stop as e:
            stops.append(f"{label}: {e}")
    uses_creates = any("h.creates" in t for t in tests)
    return (harness(lx, ps, edit_action, desc_field, creator if uses_creates else None,
                    sup if sv else None, rows if sv else None, run, calls=any("h.calls" in t for t in tests),
                    snaps=any("h.snaps" in t for t in tests),
                    awaits=any("await FNS[" in t for t in tests)) + "\n" + "\n".join(tests),
            stops, len(tests))
