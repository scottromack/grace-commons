#!/usr/bin/env python3
"""The statement printer, one form at a time: from a rule's resolved tree, the Rocq statement about the function Hydra's
coder printed for the rule's action (unit `proof: the statement is generated, tried on Task's refusals`;
assets/design/grammar-tree.md, *The Rocq route after its first proof*). A statement is generated and never
written: one statement form is designed once for each form of rule, and every rule of that form reuses it.

    python3 tools/grace/rocq_statements.py library/atoms/task.idd <printed coq root> [--out <file.v>]
                                           [--out-dir <dir>] [--pretest <json>] [--json]

<printed coq root> is the folder Hydra's coder printed the atom's modules into (`grace/<atom>.v`,
`grace/<atom>_seam.v`, `grace/<atom>_service.v`). Every name a statement uses is read there: a name the printed
modules do not define stops that rule, and the rule is reported `unstated` with why. Nothing is guessed.

Five forms are printed, each to a module of its own (`--out-dir`: <atom>_statements.v and
<atom>_effect_statements.v, _answer_statements.v, _frame_statements.v, _invariant_statements.v; `--out <file>`
writes the first alone):

- `IF <condition> THEN [Action] MUST answer <refusal>` (unit `proof: the statement is generated, tried on Task's
  refusals`): for every call where no refusal the refuses line lists before this one holds (Execution Contract,
  the refusal order), the condition holds, and the record the condition reads is the one the call's key addresses,
  the printed function answers that refusal, the left side of its answer, which carries no write. A refusal listed
  before it is assumed not to hold; another rule answering the same refusal is not, since the answer is the same
  whichever of them holds, so the statement says more.
- `[Action] MUST <effect>` (unit `proof: Task's other forms, one at a time`), the effect verbs stand, leave, give,
  stamp, replace, record, take out and append: for every admitted call (no refusal of the action holds, no
  `IF <condition> THEN [Action] MUST NOT write` of the action holds, and the rule's own condition holds) the
  function answers its right side, and its writes have the effect: every record it writes carries the value and
  it writes one at least (stand, give, stamp, replace), every record it writes carries it (leave, which asks no
  write), exactly one record carrying it (record ... EXACTLY ONE), the addressed record's key or every key the
  rule ranges over among its take outs (take out), exactly one append, or as many appends as take outs, each take
  out's record carried by one (append). Nothing is said of the order of the writes.
- `[Action] MUST answer <its answer or fields>`: for every admitted call (no refusal holds, and the condition), the
  function answers its right side, and that answer is the member (`ok`) or carries the named fields of the record
  the call addresses.
- `[Action] MUST NOT <verb>`: for every call where the condition holds, if the function answers its right side,
  that answer writes nothing (write), or every record it writes keeps the field the record had (stamp). A refusal
  writes nothing by its form, so the statement ranges over every call. `[Action] MUST NOT take|accept a <field> from
  the business caller` (unit `lane: a frame form for "an action takes no <field> from its caller"`), and `The business
  caller MUST NOT supply <field> [to [Action]]` (unit `lane: a form for "The business caller MUST NOT supply <x> [to
  [A]]"`), is stated over two calls on one read, each carrying any inputs: every record either writes carries one
  <field> (caller_statement).

- `IF <invariant> holds of the read THEN it holds of the read after the call's writes` (unit `proof: the invariants
  are kept by every action`): for each invariant read as a property of one read and each action that writes, a call
  answering its right side keeps it; the read after the writes is the store's (a put, a remove), printed once per
  atom (the class Invariants says how each invariant is read, and why the others are not).

An action whose printed function is Hydra's `hydra_fix` of its body is refused: no equation unfolds `hydra_fix`,
and Rocq proves False from it, so nothing may rest on it.

How each piece of a condition reads in Rocq, the Execution Contract's layer and nothing of one atom:
- an input is the function's parameter of the same name; a field of the addressed record is the record's field;
- `X EQUALS blank` is the runtime's blank test of X, `X is malformed` its malformed test (the seam's Runtime);
- `X EQUALS Y`, `X DOES NOT EQUAL Y` are Rocq's own equality, so a proof needs what `equal` means for the type
  (a trusted equality statement, read by a person);
- `X EXCEEDS <bound>` is the length of X, as Rocq counts a string, above the bound the runtime carries;
- the normalized X is the runtime's normalize of X (Term description: the description policy);
- `no <record> EXISTS for the <key>` is: no record the read holds carries the key the call carries;
- `X matches a <record> in the <set> of Y` reads the page's own Term matches and Term <set>, in the forms
  lower_actions.py reads them, as a record of the read that is in the set and matches;
- the addressed record is the first record the read holds that carries the call's key (the lookup by key).
"""
from __future__ import annotations

import dataclasses
import json
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
# the printed functions' parameter for what the call's transaction read (lower_actions.py names it so): never `read`,
# which an action named Read lowers to, and which Hydra's Coq coder then prints through hydra_fix (unit `lowering: the
# transaction read is not named read`)
READS = "reads"
sys.path.insert(0, str(HERE))
import resolve as R  # noqa: E402
import group as G  # noqa: E402
import lower_types as LT  # noqa: E402
from lower_types import camel, lower_camel  # noqa: E402
from lower_actions import NUMBERS  # noqa: E402
import lower_actions as LA  # noqa: E402

# The atoms whose statements are printed over any build (unit `proof: List's statements hold any build to one outcome`):
# a variable of the action's own type stands where the printed function's name does, in a Section of its own, so a
# statement is a function of the build and today's theorem is that statement of the printed function. The other atoms'
# statements stay as they were until the design review of that unit says otherwise.
ANY_BUILD = {"list", "assignment", "notification", "permissions", "due_date"}
# The atoms whose effect statements put the premises that fix the record the call addresses before the premises that read it, as
# Input 4's print does, so a proof that reads premises in order reads them (Due Date's Operation 6, under Operation 7's `not`;
# unit `proof: a take out names the record it takes, and Due Date closes whole`). The other atoms' statements stay as they were
# until the unit that closes their one outcome says otherwise.
RECORD_FIRST = {"due_date"}
FORM = "IF <condition> THEN [Action] MUST answer <refusal>"
R_CMP = {"Equals": "EQUALS", "NotEquals": "DOES NOT EQUAL"}
EFFECT = "[Action] MUST <effect>"
ANSWER = "[Action] MUST answer <its answer or fields>"
FRAME = "[Action] MUST NOT <verb>"
# the effect verbs the effect form reads, by the write each makes (Execution Contract, the pipeline's writes)
EFFECT_VERBS = {"stand": "record", "leave": "record", "give": "record", "stamp": "record", "replace": "record",
                "record": "record", "take out": "takeOut", "append": "append",
                # Profile's: `clear the profile's user name` (Operation 12) and `erase EVERY version of the profile`
                # (Profile 6, Execution Contract Database 5); no earlier atom's page says either
                "clear": "record", "erase": "erase"}


# What the host owes (unit `proof: what the host owes is stated; Read's rules; Task with Reopen`): a law about the
# runtime's pieces, each defined once in demos/todo/task/proof/host_laws.v with the rule it comes from beside it. A
# statement that leans on one takes it as a named hypothesis, and only where the page carries the rule the law cites:
# `cites` is what the page must say for the law to stand, read by form and naming no atom. A law a statement wants
# whose rule the page does not carry is not assumed: the statement is printed without it, and the law is reported
# (`laws_wanted`), so the rule stands stated and not proved.
HOST_LAWS = {
    # Shared vocabulary Term malformed: "a blank input is not malformed"
    "blank_not_malformed": {"cites": "Shared vocabulary Term malformed, cited by the page: a blank input is not malformed"},
    # Term <input>: "sequence of bytes, empty or not"; Shared vocabulary Term omitted: "absent from the call"
    "empty_bytes_not_omitted": {"cites": "Term <input>: a sequence of bytes, empty or not; Shared vocabulary Term omitted, "
                                         "cited by the page: absent from the call"},
    # Term <input>: "sequence of bytes, empty or not"; Shared vocabulary Term malformed: a value of a type other than
    # the one its specification declares
    "empty_bytes_well_formed": {"cites": "Term <input>: a sequence of bytes, empty or not; Shared vocabulary Term "
                                         "malformed, cited by the page: a value of a type other than the declared one"},
    # Term <bound>: "a whole number no less than 0"
    "cap_whole": {"cites": "Term <bound>: a whole number no less than 0"},
    # Execution Contract Logic confinement 24: "a reading taken after a call's database read is no earlier than every
    # instant the read holds that a call of the instance stamped as its own reading"
    "clock_never_back": {"cites": "Execution Contract Logic confinement 24, cited by Term now: the call's reading is no earlier "
                                  "than an instant the read holds that a call stamped as its own reading"},
}


class Unstated(Exception):
    def __init__(self, why: str):
        super().__init__(why)
        self.why = why


# ---------------------------------------------------------------- the printed modules

def _balanced(s: str, i: int) -> int:
    """The index just past the parenthesis group that opens at s[i]."""
    depth = 0
    for j in range(i, len(s)):
        if s[j] == "(":
            depth += 1
        elif s[j] == ")":
            depth -= 1
            if depth == 0:
                return j + 1
    raise ValueError("unbalanced")


class Printed:
    """The names the coder printed for one atom, read from its three modules."""

    def __init__(self, root: Path, atom: str):
        self.atom = atom
        self.mods = {m: f"grace.{m}" for m in (atom, f"{atom}_seam", f"{atom}_service")}
        self.text: dict[str, str] = {}
        self.names: set[str] = set()
        self.field_type: dict[str, str] = {}         # qualified field accessor -> its printed type
        self.ctors: dict[str, list[str]] = {}        # qualified inductive type -> its qualified constructors
        self.ctor_arg: dict[str, str] = {}           # qualified constructor -> the type of its one argument
        for m, q in self.mods.items():
            p = root / "grace" / f"{m}.v"
            if not p.exists():
                raise SystemExit(f"rocq_statements: no printed module {p}")
            t = p.read_text(encoding="utf-8")
            self.text[m] = t
            for n in re.findall(r"^Definition (\w+)", t, re.M):
                self.names.add(f"{q}.{n}")
            for rec, ctor, body in re.findall(r"^Record (\w+) : Type := (\w+) \{\n(.*?)^\}\.", t, re.M | re.S):
                self.names |= {f"{q}.{rec}", f"{q}.{ctor}"}
                for fn, ft in re.findall(r"^(\w+) : (.+?) ;$", body, re.M):
                    self.names.add(f"{q}.{fn}")
                    self.field_type[f"{q}.{fn}"] = ft.strip()
            for ind, body in re.findall(r"^Inductive (\w+) : Type :=\n(.*?)\.\n", t, re.M | re.S):
                cs = [f"{q}.{c}" for c in re.findall(r"^\| (\w+) :", body, re.M)]
                for c, at in re.findall(r"^\| (\w+) : forall \(_ : ([^()]+?)\) , \w+$", body, re.M):
                    self.ctor_arg[f"{q}.{c}"] = at.strip()
                self.names.add(f"{q}.{ind}")
                self.names |= set(cs)
                self.ctors[f"{q}.{ind}"] = cs

    def need(self, name: str) -> str:
        if name not in self.names:
            raise Unstated(f"the printed modules define no {name}")
        return name

    def params(self, fn: str) -> list[tuple[str, str]]:
        """The printed function's parameters, (name, type), in order: the leading `fun (x : T) =>` chain."""
        t = self.text[f"{self.atom}_service"]
        m = re.search(rf"^Definition {re.escape(fn)} :.*?:= ", t, re.M)
        if not m:
            raise Unstated(f"the printed service defines no function {fn}")
        i, out = m.end(), []
        while t.startswith("fun (", i):
            j = _balanced(t, i + 4)
            name, typ = t[i + 5:j - 1].split(" : ", 1)
            out.append((name, typ))
            if not t.startswith(" => ", j):
                break
            i = j + 4
        return out


# ---------------------------------------------------------------- the printer

@dataclass
class Rule:
    label: str
    text: str
    action: R.Action
    member: str
    cond: dict
    line: int
    several: bool = False          # the rule's subject names several actions: one statement for each
    arm: str = ""                  # one arm of an OR guard stated on its own (`found`: the record the key finds)


@dataclass
class Statement:
    label: str
    name: str
    text: str
    action: str
    member: str
    hyps: list[str] = field(default_factory=list)
    laws: list[str] = field(default_factory=list)       # the host laws it takes, by name
    owed: list[str] = field(default_factory=list)       # the hypotheses owed by the atom's invariants, by name
    any_fn: str = ""      # the action's function, a Variable in a Section of its own (a statement of any build, over one function)


class Printer:
    def __init__(self, page: Path, pretest: dict, printed: Path):
        self.read_var = READS  # set from each printed function (function())
        self.lookup: tuple[str, list[tuple[str, str]]] | None = None    # set with it, for a call that carries no key
        self.page = page
        self.lx = R.build_lexicon(page)
        self.atom = page.stem.replace("-", "_")
        self.pr = Printed(printed, self.atom)
        self.ns = f"grace.{self.atom}"
        self.seam = f"{self.ns}_seam"
        self.svc = f"{self.ns}_service"
        self.any_build = self.atom in ANY_BUILD
        self.rec_t = self.pr.need(f"{self.ns}.{camel(self.lx.record)}")
        self.addressed = lower_camel(self.lx.record)
        self.key = self.lx.key
        # a key the seam computes from an input the call carries (Invitation's `Term token digest: the digest of an
        # invitation token, computed at the seam`): the call carries the token and the read carries its digest, which
        # the printed lookup reads (unit `proof: generated checks for Invitation`)
        self.seam_key = self.seam_key_of = None
        if (m := re.match(r"the digest of an? ([a-z ]+?), computed at the seam\b", self.lx.terms.get(self.key, ""))) \
                and f"{self.seam}.read_{lower_camel(self.key)}" in self.pr.names and m.group(1) in self.lx.fields:
            self.seam_key = f"{self.seam}.read_{lower_camel(self.key)}"
            self.seam_key_of = lower_camel(self.lx.fields[m.group(1)].replace("_", " "))   # the input it is the digest of
        # a field the call supplies as a list of pairs (resolve.pair_list: Deletion Record's key values), its element's
        # printed type (unit `proof: generated checks for Deletion Record`)
        self.pairs = R.pair_list(self.lx)
        if self.pairs:
            self.pairs = {**self.pairs, "type": self.pr.need(f"{self.ns}.{camel(self.pairs['element'])}")}
        text = R.above_status(page.read_text(encoding="utf-8"))
        self.page_text = text
        self.pretest_rows = {row["label"]: row for row in pretest["rows"]}
        # the page's own derived inputs, read as lower_actions.py reads them: Term <x>: `a <input> as the call carries
        # it, with its leading and trailing whitespace taken off (GRACE-lang Term blank)` (Profile's trimmed user name),
        # and Term normalized <input>: `a <input> as the call carries it, ...` (Profile's normalized email)
        self.trimmed = {t: m.group(1) for t, d in self.lx.terms.items()
                        if (m := re.match(r"an? ([a-z ]+?) as the call carries it, with its leading and trailing "
                                          r"whitespace taken off \(GRACE-lang Term blank\)\.?$", d))}
        self.normalized = {t[len("normalized "):] for t, d in self.lx.terms.items() if t.startswith("normalized ")
                           and re.match(rf"an? {re.escape(t[len('normalized '):])} as the call carries it\b", d)}
        # an owner's rows, one for each <noun> (lower_types.per_rows), named as the lowering prints them
        self.rows = {k: {"type": f"{self.ns}.{camel(k[0])}{camel(k[1])}", "tag": lower_camel(f"{k[0]} {k[1]}"),
                         "write": f"Write_{camel(k[0])}{camel(k[1])}"} for k in LT.per_rows(self.lx)}
        # a label may carry a letter after its number (Notification's Operation 18b: unit `proof: generated checks for
        # Notification`)
        lines = {m.group(1): i for i, l in enumerate(text.splitlines(), 1)
                 if (m := re.match(r"^([A-Z][\w ]*? \d+[a-z]?): ", l))}
        rule_text = {m.group(1): m.group(2) for m in re.finditer(r"^([A-Z][\w ]*? \d+[a-z]?): (.+)$", text, re.M)}
        resolved = {r["label"]: r for r in R.run(page, pretest)}
        # a rule GRACE-lang Closed vocabulary 36 reads from a signature, which the page does not write (resolve.py)
        for r in R.one_answers(self.lx):
            lines[r["label"]], rule_text[r["label"]] = r["before"] - 1, r["text"]
        self.rules: list[Rule] = []        # every rule of the form, in page order
        self.effects: list[dict] = []      # every rule of the effect form, in page order
        self.frames: list[dict] = []       # every `IF <condition> THEN [Action] MUST NOT write`
        self.answers: list[dict] = []      # every rule of the answer form, in page order
        self.nots: list[dict] = []         # every rule of the frame form, in page order
        self.others: list[dict] = []       # every other code-bearing rule, with its form
        self.guard_conds: dict[str, list[dict]] = {}   # every page guard's condition, by action (group.py's seam)
        self.also: list[str] = []                        # rules another statement says with its own (Assignment 28a with 28)
        self.ties: list[dict] = []                       # rules that break the tie of another rule's order (Assignment 28a)
        self.owed_defs: dict[str, tuple[str, str]] = {}  # a hypothesis owed by the atom's invariants: its rule, its Definition
        self.laws_wanted: list[dict] = []                 # a host law a statement wanted whose rule the page does not carry
        self.chosen_rules: list[tuple[str, list]] = []    # a rule naming the record a check runs against (Credential's)
        for row in pretest["rows"]:
            r = resolved.get(row["label"])
            if r and r.get("kind") == "code" and r.get("verdict") == "resolved" \
                    and any(x["shape"] == "lookup" and (x.get("detail") or {}).get("latest") for x in r["shapes"]):
                self.chosen_rules.append((row["label"], r["shapes"]))
        carries: list[dict] = []   # rules of `[A] MUST carry`, read once every effect is known (journal_carry)
        for row in pretest["rows"]:
            lab = row["label"]
            r = resolved.get(lab)
            if not r or r.get("kind") != "code":
                continue
            if r.get("verdict") != "resolved":
                self.others.append({"label": lab, "form": "not resolved", "why": r.get("why", r.get("verdict"))})
                continue
            tree = R.parse_tree(row["tree"])
            subj = tree[2] if tree[0] == "RIf" else tree[1]
            acts = R.subject_actions(R.words_of(subj[1]), self.lx)
            for a in acts:
                if r.get("cond") and G.role(r["shapes"], a)[0] == "guard":
                    self.guard_conds.setdefault(a.name, []).append(r["cond"])
            form = self.form_of(r, acts)
            if form == FORM:
                sh = r["shapes"]
                i = [s["shape"] for s in sh].index("effect")
                for a in acts:
                    self.rules.append(Rule(lab, rule_text.get(lab, ""), a, sh[i + 1]["detail"]["member"],
                                           r["cond"], lines.get(lab, 0), len(acts) > 1))
            elif form in (EFFECT, ANSWER, FRAME):
                {EFFECT: self.effects, ANSWER: self.answers, FRAME: self.nots}[form].append(
                    {"label": lab, "text": rule_text.get(lab, ""), "acts": acts, "shapes": r["shapes"],
                     "cond": r.get("cond"), "line": lines.get(lab, 0),
                     **({"only if": r["only if"]} if r.get("only if") else {})})
            else:
                self.others.append({"label": lab, "form": form})
                # `[A] MUST order two <records> sharing an <instant> by <commit>, earliest first` (Assignment Operation
                # 28a): the tie of an order another rule gives, said with it (unit `proof: two more list answers say their
                # order, Permissions' [Read] and Assignment's [History For]`)
                if any(x["shape"] == "order" and "tie of" in (x.get("detail") or {}) for x in r["shapes"]):
                    self.ties.append({"label": lab, "text": rule_text.get(lab, ""), "acts": acts, "shapes": r["shapes"]})
            if form == "[Action] MUST carry <effect>" and acts:
                carries.append({"label": lab, "text": rule_text.get(lab, ""), "acts": acts, "shapes": r["shapes"],
                                "cond": r.get("cond"), "line": lines.get(lab, 0)})
            e = [x for x in r["shapes"] if x["shape"] == "effect"]
            if len(e) == 1 and e[0]["detail"] == {"modal": "MustNot", "verb": "write"} and r.get("cond") and acts:
                self.frames.append({"label": lab, "text": rule_text.get(lab, ""), "acts": acts, "cond": r["cond"]})

        # a journal carry rule naming a change over a set (Invitation Operation 68): the effect form's, in page order
        # (unit `proof: generated checks for Invitation`)
        for c in carries:
            if self.journal_carry(c):
                self.others = [o for o in self.others if o["label"] != c["label"]]
                self.effects.insert(next((i for i, e in enumerate(self.effects) if e["line"] > c["line"]),
                                         len(self.effects)), c)

        # `[A] MUST NOT take a <field> from the business caller` (List Identity 3; unit `lane: a frame form for "an
        # action takes no <field> from its caller"`): take is the page's own verb in its sense, which the resolver
        # stops at (GRACE-lang Term effect verbs) and the lowering reads by this wording, as a seam rule held by the
        # signature (lower_actions.py); read here by the same wording, a field the host allocates at the seam (an
        # Identity rule of the page), it is a rule of the frame form, in page order, stated by caller_statement
        for o in [o for o in self.others if o["form"] == "not resolved"]:
            m = re.match(r"\[([^\]]+)\] MUST NOT take (?:a |an |the )?(.+?) from the business caller\.$",
                         rule_text.get(o["label"], ""))
            if not (m and (a := self.lx.actions.get(m.group(1))) and m.group(2) in self.lx.allocated
                    and m.group(2) not in a.inputs):
                continue
            self.others.remove(o)
            nr = {"label": o["label"], "text": rule_text[o["label"]], "acts": [a], "cond": None,
                  "line": lines.get(o["label"], 0),
                  "shapes": [{"shape": "effect", "text": "take", "detail": {"modal": "MustNot", "verb": "take"}},
                             {"shape": "field", "text": m.group(2), "detail": {"record": self.lx.record,
                              "field": m.group(2), "which": "new", "from": "business caller"}}]}
            self.nots.insert(next((i for i, n in enumerate(self.nots) if n["line"] > nr["line"]), len(self.nots)), nr)

        # `The business caller MUST NOT supply <field> [to [A]]` (Actor Identity Identity 4 and Operation 26, Permissions
        # Identity 4, Event Log Operation 21 and 26; unit `lane: a form for "The business caller MUST NOT supply <x> [to
        # [A]]"`): the caller form with the caller as subject. The resolver reads the business caller's rules as the
        # contract's, not lowered here; read by the same wording, over the action named, or where none is named the one
        # action whose printed function writes a record carrying the <field> (none or several: no statement, as before)
        for lab, txt in rule_text.items():
            m = re.match(r"The business caller MUST NOT supply (?:a |an |the )?(.+?)(?: to \[([^\]]+)\])?\.$", txt)
            if not (m and (resolved.get(lab) or {}).get("kind") == "contract" and m.group(1) in self.lx.fields):
                continue
            f0, named = m.group(1), m.group(2)
            if named:
                acts = [a] if (a := self.lx.actions.get(named)) else []
            else:
                owner = next((o for o, (_, fs) in LT.other_records(self.lx).items() if f0 in fs), None)
                ctor = f"Write_{camel(owner) if owner else 'Record'}"
                acts = []
                for a in self.lx.actions.values():
                    try:
                        fn, _ = self.function(a)
                    except Unstated:
                        continue
                    body = re.search(rf"^Definition {re.escape(fn)} :.*?\.$", self.pr.text[f"{self.atom}_service"],
                                     re.M | re.S)
                    if body and re.search(rf"{re.escape(self.seam)}\.{ctor}\b", body.group(0)):
                        acts.append(a)
            if len(acts) != 1 or f0 in acts[0].inputs:
                continue
            nr = {"label": lab, "text": txt, "acts": acts, "cond": None, "line": lines.get(lab, 0),
                  "shapes": [{"shape": "effect", "text": "supply", "detail": {"modal": "MustNot", "verb": "supply"}},
                             {"shape": "field", "text": f0, "detail": {"record": self.lx.record, "field": f0,
                              "which": "new", "from": "business caller"}}]}
            self.nots.insert(next((i for i, n in enumerate(self.nots) if n["line"] > nr["line"]), len(self.nots)), nr)

    # ---- which form a rule stands in ------------------------------------------------------------------
    def form_of(self, r: dict, acts: list[R.Action]) -> str:
        sh = r["shapes"]
        kinds = [s["shape"] for s in sh]
        effects = [s for s in sh if s["shape"] == "effect"]
        if len(effects) != 1:
            return "several obligations"
        e = effects[0]["detail"]
        verb, modal = e["verb"], e["modal"]
        objs = sh[kinds.index("effect") + 1:]
        cond = "IF <condition> THEN " if r.get("cond") else ""
        if verb == "answer" and modal == "Must":
            if acts and r.get("cond") and len(objs) == 1 and objs[0]["shape"] == "member" \
                    and all(objs[0]["detail"].get("member") in self.refusals(a) for a in acts):
                return FORM
            if len(acts) == 1:
                return ANSWER
            return f"{cond}[Action] MUST answer <records or fields>"
        if modal == "MustNot" and len(acts) == 1:
            return FRAME
        if modal == "MustNot":
            return f"{cond}[Action] MUST NOT {verb}"
        if modal == "Must" and verb in EFFECT_VERBS and acts:
            return EFFECT
        # Credential's (unit `proof: generated checks for Credential`): `assign a fresh <key>` an effect on the record
        # written (Operation 9, 58); `check` against the record chosen, `carry` in an arm and `order` the answer, each
        # a rule of the action's answer (Operation 21, 70, 84, 69)
        if modal == "Must" and verb == "assign" and acts and any((o.get("detail") or {}).get("as") == self.key
                                                                 and o["shape"] == "derived" for o in objs):
            return EFFECT
        if modal == "Must" and verb == "assign" and acts and self.seam_key and len(objs) == 1 \
                and (objs[0].get("detail") or {}).get("constant") == "allocated" and objs[0]["detail"].get("as") == self.key:
            # `assign a fresh invitation token` (Invitation Operation 8; unit `proof: generated checks for Invitation`)
            return EFFECT
        # Assignment's (unit `proof: generated checks for Assignment`): `set the new <record>'s <field> to <input>` an
        # effect on the new record (Operation 38); `order the answer by <instant>, earliest first` a rule of a list
        # answer of the records (Operation 28)
        if modal == "Must" and verb == "set" and acts and objs and objs[0]["shape"] == "field" \
                and (objs[0].get("detail") or {}).get("role") in ("old", "new"):
            return EFFECT
        if modal == "Must" and verb == "order" and len(acts) == 1 and len(objs) == 1 and objs[0]["shape"] == "order" \
                and (ls := self.listing(acts[0])) and (objs[0].get("detail") or {}).get("by") == ls["key"]:
            # `[List Destroyed] MUST order the answer by destruction instant, then by destroyed id` (Deletion Record
            # Operation 16): a rule of the paged listing's answer (unit `proof: generated checks for Deletion Record`)
            return ANSWER
        if modal == "Must" and verb == "order" and len(acts) == 1 and len(objs) == 1 and objs[0]["shape"] == "order" \
                and len((objs[0].get("detail") or {}).get("by") or []) == 1 \
                and self.pr.field_type.get(f"{self.seam}.{lower_camel(acts[0].name)}Outcome_answer") == f"(list) ({self.rec_t})":
            return ANSWER
        if modal == "Must" and verb == "carry" and len(acts) == 1 and len(objs) == 1 and objs[0]["shape"] == "fields" \
                and (objs[0].get("detail") or {}).get("each answered") and self.matching_list(acts[0]):
            # `[Read] MUST carry the invitation id on EVERY answered invitation` (Invitation Operation 67): a rule of the
            # matching records' answer (unit `proof: generated checks for Invitation`)
            return ANSWER
        if modal == "Must" and len(acts) == 1 and (
                verb == "check" and self.checks({"cond": r.get("cond"), "shapes": sh})
                or verb == "carry" and objs and objs[0]["shape"] == "member" and (objs[0].get("detail") or {}).get("carries")
                or verb == "order" and len(objs) == 1 and objs[0]["shape"] == "order" and self.view_list(acts[0])):
            return ANSWER
        return f"{cond}[Action] MUST {verb} <effect>"

    # ---- values ---------------------------------------------------------------------------------------
    def rt(self, piece: str) -> str:
        return self.pr.need(f"{self.seam}.runtime_{piece}")

    def fld(self, phrase: str, of: str) -> str:
        if phrase not in self.lx.fields:
            raise Unstated(f"no field {phrase!r}")
        acc = self.pr.need(f"{self.ns}.{self.addressed}_{lower_camel(self.lx.fields[phrase])}")
        return f"{acc} {of}"

    def records(self) -> str:
        return f"{self.pr.need(f'{self.seam}.read_{lower_camel(self.lx.records)}')} {self.read_var}"

    def member(self, d: dict) -> str:
        of = d.get("of")
        if of not in self.lx.fields:
            raise Unstated(f"a member of {of!r}, which is no field")
        acc = f"{self.ns}.{self.addressed}_{lower_camel(self.lx.fields[of])}"
        typ = self.pr.field_type.get(self.pr.need(acc))
        ctor = f"{typ}_{camel(d['member'])}"
        if ctor not in self.pr.ctors.get(typ, []):
            raise Unstated(f"the printed type {typ} has no constructor {ctor}")
        return f"{ctor} tt"

    def value(self, sh: dict, env: dict) -> str:
        d = sh.get("detail") or {}
        s = sh["shape"]
        if s == "input" and d.get("each") and env.get("pair") and self.pairs:
            # a part of the pair the clause ranges over (Deletion Record Operation 29, 30)
            acc = self.pr.need(f"{self.ns}.{lower_camel(self.pairs['element'])}_{lower_camel(d['each'])}")
            return f"({acc} {env['pair']})"
        if s == "input":
            name = lower_camel(d["input"])
            if name not in env["params"]:
                raise Unstated(f"the printed function takes no parameter {name}")
            if d.get("defaulted"):
                # `the <input> the call carries or takes`: the input, or, where the call leaves it blank (omitted, Shared
                # vocabulary Term omitted), the default the page names for it (`... MUST take the <input> as the <default>`),
                # as the lowering takes it
                return f"(if {self.rt('isBlank')} rt {name} then {self.rt(lower_camel(d['defaulted']))} rt else {name})"
            return name
        if s == "field" and d.get("which") == "addressed" and d.get("record") == self.lx.record:
            env["reads_addressed"] = True
            return self.fld(d["field"], self.addressed)
        if s == "derived" and d.get("by") == "normalize":
            # the page's own normalization of an input, where a Term defines `normalized <input>` as `a <input> as the
            # call carries it, ...` (Profile's normalized email: trimmed, A to Z lowered), is the runtime's piece for it,
            # not the description policy, as lower_actions.py reads it (unit `proof: generated checks for Profile`)
            inp = (d["of"].get("detail") or {}).get("input", "")
            piece = "normalize" + camel(inp) if inp in self.normalized else "normalize"
            return f"({self.rt(piece)} rt {self.value(d['of'], env)})"
        if s == "derived" and d.get("term") in self.trimmed:
            # `the trimmed user name` (Profile; Term trimmed user name: `a user name as the call carries it, with its
            # leading and trailing whitespace taken off`): the runtime's trim of the input, as lower_actions.py reads it
            name = lower_camel(self.trimmed[d["term"]])
            if name not in env["params"]:
                raise Unstated(f"the printed function takes no parameter {name}")
            return f"({self.rt('trim')} rt {name})"
        if s == "member" and d.get("of") in self.lx.fields:
            return f"({self.member(d)})"
        if s == "member" and d.get("member") in self.lx.fields and lower_camel(d["member"]) in env["params"] \
                and self.lx.members.get(d["member"]) != self.lx.state:
            # `IF context EQUALS blank` (Invitation Operation 2): a member of a Term's value set of fields (Term
            # property: ... | context | ...) that the action takes as an input is that input, as lower_actions.py
            # reads it (unit `proof: generated checks for Invitation`)
            return lower_camel(d["member"])
        if s == "constant" and d.get("bound"):
            return f"({self.rt(lower_camel(d['bound']))} rt)"
        if s == "constant" and d.get("constant") == "allocated":     # the host allocates it at the seam, into the read
            acc = self.pr.need(f"{self.seam}.read_allocated{camel(d['field'])}")
            return f"({acc} {self.read_var})"
        if s == "constant" and d.get("constant") == "supplied":      # the app supplies it at the seam, into the read
            acc = self.pr.need(f"{self.seam}.read_{lower_camel(d['term'])}")
            return f"({acc} {self.read_var})"
        if s == "field" and d.get("per") and "of" in d:
            return self.row_value(d, env)
        raise Unstated(f"no statement form for the {s} shape {sh.get('text')!r}")

    def row(self, d: dict) -> tuple[dict, str, str, str]:
        """The <owner>'s row for one <noun> a field is kept in: its names, the printed type, the <noun>'s accessor and
        the field's."""
        key = (d.get("owner"), d.get("per"))
        if key not in self.rows:
            raise Unstated(f"a field of {d.get('owner')!r} kept per {d.get('per')!r}, in no row the lowering prints")
        r = self.rows[key]
        t = self.pr.need(r["type"])
        noun = self.pr.need(f"{self.ns}.{r['tag']}_{lower_camel(self.lx.fields[d['per']])}")
        acc = self.pr.need(f"{self.ns}.{r['tag']}_{lower_camel(self.lx.fields[d['field']])}")
        return r, t, noun, acc

    def row_value(self, d: dict, env: dict) -> str:
        """`the <field> of <phrase>`, a field of the <owner>'s row for one <noun> (lower_types.per_rows): the first row
        the read holds whose <noun> is the phrase, or, where none does, the number the page begins the field at
        (`... MUST begin the <field> of EVERY <noun> at <n>`), as the lowering reads it. The statement names it, and
        says what it is in a hypothesis: one of the two, as the read holds the row or not."""
        r, t, noun, acc = self.row(d)
        m = re.search(rf"^([A-Z][\w ]*? \d+): .*?MUST begin the {re.escape(d['field'])} of EVERY {re.escape(d['per'])} "
                      r"at (\w+)\.$", self.page_text, re.M)
        if not (m and m.group(2) in NUMBERS):
            raise Unstated(f"no rule begins the {d['field']} of a {d['per']} at a number the lowering reads")
        rows = f"{self.pr.need(self.seam + '.read_' + r['tag'] + 's')} {self.read_var}"
        of = self.value(d["of"], env)
        name = lower_camel(d["field"])
        have = env.setdefault("rows", {})
        if name in have:
            if have[name][0] != of:
                raise Unstated(f"two rows of the {d['field']} in one call")
            return name
        why = (f"the {d['field']} of {d['of'].get('text')}: the first row of the read's {r['tag']}s that carries it, "
               f"or, where none does, {m.group(2)} ({m.group(1)})")
        h = (f"(exists (row_before row_after : list {t}) (row : {t}), {rows} = row_before ++ row :: row_after /\\ "
             f"Forall (fun r : {t} => {noun} r <> {of}) row_before /\\ {noun} row = {of} /\\ {name} = {acc} row) \\/ "
             f"(Forall (fun r : {t} => {noun} r <> {of}) ({rows}) /\\ {name} = {NUMBERS[m.group(2)]}%Z)")
        have[name] = (of, f"({name} : {self.pr.field_type[acc]})", why, h)
        return name

    # ---- conditions, as Rocq propositions: (positive, negated) ---------------------------------------------
    def clause(self, c: dict, env: dict) -> tuple[str, str]:
        if "cmp" in c:
            op, left, right = c["cmp"], c["left"], c["right"]
            rd = right.get("detail") or {}
            ld = left.get("detail") or {}
            if left["shape"] == "input" and ld.get("each") and self.pairs and ld.get("input") == self.pairs["input"] \
                    and not env.get("pair"):
                # `IF a key word EQUALS blank`, `... a key value's value EXCEEDS the reference cap` (Deletion Record
                # Operation 29, 30): one pair of the list the call supplies, its part tested on its own, as
                # lower_actions.py reads it (unit `proof: generated checks for Deletion Record`)
                kvs = self.value({"shape": "input", "text": ld["input"], "detail": {"input": ld["input"]}}, env)
                inner = self.clause(c, {**env, "pair": "p"})[0]
                pos = f"(exists p : {self.pairs['type']}, In p {kvs} /\\ {inner})"
                return pos, f"~ {pos}"
            if op in ("Exceeds", "NotExceeds") and left["shape"] == "derived" and self.pairs \
                    and ld.get("count of") == self.pairs["input"] and rd.get("bound"):
                # `IF the count of the call's key values EXCEEDS the key value cap` (Deletion Record Operation 32): how
                # many pairs the call supplies, against the bound the runtime carries
                kvs = self.value({"shape": "input", "text": ld["count of"], "detail": {"input": ld["count of"]}}, env)
                a, b = f"Z.of_nat (List.length {kvs})", self.value(right, env)
                pos, neg = f"({a} > {b})%Z", f"({a} <= {b})%Z"
                return (pos, neg) if op == "Exceeds" else (neg, pos)
            if op == "IsIn":
                # `credential material IS IN the empty materials` (Credential Operation 2, 31): the grammar's IS IN, the
                # positive of IS NOT IN, as lower_actions.py reads it (unit `proof: generated checks for Credential`)
                op = "In"
            if op in ("Equals", "NotEquals") and (a := self.asked(right)) and left["shape"] == "input":
                # `expiry instant EQUALS no expiry` (Credential Operation 85, 86): the input carries the Term's value
                v = self.value({"shape": "input", "text": left.get("text"), "detail": {"input": ld["input"]}}, env)
                pos, neg = f"{v} = {a}", f"{v} <> {a}"
                return (pos, neg) if op == "Equals" else (neg, pos)
            if op in ("Equals", "NotEquals") and rd.get("constant") == "unbounded" and (u := self.unbounded(left)):
                # `the default validity EQUALS unbounded` (Credential Operation 13, 71): the deployment declared none
                pos, neg = f"{u} = None", f"{u} <> None"
                return (pos, neg) if op == "Equals" else (neg, pos)
            if op in ("Precedes", "NotPrecedes") and left["shape"] == "constant" and ld.get("constant") == "now" \
                    and right["shape"] == "input" and rd.get("supplied") and rd.get("optional"):
                # `now DOES NOT PRECEDE a supplied expiry instant` (Credential Operation 5, 63): the call carries one, and
                # now is not before it in the runtime's instant keys and Hydra's lt, as lower_actions.py reads it
                key = self.rt("instantKey")
                v = self.value({"shape": "input", "text": right.get("text"), "detail": {"input": rd["input"]}}, env)
                now = f"({self.pr.need(self.seam + '.read_now')} {self.read_var})"
                pos = " /\\ ".join(self.supplied(right, env) + [
                    f"hydra.core.lib.ordering.lt ({key} rt {now}) ({key} rt {v}) = {'false' if op == 'NotPrecedes' else 'true'}"])
                return pos, f"~ ({pos})"
            if op in ("Equals", "NotEquals") and right["shape"] == "constant" and rd.get("constant") == "blank" \
                    and left["shape"] == "field" and ld.get("which") == "addressed" and ld.get("record") == self.lx.record \
                    and ld.get("field") in self.lx.fields and self.optional(ld["field"]):
                # `the task's removal instant EQUALS blank` (Task Operation 71): an optional field holds none; of the
                # record a clause before it bound (`a done task carries ...`, Operation 45), where one is
                v = self.fld(ld["field"], env["this"]) if env.get("this") else self.value(left, env)
                pos, neg = f"{v} = None", f"{v} <> None"
                return (pos, neg) if op == "Equals" else (neg, pos)
            if op in ("Equals", "NotEquals") and left["shape"] == "field" and ld.get("which") == "addressed" \
                    and ld.get("record") == self.lx.record and right["shape"] == "member" \
                    and (em := self.effective_form(ld.get("field", ""))) and rd.get("of") == self.lx.members[em[1][0]]:
                # `the session's effective status EQUALS active` (Session Operation 18; Term effective status: `expired
                # where the session is lapsed, and the stored status otherwise`): derived at the read, never the stored
                # field, so the stored status and the lapse, as lower_actions.py derives it (unit `proof: generated
                # checks for Session`)
                env["reads_addressed"] = True
                lapsed = self.lapsed(em[1], self.addressed)
                if rd.get("member") == em[0]:
                    pos = lapsed
                else:
                    pos = f"{self.fld(rd['of'], self.addressed)} = ({self.member(rd)}) /\\ ~ ({lapsed})"
                return (pos, f"~ ({pos})") if op == "Equals" else (f"~ ({pos})", pos)
            if op in ("Equals", "NotEquals") and right["shape"] == "member" and (t := self.seam_set(left)):
                # a value the host reads at the seam, a Term defined as a value set (Actor Identity's `registry answer
                # EQUALS material`, Operation 9, 16 to 19, 31, 33, 40, 41), against one of its members: the Read's field
                # of the seam union, as lower_actions.py reads it (seam_sets). The member is the left Term's: the
                # resolver names `held` of credential check in Operation 32, a member both value sets carry (unit
                # `proof: generated checks for Actor Identity`)
                mem = rd.get("member", "")
                if mem not in LA.Lowering.value_set(self.lx.terms[t]):
                    raise Unstated(f"{mem!r} is no member of Term {t}")
                ctor = self.pr.need(f"{self.seam}.{camel(t)}_{camel(mem)}")
                v = f"{self.pr.need(f'{self.seam}.read_{lower_camel(t)}')} {self.read_var}"
                pos, neg = f"{v} = ({ctor} tt)", f"{v} <> ({ctor} tt)"
                return (pos, neg) if op == "Equals" else (neg, pos)
            if op in ("Equals", "NotEquals") and right["shape"] == "constant" and rd.get("constant") == "blank":
                # a whole-number input the call may leave out (Session's session duration): the runtime's isBlankInt,
                # as lower_actions.py tests it (blank_int; unit `proof: generated checks for Session`)
                wn = left["shape"] == "input" and env.get("types", {}).get(lower_camel(ld.get("input", ""))) == "Z" \
                    and f"{self.seam}.runtime_isBlankInt" in self.pr.names
                t = f"{self.rt('isBlankInt' if wn else 'isBlank')} rt {self.value(left, env)}"
                if left["shape"] == "input" and f"{self.seam}.runtime_isBlank{camel(ld.get('input', ''))}" in self.pr.names:
                    # a structured input with a blank test of its own type (Deletion Record's continuation key, Operation
                    # 26), as lower_actions.py tests it (blank_structured; unit `proof: generated checks for Deletion
                    # Record`)
                    t = f"{self.rt('isBlank' + camel(ld['input']))} rt {self.value(left, env)}"
                pos, neg = f"{t} = true", f"{t} = false"
                return (pos, neg) if op == "Equals" else (neg, pos)
            if op in ("Equals", "NotEquals"):
                a, b = self.value(left, env), self.value(right, env)
                opt = [x["shape"] == "field" and (x.get("detail") or {}).get("which") == "addressed"
                       and (x.get("detail") or {}).get("record") == self.lx.record
                       and (x.get("detail") or {}).get("field") in self.lx.fields
                       and self.optional(x["detail"]["field"]) for x in (left, right)]
                if opt[0] != opt[1]:
                    # `the trimmed user name EQUALS the profile's user name` (Profile Operation 11, 13): the value as
                    # given against the optional field, so a field that holds none equals no value, as lower_actions.py
                    # compares them (unit `proof: generated checks for Profile`)
                    a, b = (a, f"(Some {b})") if opt[0] else (f"(Some {a})", b)
                pos, neg = f"{a} = {b}", f"{a} <> {b}"
                return (pos, neg) if op == "Equals" else (neg, pos)
            if left["shape"] == "inputs" and ld.get("any"):
                # `IF a string input EXCEEDS the string cap` (Permissions String 6): the comparison holds of any one of
                # the call's string inputs, each compared on its own, as lower_actions.py reads it (unit `proof:
                # generated checks for Permissions`)
                ins = [i for i in ld.get("inputs", []) if lower_camel(i) in env["params"]
                       and env["types"].get(lower_camel(i)) == "string"]
                if not ins:
                    raise Unstated(f"{left.get('text')!r}: the call takes none of the rule's inputs")
                arms = [self.clause({**c, "left": {"shape": "input", "text": i, "detail": {"input": i}}}, env) for i in ins]
                return " \\/ ".join(f"({a})" for a, _ in arms), " /\\ ".join(f"({b})" for _, b in arms)
            if op in ("Exceeds", "NotExceeds") and right["shape"] == "constant" and rd.get("bound") \
                    and self.bytes_input(left):
                # a bound on bytes counts them, by the runtime's byte count (lower_actions.py, the byte layer)
                a = f"{self.rt('byteLength')} rt {self.value(left, env)}"
                b = self.value(right, env)
                pos, neg = f"({a} > {b})%Z", f"({a} <= {b})%Z"
                return (pos, neg) if op == "Exceeds" else (neg, pos)
            if op in ("Exceeds", "NotExceeds") and right["shape"] == "constant" and rd.get("bound") \
                    and (re.search(r"\blength\b", rd.get("term", ""))
                         or re.search(r"\blength\b", rd["bound"]) and re.search(r"\bcode points\b", rd.get("term", ""))
                         # (Deletion Record's `Term reference cap: 256 Unicode code points (Execution Contract Input 2) —
                         # the longest ...`: a count of code points; unit `proof: generated checks for Deletion Record`)
                         or re.match(r"[\d,]+ Unicode code points\b", rd.get("term", ""))):
                # a cap on a string's length; Session's `the maximum length`, whose Term counts code points as the call
                # supplies the value (unit `proof: generated checks for Session`), as lower_actions.py counts it
                a = f"Z.of_nat (String.length {self.value(left, env)})"
                b = self.value(right, env)
                pos, neg = f"({a} > {b})%Z", f"({a} <= {b})%Z"
                return (pos, neg) if op == "Exceeds" else (neg, pos)
            if op in ("Exceeds", "NotExceeds") and right["shape"] == "constant" and rd.get("constant") \
                    and self.lx.terms.get(rd["constant"]) == "a duration of no length" \
                    and env.get("types", {}).get(lower_camel((ld.get("input") or ""))) == "Z":
                # `the session duration DOES NOT EXCEED the zero duration` (Session Operation 8; Term zero duration: `a
                # duration of no length`): a whole-number input against 0, as lower_actions.py compares it (unit `proof:
                # generated checks for Session`)
                v = self.value(left, env)
                pos, neg = f"({v} > 0)%Z", f"({v} <= 0)%Z"
                return (pos, neg) if op == "Exceeds" else (neg, pos)
            if op in ("Precedes", "NotPrecedes"):
                return self.precedes(op, left, right, env)
            if op in ("In", "NotIn") and right["shape"] == "derived" and not rd.get("range") \
                    and rd.get("term") in self.lx.terms and f"{self.seam}.runtime_in{camel(rd['term'])}" in self.pr.names:
                # `the normalized email IS NOT IN the valid emails` (Profile Operation 2; Term valid emails, a set an
                # outside standard defines): membership is the runtime's, as lower_actions.py reads it (member_sets)
                t = f"{self.rt('in' + camel(rd['term']))} rt {self.value(left, env)}"
                pos, neg = f"{t} = true", f"{t} = false"
                return (pos, neg) if op == "In" else (neg, pos)
            if op in ("In", "NotIn") and right["shape"] == "derived" and rd.get("set") and left["shape"] == "field" \
                    and ld.get("field") == self.lx.state and (ms := [x.strip() for x in rd.get("definition", "").split("|")]) \
                    and all(self.lx.members.get(x) == self.lx.state for x in ms):
                # `the invitation's status IS IN the stored terminals` (Invitation Operation 16; Term stored terminal:
                # accepted | declined | revoked, members of the status): one of them, as lower_actions.py reads it (an
                # OR over the members; unit `proof: generated checks for Invitation`)
                v = self.value(left, env)
                eqs = [f"{v} = ({self.member({'member': x, 'of': self.lx.state})})" for x in ms]
                pos = "(" + " \\/ ".join(eqs) + ")"
                neg = "(" + " /\\ ".join(e.replace(" = (", " <> (", 1) for e in eqs) + ")"
                return (pos, neg) if op == "In" else (neg, pos)
            if op in ("In", "NotIn") and right["shape"] == "constant" and rd.get("bound") \
                    and f"{self.seam}.runtime_in{camel(rd['bound'])}" in self.pr.names \
                    and re.match(r"the deployment's admitted range for an? ", rd.get("term", "")):
                # `the lifespan IS NOT IN the lifespan bounds` (Invitation Operation 3; Term lifespan bounds: `the
                # deployment's admitted range for a lifespan`): the deployment's range, the runtime's test, as
                # lower_actions.py reads it (unit `proof: generated checks for Invitation`)
                t = f"{self.rt('in' + camel(rd['bound']))} rt {self.value(left, env)}"
                pos, neg = f"{t} = true", f"{t} = false"
                return (pos, neg) if op == "In" else (neg, pos)
            if op in ("In", "NotIn") and right["shape"] == "constant" and rd.get("bound") \
                    and f"{self.svc}.in{camel(rd['bound'])}" in self.pr.names \
                    and f"{self.seam}.runtime_readDate" in self.pr.names \
                    and re.match(r"the calendar dates from \d{4}-\d{2}-\d{2} through \d{4}-\d{2}-\d{2}\.?$", rd.get("term", "")):
                # `the due day IS NOT IN the date range` (Due Date Operation 3; Term date range: `the calendar dates from
                # 0001-01-01 through 9999-12-31`): the generated membership of the year, month and day the runtime reads
                # from the value, as lower_actions.py reads it (date_range_def; unit `proof: generated checks for Due Date`)
                t = f"{self.svc}.in{camel(rd['bound'])} ({self.rt('readDate')} rt {self.value(left, env)})"
                pos, neg = f"{t} = true", f"{t} = false"
                return (pos, neg) if op == "In" else (neg, pos)
            if op in ("In", "NotIn") and right["shape"] == "derived" and rd.get("range"):
                # `IS NOT IN the whole numbers from the first place to the last` (Ordering Operation 4): both ends are
                # Terms of the run (Ordering 1), read as lower_actions.py reads them (run_value)
                v = self.value(left, env)
                lo, hi = self.run_end(rd["range"]["from"], env), self.run_end(rd["range"]["to"], env)
                pos, neg = f"({lo} <= {v})%Z /\\ ({v} <= {hi})%Z", f"(({v} < {lo})%Z \\/ ({hi} < {v})%Z)"
                return (pos, neg) if op == "In" else (neg, pos)
            raise Unstated(f"no statement form for the comparison {op} of {right.get('text')!r}")
        if "pred" in c:
            p = c["pred"]
            d = p.get("detail") or {}
            od = d.get("of", {}).get("detail") or {}
            if d.get("function") and d.get("predicate") in ("declares", "refuses", "answers") and self.seam_fn(d["function"]):
                # the deployment's function at the seam (Credential Operation 4, 22, 23, 66, 67, 68): the host's
                # answer, one of its members (unit `proof: generated checks for Credential`)
                return self.seam_fn_clause(d, env)
            if d.get("predicate") == "exists" and d.get("record") == self.lx.record and d.get("except") == "addressed" \
                    and self.class_form(d.get("term", "")) and self.pair_of(d.get("for", "")):
                # `a credential beside the credential id is effective-active for the pair` (Credential Operation 65):
                # another record the read holds, of the addressed record's pair, of the class
                env["reads_addressed"] = True
                fs = self.pair_of(d["for"])
                pos = (f"(exists o : {self.rec_t}, In o ({self.records()}) /\\ {self.fld(self.key, 'o')} <> "
                       f"{self.fld(self.key, self.addressed)} /\\ " + " /\\ ".join(
                           f"{self.fld(f, 'o')} = {self.fld(f, self.addressed)}" for f in fs)
                       + f" /\\ {self.in_class(d['term'], 'o')})")
                return (f"~ {pos}", pos) if d.get("negated") else (pos, f"~ {pos}")
            if d.get("predicate") == "malformed" and d["of"].get("shape") == "inputs" and od.get("any") and self.pairs:
                # `IF a string input of the call is malformed` (Deletion Record Operation 14, 19, 28): any one of the
                # call's string inputs, and a part of any pair of the list it supplies (Term string input names a key
                # word and a key value's value), each tested on its own, as lower_actions.py reads it (unit `proof:
                # generated checks for Deletion Record`)
                arms = [self.clause({"pred": {**p, "detail": {"predicate": "malformed", "of": {
                    "shape": "input", "text": i, "detail": {"input": i}}}}}, env)[0]
                    for i in od.get("inputs", []) if lower_camel(i) in env["params"]
                    and env["types"].get(lower_camel(i)) == "string"]
                for e in od.get("each") or []:
                    if lower_camel(e["input"]) in env["params"]:
                        part = self.value({"shape": "input", "text": e["each"], "detail": e}, {**env, "pair": "p"})
                        arms.append(f"(exists p : {self.pairs['type']}, In p {lower_camel(e['input'])} /\\ "
                                    f"{self.rt('isMalformed')} rt {part} = true)")
                if not arms:
                    raise Unstated(f"{d['of'].get('text')!r}: the call takes none of the rule's inputs")
                pos = "(" + " \\/ ".join(f"({a})" for a in arms) + ")"
                return (f"~ {pos}", pos) if d.get("negated") else (pos, f"~ {pos}")
            if d.get("predicate") == "share" and self.pairs and od.get("input") == self.pairs["input"] \
                    and d.get("part") == self.pairs["parts"][0]:
                # `IF two key values of the call share a key word` (Deletion Record Operation 31): some pair of the list
                # whose word more than one pair carries, as lower_actions.py counts them (unit `proof: generated checks
                # for Deletion Record`)
                kvs = self.value(d["of"], env)
                w = lambda x: self.value({"shape": "input", "text": d["part"], "detail": {"input": od["input"], "each": d["part"]}},  # noqa: E731
                                         {**env, "pair": x})
                pos = (f"(exists p : {self.pairs['type']}, In p {kvs} /\\ (Z.of_nat (List.length (List.filter (fun q : "
                       f"{self.pairs['type']} => String.eqb {w('q')} {w('p')}) {kvs})) > 1)%Z)")
                return pos, f"~ {pos}"
            if d.get("predicate") in ("malformed", "omitted") and self.bytes_input(d["of"]):
                # the byte layer's tests, where the input is a sequence of bytes (lower_actions.py)
                piece = "isMalformedBytes" if d["predicate"] == "malformed" else "isOmittedBytes"
                t = f"{self.rt(piece)} rt {self.value(d['of'], env)}"
                pos, neg = f"{t} = true", f"{t} = false"
                return (neg, pos) if d.get("negated") else (pos, neg)
            if d.get("predicate") == "empty" and self.bytes_input(d["of"]):
                # an empty sequence of bytes holds none, by the runtime's byte count
                t = f"{self.rt('byteLength')} rt {self.value(d['of'], env)}"
                pos, neg = f"({t} = 0)%Z", f"({t} <> 0)%Z"
                return (neg, pos) if d.get("negated") else (pos, neg)
            if d.get("predicate") == "malformed" and od.get("constant") == "supplied" \
                    and "malformed" in self.lx.terms.get(od.get("term", ""), ""):
                # a value the app supplies at the seam, whose Term says what makes it malformed: its own test
                t = f"{self.rt('isMalformed' + camel(od['term']))} rt {self.value(d['of'], env)}"
                pos, neg = f"{t} = true", f"{t} = false"
                return (neg, pos) if d.get("negated") else (pos, neg)
            if d.get("predicate") == "malformed" and d["of"]["shape"] == "member" and od.get("member") in self.lx.fields \
                    and lower_camel(od["member"]) in env["params"] and self.lx.members.get(od["member"]) != self.lx.state \
                    and env.get("types", {}).get(lower_camel(od["member"])) == "string":
                # `the context is malformed` (Invitation Operation 64): the input a member of a Term's value set of
                # fields names, the runtime's malformed test (unit `proof: generated checks for Invitation`)
                t = f"{self.rt('isMalformed')} rt {lower_camel(od['member'])}"
                pos, neg = f"{t} = true", f"{t} = false"
                return (neg, pos) if d.get("negated") else (pos, neg)
            if d.get("predicate") == "malformed" and d["of"]["shape"] == "input":
                inp = od.get("input", "")
                v = self.value(d['of'], env)
                ty = env.get("types", {}).get(lower_camel(inp), "string")
                piece = "isMalformed" + camel(inp)
                if "malformed" in self.lx.terms.get(inp, "") and f"{self.seam}.runtime_{piece}" in self.pr.names:
                    # an input whose Term says what makes it malformed is tested by the runtime's piece for it, of
                    # whatever type it is (lower_actions.py: a structured input, Event Log's query; an input that takes
                    # a default, Task's window)
                    t = f"{self.rt(piece)} rt {v}"
                    if od.get("defaulted"):
                        # the code tests the window the call carries before it takes the default: a blank one is no
                        # malformed one, which the host owes
                        self.law("blank_not_malformed", f"({self.rt('isBlank')} rt) ({self.rt(piece)} rt)",
                                 self.cites_shared("malformed"), env)
                elif re.search(r"\bmalformed where it is not an instant\.?$", self.lx.terms.get(inp, "")) \
                        and f"{self.seam}.runtime_isMalformedInstant" in self.pr.names:
                    # an input whose Term says it is malformed where it is not an instant (Deletion Record Operation 27:
                    # `window start is malformed`): the runtime's instant test, as lower_actions.py tests it (unit
                    # `proof: generated checks for Deletion Record`)
                    t = f"{self.rt('isMalformedInstant')} rt {v}"
                elif ty == "Z" and f"{self.seam}.runtime_isMalformedInt" in self.pr.names:
                    # a whole-number input (Ordering's destination): Execution Contract Input 1 by its declared type,
                    # the runtime's whole-number test, as lower_actions.py tests it
                    t = f"{self.rt('isMalformedInt')} rt {v}"
                elif ty != "string":
                    raise Unstated(f"no statement form for a malformed {ty.split('.')[-1]}: the input {inp} is no "
                                   "string, and its Term says nothing of what makes it malformed")
                else:
                    t = f"{self.rt('isMalformed')} rt {v}"
                pos, neg = f"{t} = true", f"{t} = false"
                return (neg, pos) if d.get("negated") else (pos, neg)
            if d.get("predicate") == "exists" and d.get("record") == self.lx.record and d.get("where"):
                # `a <record> carries the <field> ...` / `no <record> carries ...`: a record the read holds with it
                o = "o"
                parts = [f"In {o} ({self.records()})"] + \
                        [f"{self.fld(f, o)} = {self.value(v, env)}" for f, v in d["where"].items()]
                if d.get("state"):
                    sf = self.lx.members.get(d["state"])
                    parts.append(f"{self.fld(sf, o)} = ({self.member({'member': d['state'], 'of': sf})})")
                if d.get("window"):
                    # `a pending invitation that carries the context reads live` (Invitation Operation 54, 58, 59): the
                    # record reads in the window its Term defines (unit `proof: generated checks for Invitation`)
                    if not (wt := self.window_term(d["window"])):
                        raise Unstated(f"a window no Term defines: {d['window']}")
                    parts.append(self.window(wt, o))
                pos = f"(exists {o} : {self.rec_t}, " + " /\\ ".join(parts) + ")"
                return (f"~ {pos}", pos) if d.get("negated") else (pos, f"~ {pos}")
            if d.get("predicate") == "present" and d.get("which") == "addressed" and d.get("record") == self.lx.record \
                    and d.get("field") in self.lx.fields and self.optional(d["field"]):
                # `the task is removed` (Task Operation 7, 68, 72; Term removed): the addressed record holds the field;
                # in a rule of an action with no lookup by key (Read's Operation 68), a record the rule names, bound as
                # a PRECEDES binds it
                if env.get("bind_this"):
                    if not env.get("this"):
                        env["this"] = "t"
                        env.setdefault("binders", []).append(f"(t : {self.rec_t})")
                    v = self.fld(d["field"], env["this"])
                else:
                    env["reads_addressed"] = True
                    v = self.fld(d["field"], self.addressed)
                pos, neg = f"{v} <> None", f"{v} = None"
                return (neg, pos) if d.get("negated") else (pos, neg)
            if d.get("predicate") == "term" and d.get("which") == "addressed" and d.get("record") == self.lx.record \
                    and (lm := self.lapse_form(d.get("definition", ""))):
                # `the session is lapsed` (Session Operation 16; Term lapsed: `the session's status EQUALS active and now
                # is no earlier than the session's expiry instant`): the addressed record in that state, and now not
                # before its instant, in the runtime's instant keys and Hydra's order (`lt`; Execution Contract Logic
                # confinement 10), as lower_actions.py reads it (unit `proof: generated checks for Session`)
                env["reads_addressed"] = True
                pos = self.lapsed(lm, self.addressed)
                return (f"~ ({pos})", pos) if d.get("negated") else (pos, f"~ ({pos})")
            if d.get("predicate") == "window" and d.get("which") == "addressed" and d.get("record") == self.lx.record \
                    and (wt := self.window_term(d.get("term", ""))):
                # `the invitation reads lapsed` (Invitation Operation 20; Term lapsed: `the window reading of a pending
                # invitation where now DOES NOT PRECEDE the invitation's expiry instant`): the addressed record in that
                # state, and now before its instant or not, in the runtime's instant keys and Hydra's lt, as
                # lower_actions.py reads it (window_cond; unit `proof: generated checks for Invitation`)
                env["reads_addressed"] = True
                pos = self.window(wt, self.addressed)
                return (f"~ ({pos})", pos) if d.get("negated") else (pos, f"~ ({pos})")
            if d.get("predicate") == "names" and d.get("as") and (od.get("term") or "") not in self.lx.fields \
                    and f"{self.seam}.read_{lower_camel(f'{od.get('term')} {d['as']} from')}" in self.pr.names:
                # `a revocation status names the credential revoked` (Actor Identity Operation 36; its Term: `names
                # the credential revoked as of an instant where the revocation's effective instant is no later than
                # that instant`, and [Attest] reads it as of now): the instant the host injects it names it so from is
                # given and now is not before it, in the runtime's instant keys and Hydra's lt, as lower_actions.py
                # reads it (seam_names; unit `proof: generated checks for Actor Identity`)
                acc = self.pr.need(f"{self.seam}.read_{lower_camel(f'{od['term']} {d['as']} from')}")
                at = self.value(d["as of"], env) if d.get("as of") else \
                    f"({self.pr.need(self.seam + '.read_now')} {self.read_var})"
                key = self.rt("instantKey")
                pos = (f"(exists from : string, {acc} {self.read_var} = Some from /\\ "
                       f"hydra.core.lib.ordering.lt ({key} rt {at}) ({key} rt from) = false)")
                return (f"~ {pos}", pos) if d.get("negated") else (pos, f"~ {pos}")
            if d.get("predicate") == "matches":
                pos = self.matches(d, env)
                return (f"~ ({pos})", pos) if d.get("negated") else (pos, f"~ ({pos})")
            raise Unstated(f"no statement form for the predicate {p.get('text')!r}")
        if self.key_one_absent(c):
            # `no due date EXISTS for the item reference` (unit `proof: generated checks for Due Date`)
            if not self.has_kp(self.key, env):
                raise Unstated(f"the printed function takes no parameter {self.kp(self.key)}")
            o = "o"
            pos = f"(exists {o} : {self.rec_t}, In {o} ({self.records()}) /\\ {self.fld(self.key, o)} = {self.kp(self.key)})"
            return f"~ {pos}", pos
        if (kx := self.key_parts_exists(c)):
            # (unit `proof: generated checks for Favorite`)
            o = "o"
            for k in self.lx.keys:
                if not self.has_kp(k, env):
                    raise Unstated(f"the printed function takes no parameter {self.kp(k)}")
            parts = [f"In {o} ({self.records()})"] + [f"{self.fld(k, o)} = {self.kp(k)}" for k in self.lx.keys]
            if kx[1]:
                parts.append(f"{self.fld(self.lx.state, o)} = ({self.member({'member': kx[1], 'of': self.lx.state})})")
            pos = f"(exists {o} : {self.rec_t}, " + " /\\ ".join(parts) + ")"
            return (f"~ {pos}", pos) if kx[0] else (pos, f"~ {pos}")
        if self.class_exists(c):
            # (unit `proof: generated checks for Credential`)
            return self.class_clause(c, env)
        if self.state_exists(c):
            # `an active assignment EXISTS for the task reference` (Assignment Operation 6, 49, 52): a record the read
            # holds in that member carrying the input as the field (unit `proof: generated checks for Assignment`)
            return self.state_exists_clause(c, env)
        if self.found(c, env):
            # `an attestation EXISTS for the attestation id` (Actor Identity Operation 16 to 19, 41): the record the
            # call addresses, bound by the lookup by key; it carries the key (unit `proof: generated checks for Actor
            # Identity`)
            env["reads_addressed"] = True
            pos = f"{self.fld(self.key, self.addressed)} = {self.kp(self.key)}"
            return pos, f"~ ({pos})"
        ex = c.get("exists") or []
        if self.key and len(ex) == 2 and ex[0].get("text") == f"no {self.lx.record}" \
                and (ex[1].get("detail") or {}).get("input") == self.key and self.absence(c, env):
            # `IF no list EXISTS for the list id THEN [Delete List] MUST NOT write` (List Operation 9), where no refusal
            # reads it: the same absence the refusal form says, read as `no list carries the list id` is (unit `tooling:
            # the lowering reads EXISTS for in a rule that does not write`)
            return self.clause({"pred": {"shape": "predicate", "text": f"no {self.lx.record} carries the {self.key}",
                                         "detail": {"predicate": "exists", "negated": True, "record": self.lx.record,
                                                    "where": {self.key: {"shape": "input", "text": f"the {self.key}",
                                                                         "detail": {"input": self.key}}}}}}, env)
        raise Unstated(f"no statement form for the clause {json.dumps(c)[:80]}")

    def whole_fields(self, objs: list[dict]) -> list[str]:
        """The record's fields an answer names, each a field of it, or a member of a Term whose value set is the
        record's fields (Actor Identity's Term attestation field: `proof` resolved as its member)."""
        out = []
        for o in objs:
            d = o.get("detail") or {}
            if o["shape"] == "field" and d.get("record") == self.lx.record and d.get("field") in self.lx.fields:
                out.append(d["field"])
            elif o["shape"] == "member" and d.get("member") in self.lx.fields \
                    and {x.strip() for x in re.split(r" — |\.$", self.lx.terms.get(d.get("of") or "", ""))[0].split("|")} \
                    == set(self.lx.fields) - self.other_fields():
                out.append(d["member"])
        return out

    @staticmethod
    def field_as_member(objs: list[dict]) -> bool:
        """An answer of the record's fields one of which the resolver reads as a member of a Term of the fields (Actor
        Identity's Operation 28, 49). The whole-record forms take only these for now: they would reach Permissions'
        Operation 27 and 36 too, whose statements print as before until a unit reprints its proof folder."""
        return any(o["shape"] == "member" for o in objs)

    def other_fields(self) -> set[str]:
        """The fields of the page's other records (Actor Identity's actor id, the actor's)."""
        return {f for o, (_, fs) in LT.other_records(self.lx).items() for f in fs}

    def seam_set(self, sh: dict) -> str | None:
        """A Term the host reads at the seam, defined as a value set and no field of the record (Actor Identity's
        registry answer, credential check, proof check), that the printed Read carries: its name, else None."""
        t = (sh.get("detail") or {}).get("term")
        if sh.get("shape") != "derived" or not t or t in self.lx.fields \
                or not LA.Lowering.value_set(self.lx.terms.get(t, "")) \
                or f"{self.seam}.read_{lower_camel(t)}" not in self.pr.names:
            return None
        return t

    def found(self, c: dict, env: dict) -> bool:
        """`a(n) <record> EXISTS for the <key>`, the key the call carries."""
        ex = c.get("exists") or []
        return len(ex) == 2 and ex[0].get("text") in (f"an {self.lx.record}", f"a {self.lx.record}") \
            and (ex[1].get("detail") or {}).get("input") == self.key and self.has_kp(self.key, env)

    @staticmethod
    def no_cache(c: dict) -> bool | None:
        """`no cached <result> EXISTS for ...` / `a cached <result> EXISTS ...`, where the page lets an implementation
        cache it (Actor Identity's Verification caching 1): the build keeps none (lower_actions.py, no_cache), so the
        first holds of every call and the second of none. True or False for such a clause, None for any other."""
        ex = c.get("exists") or []
        if ex and (ex[0].get("detail") or {}).get("cache") and (ex[0]["detail"].get("may") or ""):
            return ex[0]["text"].startswith("no ")
        return None

    def drop_no_cache(self, c: dict | None) -> dict | None:
        """A condition with its clauses on a cache the build keeps none of taken out where they hold of every call;
        one that holds of no call stops the statement."""
        if not c:
            return c
        parts = c.get("and") or [c]
        if not any(self.no_cache(x) is not None for x in parts):
            return c
        if any(self.no_cache(x) is False for x in parts):
            raise Unstated("a clause on a cached result, which holds of no call: the build keeps none (Verification "
                           "caching 1 lets it keep one or not)")
        kept = [x for x in parts if self.no_cache(x) is None]
        return None if not kept else kept[0] if len(kept) == 1 else {"and": kept}

    def plus_seconds(self, definition: str, env: dict) -> tuple[str, str] | None:
        """A Term defined by the declared sum, in the page's code names, of an instant field and a whole-number input
        (Session's `Term expiry deadline: \\`(issued_at + session_duration)\\``): the field, and the input as the call
        carries it, or, where the page binds a blank one to a default (`IF <input> EQUALS blank THEN [A] MUST apply the
        <default>`, Session Operation 6), the default in its place, as lower_actions.py takes it."""
        m = re.match(r"`\(([a-z_]+) \+ ([a-z_]+)\)`", definition or "")
        if not m:
            return None
        fld = next((f for f, c in self.lx.fields.items() if c == m.group(1) and "instant" in f), None)
        inp = m.group(2).replace("_", " ")
        x = lower_camel(inp)
        if not fld or env.get("types", {}).get(x) != "Z":
            return None
        b = re.search(rf"^[A-Z][\w ]*? \d+: IF {re.escape(inp)} EQUALS blank THEN \[\w[\w ]*\] MUST apply the "
                      r"([\w ]+)\.$", self.page_text, re.M)
        if b:
            x = f"(if {self.rt('isBlankInt')} rt {x} then {self.rt(lower_camel(b.group(1)))} rt else {x})"
        return fld, x

    def lapse_form(self, definition: str) -> tuple[str, str] | None:
        """A Term of the form `the <record>'s status EQUALS <member> and now is no earlier than the <record>'s
        <instant>` (Session's Term lapsed): (member, instant field), or None."""
        m = re.fullmatch(rf"the {re.escape(self.lx.record)}'s (\w[\w ]*?) EQUALS (\w+) and now is no earlier than the "
                         rf"{re.escape(self.lx.record)}'s (\w[\w ]*)", definition)
        if not (m and self.lx.members.get(m.group(2)) == m.group(1) and m.group(3) in self.lx.fields):
            return None
        return m.group(2), m.group(3)

    @property
    def code_fields(self) -> dict[str, str]:
        """The record's fields by their code names (the page's projections)."""
        return {c: f for f, c in self.lx.fields.items()}

    def nested_arm(self, atype: str, mem: str | None) -> tuple[str, str] | None:
        """The arm of an answer type whose one argument is a type of its own with a member that carries nothing: (the
        arm's constructor, the member's)."""
        for ctor in self.pr.ctors.get(atype, []):
            argt = self.pr.ctor_arg.get(ctor, "")
            inner = f"{argt}_{camel(mem or '')}"
            if mem and inner in self.pr.ctors.get(argt, []) and self.pr.ctor_arg.get(inner) == "unit":
                return ctor, inner
        return None

    def effective_form(self, phrase: str) -> tuple[str, tuple[str, str]] | None:
        """A field whose Term derives it: `<member> where the <record> is <term>, and the stored <field> otherwise`,
        <term> of the lapse form (Session's Term effective status): (member, the lapse form), or None."""
        m = re.match(rf"(\w+) where the {re.escape(self.lx.record)} is (\w+), and the stored (\w+) otherwise",
                     self.lx.terms.get(phrase, ""))
        if not m or phrase not in self.lx.fields:
            return None
        lm = self.lapse_form(self.lx.terms.get(m.group(2), ""))
        return (m.group(1), lm) if lm and self.lx.members.get(lm[0]) == m.group(3) else None

    def lapsed(self, lm: tuple[str, str], var: str) -> str:
        mem, inst = lm
        sf = self.lx.members[mem]
        key = self.rt("instantKey")
        now = f"({self.pr.need(self.seam + '.read_now')} {self.read_var})"
        return (f"{self.fld(sf, var)} = ({self.member({'member': mem, 'of': sf})}) /\\ "
                f"hydra.core.lib.ordering.lt ({key} rt {now}) ({key} rt ({self.fld(inst, var)})) = false")

    def window_term(self, term: str) -> tuple[str, bool, str] | None:
        """A window reading a Term defines (Invitation's `Term lapsed: the window reading of a pending invitation where
        now DOES NOT PRECEDE the invitation's expiry instant`), as lower_actions.py reads it: (the state, whether now
        precedes the field, the instant field), or None."""
        d = re.split(r";| — ", self.lx.terms.get(term, ""))[0].strip().rstrip(".")
        rec = re.escape(self.lx.record)
        m = re.fullmatch(rf"the window reading of an? ([a-z-]+) {rec} where now (DOES NOT PRECEDE|PRECEDES) the {rec}'s "
                         rf"([a-z ]+)", d)
        if not (m and self.lx.members.get(m.group(1)) == self.lx.state and m.group(3) in self.lx.fields):
            return None
        return m.group(1), m.group(2) == "PRECEDES", m.group(3)

    def window(self, wt: tuple[str, bool, str], var: str) -> str:
        """The record var stands in the window's state, and now precedes its instant field (or not)."""
        mem, precedes, inst = wt
        sf = self.lx.members[mem]
        key = self.rt("instantKey")
        now = f"({self.pr.need(self.seam + '.read_now')} {self.read_var})"
        return (f"{self.fld(sf, var)} = ({self.member({'member': mem, 'of': sf})}) /\\ "
                f"hydra.core.lib.ordering.lt ({key} rt {now}) ({key} rt ({self.fld(inst, var)})) = "
                f"{'true' if precedes else 'false'}")

    def bytes_input(self, sh: dict) -> bool:
        """An input whose field is a sequence of bytes (lower_types.field_type), which the lowering tests and counts
        by the runtime's byte layer."""
        i = (sh.get("detail") or {}).get("input")
        return sh.get("shape") == "input" and i in self.lx.fields and LT.field_type(self.lx, i) == {"literal": "binary"}

    # ---- the host's laws and the atom's invariants ------------------------------------------------------
    def cites_shared(self, term: str) -> bool:
        """The page cites the term from the Shared vocabulary (`Term cited: ..., <term>, ...: Shared vocabulary`)."""
        m = re.search(r"^Term cited: (.+?): Shared vocabulary\.?$", self.page_text, re.M)
        return bool(m and term in [x.strip() for x in m.group(1).split(",")])

    def law(self, name: str, args: str, stated: bool, env: dict, term: str = "") -> None:
        """A host law the statement leans on: taken as a named hypothesis where the page carries its rule, and
        otherwise reported as wanted and not assumed. `term` names the page's Term the law cites, where it cites one."""
        cites = re.sub(r"<(input|bound)>", term, HOST_LAWS[name]["cites"])
        if stated:
            if (name, args, cites) not in env.setdefault("laws", []):
                env["laws"].append((name, args, cites))
        else:
            env.setdefault("wanted", []).append(f"{name}: {cites}")

    def law_hyps(self, env: dict) -> list[tuple[str, str]]:
        return [(f"the host owes it: {c}", f"host_laws.{n} {a}") for n, a, c in env.get("laws", [])]

    def owed_unique(self, field: str, normalized: bool, set_name: str | None) -> str:
        """The page's own rule that no two records of the read share the field (in the set, where the rule names one):
        `Two <records> in one <owner>'s <set> MUST NOT share a [normalized] <field>.` or `The atom MUST NOT reuse a
        <field>.` Its Definition is printed once, named for the rule, over the runtime and the read, and the statement
        takes it as a hypothesis owed by the atom's invariants: a later form proves that every action keeps it."""
        lab = rec = None
        fp = ("normalized " if normalized else "") + field
        for m in re.finditer(r"^\s*([A-Z][\w ]*? \d+(?:\.\d+)?): (.+)$", self.page_text, re.M):
            t = m.group(2)
            a = re.fullmatch(rf"Two {re.escape(self.lx.records)} in one ([\w ]+?)'s ([\w ]+?) MUST NOT share an? "
                             rf"{re.escape(fp)}\.", t)
            b = re.fullmatch(rf"The atom MUST NOT reuse an? {re.escape(fp)}\.", t)
            if a and set_name and a.group(2) == set_name or b and not set_name and not normalized:
                lab, rec = m.group(1), t
                break
        if not lab:
            raise Unstated(f"two readings, true of different code where two {self.lx.records} share the {fp}"
                           + (f" in the {set_name}" if set_name else "") + ", and no rule of the page forbids it")
        name = re.sub(r"\W+", "_", lab.lower())
        if name in self.owed_defs:
            return name
        a_, b_ = "a", "b"
        parts = [f"In {a_} ({self.records()})", f"In {b_} ({self.records()})"]
        if set_name:
            st = self.lx.terms.get(set_name, "")
            ms = self.set_form(st)
            if not ms:
                raise Unstated(f"Term {set_name} is in no set form the printer reads")
            carry, whose, mem, absent = ms
            sv = self.member({"member": mem, "of": whose})
            parts += [f"{self.fld(carry, a_)} = {self.fld(carry, b_)}", f"{self.fld(whose, a_)} = ({sv})",
                      f"{self.fld(whose, b_)} = ({sv})"]
            if absent:
                parts += [f"{self.fld(absent, a_)} = None", f"{self.fld(absent, b_)} = None"]
        if normalized:
            norm = self.rt("normalize")
            parts.append(f"{norm} rt ({self.fld(field, a_)}) = {norm} rt ({self.fld(field, b_)})")
        else:
            parts.append(f"{self.fld(field, a_)} = {self.fld(field, b_)}")
        read_t = self.pr.need(f"{self.seam}.Read")
        rt_t = self.pr.need(f"{self.seam}.Runtime")
        d = (f"(* {lab}: {rec} Owed by the atom's invariants: a later form proves that every action keeps it. *)\n"
             f"Definition {name} (rt : {rt_t}) ({self.read_var} : {read_t}) : Prop :=\n"
             f"  forall {a_} {b_} : {self.rec_t}, " + " -> ".join(parts) + f" -> {a_} = {b_}.\n")
        self.owed_defs[name] = (lab, d)
        return name

    def owed_read_by_commit(self, tie: dict) -> str:
        """What a place in a read is, where a rule orders two records sharing an instant by their recording commit (Assignment
        Operation 28a, Term recording commit): the store answers a set read by the commit that first wrote each record
        (Execution Contract Read 5's test), so the place in the read is the place in the commits' one order. The records
        carry no commit, so the premise says nothing over them: it is named, and owed, so that the statement of the order
        says what its place stands for (unit `proof: two more list answers say their order, Permissions' [Read] and
        Assignment's [History For]`)."""
        name = f"{self.lx.records.replace(' ', '_')}_read_by_commit"
        if name in self.owed_defs:
            return name
        commit = next(x["detail"]["by commit"] for x in tie["shapes"] if (x.get("detail") or {}).get("by commit"))
        lab = (f"Execution Contract Read 5: a read lists each {self.lx.record} in the order of its {commit}, the commit that "
               f"first wrote it")
        read_t = self.pr.need(f"{self.seam}.Read")
        rt_t = self.pr.need(f"{self.seam}.Runtime")
        d = (f"(* {lab}. Owed by the store; the {self.lx.records} carry no {commit}, so it is a premise by name and says nothing\n"
             f"   over them: it is what a place in the read stands for. *)\n"
             f"Definition {name} (rt : {rt_t}) ({self.read_var} : {read_t}) : Prop := True.\n")
        self.owed_defs[name] = (lab, d)
        return name

    def owed_ids_once(self) -> str:
        """What a list answer in Execution Contract Read 5's order takes of the read: a read lists each record once, so no
        two entries of it carry one key (unit `proof: an answer that is a list says its order, on Pending For alone`). The
        page's own rule is the one `The atom MUST NOT reuse a <key>` (Identity 5), which says two records sharing a key are
        one record; the read is a list, and one record listed twice is two entries of it. Execution Contract Database 8
        (a check of one state of the records holds at every commit: no two records share an id) is the store's. Owed like
        the rule, and not read as an invariant the atom keeps: the statements of the invariants say nothing of it."""
        name = f"{self.key.replace(' ', '_')}s_listed_once"
        if name in self.owed_defs:
            return name
        lab = f"Execution Contract Database 8: a read lists each {self.lx.record} once, no two entries of it carry one {self.key}"
        read_t = self.pr.need(f"{self.seam}.Read")
        rt_t = self.pr.need(f"{self.seam}.Runtime")
        d = (f"(* {lab}. Owed by the store: a write keeps it, which no statement of this folder says. *)\n"
             f"Definition {name} (rt : {rt_t}) ({self.read_var} : {read_t}) : Prop :=\n"
             f"  NoDup (List.map (fun o : {self.rec_t} => {self.fld(self.key, 'o')}) ({self.records()})).\n")
        self.owed_defs[name] = (lab, d)
        return name

    def owed_distinct(self, field: str, same: str) -> str:
        """The page's own rule that no two distinct records of the read carrying one <same> share the field:
        `Two distinct [<qualifier> ]<records> of one <same> MUST NOT share a <field>.` (Event Log's Invariant 3.1, no two
        landed events of one stream share a sequence number), where a qualifier is a Term that defines it as every
        record a successful call wrote, which every record the read holds is. Printed once, as owed_unique prints its rule:
        a hypothesis owed by the atom's invariants, which a later form proves that every action keeps."""
        lab = rec = None
        for m in re.finditer(r"^\s*([A-Z][\w ]*? \d+(?:\.\d+)?): (.+)$", self.page_text, re.M):
            a = re.fullmatch(rf"Two distinct ((?:\w+ )*?){re.escape(self.lx.records)} of one ([\w ]+?) MUST NOT share an? "
                             rf"([\w ]+)\.", m.group(2))
            if a and (a.group(2), a.group(3)) == (same, field) and all(
                    re.fullmatch(rf"an? {re.escape(self.lx.record)} a successful \[\w[\w ]*\] wrote\.?", self.lx.terms.get(q, ""))
                    for q in a.group(1).split()):
                lab, rec = m.group(1), m.group(2)
                break
        if not lab:
            raise Unstated(f"two {self.lx.records} of one {same} may share a {field}, and no rule of the page forbids it")
        name = re.sub(r"\W+", "_", lab.lower())
        if name in self.owed_defs:
            return name
        a_, b_ = "a", "b"
        d = (f"(* {lab}: {rec} Owed by the atom's invariants: a later form proves that every action keeps it. *)\n"
             f"Definition {name} (rt : {self.pr.need(f'{self.seam}.Runtime')}) ({self.read_var} : "
             f"{self.pr.need(f'{self.seam}.Read')}) : Prop :=\n"
             f"  forall {a_} {b_} : {self.rec_t}, In {a_} ({self.records()}) -> In {b_} ({self.records()}) -> "
             f"{self.fld(same, a_)} = {self.fld(same, b_)} -> {self.fld(field, a_)} = {self.fld(field, b_)} -> {a_} = {b_}.\n")
        self.owed_defs[name] = (lab, d)
        return name

    def read_rules(self) -> tuple[list[tuple[str, str, str]], list[dict]]:
        """The invariants about what a read answers (`A read ... MUST [NOT] answer ...`), read from the rules' trees, never
        from the printed code: those the form takes, (label, text, what it says), and those it does not, each with the
        words it cannot read. Three rules together say which records a read answers and in what order: `EVERY <qualifier>
        <record> of the supplied <stream> the read's <query> matches` (Event Log's Invariant 5.1), `the <records> by <field>,
        rising` (5.2) and `an <record> of a <stream> other than the supplied <stream>` (5.4)."""
        lx = self.lx
        rec, recs = lx.record.split(), lx.records.split()
        quals = [q for q, d in lx.terms.items() if re.fullmatch(rf"an? {re.escape(lx.record)} a successful \[\w[\w ]*\] wrote\.?", d)]
        forms = {"every": ("Must", ["EVERY", *quals[:1], *rec, "of", "the", "supplied", "stream", "the", "read", "'s", "query", "matches"]),
                 "order": ("Must", ["the", *recs, "by", "sequence", "number", ",", "rising"]),
                 "other": ("MustNot", ["an", *rec, "of", "a", "stream", "other", "than", "the", "supplied", "stream"])}
        subjects = (["a", "read"], ["a", "read", "that", "takes", "a", "query"])
        taken, unread = [], []
        for m in re.finditer(r"^\s*(Invariant \d+(?:\.\d+)?): (An? read\b.+)$", self.page_text, re.M):
            lab, text = m.group(1), m.group(2)
            row = self.pretest_rows.get(lab)
            tree = R.parse_tree(row["tree"]) if row and row.get("tree") else None
            what = None
            if tree and tree[0] == "RPlain" and tree[2][0] == "MkObl" and tree[2][3][0] == "OAtom" and tree[2][2] == "v_answer" \
                    and R.words_of(tree[1][1]) in subjects:
                obj = R.words_of(tree[2][3][1])
                what = next((k for k, (modal, ws) in forms.items() if tree[2][1] == modal and obj == ws), None)
            if what:
                taken.append((lab, text, what))
            else:
                unread.append({"label": lab, "why": "a rule about what a read answers, which the printer states in no form: "
                               "the form reads `a read` that answers every landed record of the supplied stream its query "
                               "matches, the records by a field rising, or no record of another stream"})
        if taken and sorted(w for _, _, w in taken) != sorted(forms):
            unread += [{"label": lab, "why": f"a read's answer is stated from the three rules together ({', '.join(forms)}), "
                        "and the page lacks one of them"} for lab, _, _ in taken]
            taken = []
        return taken, unread

    def read_statement(self, taken: list[tuple[str, str, str]]) -> Statement:
        """What a read answers, of the read it reaches, from its three rules (unit `proof: Event Log's [Read] says which
        events it answers, and in what order`): the answer rises strictly by sequence number, and a record is in it exactly
        where the read holds it, it carries the supplied stream and the query matches it. The strictness is the page's
        Invariant 3.1 (no two distinct landed events of one stream share a sequence number) and the store's, that a read
        lists each event once, both owed. Over any build of the action's type, in a Section of its own: a build that
        never answers an event is refused by it, the printed function is proved to meet it."""
        lx = self.lx
        acts = [a for a in lx.actions.values() if a.inputs == ["query"]
                and self.pr.field_type.get(self.pr.need(f"{self.seam}.{lower_camel(a.name)}Outcome_answer")) == f"(list) ({self.rec_t})"]
        if len(acts) != 1:
            raise Unstated("a read that takes a query: no one action answers a list of the records for it")
        act = acts[0]
        fn, params = self.function(act)
        env: dict = {"params": {n for n, _ in params}, "types": dict(params)}
        hyps, bound = self.admitted(act, env, frames=False)
        if bound:
            raise Unstated("a read that addresses a record")
        env.setdefault("owed", []).extend([self.owed_ids_once(), self.owed_distinct("sequence number", "stream")])
        ans = f"{self.pr.need(f'{self.seam}.{lower_camel(act.name)}Outcome_answer')} out"
        seq, supplied = "sequence number", self.pr.need(f"{self.seam}.read_suppliedStream")
        qv = lower_camel(act.inputs[0])
        concl = [f"Stdlib.Sorting.Sorted.StronglySorted (fun a b : {self.rec_t} => ({self.fld(seq, 'a')} < {self.fld(seq, 'b')})%Z) ({ans})",
                 f"forall e : {self.rec_t}, In e ({ans}) <-> In e ({self.records()}) /\\ {self.fld('stream', 'e')} = ({supplied} "
                 f"{self.read_var}) /\\ {self.rt('queryMatches')} rt {qv} e = true"]
        labs = [lab for lab, _, _ in taken]
        head = labs[0].rsplit(" ", 1)[0]
        label = f"{head} {', '.join(l.rsplit(' ', 1)[1] for l in labs[:-1])} and {labs[-1].rsplit(' ', 1)[1]}"
        er = {"label": label, "text": " ".join(t for _, t, _ in taken)}
        st = self.emit(er, act, fn, params, False, hyps, concl,
                       f"the call answers the events of the supplied stream the query matches, the read's, by sequence number rising",
                       "admitted", env=env)
        st.text = st.text.replace(f"      {self.svc}.{fn} rt", f"      {fn} rt")
        st.any_fn = fn
        return st

    def owed_key_unique(self) -> str:
        """The page's own rule that no two records of the read carry every part of one key a Term names as two fields:
        `Two <records> MUST NOT share a <key term>.` (Favorite Invariant 1.1, `Two favorites MUST NOT share a pair`),
        printed once, as owed_unique prints its rule (unit `tooling: the printer reads Favorite's Operation 26 to 28`)."""
        lab = rec = None
        for m in re.finditer(r"^\s*([A-Z][\w ]*? \d+(?:\.\d+)?): (.+)$", self.page_text, re.M):
            if self.lx.key_term and len(self.lx.keys) > 1 \
                    and m.group(2) == f"Two {self.lx.records} MUST NOT share a {self.lx.key_term}.":
                lab, rec = m.group(1), m.group(2)
                break
        if not lab:
            raise Unstated(f"two readings, true of different code where two {self.lx.records} share a "
                           f"{self.lx.key_term or self.key}, and no rule of the page forbids it")
        name = re.sub(r"\W+", "_", lab.lower())
        if name in self.owed_defs:
            return name
        parts = [f"In a ({self.records()})", f"In b ({self.records()})"] \
            + [f"{self.fld(k, 'a')} = {self.fld(k, 'b')}" for k in self.lx.keys]
        d = (f"(* {lab}: {rec} Owed by the atom's invariants: a later form proves that every action keeps it. *)\n"
             f"Definition {name} (rt : {self.pr.need(f'{self.seam}.Runtime')}) ({self.read_var} : "
             f"{self.pr.need(f'{self.seam}.Read')}) : Prop :=\n"
             f"  forall a b : {self.rec_t}, " + " -> ".join(parts) + " -> a = b.\n")
        self.owed_defs[name] = (lab, d)
        return name

    def owed_pair(self, state: str, fields: list[str], pair: str) -> str:
        """The page's own rule that no two records of one state match one pair: `The <set> MUST NOT hold two <records>
        over one <pair>`, Term <set> the records whose <state field> EQUALS <member> (Permissions Invariant 11.1; unit
        `proof: generated checks for Permissions`), printed once, as owed_unique prints its rule."""
        lab = rec = None
        for m in re.finditer(r"^\s*([A-Z][\w ]*? \d+(?:\.\d+)?): (.+)$", self.page_text, re.M):
            a = re.match(rf"The ([\w ]+?) MUST NOT hold two {re.escape(self.lx.records)} over one {re.escape(pair)}\b",
                         m.group(2))
            if a and re.search(rf"\bwhose {re.escape(self.lx.state)} EQUALS {re.escape(state)}\b",
                               self.lx.terms.get(a.group(1), "")):
                lab, rec = m.group(1), m.group(2)
                break
        if not lab:
            raise Unstated(f"two readings, true of different code where two {state} {self.lx.records} match one "
                           f"{pair}, and no rule of the page forbids it")
        name = re.sub(r"\W+", "_", lab.lower())
        if name in self.owed_defs:
            return name
        sv = self.member({"member": state, "of": self.lx.state})
        parts = [f"In a ({self.records()})", f"In b ({self.records()})", f"{self.fld(self.lx.state, 'a')} = ({sv})",
                 f"{self.fld(self.lx.state, 'b')} = ({sv})"] + [f"{self.fld(f, 'a')} = {self.fld(f, 'b')}" for f in fields]
        read_t = self.pr.need(f"{self.seam}.Read")
        rt_t = self.pr.need(f"{self.seam}.Runtime")
        d = (f"(* {lab}: {rec} Owed by the atom's invariants: a later form proves that every action keeps it. *)\n"
             f"Definition {name} (rt : {rt_t}) ({self.read_var} : {read_t}) : Prop :=\n"
             f"  forall a b : {self.rec_t}, " + " -> ".join(parts) + " -> a = b.\n")
        self.owed_defs[name] = (lab, d)
        return name

    def run_end(self, term: str, env: dict) -> str:
        """A Term of the run (`For each <x>, the atom MUST hold ONE <group>, the <field>s running from the first
        <field> to the last with none missing`, Ordering 1) as a whole number, in the forms lower_actions.py's
        run_value reads: `the <field> <n>`; `the <field> equal to the number of <records> a <group> holds` (the records
        of the read carrying the call's <group key>); `the <field> one after the <term>`."""
        m = re.search(r"^(\w[\w ]*? \d+): For each \w[\w ]*?, the atom MUST hold ONE (\w+), the (\w+)s running from the first "
                      r"\3 to the last with none missing\.$", self.page_text, re.M)
        if not m:
            raise Unstated(f"Term {term}: no run of a field the page holds")
        grp, fld = m.group(2), m.group(3)
        gkey, d, f = self.lx.identities.get(grp), self.lx.terms.get(term, ""), re.escape(fld)
        if (n := re.match(rf"the {f} (\d+)\b", d)):
            return n.group(1)
        if re.match(rf"the {f} equal to the number of {re.escape(self.lx.records)} an? {re.escape(grp)} holds\b", d):
            if gkey not in self.lx.fields or lower_camel(gkey) not in env["params"]:
                raise Unstated(f"Term {term}: the call names no {grp} by its key")
            return (f"Z.of_nat (List.length (List.filter (fun r : {self.rec_t} => String.eqb ({self.fld(gkey, 'r')}) "
                    f"{lower_camel(gkey)}) ({self.records()})))")
        if (n := re.match(rf"the {f} one after the ([a-z ]+?)(?:,|\.|$)", d)) and n.group(1) in self.lx.terms:
            return f"({self.run_end(n.group(1), env)} + 1)%Z"
        raise Unstated(f"Term {term} in no arithmetic form of the run")

    def precedes(self, op: str, left: dict, right: dict, env: dict) -> tuple[str, str]:
        """`<a record>'s <instant> [DOES NOT] PRECEDE <the instant Term (now - the <input>)>`, as the lowering reads it:
        the runtime's instant keys in Hydra's order (`lt`; Execution Contract Logic confinement 10), on an optional
        instant a record that carries none being in neither (lower_actions.py, the query's PRECEDES)."""
        ld, rd = left.get("detail") or {}, right.get("detail") or {}
        if left["shape"] == "input" and right["shape"] == "input" \
                and all(re.search(r"\bmalformed where it is not an instant\.?$", self.lx.terms.get(x.get("input", ""), ""))
                        for x in (ld, rd)):
            # `IF window end PRECEDES window start` (Deletion Record Operation 18): two instants the call carries, in the
            # runtime's instant keys and Hydra's lt, as lower_actions.py compares them (unit `proof: generated checks for
            # Deletion Record`)
            key = self.rt("instantKey")
            pos = (f"hydra.core.lib.ordering.lt ({key} rt {self.value(left, env)}) ({key} rt {self.value(right, env)}) = "
                   f"{'true' if op == 'Precedes' else 'false'}")
            return pos, f"~ ({pos})"
        if left["shape"] != "field" or ld.get("record") != self.lx.record or ld.get("field") not in self.lx.fields:
            raise Unstated(f"a PRECEDES whose left is {left.get('text')!r}")
        if ld.get("which") == "a" and not env.get("this"):
            env["this"] = "t"
            env.setdefault("binders", []).append(f"(t : {self.rec_t})")
        var = env.get("this")
        if not var or ld.get("which") not in ("a", "addressed"):
            raise Unstated(f"a PRECEDES on {left.get('text')!r}, a record no clause names")
        m = re.match(r"\(now - the ([a-z ]+)\)", rd.get("definition", "")) if right["shape"] == "derived" else None
        if not (m and m.group(1) in self.lx.fields or m and m.group(1) in self.lx.defaults):
            raise Unstated(f"a PRECEDES of {right.get('text')!r}, no instant Term (now - the <input>)")
        inp = m.group(1)
        dflt = self.lx.defaults.get(inp)
        w = self.value({"shape": "input", "text": inp, "detail": {"input": inp, **({"defaulted": dflt} if dflt else {})}},
                       env)
        start = f"({self.rt('instantMinus')} rt ({self.pr.need(self.seam + '.read_now')} {self.read_var}) {w})"
        acc = self.fld(ld["field"], var)
        if not self.pr.field_type.get(acc.split(" ")[0], "").startswith("(option)"):
            raise Unstated("a PRECEDES on a required instant (no form written yet)")
        key = self.rt("instantKey")
        cmp = f"hydra.core.lib.ordering.lt ({key} rt c) ({key} rt {start})"
        st = []
        if ld.get("state"):
            sf = self.lx.members.get(ld["state"])
            st = [f"{self.fld(sf, var)} = ({self.member({'member': ld['state'], 'of': sf})})"]
        pos = " /\\ ".join(st + [f"(exists c : string, {acc} = Some c /\\ {cmp} = {'true' if op == 'Precedes' else 'false'})"])
        return pos, f"~ ({pos})"

    def set_form(self, st: str):
        """Term <set>: `of one <x>, the <records> that carry the <x>'s <field>[,] and whose <field> EQUALS <member>`, and,
        since Task's Restore (8cb0c028), `... and that carry no <optional field>`: (carry, whose, member, absent or None)."""
        m = re.match(r"of one (\w[\w ]*?), the \w+ that carry the \1's ([\w ]+?),? (?:and )?whose ([\w ]+?) EQUALS (\w+)"
                     r"(?: and that carry no ([\w ]+?)(?= —|$))?", st)
        if not m:
            return None
        _, carry, whose, mem, absent = m.groups()
        if absent and (absent not in self.lx.fields or not self.optional(absent)):
            return None
        return carry, whose, mem, absent

    def pair_fields(self, d: dict, env: dict) -> list[tuple[str, str]] | None:
        """`an active <record> matches the <pair>` (Permissions Operation 17, 33, 34; unit `proof: generated checks for
        Permissions`): the left a lookup of the page's record in one member of its state, the right Term <pair>, `one
        <field> with one <field>, each as the seam leaves it`, and Term matches comparing each field of the record with
        the pair's (`the <record>'s <field> EQUALS the pair's <field>`): each field with the parameter the call takes
        for it, by the field's projection. None where the condition is no such match."""
        l, r = d.get("left") or {}, d.get("right") or {}
        ld, rd = l.get("detail") or {}, r.get("detail") or {}
        if l.get("shape") != "lookup" or r.get("shape") != "derived" or ld.get("record") != self.lx.record \
                or set((ld.get("filter") or {})) != {"state"} or not rd.get("term"):
            return None
        defn = self.lx.terms.get(rd["term"], "")
        fs = re.findall(r"\bone ([a-z][a-z ]*?)(?= with |, each\b| \(|$)", defn)
        mt = self.lx.terms.get("matches", "")
        out = []
        for f in fs:
            if f not in self.lx.fields or f"the {self.lx.record}'s {f} EQUALS the {rd['term']}'s {f}" not in mt:
                return None
            p = lower_camel(self.lx.fields[f])
            if p not in env["params"]:
                return None
            out.append((f, p))
        return out or None

    def pair_match(self, d: dict, env: dict, fs: list[tuple[str, str]], o: str) -> list[str]:
        ld = d["left"]["detail"]
        st = ld["filter"]["state"]
        return [f"In {o} ({self.records()})", f"{self.fld(self.lx.state, o)} = ({self.member({'member': st, 'of': self.lx.state})})"] \
            + [f"{self.fld(f, o)} = {p}" for f, p in fs]

    def matches(self, d: dict, env: dict, bind: str | None = None) -> str | list[str]:
        """`X matches a <record> in the <set> of Y`: a record the read holds, in the set Term <set> defines, whose
        field matches X by Term matches (`the normalized form of the one EQUALS the normalized form of the other`)."""
        if (fs := self.pair_fields(d, env)) is not None:
            o = bind or "o"
            q = (d["left"]["detail"]).get("quant")
            parts = self.pair_match(d, env, fs, o)
            if bind:
                if q:
                    raise Unstated(f"that {self.lx.record}, of a lookup quantified {q!r}")
                env["match_pair"] = (d["left"]["detail"]["filter"]["state"], [f for f, _ in fs], d["right"]["detail"]["term"])
                return parts
            ex = f"(exists {o} : {self.rec_t}, " + " /\\ ".join(parts) + ")"
            if q == "none":
                return f"~ {ex}"
            if q:
                raise Unstated(f"a lookup quantified {q!r}")
            return ex
        r = d.get("right") or {}
        rd = r.get("detail") or {}
        filt = rd.get("filter") or {}
        if r.get("shape") != "lookup" or "in" not in filt or rd.get("record") != self.lx.record:
            raise Unstated(f"a match against {r.get('text')!r}")
        st = self.lx.terms.get(filt["in"], "")
        m = self.set_form(st)
        if not m:
            raise Unstated(f"Term {filt['in']} is in no set form the printer reads")
        carry, whose, mem, absent = m
        mt = self.lx.terms.get("matches", "")
        if "the normalized form of the one EQUALS the normalized form of the other" not in mt:
            raise Unstated("Term matches is in no form the printer reads")
        mf = re.match(r"of two ([\w ]+?)s\b", mt)
        if not (mf and mf.group(1) in self.lx.fields):
            raise Unstated("Term matches names no field it compares")
        o = bind or "o"
        norm = self.rt("normalize")
        parts = [f"In {o} ({self.records()})",
                 f"{self.fld(carry, o)} = {self.value(filt['of'], env)}",
                 f"{self.fld(whose, o)} = ({self.member({'member': mem, 'of': whose})})"]
        if absent:
            parts.append(f"{self.fld(absent, o)} = None")
        if rd.get("quant") == "another":
            env["reads_addressed"] = True
            parts.append(f"{self.fld(self.key, o)} <> {self.fld(self.key, self.addressed)}")
        elif rd.get("quant"):
            raise Unstated(f"a lookup quantified {rd['quant']!r}")
        left = self.value(d['left'], env)
        left = left if re.fullmatch(r"\w+|\(.*\)", left) else f"({left})"   # a field of the addressed record (Reopen's Operation 64)
        parts.append(f"{norm} rt {left} = {norm} rt ({self.fld(mf.group(1), o)})")
        if bind:
            env["match_set"] = (mf.group(1), filt["in"])
            return parts
        return f"(exists {o} : {self.rec_t}, " + " /\\ ".join(parts) + ")"

    def absence(self, c: dict, env: dict) -> bool:
        """`no <record> EXISTS for the <key>`, the key the call carries."""
        if "exists" not in c:
            return False
        rec, key = (c["exists"] + [None, None])[:2]
        kd = (key or {}).get("detail") or {}
        if len(self.lx.keys) > 1 and rec and rec["text"] == f"no {self.lx.record}" \
                and {kd.get("input"), (kd.get("in") or {}).get("field")} == set(self.lx.keys):
            # a key of several fields (Ordering Operation 3: `no entry EXISTS for the item in the sequence`): the
            # input and the record it stands in (the sequence, by its list id) name every part of the key
            for k in self.lx.keys:
                if not self.has_kp(k, env):
                    raise Unstated(f"the printed function takes no parameter {self.kp(k)}")
            return True
        parts = kd.get("parts") or {}
        if self.lx.key_term and rec and rec["text"] == f"no {self.lx.record}" and (key or {}).get("shape") == "key" \
                and sorted(parts) == sorted(self.lx.keys) \
                and all((v.get("detail") or {}).get("input") == k for k, v in parts.items()):
            # `no favorite EXISTS for the pair` (Favorite Operation 3 to 5, 11; Term pair names the key's two fields):
            # the call carries every part of the key (unit `proof: generated checks for Favorite`)
            for k in self.lx.keys:
                if not self.has_kp(k, env):
                    raise Unstated(f"the printed function takes no parameter {self.kp(k)}")
            return True
        if not self.lx.key_term and (kx := self.key_parts_exists(c)) is not None:
            # `(no) deletion record EXISTS for the destroyed pattern and the destroyed id` (Deletion Record Operation 4,
            # 13): the key's two fields named one by one; the absence where negated, the clause's own form where not
            # (unit `proof: generated checks for Deletion Record`)
            if kx[0]:
                for k in self.lx.keys:
                    if not self.has_kp(k, env):
                        raise Unstated(f"the printed function takes no parameter {self.kp(k)}")
            return kx[0]
        if self.class_exists(c):
            return False     # no record of a class (Credential's), the clause's own form
        if self.state_exists(c):
            return False     # a record of one member carrying a field (Assignment's), the clause's own form
        if not (rec and key and rec["text"] == f"no {self.lx.record}"
                and (kd.get("input") == self.key or self.seam_key and self.supplied_key(key))):
            raise Unstated(f"an EXISTS clause in no absence form: {json.dumps(c)[:80]}")
        if not self.has_kp(self.key, env):
            raise Unstated(f"the printed function takes no parameter {self.kp(self.key)}")
        return True

    def key_parts_exists(self, c: dict) -> tuple[bool, str | None] | None:
        """`no favorite EXISTS for the pair`, `a marked favorite EXISTS for the pair` (Favorite Operation 3 to 5, 11, 14;
        Term pair names the key's two fields, resolve's key_term): a record the read holds carrying every part of the
        key the call carries, standing in the member where one is named. Answers (negated, member) or None (unit
        `proof: generated checks for Favorite`)."""
        ex = c.get("exists") or []
        if len(ex) != 2 or ex[1].get("shape") != "key":
            return None
        parts = (ex[1].get("detail") or {}).get("parts") or {}
        if sorted(parts) != sorted(self.lx.keys) or any((v.get("detail") or {}).get("input") != k for k, v in parts.items()):
            return None
        rd = ex[0].get("detail") or {}
        if not self.lx.key_term:
            # `(no) deletion record EXISTS for the destroyed pattern and the destroyed id` (Deletion Record Operation 4,
            # 13): the key's two fields named one by one, each the input of its name (Identity 1), the record by the
            # page's own Term (unit `proof: generated checks for Deletion Record`)
            m = re.fullmatch(rf"(no|an?) {re.escape(self.lx.record)}", ex[0].get("text", ""))
            if ex[0].get("shape") != "derived" or rd.get("term") != self.lx.record or not m:
                return None
            return m.group(1) == "no", None
        if ex[0].get("text") == f"no {self.lx.record}":
            return True, None
        if ex[0].get("shape") == "lookup" and rd.get("record") == self.lx.record and not rd.get("quant") \
                and set(rd.get("filter") or {}) == {"state"} and self.lx.members.get(rd["filter"]["state"]) == self.lx.state:
            return False, rd["filter"]["state"]
        return None

    def key_one_exists(self, c: dict) -> bool | None:
        """`(no) due date EXISTS for the item reference` (Due Date Operation 5, 6, 7, 10, 13, 14): a record the read holds
        carrying the call's key, a key of one field no host allocates (Identity 1) and no Term pair names, as
        lower_actions.py's key_input_exists reads it. Answers whether it is negated, or None (unit `proof: generated
        checks for Due Date`)."""
        ex = c.get("exists") or []
        if not (not self.lx.key_term and self.lx.keys == [self.key] and f"{self.lx.record} id" not in self.lx.fields
                and not self.seam_key and len(ex) == 2 and (ex[0].get("detail") or {}).get("term") == self.lx.record
                and ex[1].get("shape") == "input" and (ex[1].get("detail") or {}).get("input") == self.key
                and not (ex[1].get("detail") or {}).get("in")):
            return None
        m = re.fullmatch(rf"(no|an?) {re.escape(self.lx.record)}", ex[0].get("text", ""))
        return (m.group(1) == "no") if m else None

    def key_one_absent(self, c: dict) -> bool:
        """`no due date EXISTS for the item reference` (Due Date Operation 5, 10, 14): key_one_exists, negated."""
        return self.key_one_exists(c) is True

    def optional(self, phrase: str) -> bool:
        """A field the printed record holds as an option."""
        acc = f"{self.ns}.{self.addressed}_{lower_camel(self.lx.fields[phrase])}"
        return self.pr.field_type.get(self.pr.need(acc), "").startswith("(option)")

    def or_absence(self, c: dict, env: dict) -> dict | None:
        """`no <record> EXISTS for the <key> OR <a condition on that record>` (Task Operation 7, 15, 18, 61, since
        Restore): the second arm, which reads the record the key finds; None for any other condition."""
        ors = c.get("or") or []
        if len(ors) == 2 and "exists" in ors[0] and self.absence(ors[0], env):
            return ors[1]
        return None

    def carries_key(self, c: dict) -> bool:
        """`a <record> carries the <key>`, the key the call carries, as the whole condition."""
        d = (c.get("pred") or {}).get("detail") or {}
        return d.get("predicate") == "exists" and not d.get("negated") and d.get("record") == self.lx.record \
            and not d.get("state") and list((d.get("where") or {}).keys()) == [self.key] \
            and self.key_input(d["where"][self.key])

    def carries_no_key(self, c: dict) -> bool:
        """`no <record> carries the <key>`, the key the call carries (Profile Operation 10: `no profile carries the
        actor id as the profile's owner`), a guard that looks the record up by key as `no <record> EXISTS for` does."""
        d = (c.get("pred") or {}).get("detail") or {}
        return d.get("predicate") == "exists" and bool(d.get("negated")) and d.get("record") == self.lx.record \
            and not d.get("state") and list((d.get("where") or {}).keys()) == [self.key] \
            and self.key_input(d["where"][self.key])

    def supplied_key(self, v: dict) -> bool:
        """`the token digest of the call` (Invitation Operation 15): the key the seam computes for the call."""
        d = v.get("detail") or {}
        return bool(self.seam_key) and v.get("shape") == "constant" and d.get("constant") == "supplied" \
            and d.get("field") == self.key

    def key_input(self, v: dict) -> bool:
        """The key the call carries: the input of the key's name, or an input the page names as the key (`the actor id
        as the profile's owner`, Profile Operation 4, 10, 15, 21) that the field's projection names."""
        d = v.get("detail") or {}
        return d.get("input") == self.key or d.get("as") == self.key and lower_camel(d.get("input", "")) == self.kp(self.key)

    def carries_key_with(self, c: dict) -> dict | None:
        """`a <record> of ... carries the <key>`, the key the call carries and another field, as the whole condition:
        the other fields, read on the record the call addresses (the lookup by key, as every statement reads the record
        a condition names). Reading it as any record carrying them differs only where two records carry one key."""
        d = (c.get("pred") or {}).get("detail") or {}
        where = d.get("where") or {}
        if d.get("predicate") != "exists" or d.get("negated") or d.get("record") != self.lx.record or d.get("state") \
                or self.key not in where or len(where) < 2 or not self.key_input(where[self.key]):
            return None
        return {f: v for f, v in where.items() if f != self.key}

    def arm_field(self, atype: str, fld: str) -> tuple[str, str] | None:
        """The arm of an answer type whose one argument is a record carrying the field, and that field's accessor."""
        for ctor in self.pr.ctors.get(atype, []):
            argt = self.pr.ctor_arg.get(ctor, "")
            mod, _, short = argt.rpartition(".")
            acc = f"{mod}.{short[:1].lower()}{short[1:]}_{lower_camel(self.lx.fields.get(fld, ''))}"
            if short and acc in self.pr.names:
                return ctor, acc
        return None

    def arm_record(self, act: R.Action, arm: str, fields: list[str]) -> str:
        """The printed record an answer's arm carries, built from the addressed record's fields, in the printed order."""
        name = f"{camel(act.name)}{camel(arm)}"
        m = re.search(rf"^Record {name} : Type := (\w+) \{{\n(.*?)^\}}\.", self.pr.text[f"{self.atom}_seam"], re.M | re.S)
        if not m:
            raise Unstated(f"the printed modules define no record {name} for the arm {arm}")
        order = re.findall(r"^(\w+) :", m.group(2), re.M)
        by = {f"{lower_camel(act.name)}{camel(arm)}_{lower_camel(self.lx.fields[f])}": f for f in fields}
        if sorted(order) != sorted(by):
            raise Unstated(f"the arm {arm}'s printed fields ({', '.join(order)}) are not the rule's ({', '.join(fields)})")
        return f"{self.seam}.{m.group(1)} " + " ".join(f"({self.fld(by[o], self.addressed)})" for o in order)

    def shown_by(self, name: str) -> tuple[str, str] | None:
        """A Term of an answer's arm, `<x>: its <optional field> where it carries one, and its <field> where it carries
        none` (Profile's display name): the two fields, else None."""
        m = re.fullmatch(r".*?: its ([\w ]+?) where it carries one, and its ([\w ]+?) where it carries none",
                         self.lx.terms.get(name.replace("_", " "), ""))
        if not (m and m.group(1) in self.lx.fields and m.group(2) in self.lx.fields and self.optional(m.group(1))):
            return None
        return m.group(1), m.group(2)

    def arm_names(self, act: R.Action, arm: str, names: list[str]) -> str:
        """The printed record an answer's arm carries, from the addressed record's fields by their code names and the
        Terms shown_by reads, in the printed order."""
        name = f"{camel(act.name)}{camel(arm)}"
        m = re.search(rf"^Record {name} : Type := (\w+) \{{\n(.*?)^\}}\.", self.pr.text[f"{self.atom}_seam"], re.M | re.S)
        if not m:
            raise Unstated(f"the printed modules define no record {name} for the arm {arm}")
        order = re.findall(r"^(\w+) :", m.group(2), re.M)
        by = {f"{lower_camel(act.name)}{camel(arm)}_{lower_camel(n.replace('_', ' '))}": n for n in names}
        if sorted(order) != sorted(by):
            raise Unstated(f"the arm {arm}'s printed fields ({', '.join(order)}) are not the rule's ({', '.join(names)})")
        vals = []
        for o in order:
            n = by[o]
            if n in self.code_fields:
                vals.append(f"({self.fld(self.code_fields[n], self.addressed)})")
            else:
                a, b = self.shown_by(n)
                vals.append(f"(match {self.fld(a, self.addressed)} with Some x => x | None => {self.fld(b, self.addressed)} end)")
        return f"{self.seam}.{m.group(1)} " + " ".join(vals)

    def carries_ident(self, c: dict, act: R.Action) -> tuple[str, dict] | None:
        """`a <record> carries the <value>` of one field, no key, where the page's Identity rule says the action
        identifies a record by that field (Profile Identity 2: `[Find By Email] MUST identify a profile by the profile's
        email`): (field, value), else None."""
        d = (c.get("pred") or {}).get("detail") or {}
        where = d.get("where") or {}
        if d.get("predicate") != "exists" or d.get("negated") or d.get("record") != self.lx.record or d.get("state") \
                or len(where) != 1 or self.key in where:
            return None
        f = next(iter(where))
        r = self.lx.record
        if not re.search(rf"^Identity \d+: \[{re.escape(act.name)}\] MUST identify an? {re.escape(r)} by the "
                         rf"{re.escape(r)}'s {re.escape(f)}\.$", self.page_text, re.M):
            return None
        return f, where[f]

    def conjuncts(self, c: dict) -> list[dict]:
        if "and" in c:
            return c["and"]
        if "or" in c:
            raise Unstated("a condition joined by OR")
        return [c]

    def kp(self, k: str) -> str:
        """The call's parameter that carries the key field k: the parameter of the field's projection (Profile's owner,
        projected actor_id, which the calls carry as the actor id: Identity 1), the field's own name elsewhere. A key
        the seam computes from an input (Invitation's token digest: `Term token digest: the digest of an invitation
        token, computed at the seam`) is the read's value of it, which the lowering looks the record up by (unit
        `proof: generated checks for Invitation`)."""
        if k == self.key and self.seam_key:
            return f"({self.seam_key} {self.read_var})"
        return lower_camel(self.lx.fields.get(k, k).replace("_", " "))

    def has_kp(self, k: str, env: dict) -> bool:
        """The call carries the key field k: its parameter, or, for a key the seam computes, the read's value of it."""
        return (k == self.key and bool(self.seam_key) and self.seam_key_of in env["params"]) or self.kp(k) in env["params"]

    def bind(self) -> list[tuple[str, str]]:
        if self.lookup:
            words, by = self.lookup
            return [(f"the {self.lx.record} the call addresses: {words}",
                     f"{self.records()} = before ++ {self.addressed} :: after"),
                    ("", f"Forall (fun r : {self.rec_t} => ~ ("
                         + " /\\ ".join(f"{self.fld(f, 'r')} = {v}" for f, v in by) + ")) before")] + \
                [("", f"{self.fld(f, self.addressed)} = {v}") for f, v in by]
        return [(f"the {self.lx.record} the call addresses: the first of the read's {self.lx.records} that carries "
                 f"the {self.key} the call carries", f"{self.records()} = before ++ {self.addressed} :: after"),
                ("", f"Forall (fun r : {self.rec_t} => {self.key_ne('r')}) before")] + \
            [("", f"{self.fld(k, self.addressed)} = {self.kp(k)}") for k in self.lx.keys]

    def taken(self, to: str, x: str) -> str:
        """The take out of the record x: of its key, or of the record itself where the printed take out carries the
        record (a key of several fields: Ordering's Write_TakeOut carries the entry)."""
        if self.pr.ctor_arg.get(to) == self.rec_t:
            return f"({to} {x})"
        return f"({to} ({self.fld(self.key, x)}))"

    def run_field(self) -> str | None:
        """The field of the page's run (`For each <x>, the atom MUST hold ONE <group>, the <field>s running from the
        first <field> to the last with none missing`, Ordering 1), which every write renumbers (lower_actions.py)."""
        m = re.search(r"^\w[\w ]*? \d+: For each \w[\w ]*?, the atom MUST hold ONE \w+, the (\w+)s running from the first "
                      r"\1 to the last with none missing\.$", self.page_text, re.M)
        return m.group(1) if m else None

    def call_carries_key(self, env: dict) -> bool:
        """The printed function takes the key: its one field, or every part of a key of several fields."""
        return all(self.has_kp(k, env) for k in (self.lx.keys if len(self.lx.keys) > 1 else [self.key]))

    def key_ne(self, r: str) -> str:
        """The record r carries another key than the call's: the one field differs, or, for a key of several fields
        (Ordering's list id and item id), not every part is the call's."""
        if len(self.lx.keys) == 1:
            return f"{self.fld(self.key, r)} <> {self.kp(self.key)}"
        return "~ (" + " /\\ ".join(f"{self.fld(k, r)} = {self.kp(k)}" for k in self.lx.keys) + ")"

    # ---- Credential's forms (unit `proof: generated checks for Credential`) -------------------------------------
    # Each reads a wording only Credential's page has so far, as lower_actions.py lowers it: a class of records a Term
    # defines by a state and a window reading (Term effective-active credential, Term live), EXISTS for a pair of fields
    # (Term pair) or for the key; the deployment's functions at the seam (Term derivation function, Term check
    # function); a supplied optional input (Term supplied expiry instant) and the value a call carries to ask for
    # none (Term no expiry); a bound the deployment may declare unbounded (Term default validity); the record a choice
    # picks (Operation 70); and the two records one call writes, the prior and its successor (Operation 35 to 39).
    def class_form(self, term: str) -> tuple[str, str] | None:
        """Term <class>: `a <record> whose <state> EQUALS <member> that reads <window>`, Term <window> `the window
        reading of an <member> <record> whose <field> EQUALS blank, OR now PRECEDES <field>`, the field optional
        (Credential's effective-active credential and live): (member, the instant field), or None."""
        rec = re.escape(self.lx.record)
        m = re.fullmatch(rf"an? {rec} whose ([\w ]+?) EQUALS (\w+) that reads (\w+)\.?", self.lx.terms.get(term, ""))
        if not m or self.lx.members.get(m.group(2)) != m.group(1):
            return None
        n = re.fullmatch(rf"the window reading of an? {re.escape(m.group(2))} {rec} whose ([\w ]+?) EQUALS blank, OR "
                         r"now PRECEDES (?:the )?([\w ]+?)\.?", self.lx.terms.get(m.group(3), ""))
        if not n or n.group(1) != n.group(2) or n.group(1) not in self.lx.fields or not self.optional(n.group(1)):
            return None
        return m.group(2), n.group(1)

    def in_class(self, term: str, var: str) -> str:
        """The record var is of the class: in its state, and live (no instant, or now before it, in the runtime's
        instant keys and Hydra's lt, as lower_actions.py reads it)."""
        mem, inst = self.class_form(term)
        sf = self.lx.members[mem]
        key = self.rt("instantKey")
        now = f"({self.pr.need(self.seam + '.read_now')} {self.read_var})"
        acc = self.fld(inst, var)
        return (f"{self.fld(sf, var)} = ({self.member({'member': mem, 'of': sf})}) /\\ ({acc} = None \\/ exists e : string, "
                f"{acc} = Some e /\\ hydra.core.lib.ordering.lt ({key} rt {now}) ({key} rt e) = true)")

    def pair_of(self, term: str) -> list[str] | None:
        """Term <pair>: `<field> and <field> together`, both fields of the record (Credential's pair)."""
        m = re.match(r"([\w ]+?) and ([\w ]+?) together\b", self.lx.terms.get(term, ""))
        if not m or not all(f in self.lx.fields for f in m.groups()):
            return None
        return list(m.groups())

    def pair_eqs(self, fs: list[str], var: str, env: dict) -> str:
        """var carries the call's pair: each field the parameter its projection names, or, where the call carries
        none (Credential's [Rotate], which names a credential id), the field of the record the call addresses."""
        out = []
        for f in fs:
            p = self.kp(f)
            if p in env["params"]:
                out.append(f"{self.fld(f, var)} = {p}")
            else:
                env["reads_addressed"] = True
                out.append(f"{self.fld(f, var)} = {self.fld(f, self.addressed)}")
        return " /\\ ".join(out)

    def class_exists(self, c: dict) -> tuple[bool, str, str] | None:
        """`an <class> EXISTS for the <pair>` / `no <class> EXISTS for the <key>` (Credential Operation 6, 18, 28,
        29): (negated, the class Term, `pair` or `key`), or None."""
        ex = c.get("exists") or []
        if len(ex) != 2 or ex[0].get("shape") != "derived":
            return None
        t = (ex[0].get("detail") or {}).get("term", "")
        if not self.class_form(t) or not re.match(rf"(an?|no) {re.escape(t)}$", ex[0].get("text", "")):
            return None
        d1 = ex[1].get("detail") or {}
        if ex[1].get("shape") == "derived" and self.pair_of(d1.get("term", "")):
            by = d1["term"]
        elif ex[1].get("shape") == "input" and d1.get("input") == self.key:
            by = "key"
        else:
            return None
        return ex[0]["text"].startswith("no "), t, by

    # ---- Assignment's forms (unit `proof: generated checks for Assignment`) --------------------------------------
    # Each reads a wording only Assignment's page has so far, as lower_actions.py lowers it: a record of one member
    # EXISTS for an input that is a field (`an active assignment EXISTS for the task reference`, Operation 6, 49, 52);
    # the page's `Two <member> <records> MUST NOT share a <field>` (Invariant 1.1), owed where a rule reads the one
    # record of that member carrying the field (Operation 12, 25); the two records [Reassign] writes, the old under the
    # key it addresses and the new under the key the host allocates (Operation 18, 19, 30b, 38, State 7), with
    # Capability requirement 5 (an assignment id no assignment has carried) as the host's hypothesis.
    def state_exists(self, c: dict) -> tuple[bool, str, str, dict] | None:
        """`a(n) <member> <record> EXISTS for the <input>` / `no <member> <record> EXISTS for the <input>`, the input a
        field of the record (Assignment Operation 6, 49, 52): (negated, the member, the field, the input's shape), or
        None."""
        ex = c.get("exists") or []
        if len(ex) != 2 or ex[0].get("shape") != "lookup" or ex[1].get("shape") != "input":
            return None
        d0, d1 = ex[0].get("detail") or {}, ex[1].get("detail") or {}
        st = (d0.get("filter") or {}).get("state")
        if d0.get("record") != self.lx.record or set(d0.get("filter") or {}) != {"state"} \
                or self.lx.members.get(st) != self.lx.state or d0.get("quant") not in (None, "none") \
                or d1.get("field") not in self.lx.fields or d1.get("field") == self.key:
            return None
        return d0.get("quant") == "none", st, d1["field"], ex[1]

    def state_exists_clause(self, c: dict, env: dict) -> tuple[str, str]:
        neg, st, f, inp = self.state_exists(c)
        sv = self.member({"member": st, "of": self.lx.state})
        pos = (f"(exists o : {self.rec_t}, In o ({self.records()}) /\\ {self.fld(self.lx.state, 'o')} = ({sv}) /\\ "
               f"{self.fld(f, 'o')} = {self.value(inp, env)})")
        return (f"~ {pos}", pos) if neg else (pos, f"~ {pos}")

    def owed_state_unique(self, state: str, field: str) -> str:
        """The page's own rule that no two records of one member share a field: `Two <member> <records> MUST NOT share
        a <field>.` (Assignment Invariant 1.1), printed once, as owed_unique prints its rule."""
        lab = rec = None
        for m in re.finditer(r"^\s*([A-Z][\w ]*? \d+(?:\.\d+)?): (.+)$", self.page_text, re.M):
            if re.fullmatch(rf"Two {re.escape(state)} {re.escape(self.lx.records)} MUST NOT share an? "
                            rf"{re.escape(field)}\.", m.group(2)):
                lab, rec = m.group(1), m.group(2)
                break
        if not lab:
            raise Unstated(f"two readings, true of different code where two {state} {self.lx.records} share a {field}, "
                           "and no rule of the page forbids it")
        name = re.sub(r"\W+", "_", lab.lower())
        if name in self.owed_defs:
            return name
        sv = self.member({"member": state, "of": self.lx.state})
        parts = [f"In a ({self.records()})", f"In b ({self.records()})", f"{self.fld(self.lx.state, 'a')} = ({sv})",
                 f"{self.fld(self.lx.state, 'b')} = ({sv})", f"{self.fld(field, 'a')} = {self.fld(field, 'b')}"]
        d = (f"(* {lab}: {rec} Owed by the atom's invariants: a later form proves that every action keeps it. *)\n"
             f"Definition {name} (rt : {self.pr.need(f'{self.seam}.Runtime')}) ({self.read_var} : "
             f"{self.pr.need(f'{self.seam}.Read')}) : Prop :=\n"
             f"  forall a b : {self.rec_t}, " + " -> ".join(parts) + " -> a = b.\n")
        self.owed_defs[name] = (lab, d)
        return name

    def handoff(self) -> bool:
        """The page names the two records one call writes as the old and the new (Assignment's [Reassign]), and has the
        host supply a key no record has carried for the call that records the new: the old/new forms below are its."""
        if not re.search(rf"^Capability requirement \d+: The deployment MUST supply at the seam, for each \[[\w ]+\] call"
                         rf"(?: and each \[[\w ]+\] call)*, an? {re.escape(self.key)} no {re.escape(self.lx.record)} has "
                         r"carried\b", self.page_text, re.M):
            return False
        return any((x.get("detail") or {}).get("role") in ("old", "new") for e in self.effects for x in e["shapes"])

    def stands_cond(self, c: dict, act: R.Action) -> str | None:
        """`[<the action>] stands a(n) <record> in <member>` as an effect's whole condition (Assignment Operation 50,
        53): the member, else None."""
        d = (c.get("pred") or {}).get("detail") or {}
        if d.get("predicate") == "stands" and d.get("action") == act.name and d.get("record") == self.lx.record \
                and self.lx.members.get(d.get("member")) == self.lx.state:
            return d["member"]
        return None

    def handoff_action(self, act: R.Action) -> bool:
        """An action whose rules name the old and the new record it writes (Assignment's [Reassign])."""
        return self.handoff() and any(act.name in [a.name for a in e["acts"]] and any(
            (x.get("detail") or {}).get("role") in ("old", "new") for x in e["shapes"]) for e in self.effects)

    def class_clause(self, c: dict, env: dict) -> tuple[str, str]:
        neg, t, by = self.class_exists(c)
        if by == "key":
            if not self.has_kp(self.key, env):
                raise Unstated(f"the printed function takes no parameter {self.kp(self.key)}")
            env["reads_addressed"] = True
            pos = self.in_class(t, self.addressed)
        else:
            pos = (f"(exists o : {self.rec_t}, In o ({self.records()}) /\\ {self.pair_eqs(self.pair_of(by), 'o', env)} /\\ "
                   f"{self.in_class(t, 'o')})")
        return (f"~ ({pos})", pos) if neg else (pos, f"~ ({pos})")

    def seam_fn(self, fn: str) -> tuple[str, str] | None:
        """The deployment's function the printed Read carries (Credential's derivation function, a member the host
        injects; check function, a function the host runs on a record's field): (`value` or `function`, the type of
        its answer), or None."""
        t = self.pr.field_type.get(f"{self.seam}.read_{lower_camel(fn)}", "")
        if t in self.pr.ctors:
            return "value", t
        m = re.fullmatch(r"forall \(_ : string\) , ([\w.]+)", t)
        if m and m.group(1) in self.pr.ctors:
            return "function", m.group(1)
        return None

    def checked_field(self, fn: str) -> str:
        """The field the check function is run on: `... matches a recorded <field>` (Term check function)."""
        m = re.search(r"\bmatches an? recorded ([\w ]+?)(?:[,.;]|$)", self.lx.terms.get(fn, ""))
        if not m or m.group(1) not in self.lx.fields:
            raise Unstated(f"Term {fn} names no field of the {self.lx.record} it is run on")
        return m.group(1)

    def seam_fn_clause(self, d: dict, env: dict) -> tuple[str, str]:
        fn = d["function"]
        kind, t = self.seam_fn(fn)
        mem = "no function" if d["predicate"] == "declares" and d.get("negated") else "refused" \
            if d["predicate"] == "refuses" else ("no " + d.get("answer", "") if d.get("negated") else d.get("answer", ""))
        ctor = f"{t}_{camel(mem)}"
        if ctor not in self.pr.ctors[t]:
            raise Unstated(f"Term {fn}: the printed {t} has no member {mem!r}")
        acc = self.pr.need(f"{self.seam}.read_{lower_camel(fn)}")
        if kind == "value":
            v = f"{acc} {self.read_var}"
        elif env.get("checked"):
            v = f"{acc} {self.read_var} ({self.fld(self.checked_field(fn), env['checked'])})"
        else:
            raise Unstated(f"the {fn}'s answer, where no clause names the {self.lx.record} it is run on")
        return f"{v} = ({ctor} tt)", f"{v} <> ({ctor} tt)"

    def asked(self, sh: dict) -> str | None:
        """The runtime's value for a Term an input carries to ask for something (Term no expiry), or None."""
        d = sh.get("detail") or {}
        if sh.get("shape") == "constant" and d.get("constant") == "asked value" and d.get("term"):
            return f"({self.rt(lower_camel(d['term']))} rt)"
        return None

    def supplied(self, sh: dict, env: dict) -> list[str]:
        """`a supplied <input>` (Term supplied <field>: `... that DOES NOT EQUAL blank AND DOES NOT EQUAL <term>`): the
        call carries one, not blank, and not the value it carries to ask for none, as lower_actions.py reads it."""
        d = sh.get("detail") or {}
        v = self.value({"shape": "input", "text": sh.get("text"), "detail": {"input": d["input"]}}, env)
        out = [f"{self.rt('isBlank')} rt {v} = false"]
        for t in re.findall(r"DOES NOT EQUAL ([a-z][\w ]*?)(?= AND |$|\.)", self.lx.terms.get(f"supplied {d.get('field')}", "")):
            if t != "blank":
                out.append(f"{v} <> ({self.rt(lower_camel(t))} rt)")
        return out

    def unbounded(self, sh: dict) -> str | None:
        """A bound whose Term lets it be unbounded (Term default validity), printed as an optional whole number."""
        d = sh.get("detail") or {}
        b = d.get("bound") or ""
        if sh.get("shape") == "constant" and "EQUALS unbounded" in self.lx.terms.get(b, "") \
                and self.pr.field_type.get(f"{self.seam}.runtime_{lower_camel(b)}", "").startswith("(option)"):
            return f"({self.rt(lower_camel(b))} rt)"
        return None

    def chosen_rule(self) -> dict | None:
        """The rule that names the record a check is run against: `... MUST check against the <record> carrying the
        latest <instant> among the <pair>'s <records> <class> ..., and ... the one whose <key> comes first in ascending
        order` (Credential Operation 70)."""
        for lab, sh in self.chosen_rules:
            ch = next(x for x in sh if x["shape"] == "lookup")
            d = ch["detail"]
            if d.get("record") == self.lx.record and d.get("latest") in self.lx.fields and d.get("tie") == self.key \
                    and d.get("ascending") and self.class_form(d.get("among", "")) and self.pair_of(d.get("for", "")):
                return {"label": lab, **d}
        return None

    def checked_hyps(self, act: R.Action, env: dict) -> list[tuple[str, str]]:
        """The record a proceeding call checks against, bound as `c`: one the read holds, of the pair the call carries
        and of the class, carrying the latest instant among them and the first key of those that share it (the rule
        chosen_rule finds), and no other record the read holds carrying its key (the page's `Two <records> MUST NOT
        share a <key>`); and every input within the length bound, which another answer rule of the action reads first
        (Credential String 11)."""
        ch = self.chosen_rule()
        if not ch:
            raise Unstated("no rule names the record the call checks against")
        idr = re.search(rf"^(Identity \d+): Two {re.escape(self.lx.records)} MUST NOT share an? {re.escape(self.key)}\.$",
                        self.page_text, re.M)
        if not idr:
            raise Unstated(f"two readings, true of different code where two {self.lx.records} share a {self.key}, and "
                           "no rule of the page forbids it")
        c, o = "c", "o"
        env["checked"] = c
        env.setdefault("binders", []).append(f"({c} : {self.rec_t})")
        fs = self.pair_of(ch["for"])
        key = self.rt("instantKey")
        inst = lambda v: f"({key} rt ({self.fld(ch['latest'], v)}))"  # noqa: E731
        kf = lambda v: f"({self.fld(self.key, v)})"  # noqa: E731
        hyps: list[tuple[str, str]] = []
        for other in self.answers:
            oc = other.get("cond") or {}
            if act.name in [a.name for a in other["acts"]] and "cmp" in oc and oc["left"].get("shape") == "inputs":
                hyps.append((f"not {other['label']}: {self.cond_text(other)}", self.clause(oc, env)[1]))
        hyps += [(f"the {self.lx.record} a proceeding [{act.name}] checks against ({ch['label']}): one the read holds, of "
                  f"the {ch['for']} the call carries, {ch['among']}", f"In {c} ({self.records()})"),
                 ("", self.pair_eqs(fs, c, env)),
                 ("", self.in_class(ch["among"], c)),
                 (f"the latest {ch['latest']} of them, and the first {self.key} of those that share it",
                  f"(forall {o} : {self.rec_t}, In {o} ({self.records()}) -> {self.pair_eqs(fs, o, env)} -> "
                  f"{self.in_class(ch['among'], o)} -> hydra.core.lib.ordering.lt {inst(c)} {inst(o)} = false /\\ "
                  f"({inst(o)} = {inst(c)} -> hydra.core.lib.ordering.lt {kf(o)} {kf(c)} = false))"),
                 (f"{idr.group(1)}: no other {self.lx.record} the read holds carries its {self.key}",
                  f"(forall {o} : {self.rec_t}, In {o} ({self.records()}) -> {kf(o)} = {kf(c)} -> {o} = {c})")]
        return hyps

    def checks(self, er: dict) -> bool:
        """A rule of the check function's answer (`IF the check function answers ...`, Operation 22, 23, 68) or one
        naming the record checked against (Operation 21, 70, 84)."""
        def walk(x) -> bool:
            if isinstance(x, dict):
                if x.get("function") and self.seam_fn(x["function"]) and self.seam_fn(x["function"])[0] == "function":
                    return True
                if x.get("which") == "checked":
                    return True
                return any(walk(v) for v in x.values())
            if isinstance(x, list):
                return any(walk(v) for v in x)
            return False
        return walk(er.get("cond")) or walk(er["shapes"])

    def checked_answer(self, er: dict, act: R.Action, fn: str, params, env: dict, hyps) -> Statement:
        """The answer rules of a call that checks material against a record's field at the seam (Credential's [Verify]):
        each under the record checked against (checked_hyps), but Operation 21, of any record of the class."""
        sh = er["shapes"]
        i = [x["shape"] for x in sh].index("effect")
        verb, objs = sh[i]["detail"]["verb"], sh[i + 1:]
        acc = self.pr.need(f"{self.seam}.{lower_camel(act.name)}Outcome_answer")
        atype = self.pr.field_type.get(acc, "")
        arms = {a.split("(")[0].strip(): [x.strip() for x in a.split("(", 1)[1].rstrip(")").split(",")] if "(" in a else []
                for a in act.answers}
        ok = next((a for a, ns in arms.items() if ns and all(n in self.code_fields or lower_camel(n.replace("_", " "))
                                                              in env["params"] for n in ns)), None)
        cfn = next((t for t in self.lx.terms if self.seam_fn(t) and self.seam_fn(t)[0] == "function"), None)
        if not ok or not cfn:
            raise Unstated("no answer arm carrying the checked record's fields, or no check function")
        okc = f"{atype}_{camel(ok)}"
        okt = self.pr.ctor_arg.get(okc, "")
        own: list[tuple[str, str]] = []
        if verb == "check" and objs and objs[0]["shape"] == "input" and not any(
                (o.get("detail") or {}).get("latest") for o in objs):
            # Operation 21: a verified answer rests on a match against a record of the class the call's pair holds
            ch = self.chosen_rule()
            if not ch:
                raise Unstated("no rule names the class of records checked against")
            fs = self.pair_of(ch["for"])
            env2 = dict(env)
            cv = self.fld(self.checked_field(cfn), "o")
            mt = self.seam_fn_clause({"function": cfn, "predicate": "answers", "answer": "match"}, {**env2, "checked": "o"})[0]
            concl = [f"match {acc} out with {okc} _ => exists o : {self.rec_t}, In o ({self.records()}) /\\ "
                     f"{self.pair_eqs(fs, 'o', env)} /\\ {self.in_class(ch['among'], 'o')} /\\ {mt} | _ => True end"]
            what = (f"the call answers {ok} only where the {cfn} answers a match on the {cv.split(' ')[0].split('_')[-1]} "
                    f"of a {self.lx.record} of the {ch['for']}, {ch['among']}")
            return self.emit(er, act, fn, params, False, list(hyps), concl, what, "admitted", env=env)
        own += self.checked_hyps(act, env)
        c = env["checked"]
        self.pr.need(okt)
        rec_fields = re.findall(r"^(\w+) :", re.search(rf"^Record {okt.split('.')[-1]} : Type := \w+ \{{\n(.*?)^\}}\.",
                                                       self.pr.text[f"{self.atom}_seam"], re.M | re.S).group(1), re.M)
        if [f.split("_", 1)[1] for f in rec_fields] != [lower_camel(n.replace("_", " ")) for n in arms[ok]]:
            raise Unstated(f"the arm {ok}'s printed fields are not its signature's")
        mm = None
        for o in objs:
            if o["shape"] == "member" and (o.get("detail") or {}).get("member") in arms:
                mm = o["detail"]["member"]
        if er["cond"]:
            own.append((f"{er['label']}: {self.cond_text(er)}", self.clause(er["cond"], env)[0]))
        if verb == "answer" and mm == ok:
            concl, what = [f"match {acc} out with {okc} _ => True | _ => False end"], f"the call answers {ok}"
        elif verb == "answer" and len(objs) == 1 and (nest := self.nested_arm(atype, objs[0]["detail"].get("member"))):
            concl = [f"{acc} out = ({nest[0]} ({nest[1]} tt))"]
            what = f"the call answers {nest[0].rsplit('_', 1)[1].lower()}, carrying {objs[0]['detail']['member']}"
        elif verb == "carry" and objs and (objs[0].get("detail") or {}).get("member") == ok:
            # Operation 84: a verified answer carries the principal reference and the checked record's key
            vals = [f"({self.fld(self.code_fields[n], c)})" if n in self.code_fields and
                    lower_camel(n.replace('_', ' ')) not in env["params"] else lower_camel(n.replace("_", " ")) for n in arms[ok]]
            eqs = " /\\ ".join(f"{self.seam}.{f} v = {x}" for f, x in zip(rec_fields, vals))
            concl = [f"match {acc} out with {okc} v => {eqs} | _ => True end"]
            what = (f"a {ok} answer carries the {', '.join(n.replace('_', ' ') for n in arms[ok])} of the call and the "
                    f"{self.lx.record} it checks against")
        elif verb == "check" and any((o.get("detail") or {}).get("latest") for o in objs):
            # Operation 70: the answer is the check function's on the field of the record chosen
            mt, nmt = self.seam_fn_clause({"function": cfn, "predicate": "answers", "answer": "match"}, env)
            vals = [lower_camel(n.replace("_", " ")) if lower_camel(n.replace("_", " ")) in env["params"]
                    else f"({self.fld(self.code_fields[n], c)})" for n in arms[ok]]
            mism = next((m for m in self.lx.members if self.lx.members[m] == self.lx.members.get("material-mismatch")
                         and "mismatch" in m), None)
            nest = self.nested_arm(atype, mism)
            if not nest:
                raise Unstated("no arm for a mismatch")
            concl = [f"({mt} -> {acc} out = ({okc} ({self.seam}.Build_{okt.split('.')[-1]} {' '.join(vals)})))",
                     f"({nmt} -> {acc} out = ({nest[0]} ({nest[1]} tt)))"]
            what = (f"the call answers what the {cfn} answers on the {self.checked_field(cfn)} of the {self.lx.record} "
                    f"chosen: {ok} carrying it on a match, {mism} otherwise")
        else:
            raise Unstated(f"{verb} {', '.join(o.get('text', '') for o in objs)}: no form for a checked answer")
        return self.emit(er, act, fn, params, False, list(hyps) + own, concl, what, "admitted", env=env)

    def roles(self, objs: list[dict]) -> str | None:
        """The record of a call's writes a rule names by its role (Credential's [Rotate]: the prior credential, the one
        the call addresses, and its successor, the one it records): `prior`, `successor` or None."""
        for o in objs:
            d = o.get("detail") or {}
            if o["shape"] == "lookup" and d.get("role"):
                return d["role"]
        for o in objs:
            d = o.get("detail") or {}
            if (d.get("on") or {}).get("role"):
                return d["on"]["role"]
        return None

    def fresh_hyp(self) -> tuple[str, str]:
        """`The deployment MUST supply id material naming no <record> of the database instance` (Credential Capability
        requirement 34): the key the host allocated for the call is no record's the read holds."""
        m = re.search(rf"^(Capability requirement \d+): The deployment MUST supply id material naming no "
                      rf"{re.escape(self.lx.record)} of the database instance\.$", self.page_text, re.M)
        acc = f"{self.seam}.read_allocated{camel(self.key)}"
        if not m and self.handoff():
            # `The deployment MUST supply at the seam, for each [Assign] call and each [Reassign] call, an assignment id
            # no assignment has carried` (Assignment Capability requirement 5; unit `proof: generated checks for
            # Assignment`)
            m = re.search(rf"^(Capability requirement \d+): The deployment MUST supply at the seam, for each \[[\w ]+\] "
                          rf"call(?: and each \[[\w ]+\] call)*, an? {re.escape(self.key)} no {re.escape(self.lx.record)} "
                          r"has carried\b", self.page_text, re.M)
            if m and acc in self.pr.names:
                return (f"{m.group(1)}: the host supplies {'an' if self.key[:1] in 'aeiou' else 'a'} {self.key} no {self.lx.record} has carried",
                        f"Forall (fun r : {self.rec_t} => {self.fld(self.key, 'r')} <> {acc} {self.read_var}) "
                        f"({self.records()})")
        if not m or acc not in self.pr.names:
            raise Unstated(f"the {self.lx.record} a call records apart from the one it addresses, where no rule of the "
                           f"page has the host supply a {self.key} no {self.lx.record} carries")
        return (f"{m.group(1)}: the host supplies id material naming no {self.lx.record}",
                f"Forall (fun r : {self.rec_t} => {self.fld(self.key, 'r')} <> {acc} {self.read_var}) ({self.records()})")

    def role_sel(self, role: str, w: str, env: dict) -> str:
        env["reads_addressed"] = True
        op = "=" if role in ("prior", "old") else "<>"     # Assignment's old and new (unit `proof: generated checks for Assignment`)
        return f"{self.fld(self.key, w)} {op} {self.fld(self.key, self.addressed)}"

    def record_props(self, objs: list[dict], w: str, env: dict, ws: str, own: list) -> list[str] | None:
        """What a record the call writes carries, one proposition for each object of a record, assign, give or stand
        rule in Credential's wordings; None where an object is in none of them (the earlier forms then read it)."""
        out = []
        names = env.setdefault("carried", [])
        rec = self.write_ctor("record")
        for o in objs:
            d = o.get("detail") or {}
            s = o["shape"]
            if s == "lookup" and d.get("role"):
                continue
            if s == "member" and d.get("member") == self.lx.record:
                continue
            if s == "member" and d.get("sets") in self.lx.fields:
                names.append(d["sets"])
                out.append(f"{self.fld(d['sets'], w)} = ({self.member({'member': d['member'], 'of': d['sets']})})")
            elif s == "input" and (d.get("as") or d.get("field") or d.get("input")) in self.lx.fields:
                f = d.get("as") or d.get("field") or d.get("input")
                v = self.value({"shape": "input", "text": o.get("text"), "detail": {"input": d["input"]}}, env)
                if d.get("supplied"):
                    own += [(f"a supplied {f}" if k == 0 else "", h) for k, h in enumerate(self.supplied(o, env))]
                acc = self.fld(f, w)
                names.append(f)
                out.append(f"{acc} = {self.wrap(acc, v)}")
            elif s == "constant" and d.get("constant") == "now" and d.get("as") in self.lx.fields:
                acc = self.fld(d["as"], w)
                names.append(d["as"])
                out.append(f"{acc} = {self.wrap(acc, self.pr.need(self.seam + '.read_now') + ' ' + self.read_var)}")
            elif s == "derived" and d.get("by") == "derive" and d.get("field") in self.lx.fields:
                acc = self.fld(d["field"], w)
                names.append(d["field"])
                dv = self.pr.need(f"{self.seam}.read_derived{camel(d['field'])}")
                v = f"{dv} {self.read_var}"
                out.append(f"{acc} = {self.wrap(acc, v)}")
            elif s == "derived" and d.get("as") == self.key and re.search(
                    rf"\bthe id material the seam supplies assigned as the {re.escape(self.key)}\b",
                    self.lx.terms.get(d.get("term", ""), "")):
                acc = self.fld(self.key, w)
                names.append(self.key)
                out.append(f"{acc} = {self.pr.need(f'{self.seam}.read_allocated{camel(self.key)}')} {self.read_var}")
            elif s == "field" and d.get("absent") and d.get("field") in self.lx.fields and self.optional(d["field"]):
                names.append(f"no {d['field']}")
                out.append(f"{self.fld(d['field'], w)} = None")
            elif s == "constant" and d.get("bound") and (m := re.match(r"\(now \+ ([a-z ]+)\) — the ([\w ]+?) an admitted",
                                                                       self.lx.terms.get(d["bound"], ""))) \
                    and m.group(2) in self.lx.fields and self.unbounded({"shape": "constant", "detail": {"bound": m.group(1)}}):
                acc = self.fld(m.group(2), w)
                names.append(m.group(2))
                now = f"{self.pr.need(self.seam + '.read_now')} {self.read_var}"
                out.append(f"(exists d : Z, {self.unbounded({'shape': 'constant', 'detail': {'bound': m.group(1)}})} = "
                           f"Some d /\\ {acc} = Some ({self.rt('instantPlusSeconds')} rt ({now}) d))")
            elif s == "constant" and d.get("bound") and d.get("as") in self.lx.fields \
                    and (m := re.match(r"\(([a-z ]+) \+ ([a-z ]+)\) — the value an admitted [a-z]+ records as ([a-z ]+) ",
                                       self.lx.terms.get(d["bound"], ""))) \
                    and m.group(1) in self.lx.fields and m.group(3) == d["as"] \
                    and env.get("types", {}).get(lower_camel(m.group(2))) == "Z":
                # `record the expiry bound as expiry instant` (Invitation Operation 12; Term expiry bound: `(initiation
                # instant + lifespan) — the value an admitted initiate records as expiry instant`): the instant the record
                # written carries, that many seconds after its own, the default taking a blank lifespan's place
                # (`IF lifespan EQUALS blank THEN [Initiate] MUST read the default lifespan as the lifespan`, Operation
                # 4), as lower_actions.py sums it (unit `proof: generated checks for Invitation`)
                x = lower_camel(m.group(2))
                b = re.search(rf"^[A-Z][\w ]*? \d+: IF {re.escape(m.group(2))} EQUALS blank THEN \[\w[\w ]*\] MUST read the "
                              rf"([\w ]+) as the {re.escape(m.group(2))}\.$", self.page_text, re.M)
                if b:
                    x = f"(if {self.rt('isBlankInt')} rt {x} then {self.rt(lower_camel(b.group(1)))} rt else {x})"
                acc = self.fld(d["as"], w)
                names.append(d["as"])
                v = f"{self.rt('instantPlusSeconds')} rt ({self.fld(m.group(1), w)}) {x}"
                out.append(f"{acc} = {self.wrap(acc, v)}")
            elif s == "constant" and d.get("constant") == "allocated" and d.get("fresh") and d.get("as") == self.key \
                    and d.get("digest") == self.key and self.seam_key \
                    and f"{self.seam}.read_allocated{camel(self.key)}" in self.pr.names:
                # `assign a fresh invitation token, one whose token digest no invitation of the database instance holds`
                # (Invitation Operation 8): the record written is keyed by the digest the seam allocated beside the token
                # (Identity 1, 2), as lower_actions.py keys it; that no record holds it is the host's (Identity 5,
                # Execution Contract Logic confinement 21: the commit refuses a held digest) (unit `proof: generated
                # checks for Invitation`)
                acc = self.fld(self.key, w)
                names.append(self.key)
                out.append(f"{acc} = {self.pr.need(f'{self.seam}.read_allocated{camel(self.key)}')} {self.read_var}")
            elif s == "fields" and d.get("which") == "addressed" and all(f in self.lx.fields for f in d.get("fields") or []) \
                    and d.get("fields"):
                env["reads_addressed"] = True
                names += d["fields"]
                out += [f"{self.fld(f, w)} = {self.fld(f, self.addressed)}" for f in d["fields"]]
            elif s == "field" and d.get("role") and d.get("as") in self.lx.fields and d.get("field") == self.key \
                    and self.optional(d["as"]):
                # the successor's key as the prior's field (Operation 39)
                names.append(d["as"])
                sel = self.role_sel(d["role"], "s", env)
                out.append(f"(exists s : {self.rec_t}, In ({rec} s) ({ws}) /\\ {sel} /\\ "
                           f"{self.fld(d['as'], w)} = Some ({self.fld(self.key, 's')}))")
            elif s == "field" and d.get("which") == "addressed" and not d.get("role") and d.get("field") in self.lx.fields \
                    and self.seam_key and not self.call_carries_key(env) \
                    and lower_camel(self.lx.fields[d["field"]].replace("_", " ")) in env["params"]:
                # `An admitted initiate MUST record inviter reference, context and offered scope` (Invitation Operation
                # 9): a call that addresses no record records the field from the input of its name, as lower_actions.py
                # reads it (unit `proof: generated checks for Invitation`)
                acc = self.fld(d["field"], w)
                names.append(d["field"])
                out.append(f"{acc} = {self.wrap(acc, lower_camel(self.lx.fields[d['field']].replace('_', ' ')))}")
            elif s == "field" and d.get("role") == "old" and d.get("which") == "addressed" and not d.get("as") \
                    and d.get("field") in self.lx.fields and self.handoff():
                # `... for the old assignment's task reference` (Assignment Operation 19): the new record carries the
                # field of the old, the one the call addresses (unit `proof: generated checks for Assignment`)
                env["reads_addressed"] = True
                names.append(f"old {self.lx.record}'s {d['field']}")
                out.append(f"{self.fld(d['field'], w)} = {self.fld(d['field'], self.addressed)}")
            else:
                return None
        return out or None

    @staticmethod
    def carried(env: dict) -> str:
        ns = env.get("carried") or []
        return ", ".join(n if n.startswith("no ") else f"the {n}" for n in ns) + " the rule names"

    def cred_effect(self, er: dict, act: R.Action, verb: str, objs: list[dict], env: dict, ws: str,
                    own: list) -> tuple[list[str], str] | None:
        """An effect in Credential's wordings: every record the call writes (of the role a rule names, where it names
        one) carries what record_props reads; None where the rule is in none of them."""
        if verb not in ("record", "assign", "stand"):
            return None
        role = self.roles(objs)
        if verb == "stand" and not role:
            return None
        if not role and len(objs) == 1 and objs[0]["shape"] == "input" and not (objs[0].get("detail") or {}).get("supplied"):
            return None     # one input recorded: the record form's own (Actor Identity Operation 38, 39)
        n0 = len(own)
        w = "w"
        props = self.record_props(objs, w, env, ws, own)
        if not props:
            del own[n0:]
            return None
        rec = self.write_ctor("record")
        prop = " /\\ ".join(props)
        if role == "new" and verb == "record" and self.handoff() and any(
                o["shape"] == "lookup" and (o.get("detail") or {}).get("quant") == "one" for o in objs):
            # `[Reassign] MUST record EXACTLY ONE active assignment for the old assignment's task reference` (Assignment
            # Operation 19): one record written under another key than the one the call addresses, carrying them
            # (unit `proof: generated checks for Assignment`)
            own.insert(0, self.fresh_hyp())
            sel = self.role_sel(role, w, env)
            kw = f"{self.fld(self.key, 'y')}"
            one = (f"List.length (List.filter (fun x => match x with {rec} y => negb (String.eqb ({kw}) "
                   f"({self.fld(self.key, self.addressed)})) | _ => false end) ({ws})) = 1")
            return ([one, f"(forall {w} : {self.rec_t}, In ({rec} {w}) ({ws}) -> {sel} -> {prop})"],
                    f"the call writes exactly one {self.lx.record} under another key than the one it addresses, the "
                    f"new {self.lx.record}, and it carries {self.carried(env)}")
        if role:
            own.insert(0, self.fresh_hyp())
            sel = self.role_sel(role, w, env)
            return ([f"(exists {w} : {self.rec_t}, In ({rec} {w}) ({ws}) /\\ {sel})",
                     f"(forall {w} : {self.rec_t}, In ({rec} {w}) ({ws}) -> {sel} -> {prop})"],
                    f"the call writes the {role} {self.lx.record}" + (", under the key it addresses" if role == "prior"
                                                                      else ", under another key than the one it addresses")
                    + f", and it carries {self.carried(env)}")
        return ([f"{self.count('record', ws)} = 1", f"(forall {w} : {self.rec_t}, In ({rec} {w}) ({ws}) -> {prop})"],
                f"the call writes exactly one {self.lx.record}, carrying {self.carried(env)}")

    def handoff_effect(self, act: R.Action, verb: str, objs: list[dict], env: dict, ws: str,
                       own: list) -> tuple[list[str], str] | None:
        """An effect of the action that writes the old record and the new (Assignment's [Reassign]): `stamp | set the
        new <record>'s <field> from | to <value>` (Operation 30b, 38), the record written under another key than the
        one the call addresses carries the value; a stamp or a stand that names no role (State 7: `[Reassign] MUST
        stamp transfer instant from the injected now`) is of the old, the record written under the key the call
        addresses. Either way the host supplies a key no record has carried (Capability requirement 5), so the two are
        told apart by key. None where the rule is in none of these (unit `proof: generated checks for Assignment`)."""
        if not self.handoff_action(act) or verb not in ("stamp", "set", "give", "stand"):
            return None
        d0 = (objs[0].get("detail") or {}) if objs else {}
        w, rec = "w", self.write_ctor("record")
        if verb == "stamp" and len(objs) == 3 and [(o.get("detail") or {}).get("role") for o in objs[:2]] == ["new", "old"]:
            # `stamp the new assignment's assignment instant AND the old assignment's transfer instant from the injected
            # now` (Operation 62): the two stamps, each of its record
            new, old = (self.handoff_effect(act, verb, [o, objs[2]], env, ws, own) for o in objs[:2])
            own.pop(0)      # the host's hypothesis, once
            return new[0] + old[0], f"{new[1]}, and {old[1]}"
        if verb in ("stamp", "set", "give") and len(objs) == 2 and objs[0]["shape"] == "field" \
                and d0.get("field") in self.lx.fields and (d0.get("role") in ("old", "new")
                                                           or not d0.get("role") and d0.get("which") == "addressed"):
            role = d0.get("role") or "old"
            src = objs[1]
            if (src.get("detail") or {}).get("constant") == "injected now":
                v = f"{self.pr.need(f'{self.seam}.read_now')} {self.read_var}"
            else:
                v = self.value(src, env)
            acc = self.fld(d0["field"], w)
            prop = f"{acc} = {self.wrap(acc, v)}"
            what = f"the {role} {self.lx.record}, " + ("under the key the call addresses" if role == "old" else
                                                       "under another key than the one the call addresses") \
                + f", carries the {d0['field']} it is given"
        elif verb == "stand" and not self.roles(objs) and objs and (objs[-1].get("detail") or {}).get("sets") in self.lx.fields:
            role = "old"
            mem = objs[-1]["detail"]
            prop = f"{self.fld(mem['sets'], w)} = ({self.member({'member': mem['member'], 'of': mem['sets']})})"
            what = f"the old {self.lx.record}, under the key the call addresses, stands in {mem['member']}"
        else:
            return None
        own.insert(0, self.fresh_hyp())
        sel = self.role_sel(role, w, env)
        return ([f"(exists {w} : {self.rec_t}, In ({rec} {w}) ({ws}) /\\ {sel})",
                 f"(forall {w} : {self.rec_t}, In ({rec} {w}) ({ws}) -> {sel} -> {prop})"], what)

    def stands_effect(self, mem: str, verb: str, objs: list[dict], env: dict, ws: str) -> tuple[list[str], str]:
        """`IF [A] stands a <record> in <member> THEN [A] MUST stamp the <record>'s <field> from the injected now`
        (Assignment Operation 50): every record the call writes standing in the member carries the clock's reading;
        `... THEN [A] MUST append one <type> record` (Operation 53): one append for each record it writes standing in
        the member, and as many (unit `proof: generated checks for Assignment`)."""
        w, rec = "w", self.write_ctor("record")
        sv = self.member({"member": mem, "of": self.lx.state})
        ctor = sv.rsplit(" ", 1)[0]
        stood = f"{self.fld(self.lx.state, w)} = ({sv})"
        d0 = (objs[0].get("detail") or {}) if objs else {}
        if verb == "stamp" and len(objs) == 2 and objs[0]["shape"] == "field" and d0.get("which") == "addressed" \
                and d0.get("field") in self.lx.fields and (objs[1].get("detail") or {}).get("constant") == "injected now":
            acc = self.fld(d0["field"], w)
            v = f"{self.pr.need(f'{self.seam}.read_now')} {self.read_var}"
            return ([f"(forall {w} : {self.rec_t}, In ({rec} {w}) ({ws}) -> {stood} -> {acc} = {self.wrap(acc, v)})"],
                    f"every {self.lx.record} the call writes standing in {mem} carries the {d0['field']} it is given")
        if verb == "record" and len(objs) == 1 and d0.get("constant") == "now" and d0.get("on stood") == mem \
                and d0.get("as") in self.lx.fields:
            # `record now as revocation instant on EVERY invitation the call stands in revoked` (Invitation Operation
            # 54): every record the call writes standing in the member carries the clock's reading
            acc = self.fld(d0["as"], w)
            v = f"{self.pr.need(f'{self.seam}.read_now')} {self.read_var}"
            return ([f"(forall {w} : {self.rec_t}, In ({rec} {w}) ({ws}) -> {stood} -> {acc} = {self.wrap(acc, v)})"],
                    f"every {self.lx.record} the call writes standing in {mem} carries the {d0['as']} it is given")
        if verb == "append" and len(objs) == 1 and d0.get("record type") \
                and (not d0.get("per") or d0["per"] == f"every {self.lx.record} the call stands in {mem}"):
            n = (f"List.length (List.filter (fun x => match x with {rec} y => match {self.fld(self.lx.state, 'y')} with "
                 f"{ctor} _ => true | _ => false end | _ => false end) ({ws}))")
            return ([f"{self.count('append', ws)} = {n}"],
                    f"one {d0['record type']} record for every {self.lx.record} the call writes standing in {mem}, and "
                    "as many")
        raise Unstated(f"{verb} under `[A] stands a {self.lx.record} in {mem}`: no form")

    # ---- one statement --------------------------------------------------------------------------------
    def statement(self, rule: Rule) -> Statement:
        act = rule.action
        fn, params = self.function(act)
        names = [n for n, _ in params]
        env: dict = {"params": set(names), "types": dict(params)}
        rej = self.pr.need(f"{self.seam}.{camel(act.name)}Rejection_{camel(rule.member)}")
        earlier = self.guards_of(act, before=rule.member)
        if "exists" in (rule.cond or {}) and not rule.arm and self.absence(rule.cond, dict(env)):
            # `no <record> EXISTS for the <key>` (Session Operation 22): a guard listed before it that reads the record
            # the call addresses cannot hold where the key finds none (the lowering reads it as false on no record),
            # so it is no hypothesis; binding the record for it would contradict the rule's own (unit `proof:
            # generated checks for Session`)
            def reads_record(g) -> bool:
                e = {"params": env["params"], "types": env["types"]}
                try:
                    self.negated(g, e)
                except Unstated:
                    return False
                return bool(e.get("reads_addressed"))
            earlier = [g for g in earlier if self.or_absence(g.cond, dict(env)) is None and not reads_record(g)]
        hyps: list[tuple[str, str]] = []
        bound = False
        for g in earlier:
            if (rest := self.or_absence(g.cond, env)) is not None:
                hyps += self.bind()
                bound = True
                hyps.append((f"not {g.label}: {self.cond_text(g)}", self.clause(rest, env)[1]))
                continue
            if self.absence(g.cond, env) or self.lookup_guard(g.cond, env):
                hyps += self.bind()
                bound = True
                continue
            hyps += self.negated(g, env)
        own: list[tuple[str, str]] = []
        if rule.arm == "found":
            # the OR guard's second arm: the record the key finds, and the condition on it
            hyps += self.bind()
            bound = True
            own.append((f"{rule.label}, the {self.lx.record} found: {self.cond_text(rule)}",
                        self.clause(rule.cond, env)[0]))
        elif "or" in rule.cond:
            own.append((f"{rule.label}: {self.cond_text(rule)}",
                        "(" + " \\/ ".join(self.clause(c, env)[0] for c in self.or_arms(rule.cond, env)) + ")"))
        elif self.absence(rule.cond, env):
            own.append((f"{rule.label}: {self.cond_text(rule)}",
                        f"Forall (fun r : {self.rec_t} => {self.key_ne('r')}) ({self.records()})"))
        else:
            for i, c in enumerate(self.conjuncts(rule.cond)):
                own.append((f"{rule.label}: {self.cond_text(rule)}" if i == 0 else "", self.clause(c, env)[0]))
        if env.get("reads_addressed") and not bound:
            hyps += self.bind()
            bound = True
        hyps += own
        binders = " ".join(f"({n} : {t})" for n, t in params)
        if bound:
            binders += f" (before after : list {self.rec_t}) ({self.addressed} : {self.rec_t})"
        name = re.sub(r"\W+", "_", rule.label.lower()) + ("_" + re.sub(r"\W+", "_", act.name.lower()) if rule.several else "") \
            + (f"_{rule.arm}" if rule.arm else "")
        lines = [f"(* {rule.label}{f', for [{act.name}]' if rule.several else ''}: {rule.text} *)",
                 f"Definition {name} : Prop :=", f"  forall {binders},"]
        for why, h in hyps:
            if why:
                lines.append(f"    (* {why} *)")
            lines.append(f"    {h} ->")
        call = " ".join(["rt", self.read_var] + [lower_camel(i) for i in act.inputs])
        arg = "tt"
        st_t = self.pr.field_type.get(f"{self.ns}.{self.addressed}_{lower_camel(self.lx.fields.get(self.lx.state, ''))}")
        if self.pr.ctor_arg.get(rej) and self.pr.ctor_arg[rej] != "unit":
            # `already-resolved(stored terminal)` (Invitation's refuses lines), the refusal carrying the status of the
            # record the call addresses: `A resolving write answering already-resolved MUST name the invitation's
            # status` (Operation 17), as lower_actions.py prints it (unit `proof: generated checks for Invitation`)
            if not (bound and self.pr.ctor_arg[rej] == st_t and re.search(
                    rf"^Operation \d+: A [a-z ]+ answering {re.escape(rule.member)} MUST name the "
                    rf"{re.escape(self.lx.record)}'s {re.escape(self.lx.state)}\.$", self.page_text, re.M)):
                raise Unstated(f"the refusal {rule.member} carries a {self.pr.ctor_arg[rej]}, which no rule the "
                               "printer reads names")
            arg = f"({self.fld(self.lx.state, self.addressed)})"
        lines.append(f"    {self.fnref(fn)} {call} = inl ({rej} {arg}).")
        return Statement(rule.label + (f" [{act.name}]" if rule.several else "") + (f" ({rule.arm})" if rule.arm else ""),
                         name, "\n".join(lines), act.name,
                         rule.member, [h for _, h in hyps])

    def fnref(self, fn: str) -> str:
        """How a statement names an action's function: the printed one, or (over any build) a variable of its type."""
        return fn if self.any_build else f"{self.svc}.{fn}"

    def any_section(self, texts: list[str]) -> tuple[list[str], list[str]]:
        """Over any build: the Section's opening lines (a Variable for each action function the statements name, of the
        type Hydra's coder printed it at) and its closing lines; none for an atom printed over its own function."""
        if not self.any_build:
            return [], []
        svc = self.pr.text[f"{self.atom}_service"]
        body = "\n".join(texts)
        out = ["Section AnyBuild."]
        for m in re.finditer(r"^Definition (\w+) : (.*?) :=\s", svc, re.M | re.S):
            fn, ty = m.groups()
            if re.search(rf"(?<![\w.]){re.escape(fn)} rt ", body):
                out.append(f"Variable {fn} : {ty}.")
        return out + [""], ["", "End AnyBuild."]

    def function(self, act: R.Action) -> tuple[str, list[tuple[str, str]]]:
        """The printed function for an action and its parameters. One printed as Hydra's `hydra_fix` of its body is
        refused: no equation unfolds `hydra_fix`, and Rocq proves False from it (`hydra_fix (fun x : False => x)`),
        so nothing may rest on it."""
        fn = lower_camel(act.name)
        if f"{self.svc}.{fn}" not in self.pr.names and f"{self.svc}.{fn}_" in self.pr.names and fn == "list":
            # Favorite's [List]: Hydra's coder prints `list_`, `list` being Rocq's own (unit `proof: generated checks
            # for Favorite`)
            fn += "_"
        self.pr.need(f"{self.svc}.{fn}")
        t = self.pr.text[f"{self.atom}_service"]
        m = re.search(rf"^Definition {re.escape(fn)} :.*?:=\s*(\w+)\.$", t, re.M | re.S)
        if m and re.search(rf"^Definition {re.escape(m.group(1))} :=\s*\n\s*hydra_fix", t, re.M):
            raise Unstated(f"the printed {fn} is hydra_fix of its body ({m.group(1)}): no equation unfolds hydra_fix, "
                           "and Rocq proves False from it, so no statement about it is proved")
        params = self.pr.params(fn)
        names = [n for n, _ in params]
        # the read's parameter is the second, whatever the lowering named it (`reads` since the unit `lowering: the
        # transaction read is not named read`; `read` in a function printed before it)
        self.read_var = names[1] if len(names) > 1 and names[1] in (READS, "read") else READS
        want = ["rt", self.read_var] + [lower_camel(i) for i in act.inputs]
        if names != want:
            raise Unstated(f"the printed {fn} takes ({', '.join(names)}), where the signature gives ({', '.join(want)})")
        self.lookup = self.looked_up(act, {"params": set(names), "types": dict(params)})
        return fn, params

    def lookup_guard(self, c: dict, env: dict) -> bool:
        """`no <member> <record> EXISTS for the <input>` where the call carries no key: the lookup that finds the record
        the call addresses (Assignment Operation 57, of [Reassign For Task], which takes a task reference)."""
        se = self.state_exists(c) if self.lx.keys and not any(self.has_kp(k, env) for k in self.lx.keys) else None
        return bool(se and se[0])

    def looked_up(self, act: R.Action, env: dict) -> tuple[str, list[tuple[str, str]]] | None:
        """What the record such a call addresses is found by: the words, and each field with the value it stands at."""
        for g in self.rules:
            if g.action.name == act.name and self.lookup_guard(g.cond, env):
                _, st, f, inp = self.state_exists(g.cond)
                return (f"the first {st} {self.lx.record} of the read's {self.lx.records} that carries the {f} the call "
                        f"carries ({g.label})",
                        [(self.lx.state, f"({self.member({'member': st, 'of': self.lx.state})})"), (f, self.value(inp, env))])
        return None

    # ---- the effect form ------------------------------------------------------------------------------
    @staticmethod
    def refusals(act: R.Action) -> list[str]:
        """The refusals the refuses line lists, by name: `already-resolved(stored terminal)` (Invitation's resolving
        writes) is already-resolved, carrying a value of the Term it names (unit `proof: generated checks for
        Invitation`)."""
        return [m.split("(")[0] for m in act.refuses]

    def guards_of(self, act: R.Action, before: str | None = None) -> list[Rule]:
        """The guards of every refusal the action's refuses line lists (before `before`, where given), in its order:
        the page's rules, and invalid-request's seam guard where no rule of the page answers it (group.py, Execution
        Contract Input 1 to 3). A refusal the printed function cannot answer (no constructor) has none. A refusal it
        can answer with no guard the printer states stops the statement: a call it refuses cannot be ruled out."""
        refuses = self.refusals(act)
        upto = refuses.index(before) if before else len(refuses)
        gs = [g for g in self.rules if g.action.name == act.name and refuses.index(g.member) < upto]
        # a rule of the page answering a refusal the printed function cannot answer (no constructor: the failure of a
        # commit, which the runner answers, Execution Contract Read 4) guards no call the function runs: Notification's
        # Operation 7 and 15, `IF the database refuses the write THEN ... MUST answer storage-failure` (unit `proof:
        # generated checks for Notification`)
        gs = [g for g in gs if g.member != "storage-failure"
              or f"{self.seam}.{camel(act.name)}Rejection_{camel(g.member)}" in self.pr.names]
        for m in refuses[:upto]:
            if f"{self.seam}.{camel(act.name)}Rejection_{camel(m)}" not in self.pr.names:
                continue
            if m == "storage-failure" and not any(g.member == m for g in gs) \
                    and f"Rejection_{camel(m)}" not in self.pr.text.get(f"{self.atom}_service", ""):
                # the failure of a commit, which the runner answers (Execution Contract Read 4), never the printed
                # function: Actor Identity's [Mint Actor Id], whose one refusal the lowering prints and never answers
                # (unit `proof: generated checks for Actor Identity`)
                continue
            if any(g.member == m for g in gs):
                # the page's rules answer it, and the seam's guard takes what they leave (group.py: Permissions'
                # [Grant], whose rules refuse a blank or over-long ref, and the seam a malformed one; unit `proof:
                # generated checks for Permissions`)
                sg = G.seam_guard(self.lx, act, self.guard_conds.get(act.name, [])) if m == "invalid-request" else None
                if sg:
                    ds = sg["cond"].get("or", [sg["cond"]])
                    txt = " OR ".join(d["pred"]["text"] if "pred" in d else f"{d['left']['text']} EXCEEDS {d['right']['text']}"
                                      for d in ds)
                    gs.append(Rule(sg["label"], f"IF {txt} THEN [{act.name}] MUST answer {m}.", act, m, sg["cond"],
                                   max(g.line for g in gs if g.member == m) + 1))
                continue
            sg = G.seam_guard(self.lx, act, self.guard_conds.get(act.name, [])) if m == "invalid-request" else None
            if not sg:
                raise Unstated(f"the refusal {m} of [{act.name}] has no rule the printer states, so a call it refuses "
                               "cannot be ruled out")
            ds = sg["cond"].get("or", [sg["cond"]])
            txt = " OR ".join(d["pred"]["text"] if "pred" in d else f"{d['left']['text']} EXCEEDS {d['right']['text']}"
                              for d in ds)
            gs.append(Rule(sg["label"], f"IF {txt} THEN [{act.name}] MUST answer {m}.", act, m, sg["cond"], 0))
        return sorted(gs, key=lambda g: (refuses.index(g.member), g.line))

    def or_arms(self, c: dict, env: dict) -> list[dict]:
        """The arms of a condition joined by OR that can hold of a call of the action: `IF a list id OR an item id a
        writing action is given EQUALS blank` (Ordering Operation 1), a rule of several actions, has no arm on an input
        the action is not given (lower_actions.py drops it the same way)."""
        xs = [x for x in c["or"] if not ("cmp" in x and x["left"].get("shape") == "input"
                                         and lower_camel(x["left"]["detail"]["input"]) not in env["params"])]
        if not xs:
            raise Unstated("no arm of the OR names an input of the action")
        return xs

    def negated(self, g, env: dict) -> list[tuple[str, str]]:
        """A guard's condition, not holding: one hypothesis, or one for each disjunct of a condition joined by OR."""
        why = f"not {g.label}: {self.cond_text(g)}"
        if "or" in g.cond:
            return [(why if k == 0 else "", self.clause(c, env)[1]) for k, c in enumerate(self.or_arms(g.cond, env))]
        cs = [self.clause(c, env) for c in self.conjuncts(g.cond)]
        return [(why, cs[0][1] if len(cs) == 1 else "~ (" + " /\\ ".join(p for p, _ in cs) + ")")]

    def admitted(self, act: R.Action, env: dict, frames: bool = True) -> tuple[list[tuple[str, str]], bool]:
        """An admitted call: no refusal the action has holds (every guard rule's condition negated, in the refusal
        order), the record the call addresses bound where a guard looks it up, and no `MUST NOT write` frame of the
        action holding."""
        hyps: list[tuple[str, str]] = []
        bound = False
        for g in self.guards_of(act):
            if (rest := self.or_absence(g.cond, env)) is not None:
                hyps += self.bind()
                bound = True
                hyps.append((f"not {g.label}: {self.cond_text(g)}", self.clause(rest, env)[1]))
                continue
            if self.absence(g.cond, env) or self.lookup_guard(g.cond, env):
                hyps += self.bind()
                bound = True
                continue
            hyps += self.negated(g, env)
        # a conditional answer of no keys (Task's Operation 59: a malformed list id answers no task ids) is a branch
        # of the call that takes nothing out, as the lowering splits it: an effect is stated where it does not hold
        for other in self.answers if frames else []:
            o = next((x for x in other["shapes"][[y["shape"] for y in other["shapes"]].index("effect") + 1:]), {})
            if act.name in [a.name for a in other["acts"]] and other["cond"] \
                    and (o.get("detail") or {}).get("constant") == "empty list":
                for k, c in enumerate(self.conjuncts(other["cond"])):
                    hyps.append((f"not {other['label']}: {self.cond_text(other)}" if k == 0 else "", self.clause(c, env)[1]))
        for fr in self.frames if frames else []:
            if act.name not in [a.name for a in fr["acts"]]:
                continue
            if env.get("absent") and '"which": "addressed"' in json.dumps(fr["cond"]):
                # a frame on the record the lookup by key finds, where it finds none (Favorite Operation 7 beside 3 to
                # 5): no record for it to speak of (unit `proof: generated checks for Favorite`)
                continue
            cs = [self.clause(c, env) for c in self.conjuncts(fr["cond"])]
            neg = cs[0][1] if len(cs) == 1 else "~ (" + " /\\ ".join(p for p, _ in cs) + ")"
            hyps.append((f"not {fr['label']}: {self.cond_text(fr)}", neg))
        return hyps, bound

    def frame_negations(self, act: R.Action, env: dict) -> list[tuple[str, str]]:
        out = []
        for fr in self.frames:
            if act.name not in [a.name for a in fr["acts"]]:
                continue
            cs = [self.clause(c, env) for c in self.conjuncts(fr["cond"])]
            neg = cs[0][1] if len(cs) == 1 else "~ (" + " /\\ ".join(p for p, _ in cs) + ")"
            out.append((f"not {fr['label']}: {self.cond_text(fr)}", neg))
        return out

    def wrap(self, acc: str, v: str) -> str:
        """A value given to a field: Some v where the printed field is optional."""
        t = self.pr.field_type.get(acc.split(" ")[0], "")
        return f"Some ({v})" if t.startswith("(option)") else v

    def write_t(self) -> str:
        return self.pr.need(f"{self.seam}.Write")

    def write_ctor(self, kind: str) -> str:
        return self.pr.need(f"{self.seam}.Write_{camel(kind)}")

    def count(self, kind: str, ws: str) -> str:
        c = self.write_ctor(kind)
        return f"List.length (List.filter (fun w => match w with {c} _ => true | _ => false end) ({ws}))"

    def effect_statement(self, er: dict, act: R.Action) -> Statement:
        fn, params = self.function(act)
        names = [n for n, _ in params]
        env: dict = {"params": set(names), "types": dict(params)}
        out_t = self.pr.need(f"{self.seam}.{camel(act.name)}Outcome")
        ws = f"{self.pr.need(f'{self.seam}.{lower_camel(act.name)}Outcome_writes')} out"
        if er["cond"] and ((self.key_parts_exists(er["cond"]) or (None,))[0] or self.key_one_absent(er["cond"])):
            # `IF no favorite EXISTS for the pair THEN [Mark] MUST ...` (Favorite Operation 3 to 5): the branch where the
            # lookup by key finds none, so no frame on the record it would find speaks (unit `proof: generated checks
            # for Favorite`)
            env["absent"] = True
        hyps, bound = self.admitted(act, env)
        sh = er["shapes"]
        i = [x["shape"] for x in sh].index("effect")
        verb, objs = sh[i]["detail"]["verb"], sh[i + 1:]
        own: list[tuple[str, str]] = []
        if er["cond"] and verb == "erase" and self.carries_key(er["cond"]):
            # `IF a profile carries the actor id as the profile's owner THEN [Destroy] MUST erase ...` (Profile 6): the
            # record the call addresses stands, bound by the lookup by key
            env["reads_addressed"] = True
        elif er["cond"] and self.stands_cond(er["cond"], act):
            # `IF [Recall For Task] stands an assignment in recalled THEN ...` (Assignment Operation 50, 53): a condition
            # on the call's own writes, read in the conclusion over the records it stands in the member (unit `proof:
            # generated checks for Assignment`)
            pass
        elif er["cond"]:
            if "exists" in er["cond"] and not self.state_exists(er["cond"]) and not self.key_parts_exists(er["cond"]) \
                    and not self.key_one_absent(er["cond"]):
                raise Unstated("an EXISTS condition on an effect")
            for k, c in enumerate(self.conjuncts(er["cond"])):
                own.append((f"{er['label']}: {self.cond_text(er)}" if k == 0 else "", self.clause(c, env)[0]))
        # the term a rule's object names (`EVERY admitted call that is no matched add`): its `whose` condition, for
        # the action the term names
        for o in objs:
            d = o.get("detail") or {}
            if o["shape"] == "predicate" and d.get("predicate") == "term":
                tt = self.lx.terms.get(d["term"], "")
                if f"[{act.name}]" in tt:
                    m = re.search(r"\bwhose (.+?)(?:;|$)", tt)
                    if not m:
                        raise Unstated(f"Term {d['term']} gives no `whose` condition")
                    p = R.resolve_pred(["the"] + m.group(1).split(), self.lx, [act])
                    pos, neg = self.clause({"pred": p.__dict__}, env)
                    own.append((f"the call is {'no' if d.get('negated') else 'a'} {d['term']}", neg if d.get("negated") else pos))
        w = "w"
        rec = self.write_ctor("record")
        every = lambda prop: f"(forall {w} : {self.rec_t}, In ({rec} {w}) ({ws}) -> {prop})"
        some = f"(exists {w} : {self.rec_t}, In ({rec} {w}) ({ws}))"
        concl: list[str] = []
        what = ""
        ld0 = (objs[0].get("detail") or {}) if objs else {}
        sc = self.stands_cond(er["cond"], act) if er["cond"] else None
        if not sc and verb in ("record", "append") and len(objs) == 1:
            # `... MUST record now as revocation instant on EVERY invitation the call stands in revoked` and `... MUST
            # append one invitation events record ... for EVERY invitation the call stands in revoked` (Invitation
            # Operation 54, 59): the records the call writes standing in the member, as `IF [A] stands ...` reads them
            # (unit `proof: generated checks for Invitation`)
            d1 = objs[0].get("detail") or {}
            if verb == "record" and d1.get("constant") == "now" and d1.get("on stood") in self.lx.members:
                sc = d1["on stood"]
            elif verb == "append" and d1.get("record type") and (m := re.fullmatch(
                    rf"every {re.escape(self.lx.record)} the call stands in ([a-z-]+)", d1.get("per") or "")) \
                    and m.group(1) in self.lx.members:
                sc = m.group(1)
        he = None if sc else self.handoff_effect(act, verb, objs, env, ws, own)
        ce = None if (sc or he) else self.cred_effect(er, act, verb, objs, env, ws, own)
        if verb == "carry" and self.journal_carry(er):
            # `An invitation events record an admitted [Initiate], ... and [Revoke List Invitations] appends MUST carry
            # the action AND the invitation as the call leaves the invitation` (Invitation Operation 68): every record
            # the call appends holds the action's name and a record the call writes, as lower_actions.py builds it
            # (unit `proof: generated checks for Invitation`)
            app_, ev = self.write_ctor("append"), self.pr.need(f"{self.seam}.Event")
            ea = self.pr.need(f"{self.seam}.event_action")
            er_ = self.pr.need(f"{self.seam}.event_{self.addressed}")
            old = (objs[1].get("detail") or {}).get("role") == "old"
            if old and not self.has_kp(self.key, env) and not self.lookup:
                raise Unstated(f"the old {self.lx.record} is the one the call addresses, and the printed function takes no {self.key}")
            # `the old assignment` (Assignment Operation 73): the record the call addresses, by its key; the new one the
            # call writes beside it is not the one the record carries (unit `proof: a take out names the record it takes,
            # and Due Date closes whole`)
            # a call that carries no key (Operation 73 of [Reassign For Task]) addresses the record its guard looks up, bound
            # above: the record the event carries has that one's key
            held = self.kp(self.key) if self.has_kp(self.key, env) else self.fld(self.key, self.addressed)
            keyed = f" /\\ {self.fld(self.key, f'({er_} e)')} = {held}" if old else ""
            concl = [f"(forall e : {ev}, In ({app_} e) ({ws}) -> {ea} e = \"{act.name}\"%string /\\ "
                     f"In ({rec} ({er_} e)) ({ws}){keyed})"]
            what = (f"every record the call appends carries the action's name and {'an' if self.lx.record[:1] in 'aeiou' else 'a'} "
                    f"{self.lx.record} the call writes, as the call leaves it" +
                    (f", the {self.lx.record} the call addresses (the old one, not the new one it makes beside it)" if old else ""))
        elif sc:
            concl, what = self.stands_effect(sc, verb, objs, env, ws)
        elif he:
            concl, what = he
        elif ce:
            concl, what = ce
        elif verb == "leave" and len(objs) == 1 and objs[0]["shape"] == "lookup" and ld0.get("record") == self.lx.record \
                and ld0.get("every") and ld0.get("except") == "addressed" and ld0.get("by") == [self.key] \
                and self.has_kp(self.key, env):
            # `[A] MUST leave EVERY <record> other than the <record> the <key> identifies` (Permissions Identity 8; unit
            # `proof: generated checks for Permissions`): every record the call writes, and every key it takes out,
            # is the call's
            kp = self.kp(self.key)
            to = self.write_ctor("take_out")
            concl = [every(f"{self.fld(self.key, w)} = {kp}"), f"(forall k : string, In ({to} k) ({ws}) -> k = {kp})"]
            what = f"every {self.lx.record} the call writes or takes out is the one its {self.key} identifies"
        elif verb in ("replace", "give", "stamp", "leave") and objs and objs[0]["shape"] == "field" \
                and (objs[0].get("detail") or {}).get("per"):
            concl, what = self.row_effect(verb, objs, env, ws)
        elif verb == "replace" and len(objs) == 2 and objs[0]["shape"] in ("fields", "field") \
                and (objs[1].get("detail") or {}).get("constant") == "blank":
            # `replace the <field> AND the <field> with blank`: every record the call writes carries none of them, an
            # optional field left with no value (GRACE-lang Term blank), and it writes one at least; one field the same
            # way (`replace the removal instant with blank`, Task Operation 73)
            fs = objs[0]["detail"].get("fields") or [] if objs[0]["shape"] == "fields" else [objs[0]["detail"]["field"]]
            for f in fs:
                if not self.pr.field_type.get(self.fld(f, w).split(" ")[0], "").startswith("(option)"):
                    raise Unstated(f"a replace of the required {f} with blank")
            concl = [some] + [every(f"{self.fld(f, w)} = None") for f in fs]
            what = f"every {self.lx.record} the call writes carries no {' and no '.join(fs)}, and it writes one at least"
        elif verb == "leave" and len(objs) == 1 and objs[0]["shape"] == "fields" and objs[0]["detail"].get("every"):
            # `leave EVERY field of the <record> other than <fields>`: every record the call writes carries each other
            # field as the record the call addresses had it
            ex = objs[0]["detail"].get("except") or []
            if any(f not in self.lx.fields for f in ex):
                raise Unstated(f"a leave of every field but {', '.join(ex)}, not all fields")
            keep = [f for f in self.lx.fields if f not in ex]
            env["reads_addressed"] = True
            concl = [every(" /\\ ".join(f"{self.fld(f, w)} = {self.fld(f, self.addressed)}" for f in keep))]
            what = f"every {self.lx.record} the call writes carries the {', '.join(keep)} the {self.lx.record} had"
        elif verb == "clear" and len(objs) == 1 and objs[0]["shape"] == "field" and ld0.get("which") == "addressed" \
                and ld0.get("field") in self.lx.fields and self.optional(ld0["field"]):
            # `clear the profile's user name` (Profile Operation 12): every record the call writes carries none, an
            # optional field left with no value, and it writes one at least (unit `proof: generated checks for Profile`)
            concl = [some, every(f"{self.fld(ld0['field'], w)} = None")]
            what = f"every {self.lx.record} the call writes carries no {ld0['field']}, and it writes one at least"
        elif verb == "erase" and len(objs) == 1 and objs[0]["shape"] == "lookup" and ld0.get("which") == "addressed" \
                and ld0.get("record") == self.lx.record and ld0.get("versions") == "every":
            # `erase EVERY version of the profile` (Profile 6): the call's writes erase the record it addresses, which
            # the store takes with every version of it (Execution Contract Database 5, store.sdd)
            if not self.has_kp(self.key, env):
                raise Unstated(f"an erase of the {self.lx.record}, where the call carries no {self.key}")
            env["reads_addressed"] = True
            concl = [f"In ({self.write_ctor('erase')} {self.addressed}) ({ws})"]
            what = f"the call erases the {self.lx.record} it addresses, every version of it"
        elif verb == "record" and objs and objs[-1]["shape"] == "field" and (objs[-1].get("detail") or {}).get("absent") \
                and objs[-1]["detail"].get("field") in self.lx.fields and self.optional(objs[-1]["detail"]["field"]) \
                and objs[0]["shape"] == "lookup" and objs[0]["detail"].get("new"):
            # `record the profile with no user name` (Profile Operation 8): every record the call writes carries none,
            # and it writes one at least (unit `proof: generated checks for Profile`)
            f = objs[-1]["detail"]["field"]
            concl = [some, every(f"{self.fld(f, w)} = None")]
            what = f"every {self.lx.record} the call writes carries no {f}, and it writes one at least"
        elif verb == "leave" and len(objs) == 2 and objs[0]["shape"] == "field" and ld0.get("which") == "addressed" \
                and ld0.get("field") in self.lx.fields and objs[1]["shape"] == "lookup" \
                and (l1 := objs[1].get("detail") or {}).get("quant") == "none" and l1.get("record") == self.lx.record \
                and set(l1.get("filter") or {}) == {"state"} and l1.get("carrying field") == ld0["field"] \
                and self.lx.members.get(l1["filter"]["state"]) == self.lx.state:
            # `[Recall] MUST leave the assignment's task reference with no active assignment` (Assignment Operation 12):
            # every record of the member the read holds carrying the addressed record's field is written out of the
            # member under its key, and no record the call writes carrying it stands in the member, so the read after
            # the writes holds none. Under the page's own rule that two records of the member share no such field
            # (Invariant 1.1), owed (unit `proof: generated checks for Assignment`)
            st, f = l1["filter"]["state"], ld0["field"]
            env.setdefault("owed", []).append(self.owed_state_unique(st, f))
            env["reads_addressed"] = True
            sv = f"({self.member({'member': st, 'of': self.lx.state})})"
            fa = self.fld(f, self.addressed)
            concl = [f"(forall t : {self.rec_t}, In t ({self.records()}) -> {self.fld(self.lx.state, 't')} = {sv} -> "
                     f"{self.fld(f, 't')} = {fa} -> exists {w} : {self.rec_t}, In ({rec} {w}) ({ws}) /\\ "
                     f"{self.fld(self.key, w)} = {self.fld(self.key, 't')} /\\ {self.fld(self.lx.state, w)} <> {sv})",
                     every(f"{self.fld(f, w)} = {fa} -> {self.fld(self.lx.state, w)} <> {sv}")]
            what = (f"every {st} {self.lx.record} the read holds carrying the {f} of the {self.lx.record} the call "
                    f"addresses is written under its key out of {st}, and none the call writes carrying it stands in {st}")
        elif verb in ("stand", "leave"):
            mem = objs[-1]["detail"]
            sf = mem.get("sets")
            prop = f"{self.fld(sf, w)} = ({self.member({'member': mem['member'], 'of': sf})})"
            concl = [some, every(prop)] if verb == "stand" else [every(prop)]
            what = f"every {self.lx.record} the call writes stands in {mem['member']}" + \
                   (f", and it writes one at least" if verb == "stand" else "")
        elif verb in ("give", "replace", "stamp"):
            f0 = objs[0]["detail"]
            if objs[0]["shape"] != "field" or f0.get("which") != "addressed":
                raise Unstated(f"a {verb} of {objs[0].get('text')!r}")
            if f0.get("per action") and f0.get("field") not in self.lx.fields:
                # `A terminal transition MUST stamp the transition's terminal stamp from the injected now` (Notification
                # State 8; Term terminal stamp, a value set of fields): the field the resolver names for the action
                # (unit `proof: generated checks for Notification`)
                if f0["per action"].get(act.name) not in self.lx.fields:
                    raise Unstated(f"the {f0['field']} of [{act.name}]: no field the resolver names for it")
                f0 = {**f0, "field": f0["per action"][act.name]}
            src = objs[1]
            if (src.get("detail") or {}).get("constant") == "injected now":
                v = f"{self.pr.need(f'{self.seam}.read_now')} {self.read_var}"  # Term now: the clock reading the host injects
            elif src["shape"] == "derived" and (ps := self.plus_seconds(src["detail"].get("definition", ""), env)):
                # `stamp expiry instant from the expiry deadline` (Session Operation 10; Term expiry deadline:
                # `(issued_at + session_duration)`, the default taking a blank duration's place, Operation 6): the
                # instant the record written carries, that many seconds after, as lower_actions.py sums it (unit
                # `proof: generated checks for Session`)
                fld, x = ps
                v = f"({self.rt('instantPlusSeconds')} rt ({self.fld(fld, w)}) {x})"
            else:
                v = self.value(src, env)
            acc = self.fld(f0["field"], w)
            if verb == "replace" and f0["field"] == self.run_field():
                # the field of a run (Ordering 1: the places running from the first to the last, none missing): the call
                # renumbers the run so it holds (lower_actions.py, read_run), so it writes the others of the group too;
                # the record it addresses is written carrying the value, the others are the run's (Invariant 2.1, 2.2)
                env["reads_addressed"] = True
                same = " /\\ ".join(f"{self.fld(k, w)} = {self.fld(k, self.addressed)}" for k in self.lx.keys)
                concl = [f"(exists {w} : {self.rec_t}, In ({rec} {w}) ({ws}) /\\ {same} /\\ {acc} = {self.wrap(acc, v)})"]
                what = (f"the call writes the {self.lx.record} it addresses carrying the {f0['field']} it is given (the "
                        f"others it writes are the run's renumbering)")
            elif verb == "replace" and self.optional(f0["field"]) and src["shape"] in ("input", "derived"):
                # `[Edit] MUST replace the task's note with the normalized new note` (Task Operation 80): an optional
                # field takes the value from the call, none where the value is blank (GRACE-lang Term blank; Task Term
                # note), as lower_actions builds it
                concl = [some, every(f"{acc} = (if {self.rt('isBlank')} rt ({v}) then None else Some ({v}))")]
                what = (f"every {self.lx.record} the call writes carries the {f0['field']} it is given, none where "
                        "that is blank, and it writes one at least")
            else:
                concl = [some, every(f"{acc} = {self.wrap(acc, v)}")]
                what = f"every {self.lx.record} the call writes carries the {f0['field']} it is given, and it writes one at least"
        elif verb == "record":
            src = objs[-1]
            sd = src.get("detail") or {}
            if src["shape"] == "field" and sd.get("per") and sd.get("names") in self.lx.fields:
                base = sd["names"]      # the record's field the row's number names (`the next sequence number of ...`)
            elif src["shape"] == "derived" and not sd.get("of") and self.run_field() \
                    and re.match(rf"the {re.escape(self.run_field())} ", self.lx.terms.get(sd.get("term", ""), "")):
                # `record ONE entry, the entry carrying the bottom` (Ordering 2): a Term of the run, its field's value
                base = self.run_field()
                acc = self.fld(base, w)
                v = self.run_end(sd["term"], env)
                concl = [f"{self.count('record', ws)} = 1", every(f"{acc} = {v}")]
                what = f"the call writes exactly one {self.lx.record}, carrying the {base} the {sd['term']} names"
                base = None
            elif src["shape"] == "derived" and not sd.get("of") and sd.get("term") and (fs := self.pair_fields(
                    {"left": {"shape": "lookup", "detail": {"record": self.lx.record, "filter": {"state": "_"}}},
                     "right": src}, env)):
                # `record EXACTLY ONE grant per successful call, the grant carrying the pair` (Permissions Operation
                # 1): one record, carrying each field of the call's pair (unit `proof: generated checks for Permissions`)
                concl = [f"{self.count('record', ws)} = 1",
                         every(" /\\ ".join(f"{self.fld(f, w)} = {p_}" for f, p_ in fs))]
                what = f"the call writes exactly one {self.lx.record}, carrying the {sd['term']} it is given"
                base = None
            elif (self.lx.key_term or self.key_one_absent(er["cond"] or {})) and objs[0]["shape"] == "lookup" \
                    and (objs[0].get("detail") or {}).get("new") \
                    and len(objs) > 2 and all(o["shape"] == "input" and (o.get("detail") or {}).get("input") in self.lx.fields
                                              for o in objs[1:]):
                # `record EXACTLY ONE favorite carrying the person reference AND the item reference of the call` (Favorite
                # Operation 3; Due Date Operation 5, `... the item reference AND the due day the call carries`, under its
                # absence form, unit `proof: generated checks for Due Date`): one record, carrying each input in the
                # field of its name (unit `proof: generated checks
                # for Favorite`)
                fs = [o["detail"]["input"] for o in objs[1:]]
                concl = [f"{self.count('record', ws)} = 1",
                         every(" /\\ ".join(f"{self.fld(f, w)} = {self.wrap(self.fld(f, w), self.value(o, env))}"
                                             for f, o in zip(fs, objs[1:])))]
                what = f"the call writes exactly one {self.lx.record}, carrying the {' and the '.join(fs)} it is given"
                base = None
            elif not self.lx.key_term and len(self.lx.keys) > 1 and objs[0]["shape"] == "lookup" \
                    and (objs[0].get("detail") or {}).get("new") and (objs[0].get("detail") or {}).get("quant") == "one" \
                    and len(objs) > 2 and all(o["shape"] == "input" and ((o.get("detail") or {}).get("field")
                                                                         or o["detail"].get("input")) in self.lx.fields
                                              for o in objs[1:]) \
                    and set(self.lx.keys) <= {o["detail"].get("field") or o["detail"]["input"] for o in objs[1:]} \
                    and re.search(r" per successful call, carrying the call's ", er["text"]):
                # `[Record Destruction] MUST record EXACTLY ONE deletion record per successful call, carrying the call's
                # destroyed pattern, destroyed id, authority kind, authority reference, actor reference and key values`
                # (Deletion Record Operation 1): one record, carrying each input in its field, the key's two fields among
                # them (unit `proof: generated checks for Deletion Record`)
                fs = [o["detail"].get("field") or o["detail"]["input"] for o in objs[1:]]
                vs = [self.value({"shape": "input", "text": o.get("text"), "detail": {"input": o["detail"]["input"]}}, env)
                      for o in objs[1:]]
                concl = [f"{self.count('record', ws)} = 1",
                         every(" /\\ ".join(f"{self.fld(f, w)} = {self.wrap(self.fld(f, w), v)}" for f, v in zip(fs, vs)))]
                what = f"the call writes exactly one {self.lx.record}, carrying the {', the '.join(fs)} it is given"
                base = None
            elif src["shape"] == "lookup" and sd.get("in all"):
                raise Unstated(f"{src.get('text')!r}: a count over the calls together, a rule over time")
            elif src["shape"] == "lookup" and sd.get("new") and sd.get("quant") == "one" and len(objs) == 1 \
                    and (re.search(r" per admitted \w+\.$", er["text"]) or re.search(r" per successful call\.$", er["text"])
                         and any(r.member == "storage-failure" and r.action.name == act.name for r in self.rules)) \
                    and f"{self.seam}.Write_{'Record' if sd.get('record') == self.lx.record else camel(sd.get('record', ''))}" \
                    in self.pr.names:
                # `[Attest] MUST record EXACTLY ONE attestation per admitted attest` (Actor Identity Operation 2, and
                # Operation 43 of its actor, a record of its own): the admitted call, as every statement here takes
                # it, writes one of that record (unit `proof: generated checks for Actor Identity`); `per successful
                # call` the same (Notification Operation 1; unit `proof: generated checks for Notification`), held for
                # now to a page whose own rule says the action answers storage-failure where the write is refused
                # (Operation 7), so that a call the printed function admits is the successful one: without it the form
                # would reach Session's Operation 1 too, whose proof folder this unit does not reprint
                concl = [f"{self.count('record' if sd['record'] == self.lx.record else sd['record'], ws)} = 1"]
                what = f"the call writes exactly one {sd['record']}"
                base = None
            else:
                base = (sd.get("of") or {}).get("detail", {}).get("input") if src["shape"] == "derived" else sd.get("input")
                if base not in self.lx.fields and src["shape"] == "input" and sd.get("as") in self.lx.fields:
                    # `the actor id as the profile's owner` (Profile Operation 6): the input the page names as a field
                    # (unit `proof: generated checks for Profile`)
                    base = sd["as"]
                if base not in self.lx.fields and src["shape"] in ("input", "constant") \
                        and (sd.get("field") in self.lx.fields and (src["shape"] == "input" or sd.get("constant") == "supplied")):
                    # an input whose field the resolver names (`the action reference the call carries`, the input action
                    # ref: Actor Identity Operation 38, 39), or a value the deployment supplies at the seam for a field
                    # (`the proof the deployment supplies at the seam`, Operation 1) (unit `proof: generated checks for
                    # Actor Identity`)
                    base = sd["field"]
            if base is not None:
                if base not in self.lx.fields:
                    raise Unstated(f"a record carrying {src.get('text')!r}, no field")
                acc = self.fld(base, w)
                concl = [f"{self.count('record', ws)} = 1", every(f"{acc} = {self.wrap(acc, self.value(src, env))}")]
                what = f"the call writes exactly one {self.lx.record}, carrying the {base} it is given"
        elif verb == "take out":
            lk = objs[0]["detail"]
            to = self.write_ctor("take out".replace(" ", "_"))
            filt = lk.get("filter") or {}
            if "state" in filt and not lk.get("quant"):
                if not bound:
                    raise Unstated("a take out of the addressed record with no lookup by key")
                sf = self.lx.members.get(filt["state"])
                own.append((f"{er['label']}: the {self.lx.record} is {filt['state']}",
                            f"{self.fld(sf, self.addressed)} = ({self.member({'member': filt['state'], 'of': sf})})"))
                concl = [f"In ({to} ({self.fld(self.key, self.addressed)})) ({ws})"]
                what = f"the call takes the {self.lx.record} it addresses out"
            elif "carrying" in filt and lk.get("quant") == "every":
                cv = filt["carrying"]
                cf = (cv.get("detail") or {}).get("input")
                if cf not in self.lx.fields:
                    raise Unstated(f"a take out of records carrying {cv.get('text')!r}, no field")
                t = "t"
                concl = [f"(forall {t} : {self.rec_t}, In {t} ({self.records()}) -> {self.fld(cf, t)} = {self.value(cv, env)} -> "
                         f"In {self.taken(to, t)} ({ws}))"]
                what = f"every {self.lx.record} the read holds that carries the {cf} the call carries is taken out"
            elif objs[0]["shape"] == "lookup" and lk.get("addressed") and len(self.lx.keys) > 1 \
                    and sorted(lk.get("by") or []) == sorted(self.lx.keys):
                # `[Remove Item] MUST take out the item's entry` (Ordering 4): the record the call addresses by every
                # part of its key
                for k in self.lx.keys:
                    if not self.has_kp(k, env):
                        raise Unstated(f"a take out of the {self.lx.record}, where the call carries no {k}")
                env["reads_addressed"] = True
                concl = [f"In {self.taken(to, self.addressed)} ({ws})"]
                what = f"the call takes the {self.lx.record} it addresses out"
            elif objs[0]["shape"] == "lookup" and set(filt) == {"carrying"} and not lk.get("quant") \
                    and lk.get("record") == self.lx.record and self.lx.keys == [self.key] \
                    and (filt["carrying"].get("detail") or {}).get("input") == self.key and self.has_kp(self.key, env):
                # `[Clear] MUST take out the due date carrying the item reference` (Due Date Operation 9): the record the
                # call addresses, by its key of one field (unit `proof: generated checks for Due Date`)
                env["reads_addressed"] = True
                concl = [f"In {self.taken(to, self.addressed)} ({ws})"]
                what = f"the call takes the {self.lx.record} it addresses out"
            elif objs[0]["shape"] == "derived" and lk.get("term") == self.lx.record:
                # `[A] MUST take out the <record>`: the record the call addresses, the first the read holds carrying the
                # key the call carries (the Execution Contract's addressed record)
                if not self.has_kp(self.key, env):
                    raise Unstated(f"a take out of the {self.lx.record}, where the call carries no {self.key}")
                env["reads_addressed"] = True
                concl = [f"In ({to} ({self.fld(self.key, self.addressed)})) ({ws})"]
                what = f"the call takes the {self.lx.record} it addresses out"
            else:
                raise Unstated(f"a take out of {objs[0].get('text')!r}")
        elif verb == "append":
            d = objs[0].get("detail") or {}
            if not d.get("record type"):
                raise Unstated(f"an append of {objs[0].get('text')!r}")
            if d.get("per") == f"every {self.lx.record} the call takes out":
                ap, to = self.write_ctor("append"), self.write_ctor("take_out")
                ev = self.pr.need(f"{self.seam}.event_{lower_camel(self.lx.record)}")
                concl = [f"{self.count('append', ws)} = {self.count('take_out', ws)}",
                         f"(forall k : string, In ({to} k) ({ws}) -> exists e, In ({ap} e) ({ws}) /\\ "
                         f"{self.fld(self.key, f'({ev} e)')} = k)"]
                what = f"one {d['record type']} record for every {self.lx.record} the call takes out, and as many" + (
                    "; their order is the generated tests'" if d.get("order") else "")  # Operation 53, as 51's answer
            elif d.get("per"):
                raise Unstated(f"an append per {d['per']!r}")
            else:
                concl = [f"{self.count('append', ws)} = 1"]
                what = f"the call appends exactly one {d['record type']} record"
        else:
            raise Unstated(f"no statement form for the effect {verb!r}")
        if not concl:
            raise Unstated(f"{verb} {', '.join(o.get('text', '') for o in objs)}: no conclusion the printer reads")
        if (env.get("reads_addressed") or verb in ("take out",) and bound) and not bound:
            # the premises that fix the record come first where a premise already read it (Due Date's Operation 6, under
            # Operation 7's `not`), as Input 4's print has them: the proof reads the premises in order (unit `proof: a take
            # out names the record it takes, and Due Date closes whole`)
            fix = self.bind()
            if self.atom in RECORD_FIRST and any(re.search(rf"(?<![\w.]){re.escape(self.addressed)}(?!\w)", h) for _, h in hyps):
                hyps = fix + hyps
            else:
                hyps += fix
            bound = True
        rows = list(env.get("rows", {}).values())
        # a hypothesis owed by the atom's invariants (Assignment Operation 12 under Invariant 1.1: unit `proof:
        # generated checks for Assignment`), first, as emit takes it
        owed = env.get("owed", [])
        hyps = [(f"owed by {'the store' if n.endswith(('_listed_once', '_read_by_commit')) else 'the atom' + chr(39) + 's invariants'}: {self.owed_defs[n][0]}", f"{n} rt {self.read_var}") for n in owed] + hyps
        seen, hs = set(), []
        for why, h in hyps + own + [(w_, h_) for _, _, w_, h_ in rows]:
            if h in seen:
                continue
            seen.add(h)
            hs.append((why, h))
        binders = " ".join(f"({n} : {t})" for n, t in params)
        if bound:
            binders += f" (before after : list {self.rec_t}) ({self.addressed} : {self.rec_t})"
        binders += "".join(f" {b}" for _, b, _, _ in rows)
        name = re.sub(r"\W+", "_", er["label"].lower()) + ("" if len(er["acts"]) == 1 else "_" + re.sub(r"\W+", "_", act.name.lower()))
        call = " ".join(["rt", self.read_var] + [lower_camel(i) for i in act.inputs])
        lines = [f"(* {er['label']}{'' if len(er['acts']) == 1 else ', for [' + act.name + ']'}: {er['text']} *)",
                 f"Definition {name} : Prop :=", f"  forall {binders},",
                 "    (* an admitted call *)"]
        for why, h in hs:
            if why:
                lines.append(f"    (* {why} *)")
            lines.append(f"    {h} ->")
        lines.append(f"    exists out : {out_t},")
        lines.append(f"      {self.fnref(fn)} {call} = inr out /\\")
        lines.append(f"      (* {er['label']}: {what} *)")
        lines.append("      " + " /\\\n      ".join(concl) + ".")
        return Statement(er["label"] + ("" if len(er["acts"]) == 1 else f" [{act.name}]"), name, "\n".join(lines),
                         act.name, verb, [h for _, h in hs] + concl, [], list(owed))

    def row_effect(self, verb: str, objs: list[dict], env: dict, ws: str) -> tuple[list[str], str]:
        """An effect on a field of the <owner>'s row for one <noun>. Replace (give, stamp) the field of the row of a
        phrase with a value: the call writes a row of the phrase, and every row of the phrase it writes carries the
        value. Leave the field of EVERY <noun> other than a phrase: every row the call writes for another <noun> is
        one the read holds, unchanged. A value the page defines `of a <noun>, (<field> + <n>)` (GRACE-lang Closed
        vocabulary 9) is that sum on the <noun>'s row value, as the lowering reads it."""
        d = objs[0]["detail"]
        r, t, noun, acc = self.row(d)
        wc, w = self.pr.need(f"{self.seam}.{r['write']}"), "w"
        if verb == "leave" and d.get("every") and d.get("except"):
            ex = self.value(d["except"], env)
            rows = f"{self.pr.need(self.seam + '.read_' + r['tag'] + 's')} {self.read_var}"
            return ([f"(forall {w} : {t}, In ({wc} {w}) ({ws}) -> {noun} {w} <> {ex} -> In {w} ({rows}))"],
                    f"every row the call writes for a {d['per']} other than {d['except'].get('text')} is one the read "
                    "holds, unchanged")
        if verb in ("replace", "give", "stamp") and "of" in d and len(objs) == 2:
            of = self.value(d["of"], env)
            src, sd = objs[1], objs[1].get("detail") or {}
            m = re.match(r"of an? ([a-z]+), \(([a-z ]+) \+ (\d+|one|two)\)", sd.get("definition", ""))
            if src["shape"] == "derived" and m and m.group(1) == d["per"] and m.group(2) in self.lx.field_of:
                n = int(m.group(3)) if m.group(3).isdigit() else NUMBERS[m.group(3)]
                base = self.row_value({"field": m.group(2), "owner": self.lx.field_of[m.group(2)], "per": m.group(1),
                                       "of": d["of"]}, env)
                v = f"({base} + {n})%Z"
            else:
                v = self.value(src, env)
            return ([f"(exists {w} : {t}, In ({wc} {w}) ({ws}) /\\ {noun} {w} = {of})",
                     f"(forall {w} : {t}, In ({wc} {w}) ({ws}) -> {noun} {w} = {of} -> {acc} {w} = {v})"],
                    f"the call writes a row for {d['of'].get('text')}, and every row for it the call writes carries "
                    f"the {d['field']} it is given")
        raise Unstated(f"a {verb} of {objs[0].get('text')!r}")

    def emit(self, er: dict, act: R.Action, fn: str, params, bound: bool, hyps, concl: list[str], what: str,
             shape: str, head: str = "an admitted call", env: dict | None = None) -> Statement:
        env = env or {}
        owed = env.get("owed", [])
        hyps = self.law_hyps(env) + [(f"owed by {'the store' if n.endswith(('_listed_once', '_read_by_commit')) else 'the atom' + chr(39) + 's invariants'}: {self.owed_defs[n][0]}", f"{n} rt {self.read_var}")
                                     for n in owed] + list(hyps)
        self.laws_wanted += [{"label": er["label"], "law": w} for w in env.get("wanted", [])]
        seen, hs = set(), []
        for why, h in hyps:
            if h in seen:
                continue
            seen.add(h)
            hs.append((why, h))
        binders = " ".join(f"({n} : {t})" for n, t in params)
        if bound:
            binders += f" (before after : list {self.rec_t}) ({self.addressed} : {self.rec_t})"
        binders += "".join(f" {b}" for b in env.get("binders", []))
        name = re.sub(r"\W+", "_", er["label"].lower())
        call = " ".join(["rt", self.read_var] + [lower_camel(i) for i in act.inputs])
        lines = [f"(* {er['label']}: {er['text']} *)", f"Definition {name} : Prop :=", f"  forall {binders},"]
        if head:
            lines.append(f"    (* {head} *)")
        for why, h in hs:
            if why:
                lines.append(f"    (* {why} *)")
            lines.append(f"    {h} ->")
        if shape == "admitted":
            lines += [f"    exists out : {self.pr.need(f'{self.seam}.{camel(act.name)}Outcome')},",
                      f"      {self.fnref(fn)} {call} = inr out /\\", f"      (* {er['label']}: {what} *)",
                      "      " + " /\\\n      ".join(concl) + "."]
        elif shape == "answers":
            lines += [f"    exists out : {self.pr.need(f'{self.seam}.{camel(act.name)}Outcome')},",
                      f"      {self.fnref(fn)} {call} = inr out (* {er['label']}: {what} *)."]
        elif shape == "refusal":
            lines += [f"    match {self.fnref(fn)} {call} with",
                      f"    | inl r => (* {er['label']}: {what} *)",
                      "        " + " /\\\n        ".join(concl), "    | inr _ => True", "    end."]
        else:
            lines += [f"    match {self.fnref(fn)} {call} with",
                      f"    | inr out => (* {er['label']}: {what} *)",
                      "        " + " /\\\n        ".join(concl), "    | inl _ => True", "    end."]
        return Statement(er["label"], name, "\n".join(lines), act.name, shape, [h for _, h in hs] + concl,
                         [n for n, _, _ in env.get("laws", [])], list(owed))

    def answer_statement(self, er: dict, act: R.Action) -> Statement:
        fn, params = self.function(act)
        env: dict = {"params": {n for n, _ in params}, "types": dict(params)}
        hyps, bound = self.admitted(act, env, frames=False)
        if self.chosen_rules and self.checks(er):
            # a rule of a call that checks material at the seam (Credential's [Verify]; unit `proof: generated checks
            # for Credential`)
            return self.checked_answer(er, act, fn, params, env, hyps)
        c0 = self.drop_no_cache(er["cond"])
        acc0 = self.pr.need(f"{self.seam}.{lower_camel(act.name)}Outcome_answer")
        if self.pr.field_type.get(acc0, "").startswith("(list)"):
            return self.list_answer(er, act, fn, params, env, hyps, acc0)
        objs0 = er["shapes"][[x["shape"] for x in er["shapes"]].index("effect") + 1:]
        if any((o.get("detail") or {}).get("which") == "that" for o in objs0):
            return self.that_answer(er, act, fn, params, env, hyps, bound, objs0, acc0)
        if c0 and (kx := self.key_parts_exists(c0)) and not kx[0] and objs0 and objs0[-1]["shape"] == "member":
            # `IF a marked favorite EXISTS for the pair THEN [Look Up] MUST answer marked` (Favorite Operation 26): any
            # record the read holds that carries both parts of the key the call carries and stands in the member. The
            # printed lookup finds the first that carries the key; the two differ only where two records carry one key,
            # which the page's own rule forbids (Invariant 1.1), so the statement takes it as owed. Stated where the
            # answer rules of the other member under a condition on the inputs (Operation 22, 23) do not hold, as
            # lower_actions.py tests them before the lookup (unit `tooling: the printer reads Favorite's Operation 26
            # to 28`)
            env.setdefault("owed", []).append(self.owed_key_unique())
            mem0 = (objs0[-1].get("detail") or {}).get("member")
            for other in self.answers:
                o1 = other["shapes"][-1]
                if other is er or act.name not in [a.name for a in other["acts"]] or not other["cond"] \
                        or "or" not in other["cond"] or o1.get("shape") != "member" \
                        or (o1.get("detail") or {}).get("member") == mem0:
                    continue
                hyps += [(f"not {other['label']}: {self.cond_text(other)}" if k == 0 else "", self.clause(c, env)[1])
                         for k, c in enumerate(self.or_arms(other["cond"], env))]
            hyps.append((f"{er['label']}: {self.cond_text(er)}", self.clause(c0, env)[0]))
        elif c0 and self.key_one_exists(c0) is False:
            # `IF a due date EXISTS for the item reference THEN [Read] MUST answer found, ...` (Due Date Operation 13): the
            # record the call addresses, bound by the lookup by key; stated where the answer rules of the other member
            # under a condition on the inputs alone (Operation 15) do not hold, as lower_actions.py tests them before
            # the lookup (unit `proof: generated checks for Due Date`)
            if not bound:
                hyps += [(f"{er['label']}: {self.cond_text(er)}; " + hyps_w, h) if i == 0 else (hyps_w, h)
                         for i, (hyps_w, h) in enumerate(self.bind())]
                bound = True
            mem0 = (objs0[-1].get("detail") or {}).get("member")
            for other in self.answers:
                o1 = other["shapes"][-1]
                if other is er or act.name not in [a.name for a in other["acts"]] or not other["cond"] \
                        or "or" not in other["cond"] or "exists" in json.dumps(other["cond"]) \
                        or o1.get("shape") != "member" or (o1.get("detail") or {}).get("member") == mem0:
                    continue
                hyps += [(f"not {other['label']}: {self.cond_text(other)}" if k == 0 else "", self.clause(c, env)[1])
                         for k, c in enumerate(self.or_arms(other["cond"], env))]
        elif c0 and self.absence(c0, env):
            hyps.append((f"{er['label']}: {self.cond_text(er)}",
                         f"Forall (fun r : {self.rec_t} => {self.key_ne('r')}) ({self.records()})"))
        elif c0 and (extra := self.carries_key_with(c0)) is not None and not bound:
            # any record the read holds that carries the key the call carries and the condition's other fields. The
            # printed lookup finds the first that carries the key; the two differ only where two records carry one key,
            # which the page's own rule forbids, so the statement takes that rule as a hypothesis owed by the atom's
            # invariants (Event Log's Operation 28 under Identity 5; Task's Operation 4 is treated the same way)
            owed = self.owed_unique(self.key, False, None)
            env.setdefault("owed", []).append(owed)
            env.setdefault("binders", []).append(f"({self.addressed} : {self.rec_t})")
            env["any_bound"] = True
            hyps.append((f"{er['label']}: {self.cond_text(er)}; any {self.lx.record} the read holds that does",
                         f"In {self.addressed} ({self.records()})"))
            hyps.append(("", f"{self.fld(self.key, self.addressed)} = {self.kp(self.key)}"))
            for f, v in extra.items():
                hyps.append(("", f"{self.fld(f, self.addressed)} = {self.value(v, env)}"))
        elif c0 and (extra := self.carries_key_with(c0)) is not None:
            # the record the call addresses, bound by the lookup by key, carrying the condition's other fields
            if not bound:
                hyps += [(f"{er['label']}: {self.cond_text(er)}; " + hyps_w, h) if i == 0 else (hyps_w, h)
                         for i, (hyps_w, h) in enumerate(self.bind())]
                bound = True
            for f, v in extra.items():
                hyps.append(("", f"{self.fld(f, self.addressed)} = {self.value(v, env)}"))
        elif c0 and self.carries_key(c0):
            # `a <record> carries the <key>`: the record the call addresses stands, bound by the lookup by key
            if not bound:
                hyps += [(f"{er['label']}: {self.cond_text(er)}; " + hyps_w, h) if i == 0 else (hyps_w, h)
                         for i, (hyps_w, h) in enumerate(self.bind())]
                bound = True
        elif c0 and not bound and (idf := self.carries_ident(c0, act)):
            # `a profile carries the normalized email` in [Find By Email], which identifies a profile by its email
            # (Profile Identity 2, Operation 18): the record the call addresses is the first of the read's that carries
            # the value, as the printed lookup finds it; a call whose input another answer rule of the action reads as
            # no string answers that rule's member, so this one takes it as a string (Operation 19's first arm) (unit
            # `proof: generated checks for Profile`)
            f, v = idf
            val = self.value(v, env)
            for other in self.answers:
                if other is er or act.name not in [a.name for a in other["acts"]] or "or" not in (other["cond"] or {}):
                    continue
                for arm in other["cond"]["or"]:
                    d = ((arm.get("pred") or {}).get("detail") or {})
                    if d.get("predicate") == "malformed" and (d.get("of") or {}).get("shape") == "input":
                        hyps.append((f"not {other['label']}: {(arm['pred'].get('text') or '')}", self.clause(arm, env)[1]))
            hyps += [(f"{er['label']}: {self.cond_text(er)}; the {self.lx.record} the call addresses: the first of the "
                      f"read's {self.lx.records} that carries it", f"{self.records()} = before ++ {self.addressed} :: after"),
                     ("", f"Forall (fun r : {self.rec_t} => {self.fld(f, 'r')} <> {val}) before"),
                     ("", f"{self.fld(f, self.addressed)} = {val}")]
            bound = True
        elif c0 and "or" in c0 and er["shapes"][-1]["shape"] == "member":
            # `IF <a> OR <b> THEN [A] MUST answer <member>` (Permissions String 7): one hypothesis, the disjunction
            # (unit `proof: generated checks for Permissions`)
            hyps.append((f"{er['label']}: {self.cond_text(er)}", " \\/ ".join(f"({self.clause(c, env)[0]})" for c in c0["or"])))
        elif c0:
            for k, c in enumerate(self.conjuncts(c0)):
                hyps.append((f"{er['label']}: {self.cond_text(er)}" if k == 0 else "", self.clause(c, env)[0]))
        sh = er["shapes"]
        objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
        acc = self.pr.need(f"{self.seam}.{lower_camel(act.name)}Outcome_answer")
        atype = self.pr.field_type.get(acc, "")
        if len(objs) == 1 and objs[0]["shape"] == "field" and (objs[0].get("detail") or {}).get("role") \
                and objs[0]["detail"].get("field") in self.lx.fields \
                and atype == self.pr.field_type.get(self.fld(objs[0]["detail"]["field"], "").strip()):
            # `[Rotate] MUST answer the successor's credential id` (Credential Operation 41): the field of the record
            # of that role the call writes (unit `proof: generated checks for Credential`)
            role, f = objs[0]["detail"]["role"], objs[0]["detail"]["field"]
            ws = f"{self.pr.need(f'{self.seam}.{lower_camel(act.name)}Outcome_writes')} out"
            rec = self.write_ctor("record")
            hyps = [self.fresh_hyp()] + list(hyps)
            sel = self.role_sel(role, "w", env)
            if not bound:
                hyps += self.bind()
                bound = True
            concl = [f"(exists w : {self.rec_t}, In ({rec} w) ({ws}) /\\ {sel})",
                     f"(forall w : {self.rec_t}, In ({rec} w) ({ws}) -> {sel} -> {acc} out = {self.fld(f, 'w')})"]
            return self.emit(er, act, fn, params, bound, hyps, concl,
                             f"the call answers the {f} of the {role} {self.lx.record} it writes", "admitted", env=env)
        arms = {a.split("(")[0].strip(): [x.strip() for x in a.split("(", 1)[1].rstrip(")").split(",")] if "(" in a else []
                for a in act.answers}
        fields = [o["detail"]["field"] for o in objs if o["shape"] == "field" and o["detail"].get("which") == "addressed"]
        if len(objs) == 1 and objs[0]["shape"] == "member" and objs[0]["detail"].get("member") in arms:
            mem = objs[0]["detail"]["member"]
            ctor = f"{atype}_{camel(mem)}"
            if atype == "string":
                concl, what = [f'{acc} out = "{mem}"%string'], f"the call answers {mem}"
            elif ctor in self.pr.ctors.get(atype, []) and self.pr.ctor_arg.get(ctor) == self.rec_t:
                # an arm that carries the record itself: the record the call addresses
                concl = [f"{acc} out = ({ctor} {self.addressed})"]
                env["reads_addressed"] = True
                what = f"the call answers {mem}, carrying the {self.lx.record} the call addresses"
            elif ctor in self.pr.ctors.get(atype, []) and not arms[mem] and self.pr.ctor_arg.get(ctor) == "unit":
                # an answer of several arms, printed as a type of its own: the arm that carries nothing
                concl, what = [f"{acc} out = ({atype}_{camel(mem)} tt)"], f"the call answers {mem}"
            elif ctor in self.pr.ctors.get(atype, []) and arms[mem] and (cs := objs[0]["detail"].get("carries")) \
                    and any(c["shape"] == "input" for c in cs) and any(c["shape"] == "field" for c in cs) \
                    and len(cs) == len(arms[mem]) \
                    and all(c["shape"] == "input" and lower_camel(c["detail"]["input"]) in env["params"]
                            or c["shape"] == "field" and (c.get("detail") or {}).get("which") == "addressed" for c in cs):
                # `answer accepted carrying the accepting identity reference the accept records AND the invitation's
                # offered scope` (Invitation Operation 61): the arm carrying, in the printed order, the input the call
                # carries and the field of the record the call addresses, as lower_actions.py builds it (unit `proof:
                # generated checks for Invitation`)
                vals = {}
                for c in cs:
                    cd = c["detail"]
                    if c["shape"] == "input":
                        vals[lower_camel(cd.get("field") and self.lx.fields.get(cd["field"], "") or cd["input"])] = \
                            lower_camel(cd["input"])
                    else:
                        env["reads_addressed"] = True
                        vals[lower_camel(self.lx.fields[cd["field"]])] = f"({self.fld(cd['field'], self.addressed)})"
                name = f"{camel(act.name)}{camel(mem)}"
                m = re.search(rf"^Record {name} : Type := (\w+) \{{\n(.*?)^\}}\.", self.pr.text[f"{self.atom}_seam"],
                              re.M | re.S)
                if not m:
                    raise Unstated(f"the printed modules define no record {name} for the arm {mem}")
                order = [o.split("_", 1)[1] for o in re.findall(r"^(\w+) :", m.group(2), re.M)]
                if sorted(order) != sorted(vals):
                    raise Unstated(f"the arm {mem}'s printed fields ({', '.join(order)}) are not the rule's")
                concl = [f"{acc} out = ({ctor} ({self.seam}.{m.group(1)} " + " ".join(vals[o] for o in order) + "))"]
                what = (f"the call answers {mem}, carrying " + " and ".join(
                    f"the {c['detail']['input']} the call carries" if c["shape"] == "input" else
                    f"the {c['detail']['field']} of the {self.lx.record} the call addresses" for c in cs))
            elif ctor in self.pr.ctors.get(atype, []) and arms[mem] and \
                    all(n in self.code_fields for n in arms[mem]):
                # an arm carrying fields of the record the call addresses (Session's `valid(principal_ref,
                # expires_at)`, Operation 18 with Operation 19): that arm, carrying them (unit `proof: generated checks
                # for Session`)
                fs = [self.code_fields[n] for n in arms[mem]]
                concl = [f"{acc} out = ({ctor} ({self.arm_record(act, mem, fs)}))"]
                env["reads_addressed"] = True
                what = f"the call answers {mem}, carrying the {', '.join(fs)} of the {self.lx.record} the call addresses"
            elif ctor in self.pr.ctors.get(atype, []) and arms[mem] \
                    and all(n in self.code_fields or self.shown_by(n) for n in arms[mem]):
                # an arm carrying fields of the record the call addresses and a Term derived from them (Profile's
                # `found(email, user_name, display_name, creation_instant)`, Operation 15, 18; Term display name: `its
                # user name where it carries one, and its email where it carries none`), as lower_actions.py builds it
                # (unit `proof: generated checks for Profile`)
                concl = [f"{acc} out = ({ctor} ({self.arm_names(act, mem, arms[mem])}))"]
                env["reads_addressed"] = True
                what = (f"the call answers {mem}, carrying the {', '.join(n.replace('_', ' ') for n in arms[mem])} of "
                        f"the {self.lx.record} the call addresses")
            else:
                raise Unstated(f"the answer {mem!r} where the printed answer is {atype}")
        elif fields and len(fields) == len(objs) and atype in self.pr.ctors and \
                (arm := next((a for a, ns in arms.items() if ns == fields), None)):
            # an answer of several arms whose one arm carries the fields: that arm, carrying the addressed record's
            concl = [f"{acc} out = ({atype}_{camel(arm)} ({self.arm_record(act, arm, fields)}))"]
            env["reads_addressed"] = True
            what = f"the call answers {arm}, carrying the {', '.join(fields)} of the {self.lx.record} the call addresses"
        elif len(fields) == 1 == len(objs) and objs[0]["detail"].get("which") == "addressed" and self.seam_key \
                and not self.call_carries_key(env) and fields[0] in LT.unstored(self.page_text, self.lx) \
                and f"{self.seam}.read_allocated{camel(fields[0])}" in self.pr.names and atype == "string":
            # `An admitted initiate MUST answer the invitation token` (Invitation Operation 14): a field the atom never
            # stores (State 14), the token material the seam allocated for the call, as lower_actions.py answers it
            # (unit `proof: generated checks for Invitation`)
            concl = [f"{acc} out = {self.pr.need(f'{self.seam}.read_allocated{camel(fields[0])}')} {self.read_var}"]
            what = f"the call answers the {fields[0]} the seam allocated for it"
        elif len(fields) == 1 == len(objs) and objs[0]["detail"].get("which") == "addressed" and \
                not self.call_carries_key(env) and \
                atype == self.pr.field_type.get(self.pr.need(f"{self.ns}.{self.addressed}_{lower_camel(self.lx.fields.get(fields[0], ''))}")):
            # the call carries no key, so the record it addresses is the one it records: the answer is that record's field
            # (where a `MUST NOT write` frame's condition holds the call records none: Permissions Operation 3 beside
            # Operation 34, a held pair answering the grant in force; the frame's condition negated)
            hyps = list(hyps) + self.frame_negations(act, env)
            ws = f"{self.pr.need(f'{self.seam}.{lower_camel(act.name)}Outcome_writes')} out"
            rec, w = self.write_ctor("record"), "w"
            concl = [f"(exists {w} : {self.rec_t}, In ({rec} {w}) ({ws}))",
                     f"(forall {w} : {self.rec_t}, In ({rec} {w}) ({ws}) -> {acc} out = {self.fld(fields[0], w)})"]
            what = f"the call answers the {fields[0]} of the {self.lx.record} it writes, and it writes one at least"
        elif len(fields) == 1 == len(objs) and not self.call_carries_key(env) and \
                (arm := self.arm_field(atype, fields[0])):
            # the call carries no key, so the record it addresses is the one it records: the answer's arm carries that
            # record's field
            ctor, armacc = arm
            ws = f"{self.pr.need(f'{self.seam}.{lower_camel(act.name)}Outcome_writes')} out"
            rec, w = self.write_ctor("record"), "w"
            other = " | _ => False" if len(self.pr.ctors[atype]) > 1 else ""
            concl = [f"(exists {w} : {self.rec_t}, In ({rec} {w}) ({ws}))",
                     f"(forall {w} : {self.rec_t}, In ({rec} {w}) ({ws}) -> "
                     f"match {acc} out with {ctor} a => {armacc} a = {self.fld(fields[0], w)}{other} end)"]
            what = (f"the call answers {ctor.rsplit('_', 1)[1]}, carrying the {fields[0]} of the {self.lx.record} it "
                    "writes, and it writes one at least")
        elif len(fields) == 1 == len(objs) and len(self.lx.keys) > 1 and self.call_carries_key(env) and \
                atype == self.pr.field_type.get(self.fld(fields[0], "").strip()):
            # a key of several fields the call carries (Ordering's [Place Item], [Move Item]: `the place of the item's
            # entry`, `the entry's new place`): the field of the record carrying the call's key after the call, the
            # one it writes under that key, or, where it writes none, the one the read holds. A call may write other
            # records too (the run's renumbering), so the answer is read off the one its key names
            ws = f"{self.pr.need(f'{self.seam}.{lower_camel(act.name)}Outcome_writes')} out"
            rec, w = self.write_ctor("record"), "w"
            kw = " /\\ ".join(f"{self.fld(k, w)} = {self.kp(k)}" for k in self.lx.keys)
            ke = " /\\ ".join(f"{self.fld(k, 'e')} = {self.kp(k)}" for k in self.lx.keys)
            concl = [f"((exists {w} : {self.rec_t}, In ({rec} {w}) ({ws}) /\\ {kw} /\\ {acc} out = {self.fld(fields[0], w)}) \\/ "
                     f"((forall {w} : {self.rec_t}, In ({rec} {w}) ({ws}) -> ~ ({kw})) /\\ "
                     f"exists e : {self.rec_t}, In e ({self.records()}) /\\ {ke} /\\ {acc} out = {self.fld(fields[0], 'e')}))"]
            what = (f"the call answers the {fields[0]} of the {self.lx.record} carrying its key after the call: the one it "
                    f"writes under the key, or, writing none, the one the read holds")
        elif len(objs) == 1 and objs[0]["shape"] == "constant" and objs[0]["detail"].get("constant") == "allocated" \
                and atype == "string":
            # `[Mint Actor Id] MUST answer the actor id the host allocated for the call` (Actor Identity Operation 44):
            # the value the host allocates at the seam, into the read (unit `proof: generated checks for Actor Identity`)
            concl = [f"{acc} out = {self.value(objs[0], env)}"]
            what = f"the call answers the {objs[0]['detail']['field']} the host allocated"
        elif objs and len(objs) == len(self.whole_fields(objs)) and self.field_as_member(objs) \
                and set(self.whole_fields(objs)) == set(self.lx.fields) - self.other_fields() \
                and (ctor := next((c for c in self.pr.ctors.get(atype, []) if self.pr.ctor_arg.get(c) == self.rec_t), None)):
            # every field of the record (Actor Identity Operation 49: `the attestation's attestation id, action reference,
            # actor reference, proof AND attestation instant`; the resolver reads `proof` as a member of Term
            # attestation field, whose members are the fields) where an arm carries the record itself: that arm,
            # carrying the record the call addresses (unit `proof: generated checks for Actor Identity`)
            concl = [f"{acc} out = ({ctor} {self.addressed})"]
            env["reads_addressed"] = True
            what = f"the call answers {ctor.rsplit('_', 1)[1].lower()}, carrying the {self.lx.record} the call addresses, every field"
        elif len(objs) == 1 and objs[0]["shape"] == "fields" and (objs[0].get("detail") or {}).get("every") \
                and objs[0]["detail"].get("stored") and objs[0]["detail"].get("which") == "addressed" \
                and objs[0]["detail"].get("record") == self.lx.record and atype == self.rec_t:
            # `[Status Of] MUST answer the notification's stored fields` (Notification Operation 17), where the printed
            # answer is the record itself: the record the call addresses, every field as stored (unit `proof: generated
            # checks for Notification`)
            concl = [f"{acc} out = {self.addressed}"]
            env["reads_addressed"] = True
            what = f"the call answers the {self.lx.record} it addresses, every field as stored"
        elif objs and all(o["shape"] == "field" and (o.get("detail") or {}).get("which") == "addressed" for o in objs):
            if atype != self.rec_t:
                raise Unstated(f"the fields of the {self.lx.record}, where the printed answer is {atype}")
            concl = [f"{self.fld(o['detail']['field'], f'({acc} out)')} = {self.fld(o['detail']['field'], self.addressed)}"
                     for o in objs]
            env["reads_addressed"] = True
            what = f"the answer carries the {', '.join(o['detail']['field'] for o in objs)} of the {self.lx.record} the call addresses"
        elif any((o.get("detail") or {}).get("which") == "that" for o in objs):
            raise Unstated("two readings, true of different code: `that task` is a task the condition finds, or every "
                           "such task; the printed lookup answers the first it finds, so the two differ where the read "
                           "holds two tasks of the set that match")
        elif len(objs) == 1 and objs[0]["shape"] == "member" and (nest := self.nested_arm(atype, objs[0]["detail"].get("member"))):
            # a member inside an arm (Session's `invalid(validation failure)`, whose members not-known, revoked and
            # expired Operation 14 to 17 answer): that arm, carrying the member (unit `proof: generated checks for
            # Session`)
            concl = [f"{acc} out = ({nest[0]} ({nest[1]} tt))"]
            what = f"the call answers {nest[0].rsplit('_', 1)[1].lower()}, carrying {objs[0]['detail']['member']}"
        elif len(objs) == 1 and objs[0]["shape"] == "lookup" and (od1 := objs[0].get("detail") or {}).get("for") \
                and od1.get("record") == self.lx.record and not od1.get("quant") \
                and set(od1.get("filter") or {}) == {"state", "carrying"} \
                and self.lx.members.get(od1["filter"]["state"]) == self.lx.state \
                and (od1["filter"]["carrying"].get("detail") or {}).get("field") in self.lx.fields \
                and (ctor := next((c for c in self.pr.ctors.get(atype, []) if self.pr.ctor_arg.get(c) == self.rec_t), None)):
            # `[Active For] MUST answer the active assignment for the task reference` (Assignment Operation 25): any
            # record the read holds in the member carrying the input as the field is the one answered. The printed
            # lookup answers the first it finds; the two differ only where two such records stand, which the page's
            # own rule forbids (Invariant 1.1), so the statement takes it as owed (unit `proof: generated checks for
            # Assignment`)
            st, cv = od1["filter"]["state"], od1["filter"]["carrying"]
            cf = cv["detail"]["field"]
            env.setdefault("owed", []).append(self.owed_state_unique(st, cf))
            env.setdefault("binders", []).append(f"(o : {self.rec_t})")
            env["any_bound"] = True
            hyps = list(hyps) + [(f"any {st} {self.lx.record} the read holds carrying the {cf} the call carries",
                                  f"In o ({self.records()})"),
                                 ("", f"{self.fld(self.lx.state, 'o')} = ({self.member({'member': st, 'of': self.lx.state})})"),
                                 ("", f"{self.fld(cf, 'o')} = {self.value(cv, env)}")]
            concl = [f"{acc} out = ({ctor} o)"]
            what = f"the call answers {ctor.rsplit('_', 1)[1].lower()}, carrying that {self.lx.record}"
        elif len(objs) == 1 and objs[0]["shape"] == "lookup" and not c0 and not self.lx.key_term \
                and (od1 := objs[0].get("detail") or {}).get("record") == self.lx.record and not od1.get("quant") \
                and not od1.get("filter") and sorted(od1.get("key") or {}) == sorted(self.lx.keys) \
                and all((v.get("detail") or {}).get("input") == k for k, v in od1["key"].items()) \
                and self.call_carries_key(env) \
                and (ctor := next((c for c in self.pr.ctors.get(atype, []) if self.pr.ctor_arg.get(c) == self.rec_t), None)):
            # `[Read Deletion Record] MUST answer the deletion record the destroyed pattern and the destroyed id
            # identify` (Deletion Record Operation 12): where the read holds one carrying the key the call carries, the
            # arm carrying the record the call addresses, bound by the lookup by key (unit `proof: generated checks for
            # Deletion Record`)
            if not bound:
                hyps = list(hyps) + self.bind()
                bound = True
            concl = [f"{acc} out = ({ctor} {self.addressed})"]
            what = f"the call answers {ctor.rsplit('_', 1)[1].lower()}, carrying the {self.lx.record} the call addresses"
        elif len(objs) == 1 and objs[0]["shape"] == "arms" and self.lx.key_term and atype == "string" \
                and sorted((objs[0].get("detail") or {}).get("one of") or []) == sorted(act.answers) and not c0:
            # `[Look Up] MUST answer EXACTLY ONE OF marked, unmarked` (Favorite Operation 13): the printed answer is a
            # string, so the rule says it is one of the arms (unit `proof: generated checks for Favorite`)
            concl = ["(" + " \\/ ".join(f'{acc} out = "{x}"%string' for x in objs[0]["detail"]["one of"]) + ")"]
            what = f"the call answers one of {', '.join(objs[0]['detail']['one of'])}"
        else:
            raise Unstated(f"an answer of {', '.join(o.get('text', '') for o in objs)!r}")
        if env.get("reads_addressed") and not bound and not env.get("any_bound") and not self.guards_of(act) \
                and self.call_carries_key(env) and not (c0 and "exists" in c0):
            # an action that refuses nothing and looks its record up by the key the call carries (Session's
            # [Validate]): the record the call addresses, bound by the lookup (unit `proof: generated checks for
            # Session`)
            hyps = self.bind() + list(hyps)
            bound = True
        if env.get("reads_addressed") and not bound and not env.get("any_bound"):
            raise Unstated("an answer of the addressed record with no lookup by key")
        # `[A] MUST answer <m> ONLY IF <p>` (Permissions Operation 17): where the call answers <m>, <p> holds; and `[A]
        # MUST answer <m> for a <pair> no <record> matches` (Operation 18): where none matches, the call answers <m>.
        # Before, both were printed as an answer to every call, true of no code that answers two ways (unit `proof:
        # generated checks for Permissions`)
        wd = (objs[-1].get("detail") or {}).get("where") or {} if objs else {}
        if er.get("only if") and (kx := self.key_parts_exists(er["only if"])) and not kx[0]:
            # `[Look Up] MUST answer marked ONLY IF a marked favorite EXISTS for the pair` (Favorite Operation 14): where
            # the call answers it, the read holds such a record (unit `proof: generated checks for Favorite`)
            concl = [f"({' /\\ '.join(concl)} -> {self.clause(er['only if'], env)[0]})"]
            what += f", only where a {kx[1]} {self.lx.record} carrying the {self.lx.key_term} the call carries stands"
        elif er.get("only if"):
            pc = er["only if"]
            if "pred" not in pc and "cmp" not in pc:
                raise Unstated("an ONLY IF condition other than one predicate or comparison")
            concl = [f"({' /\\ '.join(concl)} -> {self.clause(pc, env)[0]})"]
            # (one comparison: Session Operation 17, `answer expired ONLY IF the session's status EQUALS active`; unit
            # `proof: generated checks for Session`)
            what += f", only where {pc['pred'].get('text', '')}" if "pred" in pc else \
                f", only where {pc['left'].get('text', '')} {R_CMP.get(pc['cmp'], pc['cmp'])} {pc['right'].get('text', '')}"
            if env.get("reads_addressed") and not bound and not env.get("any_bound") and not self.guards_of(act) \
                    and self.call_carries_key(env):
                hyps = self.bind() + list(hyps)
                bound = True
        elif wd.get("none") and wd.get("matches"):
            lk = {"shape": "lookup", "detail": {**wd["none"], "quant": "none"}}
            pc = {"pred": {"shape": "predicate", "text": f"no {wd['none'].get('record')} matches the {wd['matches']}",
                           "detail": {"predicate": "matches", "negated": False, "left": lk,
                                      "right": {"shape": "derived", "detail": {"term": wd["matches"]}}}}}
            if self.pair_fields(pc["pred"]["detail"], env) is None:
                raise Unstated(f"an answer where no {wd['none'].get('record')} matches the {wd['matches']}, in no pair form")
            hyps.append((f"{er['label']}: {pc['pred']['text']}", self.clause(pc, env)[0]))
        elif wd.get("none") and not wd.get("matches") and (wd["none"].get("record") == self.lx.record) \
                and set(wd["none"].get("filter") or {}) == {"state", "carrying"} and wd["none"].get("for"):
            # `[Active For] MUST answer none for a task reference with no active assignment, a blank one included`
            # (Assignment Operation 26): where the read holds no record of the member carrying the input as the field.
            # Before, the condition was dropped and the rule printed as an answer to every call, true of no code that
            # answers two ways (unit `proof: generated checks for Assignment`)
            filt = wd["none"]["filter"]
            c = {"exists": [{"shape": "lookup", "text": f"no {filt['state']} {self.lx.record}",
                             "detail": {"record": self.lx.record, "filter": {"state": filt["state"]}, "quant": "none"}},
                            filt["carrying"]]}
            if not self.state_exists(c):
                raise Unstated(f"an answer where no {filt['state']} {self.lx.record} carries {filt['carrying'].get('text')!r}")
            hyps.append((f"{er['label']}: no {filt['state']} {self.lx.record} the read holds carries the "
                         f"{(filt['carrying'].get('detail') or {}).get('field')} the call carries", self.clause(c, env)[0]))
        return self.emit(er, act, fn, params, bound, hyps, concl, what, "admitted", env=env)

    def that_answer(self, er: dict, act: R.Action, fn: str, params, env: dict, hyps, bound: bool, objs, acc: str) -> Statement:
        """`IF <X> matches a <record> in the <set> of <Y> THEN [A] MUST answer that <record>'s <field>`: for any record
        the read holds that the condition finds, the answer is its field. The printed lookup answers the first it
        finds; the two differ only where two records of the set match, which the page's own rule forbids (`Two
        <records> in one <owner>'s <set> MUST NOT share a normalized <field>`), so the statement takes that rule as a
        hypothesis owed by the atom's invariants. Where the page has no such rule, the two readings stand and the rule
        is not stated."""
        cs = self.conjuncts(er["cond"]) if er["cond"] else []
        # the `matches` conjunct binds that record; any other conjunct (Task Operation 4's `AND the note is not
        # malformed AND the note the call carries DOES NOT EXCEED the note cap`, since the note) is a hypothesis of
        # its own, as the clause reads it
        mi = next((i for i, c in enumerate(cs) if (((c.get("pred") or {}).get("detail") or {}).get("predicate")
                                                   == "matches")), None)
        d = ((cs[mi].get("pred") or {}).get("detail") or {}) if mi is not None else {}
        rest = [c for i, c in enumerate(cs) if i != mi]
        if d.get("predicate") != "matches" or d.get("negated") or len(objs) != 1 or objs[0]["shape"] != "field":
            raise Unstated("two readings, true of different code: `that task` is a task the condition finds, or every "
                           "such task; the printed lookup answers the first it finds, so the two differ where the read "
                           "holds two tasks of the set that match")
        v = "that"
        parts = self.matches(d, env, bind=v)
        if env.get("match_pair"):
            env.setdefault("owed", []).append(self.owed_pair(*env["match_pair"]))
        else:
            mfield, set_name = env["match_set"]
            env.setdefault("owed", []).append(self.owed_unique(mfield, True, set_name))
        env.setdefault("binders", []).append(f"({v} : {self.rec_t})")
        own = [(f"{er['label']}: {self.cond_text(er)}; that {self.lx.record}: any {self.lx.record} the read holds that "
                "the condition finds" if i == 0 else "", p) for i, p in enumerate(parts)]
        own += [("", self.clause(c, env)[0]) for c in rest]
        f = objs[0]["detail"]["field"]
        accf = self.fld(f, v)
        if self.pr.field_type.get(acc) != self.pr.field_type.get(accf.split(" ")[0]):
            raise Unstated(f"that {self.lx.record}'s {f}, where the printed answer is {self.pr.field_type.get(acc)}")
        concl = [f"{acc} out = {accf}"]
        return self.emit(er, act, fn, params, bound, list(hyps) + own, concl,
                         f"the call answers that {self.lx.record}'s {f}", "admitted", env=env)

    # ---- Deletion Record's paged listing (unit `proof: generated checks for Deletion Record`) ----------------------
    def listing(self, act: R.Action) -> dict | None:
        """The paged listing the page's Terms define (Term matching deletion record, Term window, Term listing key), as
        lower_actions.py reads it (Lowering.listing_of, the one reading of those Terms), where the printed runtime
        compares a record's listing key with the continuation key; None elsewhere."""
        if f"{self.seam}.runtime_listingKeyAfter" not in self.pr.names:
            return None
        import types
        return LA.Lowering.listing_of(types.SimpleNamespace(lx=self.lx), act)

    def listing_match(self, ls: dict, t: str, env: dict) -> str:
        """Term matching <record>, of the record t: of the call's <by>, its <when> in the half-open window (start
        included, end excluded, in the runtime's instant keys and Hydra's lt), and, where the call gives a continuation
        key, its listing key after it (the runtime's listingKeyAfter), as lower_actions.py builds it."""
        key = self.rt("instantKey")
        v = lambda x: self.value({"shape": "input", "text": x, "detail": {"input": x}}, env)  # noqa: E731
        after = v(ls["after"])
        blank = f"isBlank{camel(ls['after'])}"
        blank = self.rt(blank) if f"{self.seam}.runtime_{blank}" in self.pr.names else self.rt("isBlank")
        inst, ident = ls["key"]
        w = self.fld(ls["when"], t)
        return (f"{self.fld(ls['by'], t)} = {v(ls['by'])} /\\ "
                f"hydra.core.lib.ordering.lt ({key} rt ({w})) ({key} rt {v(ls['start'])}) = false /\\ "
                f"hydra.core.lib.ordering.lt ({key} rt ({w})) ({key} rt {v(ls['end'])}) = true /\\ "
                f"({blank} rt {after} = true \\/ {self.rt('listingKeyAfter')} rt {after} ({self.fld(inst, t)}) "
                f"({self.fld(ident, t)}) = true)")

    def listing_before(self, ls: dict, a: str, b: str) -> str:
        """Term listing key's order, strictly: a's instant before b's in the runtime's instant keys, or the same key and
        a's id before b's in code point order (Hydra's lt), as the printed sort orders them."""
        key = self.rt("instantKey")
        inst, ident = ls["key"]
        ka, kb = f"({key} rt ({self.fld(inst, a)}))", f"({key} rt ({self.fld(inst, b)}))"
        return (f"(hydra.core.lib.ordering.lt {ka} {kb} = true \\/ ({ka} = {kb} /\\ "
                f"hydra.core.lib.ordering.lt ({self.fld(ident, a)}) ({self.fld(ident, b)}) = true))")

    def listing_answer(self, er: dict, act: R.Action, fn: str, params, env: dict, hyps, acc: str, ls: dict) -> Statement:
        """`[List Destroyed] MUST answer the matching deletion records with the earliest listing keys, up to the page
        size` (Deletion Record Operation 15): for an admitted call, no more than the page size; no matching record the
        read holds that is not answered comes before one answered in Term listing key's order; and, where fewer than the
        page size are answered, every matching record the read holds is. `[List Destroyed] MUST order the answer by
        destruction instant, then by destroyed id` (Operation 16): no answered record comes before one answered ahead of
        it. That every answered record is a matching one the read holds is Operation 24's (frame_statement)."""
        ans = f"({acc} out)"
        sh = er["shapes"]
        objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
        od = (objs[0].get("detail") or {}) if len(objs) == 1 else {}
        if er["cond"]:
            raise Unstated("a rule of the listing under a condition")
        if objs and objs[0]["shape"] == "order" and od.get("by") == ls["key"] and od.get("ascending"):
            concl = [f"(forall (before after : list {self.rec_t}) (a : {self.rec_t}), {ans} = before ++ a :: after -> "
                     f"Forall (fun b : {self.rec_t} => ~ {self.listing_before(ls, 'b', 'a')}) after)"]
            what = (f"no {self.lx.record} the call answers comes, by {ls['key'][0]} then {ls['key'][1]}, before one it "
                    "answers ahead of it")
        elif objs and objs[0]["shape"] == "lookup" and od.get("term") == f"matching {self.lx.record}" \
                and od.get("earliest by") == "listing key" and od.get("up to") in self.lx.bounds:
            cap = self.value({"shape": "constant", "text": od["up to"], "detail": {"bound": od["up to"]}}, env)
            m = self.listing_match(ls, "m", env)
            concl = [f"(Z.of_nat (List.length {ans}) <= {cap})%Z",
                     f"(forall t : {self.rec_t}, In t {ans} -> forall m : {self.rec_t}, In m ({self.records()}) -> "
                     f"{m} -> ~ In m {ans} -> ~ {self.listing_before(ls, 'm', 't')})",
                     f"((Z.of_nat (List.length {ans}) < {cap})%Z -> forall m : {self.rec_t}, In m ({self.records()}) -> "
                     f"{m} -> In m {ans})"]
            what = (f"no more than the {od['up to']}, none of the matching {self.lx.records} left out before one answered, "
                    f"and every one where fewer than the {od['up to']} are answered")
        else:
            raise Unstated(f"an answer of the listing: {', '.join(o.get('text', '') for o in objs)!r}")
        return self.emit(er, act, fn, params, False, hyps, concl, what, "admitted", env=env)

    def list_answer(self, er: dict, act: R.Action, fn: str, params, env: dict, hyps, acc: str) -> Statement:
        """An answer the printed function gives as a list of the atom's records (Task's Read, Event Log's Read), as
        membership, since the list's order is no rule's here: EVERY <record> of a lookup is among those answered; the
        record a condition names (`a done task carries ...`, any the read holds that does) is; no <records> is the
        empty list, and so is an empty sequence for a <query> matching nothing (the runtime's <query>Matches, false for
        every record the read holds). `IF [A] answers a <record> THEN [A] MUST answer the <record>'s <fields>`: every
        record it answers carries those fields of one the read holds."""
        atype = self.pr.field_type.get(acc, "")
        if (ls := self.listing(act)) and atype == f"(list) ({self.rec_t})":
            return self.listing_answer(er, act, fn, params, env, hyps, acc, ls)
        if atype == "(list) (string)" and self.key:
            return self.key_list_answer(er, act, fn, params, env, hyps, acc)
        if (vt := self.member_list(act)):
            return self.member_list_answer(er, act, fn, params, env, hyps, acc, vt)
        if (vt := self.view_list(act)):
            return self.view_list_answer(er, act, fn, params, env, hyps, acc, vt)
        if (vt := self.matching_list(act)):
            return self.matching_list_answer(er, act, fn, params, env, hyps, acc, vt)
        if atype != f"(list) ({self.rec_t})":
            raise Unstated(f"an answer of {atype}, no list of {self.lx.records}")
        ans = f"({acc} out)"
        sh = er["shapes"]
        objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
        c0 = er["cond"]
        d0 = ((c0.get("pred") or {}).get("detail") or {}) if c0 else {}
        if not c0 and objs and len(self.whole_fields(objs)) == len(objs) and self.field_as_member(objs) \
                and set(self.whole_fields(objs)) == set(self.lx.fields) - self.other_fields():
            # `[Read] MUST answer an attestation's attestation id, action reference, actor reference, proof AND
            # attestation instant` (Actor Identity Operation 28): every record the call answers carries every field of
            # one the read holds (unit `proof: generated checks for Actor Identity`)
            fs = self.whole_fields(objs)
            concl = [f"(forall t : {self.rec_t}, In t {ans} -> exists o : {self.rec_t}, In o ({self.records()}) /\\ "
                     + " /\\ ".join(f"{self.fld(f, 't')} = {self.fld(f, 'o')}" for f in fs) + ")"]
            return self.emit(er, act, fn, params, False, [], concl,
                             f"every {self.lx.record} the call answers carries the {', '.join(fs)} of one the read holds",
                             "every", head="every call", env=env)
        if d0.get("predicate") == "answers":
            fs = []
            for o in objs:
                od = o.get("detail") or {}
                f = od.get("field") if o["shape"] == "field" and od.get("which") == "addressed" else \
                    od.get("input") if o["shape"] == "input" else None
                if f not in self.lx.fields:
                    raise Unstated(f"an answer of {o.get('text')!r}, no field of the {self.lx.record}")
                fs.append(f)
            concl = [f"(forall t : {self.rec_t}, In t {ans} -> exists o : {self.rec_t}, In o ({self.records()}) /\\ "
                     + " /\\ ".join(f"{self.fld(f, 't')} = {self.fld(f, 'o')}" for f in fs) + ")"]
            return self.emit(er, act, fn, params, False, [], concl,
                             f"every {self.lx.record} the call answers carries the {', '.join(fs)} of one the read holds",
                             "every", head="every call", env=env)
        own: list[tuple[str, str]] = []
        for k, c in enumerate(self.conjuncts(c0) if c0 else []):
            d = (c.get("pred") or {}).get("detail") or {}
            why = f"{er['label']}: {self.cond_text(er)}" if k == 0 else ""
            if d.get("predicate") == "exists" and not d.get("negated") and d.get("record") == self.lx.record \
                    and not env.get("this"):
                # `a <record> ... carries ...`: the record the rule answers, any the read holds that does
                env["this"] = "t"
                env.setdefault("binders", []).append(f"(t : {self.rec_t})")
                parts = [f"In t ({self.records()})"] + \
                        [f"{self.fld(f, 't')} = {self.value(v, env)}" for f, v in d["where"].items()]
                if d.get("state"):
                    sf = self.lx.members.get(d["state"])
                    parts.append(f"{self.fld(sf, 't')} = ({self.member({'member': d['state'], 'of': sf})})")
                own += [(why if i == 0 else "", p) for i, p in enumerate(parts)]
            else:
                own.append((why, self.clause(c, env)[0]))
        o0 = objs[0] if len(objs) == 1 else {}
        od = o0.get("detail") or {}
        sts = [o["detail"]["member"] for o in objs[1:] if o["shape"] == "member" and (o.get("detail") or {}).get("of") == self.lx.state]
        if not c0 and len(objs) == 1 and objs[0]["shape"] == "member" and od.get("member") == self.lx.record \
                and objs[0].get("text") == f"EVERY {self.lx.record}":
            # `[Read] MUST answer EVERY attestation` (Actor Identity Operation 27; the resolver reads it as a member of
            # Term attestation field): every record the read holds is among those answered (unit `proof: generated
            # checks for Actor Identity`)
            concl = [f"(forall t : {self.rec_t}, In t ({self.records()}) -> In t {ans})"]
            what = f"every {self.lx.record} the read holds is among the {self.lx.records} the call answers"
        elif not c0 and len(objs) > 2 and objs[0]["shape"] == "member" and objs[0].get("text") == self.lx.record \
                and len(sts) == len(objs) - 1 and f"answer EVERY {self.lx.record}, {' AND '.join(sts)}" in er["text"]:
            # `[Read] MUST answer EVERY grant, active AND revoked` (Permissions Operation 26; unit `proof: generated
            # checks for Permissions`): every record the read holds in one of the states named is among those answered
            sv = " \\/ ".join(f"{self.fld(self.lx.state, 't')} = ({self.member({'member': s, 'of': self.lx.state})})" for s in sts)
            concl = [f"(forall t : {self.rec_t}, In t ({self.records()}) -> ({sv}) -> In t {ans})"]
            what = f"every {self.lx.record} the read holds, {' or '.join(sts)}, is among the {self.lx.records} the call answers"
        elif o0.get("shape") == "lookup" and od.get("record") == self.lx.record and not od.get("quant"):
            filt = od.get("filter") or {}
            if set(filt) - {"state", "carrying", "absent"}:
                raise Unstated(f"an answer of {o0.get('text')!r}")
            parts = [f"In t ({self.records()})"]
            if filt.get("absent"):
                # `... AND carries no removal instant` (Task Operation 28): an optional field the record holds none of
                if filt["absent"] not in self.lx.fields or not self.optional(filt["absent"]):
                    raise Unstated(f"carries no {filt['absent']!r}, no optional field")
                parts.append(f"{self.fld(filt['absent'], 't')} = None")
            if filt.get("state"):
                sf = self.lx.members.get(filt["state"])
                parts.append(f"{self.fld(sf, 't')} = ({self.member({'member': filt['state'], 'of': sf})})")
            if "carrying" in filt:
                cv = filt["carrying"]
                cf = (cv.get("detail") or {}).get("input")
                if cf not in self.lx.fields:
                    raise Unstated(f"an answer of {self.lx.records} carrying {cv.get('text')!r}, no field")
                parts.append(f"{self.fld(cf, 't')} = {self.value(cv, env)}")
            concl = [f"(forall t : {self.rec_t}, " + " -> ".join(parts) + f" -> In t {ans})"]
            what = f"every {o0['text']} the read holds is among the {self.lx.records} the call answers"
        elif o0.get("shape") == "member" and o0.get("text") == f"the {self.lx.record}" and env.get("this"):
            concl = [f"In {env['this']} {ans}"]
            what = f"the {self.lx.record} is among the {self.lx.records} the call answers"
        elif o0.get("shape") == "member" and o0.get("text") == f"no {self.lx.records}":
            concl, what = [f"{ans} = nil"], f"the call answers no {self.lx.records}"
        elif o0.get("shape") == "constant" and od.get("constant") == "empty" and od.get("unmatched"):
            u = lower_camel(od["unmatched"])
            if u not in env["params"]:
                raise Unstated(f"the printed function takes no parameter {u}")
            own.append((f"{er['label']}: the {od['unmatched']} matches no {self.lx.record} the read holds",
                        f"(forall e : {self.rec_t}, In e ({self.records()}) -> {self.rt(u + 'Matches')} rt {u} e = false)"))
            concl, what = [f"{ans} = nil"], "the call answers an empty sequence"
        elif o0.get("shape") == "lookup" and od.get("record") == self.lx.record and od.get("quant") == "every" \
                and set(od.get("filter") or {}) == {"carrying"} and not c0 \
                and ((od["filter"]["carrying"].get("detail") or {}).get("field") in self.lx.fields):
            # `[History For] MUST answer EVERY assignment carrying the task reference, none for a blank one` (Assignment
            # Operation 27): membership both ways; a blank one is answered no record where the read holds none carrying
            # it, which [Assign] refuses to record (Operation 4), and the printed filter compares the value as given
            # (unit `proof: generated checks for Assignment`)
            cv = od["filter"]["carrying"]
            cf = cv["detail"]["field"]
            p_ = f"{self.fld(cf, 't')} = {self.value(cv, env)}"
            concl = [f"(forall t : {self.rec_t}, In t ({self.records()}) -> {p_} -> In t {ans})",
                     f"(forall t : {self.rec_t}, In t {ans} -> In t ({self.records()}) /\\ {p_})"]
            what = (f"the {self.lx.records} answered are those the read holds carrying the {cf} the call carries, every "
                    "one" + (f", a blank one included as any other value" if od.get("included") else ""))
        elif o0.get("shape") == "order" and len(od.get("by") or []) == 1 and od["by"][0] in self.lx.fields \
                and od.get("ascending") and "instant" in od["by"][0] and not c0 \
                and not self.optional(od["by"][0]):
            # `[History For] MUST order the answer by assignment instant, earliest first` (Assignment Operation 28): no
            # record answered before another with an earlier instant, in the runtime's instant keys and Hydra's lt
            # (Execution Contract Logic confinement 10); the tie is Operation 28a's (unit `proof: generated checks for
            # Assignment`)
            key = self.rt("instantKey")
            ia_, ib_ = f"({key} rt ({self.fld(od['by'][0], 'a')}))", f"({key} rt ({self.fld(od['by'][0], 'b')}))"
            tie = next((t for t in self.ties if act.name in [a.name for a in t["acts"]] and any(
                (x.get("detail") or {}).get("tie of") == od["by"][0] and (x.get("detail") or {}).get("by commit")
                for x in t["shapes"])), None)
            if tie:
                # Operation 28 and 28a as the one order: an earlier instant, or the same instant and an earlier place in the
                # read, which the store keeps the order of the recording commits (Execution Contract Read 5's test; Term
                # recording commit). The answer is the records the call's filter keeps, in the read's own order where the
                # instants are one, so the order is strict where the read lists each record once (unit `proof: two more list
                # answers say their order, Permissions' [Read] and Assignment's [History For]`)
                env.setdefault("owed", []).extend([self.owed_ids_once(), self.owed_read_by_commit(tie)])
                lt = "hydra.core.lib.ordering.lt"
                concl = [f"Stdlib.Sorting.Sorted.StronglySorted (fun a b : {self.rec_t} => {lt} {ia_} {ib_} = true \\/ "
                         f"({lt} {ib_} {ia_} = false /\\ exists p m q : list {self.rec_t}, {self.records()} = p ++ a :: m ++ b :: q)) {ans}"]
                what = (f"the {self.lx.records} answered are strictly in order: one with an earlier {od['by'][0]}, or with the "
                        f"same and an earlier place in the read ({tie['label']}: the place is the {tie['shapes'][-1]['detail']['by commit']}'s)")
                self.others = [o for o in self.others if o["label"] != tie["label"]]
                self.also.append(tie["label"])
                er = {**er, "text": f"{er['text']} {tie['label']}: {tie['text']}"}
            else:
                concl = [f"(forall (before rest : list {self.rec_t}) (a : {self.rec_t}), {ans} = before ++ a :: rest -> "
                         f"forall b : {self.rec_t}, In b rest -> hydra.core.lib.ordering.lt {ib_} {ia_} = false)"]
                what = f"no {self.lx.record} answered comes before one with an earlier {od['by'][0]}"
        else:
            raise Unstated(f"an answer of {', '.join(o.get('text', '') for o in objs)!r}")
        return self.emit(er, act, fn, params, False, list(hyps) + own, concl, what, "admitted", env=env)

    def view_list(self, act: R.Action) -> str | None:
        """The seam's own record an action answers a list of, where the runtime decides which records the call's input
        matches (`runtime_<record><Input>Matches`, Credential's [Read]): its type, or None."""
        t = self.pr.field_type.get(f"{self.seam}.{lower_camel(act.name)}Outcome_answer", "")
        m = re.fullmatch(rf"\(list\) \(({re.escape(self.seam)}\.\w+)\)", t)
        if not m or m.group(1) == self.rec_t or len(act.inputs) != 1 or f"{self.seam}.runtime_" \
                f"{lower_camel(self.lx.record)}{camel(act.inputs[0])}Matches" not in self.pr.names:
            return None
        return m.group(1)

    def member_list(self, act: R.Action) -> str | None:
        """The seam's own record an action answers a list of, where the signature answers a member of its own answer
        carrying fields (`answers favorites(item_reference, first_marked_instant)`, Favorite's [List]; Term value sets:
        the List answer), as lower_actions.py builds it: its type, or None (unit `proof: generated checks for
        Favorite`)."""
        t = self.pr.field_type.get(f"{self.seam}.{lower_camel(act.name)}Outcome_answer", "")
        m = re.fullmatch(rf"\(list\) \(({re.escape(self.seam)}\.\w+)\)", t)
        a = re.fullmatch(r"([a-z]+)\(([a-z_, ]+)\)", act.answers[0]) if len(act.answers) == 1 else None
        if not m or not a or not self.lx.key_term \
                or self.lx.members.get(a.group(1)) != f"{act.name} answer" \
                or m.group(1) != f"{self.seam}.{camel(act.name)}{camel(a.group(1))}":
            return None
        return m.group(1)

    def member_list_fields(self, vt: str) -> list[tuple[str, str]]:
        """The member list's record (Favorite's ListFavorites), as the printed seam declares it: each accessor with the
        field of the record it carries, in the printed order (unit `proof: generated checks for Favorite`;
        a function of its own since unit `tooling: the printer reads Favorite's Operation 26 to 28`)."""
        short = vt.split(".")[-1]
        m = re.search(rf"^Record {short} : Type := \w+ \{{\n(.*?)^\}}\.", self.pr.text[f"{self.atom}_seam"], re.M | re.S)
        if not m:
            raise Unstated(f"the printed modules define no record {short}")
        pre = short[:1].lower() + short[1:] + "_"
        by_code = {lower_camel(c): f for f, c in self.lx.fields.items()}
        pairs = []
        for x in re.findall(r"^(\w+) :", m.group(1), re.M):
            f = by_code.get(x[len(pre):])
            if not f:
                raise Unstated(f"{x}: no field of the {self.lx.record}")
            pairs.append((f"{self.seam}.{x}", f))
        return pairs

    def member_list_answer(self, er: dict, act: R.Action, fn: str, params, env: dict, hyps, acc: str, vt: str) -> Statement:
        """`[List] MUST answer EVERY marked favorite carrying the person reference` (Favorite Operation 16): the records
        the read holds in the member carrying the call's input, both ways, each by the fields the answer carries;
        `... a favorite's item reference AND first marked instant` (17): each answered one carries those fields of one
        the read holds; `... an empty list for a person reference no marked favorite carries` (18) and `IF <the input
        is malformed, blank or over the cap> THEN ... an empty list` (24): nil; `... by first marked instant, earliest
        first, then by item reference` (25): no record answered before one earlier by the two, the instant in the
        runtime's instant keys and the string by Hydra's lt (Execution Contract Logic confinement 10). A rule other than
        24 is stated where 24's condition does not hold, as lower_actions.py splits the call there (unit `proof:
        generated checks for Favorite`)."""
        sh = er["shapes"]
        objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
        pairs = self.member_list_fields(vt)
        ans = f"({acc} out)"
        own = list(hyps)
        if not er["cond"]:
            for other in self.answers:
                o1 = next((x for x in other["shapes"][[y["shape"] for y in other["shapes"]].index("effect") + 1:]), {})
                if act.name in [a.name for a in other["acts"]] and other["cond"] and "or" in other["cond"] \
                        and (o1.get("detail") or {}).get("constant") == "empty":
                    own += [(f"not {other['label']}: {self.cond_text(other)}" if k == 0 else "", self.clause(c, env)[1])
                            for k, c in enumerate(self.or_arms(other["cond"], env))]
        od = (objs[0].get("detail") or {}) if len(objs) == 1 else {}
        same = lambda a, t: " /\\ ".join(f"{x} {a} = {self.fld(f, t)}" for x, f in pairs)
        if er["cond"] and "or" in er["cond"] and od.get("constant") == "empty":
            own.append((f"{er['label']}: {self.cond_text(er)}",
                        " \\/ ".join(f"({self.clause(c, env)[0]})" for c in self.or_arms(er["cond"], env))))
            concl, what = [f"{ans} = nil"], "the call answers an empty list"
        elif er["cond"]:
            raise Unstated(f"an answer of {self.lx.records} under {self.cond_text(er)!r}")
        elif objs and objs[0]["shape"] == "lookup" and od.get("quant") == "every" and set(od.get("filter") or {}) == {"state", "carrying"} \
                and self.lx.members.get(od["filter"]["state"]) == self.lx.state \
                and (cf := (od["filter"]["carrying"].get("detail") or {}).get("input")) in self.lx.fields:
            st = od["filter"]["state"]
            p_ = (f"{self.fld(self.lx.state, 't')} = ({self.member({'member': st, 'of': self.lx.state})}) /\\ "
                  f"{self.fld(cf, 't')} = {self.value(od['filter']['carrying'], env)}")
            concl = [f"(forall t : {self.rec_t}, In t ({self.records()}) -> {p_} -> exists a : {vt}, In a {ans} /\\ {same('a', 't')})",
                     f"(forall a : {vt}, In a {ans} -> exists t : {self.rec_t}, In t ({self.records()}) /\\ {p_} /\\ {same('a', 't')})"]
            what = (f"the {self.lx.records} answered are those the read holds in {st} carrying the {cf} the call carries, "
                    f"every one, each by its {' and '.join(f for _, f in pairs)}")
        elif objs and all(o["shape"] == "field" and (o.get("detail") or {}).get("field") in [f for _, f in pairs] for o in objs) \
                and len(objs) == len(pairs):
            concl = [f"(forall a : {vt}, In a {ans} -> exists t : {self.rec_t}, In t ({self.records()}) /\\ {same('a', 't')})"]
            what = f"every {self.lx.record} the call answers carries the {' and the '.join(f for _, f in pairs)} of one the read holds"
        elif od.get("constant") == "empty" and od.get("unmatched") and od.get("state") in self.lx.members:
            u, st = od["unmatched"], od["state"]
            if lower_camel(u) not in env["params"] or u not in self.lx.fields:
                raise Unstated(f"the printed function takes no parameter {lower_camel(u)}")
            own.append((f"{er['label']}: no {st} {self.lx.record} the read holds carries the {u} the call carries",
                        f"~ (exists t : {self.rec_t}, In t ({self.records()}) /\\ "
                        f"{self.fld(self.lx.state, 't')} = ({self.member({'member': st, 'of': self.lx.state})}) /\\ "
                        f"{self.fld(u, 't')} = {lower_camel(u)})"))
            concl, what = [f"{ans} = nil"], "the call answers an empty list"
        elif objs and objs[0]["shape"] == "order" and od.get("ascending") and len(od.get("by") or []) == 2 \
                and all(any(f == b for _, f in pairs) for b in od["by"]) and "instant" in od["by"][0] \
                and "instant" not in od["by"][1]:
            ia = next(a for a, f in pairs if f == od["by"][0])
            ka = next(a for a, f in pairs if f == od["by"][1])
            key = self.rt("instantKey")
            ia_, ib_ = f"({key} rt ({ia} a))", f"({key} rt ({ia} b))"
            concl = [f"(forall (before rest : list {vt}) (a : {vt}), {ans} = before ++ a :: rest -> forall b : {vt}, "
                     f"In b rest -> hydra.core.lib.ordering.lt {ib_} {ia_} = false /\\ "
                     f"({ia_} = {ib_} -> hydra.core.lib.ordering.lt ({ka} b) ({ka} a) = false))"]
            what = (f"no {self.lx.record} answered comes before one with an earlier {od['by'][0]}, or with the same and "
                    f"an {od['by'][1]} before its own")
        else:
            raise Unstated(f"an answer of {', '.join(o.get('text', '') for o in objs)!r}")
        return self.emit(er, act, fn, params, False, own, concl, what, "admitted", env=env)

    def matching_list(self, act: R.Action) -> str | None:
        """The seam's own record an action answers a list of, where the signature answers `the matching <records>`, a
        Term defines `matching <record>` by the call's one input, and the runtime decides which records it matches
        (`runtime_<input>Matches`, Invitation's [Read]): its type, or None (unit `proof: generated checks for
        Invitation`)."""
        t = self.pr.field_type.get(f"{self.seam}.{lower_camel(act.name)}Outcome_answer", "")
        m = re.fullmatch(rf"\(list\) \(({re.escape(self.seam)}\.\w+)\)", t)
        if not m or m.group(1) == self.rec_t or len(act.inputs) != 1 \
                or act.answers != [f"the matching {self.lx.records}"] \
                or not re.match(rf"an? {re.escape(self.lx.record)} the read's {re.escape(act.inputs[0])} matches\b",
                                self.lx.terms.get(f"matching {self.lx.record}", "")) \
                or f"{self.seam}.runtime_{lower_camel(act.inputs[0])}Matches" not in self.pr.names:
            return None
        return m.group(1)

    def effective_value(self, fld: str, var: str) -> str | None:
        """A field never stored, from its Term (`Term effective status: [Expired] where a pending invitation reads
        lapsed, and the stored status otherwise`, Term lapsed a window reading): the member's name where the window
        holds, else the stored state's name, as lower_actions.py's derived_value builds it; None for any other Term."""
        m = re.match(r"\[?([a-z-]+)\]? where an? ([a-z-]+) [a-z]+ reads ([a-z]+), and the stored ([a-z ]+) otherwise",
                     self.lx.terms.get(fld, ""), re.I)
        if not (m and m.group(4) == self.lx.state and (wt := self.window_term(m.group(3))) and wt[0] == m.group(2)
                and not wt[1]):
            return None
        sf = self.lx.state
        typ = self.pr.field_type.get(self.pr.need(f"{self.ns}.{self.addressed}_{lower_camel(self.lx.fields[sf])}"))
        key = self.rt("instantKey")
        now = f"({self.pr.need(self.seam + '.read_now')} {self.read_var})"
        arms = []
        for mem in [x for x, of in self.lx.members.items() if of == sf]:
            ctor = f"{typ}_{camel(mem)}"
            if ctor not in self.pr.ctors.get(typ, []):
                return None
            if mem == wt[0]:
                arms.append(f"{ctor} _ => if hydra.core.lib.ordering.lt ({key} rt {now}) ({key} rt ({self.fld(wt[2], var)})) "
                            f'then "{mem}"%string else "{m.group(1).lower()}"%string')
            else:
                arms.append(f'{ctor} _ => "{mem}"%string')
        return f"(match {self.fld(sf, var)} with " + " | ".join(arms) + " end)"

    def matching_list_answer(self, er: dict, act: R.Action, fn: str, params, env: dict, hyps, acc: str,
                             vt: str) -> Statement:
        """Invitation's [Read], `answers the matching invitations` (Term matching invitation), each the record whole with
        its effective status (unit `proof: generated checks for Invitation`): `[Read] MUST answer the effective status
        PER matching invitation` (Operation 42), every record the read holds that the input matches is answered, with
        the effective status its Term derives; `[Read] MUST carry the <field> on EVERY answered invitation` (Operation
        67), every record answered is one the read holds that the input matches, carrying its <field>; `[Read] MUST
        answer the matching invitations in <instant> order, earliest first, then by <field> ascending` (Operation 66),
        no record answered before another that comes earlier by the two."""
        sh = er["shapes"]
        objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
        verb = sh[[x["shape"] for x in sh].index("effect")]["detail"]["verb"]
        short = vt.split(".")[-1]
        m = re.search(rf"^Record {short} : Type := \w+ \{{\n(.*?)^\}}\.", self.pr.text[f"{self.atom}_seam"], re.M | re.S)
        if not m:
            raise Unstated(f"the printed modules define no record {short}")
        pre = short[:1].lower() + short[1:] + "_"
        by_code = {lower_camel(c): f for f, c in self.lx.fields.items()}
        va = {by_code[a[len(pre):]]: f"{self.seam}.{a}" for a in re.findall(r"^(\w+) :", m.group(1), re.M)
              if a[len(pre):] in by_code}
        inp = lower_camel(act.inputs[0])
        if inp not in env["params"] or self.key not in va or er["cond"]:
            raise Unstated(f"an answer of the matching {self.lx.records} in no form the printer reads")
        mt = f"{self.rt(inp + 'Matches')} rt {inp}"
        ans = f"({acc} out)"
        od = (objs[0].get("detail") or {}) if len(objs) == 1 else {}
        k = va[self.key]
        if verb == "answer" and len(objs) == 1 and objs[0]["shape"] == "field" and od.get("field") in va \
                and R.never_stored(self.lx, od["field"]) and (ev := self.effective_value(od["field"], "t")):
            concl = [f"(forall t : {self.rec_t}, In t ({self.records()}) -> {mt} t = true -> exists a : {vt}, In a {ans} /\\ "
                     f"{k} a = {self.fld(self.key, 't')} /\\ {va[od['field']]} a = {ev})"]
            what = (f"every {self.lx.record} the read holds that the {act.inputs[0]} matches is answered, carrying the "
                    f"{od['field']} its Term derives")
        elif verb == "carry" and len(objs) == 1 and objs[0]["shape"] == "fields" and od.get("each answered") \
                and len(od.get("fields") or []) == 1 and od["fields"][0] in va:
            f = od["fields"][0]
            concl = [f"(forall a : {vt}, In a {ans} -> exists t : {self.rec_t}, In t ({self.records()}) /\\ {mt} t = true /\\ "
                     f"{k} a = {self.fld(self.key, 't')} /\\ {va[f]} a = {self.fld(f, 't')})"]
            what = (f"every {self.lx.record} answered is one the read holds that the {act.inputs[0]} matches, carrying "
                    f"its {f}")
        elif verb == "answer" and len(objs) == 1 and objs[0]["shape"] == "order" and od.get("ascending") \
                and len(od.get("by") or []) == 2 and all(b in va for b in od["by"]) and "instant" in od["by"][0]:
            ia, ka = va[od["by"][0]], va[od["by"][1]]
            key = self.rt("instantKey")
            ia_, ib_ = f"({key} rt ({ia} a))", f"({key} rt ({ia} b))"
            concl = [f"(forall (before rest : list {vt}) (a : {vt}), {ans} = before ++ a :: rest -> forall b : {vt}, "
                     f"In b rest -> hydra.core.lib.ordering.lt {ib_} {ia_} = false /\\ "
                     f"({ia_} = {ib_} -> hydra.core.lib.ordering.lt ({ka} b) ({ka} a) = false))"]
            what = (f"no {self.lx.record} answered comes before one with an earlier {od['by'][0]}, or with the same and "
                    f"{'an' if od['by'][1][:1] in 'aeiou' else 'a'} {od['by'][1]} before its own")
        else:
            raise Unstated(f"an answer of {', '.join(o.get('text', '') for o in objs)!r}")
        return self.emit(er, act, fn, params, False, list(hyps), concl, what, "admitted", env=env)

    def view_list_answer(self, er: dict, act: R.Action, fn: str, params, env: dict, hyps, acc: str, vt: str) -> Statement:
        """An answer the printed function gives as a list of a record of the seam's own, each the atom's record less
        some fields (Credential's [Read], `ReadCredential`, the verifier left out: Operation 53): `[A] MUST answer EVERY
        matching <record>` (Operation 51), every record the read holds that the call's <input> matches (the runtime's
        <record><Input>Matches, as lower_actions.py reads Term filter) among those answered, each field it carries;
        `[A] MUST order the answer by <instant>, earliest first, and ... by <key> ascending` (Operation 69), no record
        answered before another that comes earlier by the two (unit `proof: generated checks for Credential`)."""
        sh = er["shapes"]
        objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
        short = vt.split(".")[-1]
        m = re.search(rf"^Record {short} : Type := \w+ \{{\n(.*?)^\}}\.", self.pr.text[f"{self.atom}_seam"], re.M | re.S)
        if not m:
            raise Unstated(f"the printed modules define no record {short}")
        vacc = [f"{self.seam}.{a}" for a in re.findall(r"^(\w+) :", m.group(1), re.M)]
        pre = short[:1].lower() + short[1:] + "_"
        by_code = {lower_camel(c): f for f, c in self.lx.fields.items()}
        pairs = []
        for a in vacc:
            f = by_code.get(a.split(".")[-1][len(pre):])
            if not f:
                raise Unstated(f"{a}: no field of the {self.lx.record}")
            pairs.append((a, f))
        ans = f"({acc} out)"
        od = (objs[0].get("detail") or {}) if len(objs) == 1 else {}
        if er["cond"]:
            ci = (er["cond"].get("left") or {}).get("detail") or {}
            if ci.get("on field"):
                ft = re.search(rf"^Definition {camel(ci.get('input', ''))} : Type := (\w+)\.$",
                               self.pr.text[f"{self.atom}_seam"], re.M)
                raise Unstated(f"what a {ci.get('input')} names, where the printed {camel(ci.get('input', ''))} is "
                               f"{ft.group(1) if ft else 'a type of the seam'} and the runtime decides what it matches: "
                               "no field of it to compare")
            raise Unstated(f"an answer of {self.lx.records} under {self.cond_text(er)!r}")
        if objs and objs[0]["shape"] == "lookup" and od.get("every") and od.get("matches input") and not od.get("project"):
            inp = lower_camel(od["matches input"])
            if inp not in env["params"]:
                raise Unstated(f"the printed function takes no parameter {inp}")
            mt = self.rt(f"{lower_camel(self.lx.record)}{camel(od['matches input'])}Matches")
            concl = [f"(forall t : {self.rec_t}, In t ({self.records()}) -> {mt} rt {inp} t = true -> exists a : {vt}, "
                     f"In a {ans} /\\ " + " /\\ ".join(f"{a} a = {self.fld(f, 't')}" for a, f in pairs) + ")"]
            what = (f"every {self.lx.record} the read holds that the {od['matches input']} matches is among those the call "
                    f"answers, each field it carries")
        elif objs and objs[0]["shape"] == "lookup" and od.get("project"):
            if not any(f == od["project"] for _, f in pairs):
                raise Unstated(f"the {od['project']} of each {self.lx.record}, where the printed {short} carries no "
                               f"{od['project']}: the build answers {', '.join(f for _, f in pairs)}")
            raise Unstated(f"an answer of the {od['project']}")
        elif od.get("by") and objs[0]["shape"] == "order" and od.get("ascending") and len(od["by"]) == 2 \
                and all(any(f == b for _, f in pairs) for b in od["by"]) and od["by"][1] == self.key \
                and "instant" in od["by"][0]:
            ia = next(a for a, f in pairs if f == od["by"][0])
            ka = next(a for a, f in pairs if f == od["by"][1])
            key = self.rt("instantKey")
            ia_, ib_ = f"({key} rt ({ia} a))", f"({key} rt ({ia} b))"
            concl = [f"(forall (before rest : list {vt}) (a : {vt}), {ans} = before ++ a :: rest -> forall b : {vt}, "
                     f"In b rest -> hydra.core.lib.ordering.lt {ib_} {ia_} = false /\\ "
                     f"({ia_} = {ib_} -> hydra.core.lib.ordering.lt ({ka} b) ({ka} a) = false))"]
            what = (f"no {self.lx.record} answered comes before one with an earlier {od['by'][0]}, or with the same and "
                    f"a {self.key} before its own")
        else:
            raise Unstated(f"an answer of {', '.join(o.get('text', '') for o in objs)!r}")
        return self.emit(er, act, fn, params, False, list(hyps), concl, what, "admitted", env=env)

    def key_list_answer(self, er: dict, act: R.Action, fn: str, params, env: dict, hyps, acc: str) -> Statement:
        """An answer of the keys of the records a take out over a set takes (Task's Delete List Tasks, `answers task
        ids`): `no <key>s` under a condition is the empty list (Operation 59); `the <key> of EVERY <record> the call takes
        out` (Operation 51) is stated as membership both ways, under every other answer rule's condition not holding:
        every record the read holds carrying the value the take out names has its key answered, and every key answered is
        one such record's. Its order is the generated tests' (gen_cases), not this statement's."""
        ans = f"({acc} out)"
        sh = er["shapes"]
        objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
        o0 = objs[0] if len(objs) == 1 else {}
        od = o0.get("detail") or {}
        own: list[tuple[str, str]] = []
        for k, c in enumerate(self.conjuncts(er["cond"]) if er["cond"] else []):
            own.append((f"{er['label']}: {self.cond_text(er)}" if k == 0 else "", self.clause(c, env)[0]))
        if o0.get("shape") == "constant" and od.get("constant") == "empty list" and od.get("of") == self.key:
            concl, what = [f"{ans} = nil"], f"the call answers no {self.key}s"
        elif o0.get("shape") == "constant" and od.get("constant") == "empty" and not od.get("unmatched") \
                and not od.get("of") and er["cond"]:
            # `IF a recipient reference is malformed THEN [Pending For] MUST answer an empty list` (Notification
            # Operation 33), and `[Pending For] MUST read a blank recipient reference as matching nothing` (String 9,
            # String 8 over the cap), which the resolver reads as the same answer under its condition (unit `proof:
            # generated checks for Notification`)
            concl, what = [f"{ans} = nil"], f"the call answers no {self.key}s"
        elif o0.get("shape") == "lookup" and od.get("every") and od.get("project") == self.key \
                and od.get("record") == self.lx.record and not od.get("taken out") \
                and set(od.get("filter") or {}) <= {"state", "carrying"} and od.get("filter"):
            # `[Pending For] MUST answer the notification id of EVERY pending notification carrying the recipient
            # reference` (Notification Operation 19): membership both ways, under every other answer rule's condition
            # not holding, as for the keys a take out answers; their order is Execution Contract Read 5's, no rule of
            # the page (unit `proof: generated checks for Notification`)
            filt = od["filter"]
            parts = []
            if filt.get("state"):
                sf = self.lx.members.get(filt["state"])
                parts.append(f"{self.fld(sf, 't')} = ({self.member({'member': filt['state'], 'of': sf})})")
            if "carrying" in filt:
                cv = filt["carrying"]
                cf = (cv.get("detail") or {}).get("field") or (cv.get("detail") or {}).get("input")
                if cf not in self.lx.fields:
                    raise Unstated(f"an answer of {self.lx.records} carrying {cv.get('text')!r}, no field")
                parts.append(f"{self.fld(cf, 't')} = {self.value(cv, env)}")
            for other in self.answers:
                if other is er or act.name not in [a.name for a in other["acts"]] or not other["cond"]:
                    continue
                for k, c in enumerate(self.conjuncts(other["cond"])):
                    own.append((f"not {other['label']}: {self.cond_text(other)}" if k == 0 else "", self.clause(c, env)[1]))
            kf = lambda v: self.fld(self.key, v)  # noqa: E731
            concl = [f"(forall t : {self.rec_t}, In t ({self.records()}) -> " + " -> ".join(parts) + f" -> In ({kf('t')}) {ans})",
                     f"(forall k : string, In k {ans} -> exists t : {self.rec_t}, In t ({self.records()}) /\\ "
                     + " /\\ ".join(parts) + f" /\\ {kf('t')} = k)"]
            what = (f"the {self.key}s answered are those of every {filt.get('state', '')} {self.lx.record} carrying the "
                    f"{(filt.get('carrying') or {}).get('detail', {}).get('field', '')} the call carries, every one; their "
                    "order is Execution Contract Read 5's").replace("every  ", "every ")
            if "creation instant" in self.lx.fields and not any(
                    x["shape"] == "order" for o_ in self.answers if act.name in [a.name for a in o_["acts"]] for x in o_["shapes"]):
                # the order Execution Contract Read 5 gives a read that names none: each record's creation instant, earliest
                # first (the runtime's instant keys, Hydra's lt), then its id ascending; the answer is the ids of one list of
                # the records, strictly in that order, holding the records the statement names (unit `proof: an answer that is
                # a list says its order, on Pending For alone`). From the rule's tree and the contract's, never the printed code.
                lt, ik = "hydra.core.lib.ordering.lt", self.rt("instantKey")
                kc = lambda v: f"{ik} rt ({self.fld('creation instant', v)})"  # noqa: E731
                before = (f"fun a b : {self.rec_t} => {lt} ({kc('a')}) ({kc('b')}) = true \\/ "
                          f"({lt} ({kc('b')}) ({kc('a')}) = false /\\ {lt} ({kf('a')}) ({kf('b')}) = true)")
                env.setdefault("owed", []).append(self.owed_ids_once())
                concl.append(f"(exists l : list {self.rec_t}, {ans} = List.map (fun o : {self.rec_t} => {kf('o')}) l /\\\n"
                             f"        Stdlib.Sorting.Sorted.StronglySorted ({before}) l /\\\n"
                             f"        forall t : {self.rec_t}, In t l <-> In t ({self.records()}) /\\ " + " /\\ ".join(parts) + ")")
                what += ": the ids of one list of the records, in the order of their creation instants, earliest first, then by id"
        elif o0.get("shape") == "constant" and od.get("constant") == "empty" and od.get("unmatched") in self.lx.fields \
                and f"{self.seam}.runtime_{lower_camel(od['unmatched'])}Matches" not in self.pr.names:
            # `an empty list for a list id whose sequence holds no entry` (Ordering Operation 7): no record the read
            # holds carries the value the call carries, the field itself (no runtime match of a query)
            u = lower_camel(od["unmatched"])
            if u not in env["params"]:
                raise Unstated(f"the printed function takes no parameter {u}")
            own.append((f"{er['label']}: no {self.lx.record} the read holds carries the {od['unmatched']}",
                        f"Forall (fun e : {self.rec_t} => {self.fld(od['unmatched'], 'e')} <> {u}) ({self.records()})"))
            concl, what = [f"{ans} = nil"], "the call answers an empty sequence"
        elif o0.get("shape") == "lookup" and od.get("taken out") and od.get("project") == self.key:
            take = next((e for e in self.effects if act.name in [a.name for a in e["acts"]]
                         and any(x.get("detail", {}).get("verb") == "take out" for x in e["shapes"] if x["shape"] == "effect")), None)
            tl = next((x for x in (take or {}).get("shapes", []) if x["shape"] == "lookup"), None)
            cv = (((tl or {}).get("detail") or {}).get("filter") or {}).get("carrying") or {}
            cf = (cv.get("detail") or {}).get("input")
            if cf not in self.lx.fields:
                raise Unstated("the keys taken out, where no take out over a set names the field it carries")
            for other in self.answers:
                if other is er or act.name not in [a.name for a in other["acts"]] or not other["cond"]:
                    continue
                for k, c in enumerate(self.conjuncts(other["cond"])):
                    own.append((f"not {other['label']}: {self.cond_text(other)}" if k == 0 else "", self.clause(c, env)[1]))
            kf = lambda v: self.fld(self.key, v)  # noqa: E731
            concl = [f"(forall t : {self.rec_t}, In t ({self.records()}) -> {self.fld(cf, 't')} = {self.value(cv, env)} -> "
                     f"In ({kf('t')}) {ans})",
                     f"(forall k : string, In k {ans} -> exists t : {self.rec_t}, In t ({self.records()}) /\\ "
                     f"{self.fld(cf, 't')} = {self.value(cv, env)} /\\ {kf('t')} = k)"]
            what = (f"the {self.key}s answered are those of the {self.lx.records} the call takes out, every one; "
                    "their order is the generated tests'")
        else:
            raise Unstated(f"an answer of {', '.join(o.get('text', '') for o in objs)!r}")
        return self.emit(er, act, fn, params, False, list(hyps) + own, concl, what, "admitted", env=env)

    def frame_statement(self, er: dict, act: R.Action) -> Statement:
        fn, params = self.function(act)
        env: dict = {"params": {n for n, _ in params}, "types": dict(params)}
        if not any(self.absence(g.cond, env) or self.or_absence(g.cond, env) is not None or self.carries_no_key(g.cond)
                   for g in self.guards_of(act)):
            env["bind_this"] = True   # no lookup by key: a record a condition names is any the rule speaks of
        hyps: list[tuple[str, str]] = []
        if er["cond"]:
            for k, c in enumerate(self.conjuncts(er["cond"])):
                hyps.append((f"{er['label']}: {self.cond_text(er)}" if k == 0 else "", self.clause(c, env)[0]))
        sh = er["shapes"]
        i = [x["shape"] for x in sh].index("effect")
        verb, objs = sh[i]["detail"]["verb"], sh[i + 1:]
        ws = f"{self.pr.need(f'{self.seam}.{lower_camel(act.name)}Outcome_writes')} out"
        bound = False
        shape = "every"
        if verb == "write" and not objs:
            concl, what = [f"{ws} = nil"], "the call writes nothing"
        elif verb == "answer" and len(objs) == 1 and (ls := self.listing(act)) \
                and (objs[0].get("detail") or {}).get("not") == f"matching {self.lx.record}" and not er["cond"]:
            # `[List Destroyed] MUST NOT answer a deletion record that is not a matching deletion record` (Deletion
            # Record Operation 24): every record the call answers is one the read holds, and a matching one (unit
            # `proof: generated checks for Deletion Record`)
            acc = self.pr.need(f"{self.seam}.{lower_camel(act.name)}Outcome_answer")
            concl = [f"(forall t : {self.rec_t}, In t ({acc} out) -> In t ({self.records()}) /\\ "
                     f"{self.listing_match(ls, 't', env)})"]
            what = f"every {self.lx.record} the call answers is a matching one the read holds"
        elif verb == "record" and len(objs) == 1 and objs[0]["shape"] == "fields" \
                and (objs[0].get("detail") or {}).get("every") and objs[0]["detail"].get("any") \
                and objs[0]["detail"].get("record") == self.lx.record:
            # `[Verify] MUST NOT record a field` (Credential Operation 26, 54): the call writes nothing (unit `proof:
            # generated checks for Credential`)
            concl, what = [f"{ws} = nil"], "the call writes nothing"
        elif verb == "answer" and len(objs) == 1 and objs[0]["shape"] == "member" \
                and objs[0]["detail"].get("member") in self.refusals(act):
            mem = objs[0]["detail"]["member"]
            rej = self.pr.need(f"{self.seam}.{camel(act.name)}Rejection_{camel(mem)}")
            concl, what, shape = [f"r <> ({rej} tt)"], f"the call is not refused {mem}", "refusal"
            self.empty_laws(act, mem, er["cond"], env)
        elif verb == "answer" and len(objs) == 1 and objs[0]["shape"] == "member" \
                and objs[0].get("text") == f"the {self.lx.record}" and env.get("this"):
            # `... a <record>'s ... THEN [A] MUST NOT answer the <record>`: that record is among none the call answers
            acc = self.pr.need(f"{self.seam}.{lower_camel(act.name)}Outcome_answer")
            if self.pr.field_type.get(acc) != f"(list) ({self.rec_t})":
                raise Unstated(f"MUST NOT answer the {self.lx.record}, where the printed answer is {self.pr.field_type.get(acc)}")
            concl, what = [f"~ In {env['this']} ({acc} out)"], f"the call does not answer the {self.lx.record}"
        elif verb == "answer" and len(objs) == 1 and objs[0]["shape"] == "field" \
                and (objs[0].get("detail") or {}).get("which") == "a" and objs[0]["detail"].get("states") \
                and objs[0]["detail"].get("field") == self.key \
                and self.pr.field_type.get(f"{self.seam}.{lower_camel(act.name)}Outcome_answer") == "(list) (string)":
            # `[Pending For] MUST NOT answer a terminal notification's notification id` (Notification Operation 20): no
            # record the read holds in one of the states has its key answered. The printed list is of the keys of the
            # records it keeps; the two readings differ only where two records carry one key, which the page's own rule
            # forbids, so the statement takes that rule as owed by the atom's invariants (unit `proof: generated checks
            # for Notification`)
            acc = f"{self.seam}.{lower_camel(act.name)}Outcome_answer"
            env.setdefault("owed", []).append(self.owed_unique(self.key, False, None))
            sts = objs[0]["detail"]["states"]
            sv = " \\/ ".join(f"{self.fld(self.lx.state, 't')} = ({self.member({'member': x, 'of': self.lx.state})})"
                                for x in sts)
            concl = [f"(forall t : {self.rec_t}, In t ({self.records()}) -> ({sv}) -> "
                     f"~ In ({self.fld(self.key, 't')}) ({acc} out))"]
            what = f"no {' or '.join(sts)} {self.lx.record}'s {self.key} is among those the call answers"
        elif verb in ("accept", "take", "supply") and len(objs) == 1 and objs[0]["shape"] == "field" \
                and (objs[0].get("detail") or {}).get("which") == "new" and objs[0]["detail"].get("from") \
                and lower_camel(objs[0]["detail"].get("field", "")) not in env["params"]:
            # `[Make List] MUST NOT take a list id from the business caller` (List Identity 3), `[Create] MUST NOT accept
            # a notification id from the business caller` (Notification Identity 4), `[Record Destruction] MUST NOT
            # accept a caller-supplied destruction instant` (Deletion Record Clock dependence 2): the caller form (unit
            # `lane: a frame form for "an action takes no <field> from its caller"`)
            return self.caller_statement(er, act, fn, params, objs[0]["detail"]["field"], verb)
        elif len(objs) == 1 and objs[0]["shape"] == "derived" \
                and "the atom keeps none" in self.lx.terms.get((objs[0].get("detail") or {}).get("term", ""), ""):
            # `[Expire] MUST NOT require a delivery attempt` (Notification Operation 13; Term delivery outcome: the
            # atom keeps none)
            raise Unstated(f"no field holds {objs[0].get('text')} (Term {objs[0]['detail']['term']}: the atom keeps "
                           "none), so no printed code can require one: kept by construction")
        elif verb == "write" and len(objs) == 1 and objs[0]["shape"] == "lookup" \
                and (objs[0].get("detail") or {}).get("every") and objs[0]["detail"].get("record") == self.lx.record \
                and (mem := (objs[0]["detail"].get("except") or {}).get("stood in")) and (sw := self.sweep_set(act, mem, env)):
            # `[Revoke List Invitations] MUST NOT write an invitation other than one Operation 53 stands in revoked`
            # (Invitation Operation 56): every record the call writes is one the read holds in the set the stand rule
            # names, under its key (unit `proof: generated checks for Invitation`)
            rec, w = self.write_ctor("record"), "w"
            concl = [f"(forall {w} : {self.rec_t}, In ({rec} {w}) ({ws}) -> exists r : {self.rec_t}, In r ({self.records()}) /\\ "
                     f"{self.fld(self.key, 'r')} = {self.fld(self.key, w)} /\\ {sw('r')})"]
            what = (f"every {self.lx.record} the call writes is one the read holds that the call stands in {mem}, under its "
                    f"{self.key}")
        elif verb == "record" and len(objs) == 1 and objs[0]["shape"] == "fields" and (objs[0].get("detail") or {}).get("except") \
                and all(f in self.lx.fields for f in objs[0]["detail"].get("fields") or []) and objs[0]["detail"].get("fields") \
                and self.sweep_set(act, None, env):
            # `[Revoke List Invitations] MUST NOT record a resolution field but revocation instant` (Invitation
            # Operation 55): every record the call writes carries each of those fields as the record of its key the
            # read holds (unit `proof: generated checks for Invitation`)
            fs = objs[0]["detail"]["fields"]
            rec, w = self.write_ctor("record"), "w"
            concl = [f"(forall {w} : {self.rec_t}, In ({rec} {w}) ({ws}) -> exists r : {self.rec_t}, In r ({self.records()}) /\\ "
                     f"{self.fld(self.key, 'r')} = {self.fld(self.key, w)} /\\ "
                     + " /\\ ".join(f"{self.fld(f, w)} = {self.fld(f, 'r')}" for f in fs) + ")"]
            what = (f"every {self.lx.record} the call writes carries the {', '.join(fs)} the {self.lx.record} of its "
                    f"{self.key} had")
        elif verb == "refuse" and len(objs) == 1 and objs[0]["shape"] == "input" and not act.refuses \
                and lower_camel((objs[0].get("detail") or {}).get("input", "")) in env["params"] \
                and self.pr.field_type.get(f"{self.seam}.{lower_camel(act.name)}Outcome_answer"):
            # `[Read] MUST NOT refuse a filter` (Invitation Operation 44): the refuses line is empty, and the call answers
            # its right side whatever it carries (unit `proof: generated checks for Invitation`)
            concl, what, shape = ["True"], f"the call answers, whatever {objs[0].get('text')} it carries", "answers"
        elif verb == "stamp" and len(objs) == 1 and objs[0]["shape"] == "field":
            f0 = objs[0]["detail"]["field"]
            # the record the call addresses is the one the field is read from
            if not any(self.absence(g.cond, env) or self.or_absence(g.cond, env) is not None for g in self.guards_of(act)):
                raise Unstated("a field kept on the addressed record, with no lookup by key")
            hyps = self.bind() + hyps
            bound = True
            rec, w = self.write_ctor("record"), "w"
            concl = [f"(forall {w} : {self.rec_t}, In ({rec} {w}) ({ws}) -> {self.fld(f0, w)} = {self.fld(f0, self.addressed)})"]
            what = f"every {self.lx.record} the call writes keeps the {f0} the {self.lx.record} had"
        elif verb == "answer" and len(objs) == 1 and objs[0]["shape"] == "lookup" and (vt := self.member_list(act)) \
                and (objs[0].get("detail") or {}).get("record") == self.lx.record and not objs[0]["detail"].get("quant") \
                and ((fl := objs[0]["detail"].get("filter") or {}) and set(fl) == {"state"}
                     and self.lx.members.get(fl["state"]) == self.lx.state
                     or set(fl) == {"carrying"} and fl["carrying"].get("shape") == "input"
                     and fl["carrying"].get("text") == f"another {(fl['carrying'].get('detail') or {}).get('input')}"
                     and fl["carrying"]["detail"]["input"] in self.lx.fields
                     and lower_camel(fl["carrying"]["detail"]["input"]) in env["params"]):
            # `[List] MUST NOT answer an unmarked favorite` (Favorite Operation 27) and `... a favorite carrying another
            # person reference` (28): the answer carries no record of its own, only fields of one (ListFavorites), so
            # every one answered is, by those fields, one the read holds not standing in the member, or carrying the
            # input the call carries (unit `tooling: the printer reads Favorite's Operation 26 to 28`)
            acc = self.pr.need(f"{self.seam}.{lower_camel(act.name)}Outcome_answer")
            pairs = self.member_list_fields(vt)
            same = " /\\ ".join(f"{x} a = {self.fld(f, 't')}" for x, f in pairs)
            if "state" in fl:
                p_ = f"{self.fld(self.lx.state, 't')} <> ({self.member({'member': fl['state'], 'of': self.lx.state})})"
                what = f"every {self.lx.record} answered is, by its fields, one the read holds not standing in {fl['state']}"
            else:
                cf = fl["carrying"]["detail"]["input"]
                p_ = f"{self.fld(cf, 't')} = {self.value(fl['carrying'], env)}"
                what = f"every {self.lx.record} answered is, by its fields, one the read holds carrying the {cf} the call carries"
            concl = [f"(forall a : {vt}, In a ({acc} out) -> exists t : {self.rec_t}, In t ({self.records()}) /\\ {p_} /\\ "
                     f"{same})"]
        else:
            raise Unstated(f"MUST NOT {verb} {', '.join(o.get('text', '') for o in objs)}".strip())
        if env.get("reads_addressed") and not bound:
            hyps = self.bind() + hyps
            bound = True
        # a frame over every call needs no law for the window the call takes: where the call carries a malformed one the
        # code answers before any other test, and otherwise it tests the window it takes, as the statement reads it
        env["laws"] = [x for x in env.get("laws", []) if x[0] != "blank_not_malformed"]
        return self.emit(er, act, fn, params, bound, hyps, concl, what, shape, head="every call", env=env)

    def caller_statement(self, er: dict, act: R.Action, fn: str, params, f0: str, verb: str) -> Statement:
        """`[A] MUST NOT take a <field> from the business caller` (and `accept`, `accept a caller-supplied <field>`, and
        `The business caller MUST NOT supply <field> [to [A]]`): the
        call takes no <field> from its caller where the <field> every record it writes carries is the same whatever the
        caller carries. Two calls on one runtime and one read, each carrying any inputs, that both answer their right
        side: every record the one writes carries the <field> every record the other writes carries (unit `lane: a frame
        form for "an action takes no <field> from its caller"`). Nothing is said of how many records each writes: Task's
        [Add] of a duplicate active description writes none. The runtime and the read are the host's, never the caller's (Term business
        caller: never the source of an injected value). The record is the one the <field> is a field of: the atom's own,
        or a record the page keeps beside it (Actor Identity's actor, whose actor id [Mint Actor Id] writes; unit `lane:
        Actor Identity's Identity 12 stated, Mint Actor Id writing an actor row`). A function that takes no input from
        its caller is stated the same way, its two calls being one: every record it writes carries one <field>, which the
        runtime and the read alone decide. A function that writes no such record gives the statement nothing to say: it
        is reported, kept by the signature."""
        if er["cond"]:
            raise Unstated(f"MUST NOT {verb} a {f0} under a condition")
        owner = next((o for o, (_, fs) in LT.other_records(self.lx).items() if f0 in fs), None)
        if owner:
            rec, record = self.write_ctor(owner), owner.lower()
            acc = self.pr.need(f"{self.ns}.{lower_camel(owner)}_{lower_camel(self.lx.fields[f0])}")
            fld = lambda v: f"{acc} {v}"  # noqa: E731
        else:
            rec, record, fld = self.write_ctor("record"), self.lx.record, lambda v: self.fld(f0, v)
        body = re.search(rf"^Definition {re.escape(fn)} :.*?\.$", self.pr.text[f"{self.atom}_service"], re.M | re.S)
        if not body or rec.rsplit(".", 1)[-1] not in body.group(0):
            raise Unstated(f"the printed {fn} writes no {record}: kept by its signature, which no statement states")
        caller = [(n, t) for n, t in params[2:]]
        ws = self.pr.need(f"{self.seam}.{lower_camel(act.name)}Outcome_writes")
        binders = " ".join([f"({n} : {t})" for n, t in params] + [f"({n}' : {t})" for n, t in caller])
        call = " ".join(n for n, _ in params)
        call2 = " ".join(["rt", self.read_var] + [f"{n}'" for n, _ in caller])
        name = re.sub(r"\W+", "_", er["label"].lower())
        what = (f"every {record} the two calls write carries one {f0}, whatever each carries" if caller else
                f"every {record} the call writes carries one {f0}, which the runtime and the read decide")
        lines = [f"(* {er['label']}: {er['text']} *)", f"Definition {name} : Prop :=", f"  forall {binders},",
                 "    (* two calls on one read, each carrying any inputs *)" if caller else
                 "    (* two calls on one read; the call carries no input, so the two are one *)",
                 f"    match {self.fnref(fn)} {call}, {self.fnref(fn)} {call2} with",
                 f"    | inr out, inr out' => (* {er['label']}: {what} *)",
                 f"        forall w w' : {self.write_t()}, In w ({ws} out) -> In w' ({ws} out') ->",
                 f"        match w, w' with {rec} r, {rec} r' => {fld('r')} = {fld("r'")} | _, _ => True end",
                 "    | _, _ => True", "    end."]
        return Statement(er["label"], name, "\n".join(lines), act.name, "caller", [], [], [])

    def journal_carry(self, r: dict) -> bool:
        """`A <record> events record an admitted [A], ... appends MUST carry the action AND the <record> as the call
        leaves the <record>` (Invitation Operation 68, Assignment Operation 72): every record an action's call appends holds
        the action's name and a record the call writes. The rule was read only where one of the actions it names stands a
        set of records in a member (Invitation's [Revoke List Invitations], the one page then resolved whole); Assignment's
        Operation 72 is resolved whole and names no such action, and was stated by no form (unit `proof: a take out names
        the record it takes, and Due Date closes whole`). Where the rule names an action the printed service has no function
        for, that action is skipped, and the rule stands if one has."""
        sh = r["shapes"]
        objs = sh[[x["shape"] for x in sh].index("effect") + 1:]
        e = sh[[x["shape"] for x in sh].index("effect")]["detail"]
        if not (e.get("verb") == "carry" and e.get("modal") == "Must" and bool(e.get("record type")) and not r.get("cond")
                and len(objs) == 2 and (objs[0].get("detail") or {}).get("constant") == "action name"
                and objs[1]["shape"] == "lookup" and (objs[1].get("detail") or {}).get("which") == "left"):
            return False
        for a in r["acts"]:
            try:
                params = {n for n, _ in self.pr.params(lower_camel(a.name))}
            except Unstated:
                continue      # an action the printed service defines no function for (Task's [Move], printed before it)
            return True
        return False

    def sweep_set(self, act: R.Action, mem: str | None, env: dict):
        """The set a change over a set stands in a member (`[A] MUST stand in <member> EVERY <state> <record> that
        carries the <input> AND reads <window>`, Invitation Operation 53): a function from a record's name to what it
        is to be in the set, or None where the action has no such rule (unit `proof: generated checks for
        Invitation`)."""
        for e in self.effects:
            if act.name not in [a.name for a in e["acts"]] or e.get("cond"):
                continue
            sh = e["shapes"]
            if not (len(sh) == 3 and sh[0]["shape"] == "effect" and sh[0]["detail"].get("verb") == "stand"
                    and sh[1]["shape"] == "lookup" and sh[2]["shape"] == "member"):
                continue
            d = sh[1].get("detail") or {}
            f = d.get("filter") or {}
            carry = f.get("carrying") or {}
            cd = carry.get("detail") or {}
            if d.get("quant") != "every" or f.get("state") not in self.lx.members or (mem and sh[2]["detail"]["member"] != mem) \
                    or cd.get("field") not in self.lx.fields or lower_camel(cd.get("input", "")) not in env["params"]:
                continue
            wt = self.window_term(f["window"]) if f.get("window") else None
            if f.get("window") and not wt:
                continue
            st = f["state"]
            sf = self.lx.members[st]

            def inset(r: str, st=st, sf=sf, cd=cd, wt=wt) -> str:
                parts = [f"{self.fld(cd['field'], r)} = {lower_camel(cd['input'])}"]
                if not (wt and wt[0] == st):      # the window's own reading names the state (Term live: a pending one)
                    parts.append(f"{self.fld(sf, r)} = ({self.member({'member': st, 'of': sf})})")
                if wt:
                    parts.append(self.window(wt, r))
                return " /\\ ".join(parts)
            return inset
        return None

    def empty_laws(self, act: R.Action, mem: str, cond: dict | None, env: dict) -> None:
        """`IF <input> is empty THEN [A] MUST NOT answer <refusal>`, the input a sequence of bytes: the printed code
        answers the refusal by other tests of the input (omitted, malformed, over a bound), which nothing in the seam
        ties to an empty sequence but the host. One law for each such test the refusal's rules make, taken where the
        page carries the rule it cites (Event Log's Operation 6; the report of 2026-12-02 proved it false without)."""
        d = ((cond or {}).get("pred") or {}).get("detail") or {}
        if d.get("predicate") != "empty" or d.get("negated") or not self.bytes_input(d.get("of", {})):
            return
        inp = d["of"]["detail"]["input"]
        empty = "empty or not" in self.lx.terms.get(inp, "")
        bl = f"({self.rt('byteLength')} rt)"
        for g in self.guards_of(act):
            if g.member != mem:
                continue
            for c in g.cond.get("or") or self.conjuncts(g.cond):
                pd = (c.get("pred") or {}).get("detail") or {}
                if pd.get("predicate") in ("omitted", "malformed") and self.bytes_input(pd.get("of", {})) \
                        and pd["of"]["detail"]["input"] == inp:
                    om = pd["predicate"] == "omitted"
                    self.law("empty_bytes_not_omitted" if om else "empty_bytes_well_formed",
                             f"{bl} ({self.rt('isOmittedBytes' if om else 'isMalformedBytes')} rt)",
                             empty and self.cites_shared(pd["predicate"]), env, inp)
                elif c.get("cmp") == "Exceeds" and self.bytes_input(c["left"]) and c["left"]["detail"]["input"] == inp \
                        and (c["right"].get("detail") or {}).get("bound"):
                    b = c["right"]["detail"]["bound"]
                    self.law("cap_whole", f"({self.rt(lower_camel(b))} rt)", "no less than 0" in self.lx.terms.get(b, ""), env, b)

    def run_form(self, rules: list[dict], build) -> tuple[list[Statement], list[dict]]:
        out, unstated = [], []
        for er in rules:
            try:
                out.append(build(er, er["acts"][0]))
            except Unstated as e:
                unstated.append({"label": er["label"], "why": e.why})
        if build == self.answer_statement:
            # what a read answers, as the invariants say it (unit `proof: Event Log's [Read] says which events it
            # answers, and in what order`): stated of the read, with the answers
            taken, unread = self.read_rules()
            unstated += unread
            if taken:
                try:
                    out.append(self.read_statement(taken))
                except Unstated as e:
                    unstated += [{"label": lab, "why": e.why} for lab, _, _ in taken]
        return out, unstated

    def run_effects(self) -> tuple[list[Statement], list[dict]]:
        out, unstated = [], []
        for er in self.effects:
            for act in er["acts"]:
                lab = er["label"] + ("" if len(er["acts"]) == 1 else f" [{act.name}]")
                try:
                    out.append(self.effect_statement(er, act))
                except Unstated as e:
                    unstated.append({"label": lab, "why": e.why})
        if self.any_build:
            for act in self.lx.actions.values():
                if any(act.name in [a.name for a in er["acts"]] and er["shapes"][[x["shape"] for x in er["shapes"]].index("effect")]
                       ["detail"].get("verb") in ("stand", "give", "stamp", "replace", "record") for er in self.effects):
                    try:
                        out.append(self.input_4_statement(act))
                    except Unstated as e:
                        unstated.append({"label": f"Execution Contract Input 4 [{act.name}]", "why": e.why})
            # Execution Contract Read 8 (unit `shapes: an action changes only what its rules name`): the contract's own rule,
            # stated for each action whose rules name a write, over any build
            for act in self.lx.actions.values():
                try:
                    st = self.read_8_statement(act)
                except Unstated as e:
                    unstated.append({"label": f"Execution Contract Read 8 [{act.name}]", "why": e.why})
                    continue
                if st:
                    out.append(st)
                try:
                    fs = self.fields_statement(act)
                except Unstated as e:
                    unstated.append({"label": f"Execution Contract Read 8, the fields [{act.name}]", "why": e.why})
                    continue
                if fs:
                    out.append(fs)
        return out, unstated

    def write_kinds(self, act: R.Action) -> list[str]:
        """The writes the rules of an action name, by kind (record, takeOut, append, erase), in the page's order: the verb of each
        effect rule that reaches the action."""
        kinds: list[str] = []
        for er in self.effects:
            if act.name not in [a.name for a in er["acts"]]:
                continue
            verb = next((x["detail"].get("verb") for x in er["shapes"] if x["shape"] == "effect"), None)
            kind = EFFECT_VERBS.get(verb or "")
            if kind and kind not in kinds:
                kinds.append(kind)
        return kinds

    def named_fields(self, act: R.Action) -> set[str]:
        """The fields a rule of the action sets, read from the rules' trees and never from the printed function: the
        field an effect rule stamps, gives, sets or records on the record the call addresses (`field`, `member ... sets`),
        and each input the contract's Input 4 has the call record as the field of its name, for an action that records.
        A field a rule only mentions is not named: `leave the assignment's task reference with no active assignment`
        (Assignment Operation 12) and `record ... for the old assignment's task reference` (Operation 19) set none, and a
        field of the new record (`role new`) is no field of the addressed one. Where a rule's words are a Term over
        several fields (Notification's `terminal stamp`), the field the rule's `per action` row gives this action is the
        one named; where they are the name of no field and stand for none, the printer stops and names the rule (unit
        `proof: no printed statement is false of the printed code, and four open actions close`, step 2 and 7)."""
        named: set[str] = set()
        for er in self.effects:
            if act.name not in [a.name for a in er["acts"]]:
                continue
            verb = next((((s.get("detail") or {}).get("verb")) for s in er["shapes"] if s["shape"] == "effect"), None)
            for sh in er["shapes"]:
                d = sh.get("detail") or {}
                if sh["shape"] == "field" and d.get("field"):
                    f = (d.get("per action") or {}).get(act.name, d["field"])
                    if verb == "leave" or d.get("role") == "new" or (verb == "record" and d.get("role") == "old"):
                        continue
                    if f not in self.lx.fields:
                        raise Unstated(f"{er['label']}: '{f}' is the name of no field of the {self.lx.record}, and "
                                       f"the rule gives none for [{act.name}]")
                    named.add(f)
                if sh["shape"] == "member" and d.get("sets"):
                    named.add(d["sets"])
        if "record" in self.write_kinds(act):
            named |= {i for i in act.inputs if i in self.lx.fields and i not in act.optional}
        return named

    def fields_statement(self, act: R.Action) -> Statement | None:
        """Execution Contract Read 8, the fields half (unit `proof: the statements of four more atoms hold any build`, step 3):
        where a record an admitted call writes carries the key of the record the call addresses, each field no rule of the
        action names keeps the addressed record's value. None where the action addresses no record by the key the call
        carries, writes none, or has every field named."""
        if "record" not in self.write_kinds(act):
            return None
        fn, params = self.function(act)
        if len(self.lx.keys) != 1 or self.kp(self.key) not in [n for n, _ in params] and not self.lookup:
            return None
        named = self.named_fields(act)
        keep = [f for f in self.lx.fields if f not in named and f != self.key]
        if not keep:
            return None
        out_t = self.pr.need(f"{self.seam}.{camel(act.name)}Outcome")
        ws = self.pr.need(f"{self.seam}.{lower_camel(act.name)}Outcome_writes")
        rec = self.write_ctor("record")
        binders = " ".join(f"({n} : {t})" for n, t in params)
        call = " ".join(n for n, _ in params)
        a = self.addressed
        name = "execution_contract_read_8_fields_" + re.sub(r"\W+", "_", act.name.lower())
        lines = [f"(* Execution Contract Read 8, the fields, for [{act.name}]: a record the call writes under the key of the record it "
                 f"addresses keeps that record's value of each field no rule of the action names ({', '.join(sorted(named)) or 'none'} named). *)",
                 f"Definition {name} : Prop :=",
                 f"  forall {binders} (before after : list {self.rec_t}) ({a} : {self.rec_t}) (out : {out_t}),"]
        # a call that also makes a new record: the key the host supplies for it is none the read holds (Assignment Capability
        # requirement 5), or the new record could stand under the addressed one's key and keep none of its values
        hyps = self.bind() + ([self.fresh_hyp()] if self.handoff_action(act) else [])
        lines += [f"    {h} ->" if not why else f"    (* {why} *)\n    {h} ->" for why, h in hyps]
        lines += [f"    {self.fnref(fn)} {call} = inr out ->",
                  f"    forall w : {self.rec_t}, In ({rec} w) ({ws} out) -> {self.fld(self.key, 'w')} = {self.fld(self.key, a)} ->",
                  "      " + " /\\ ".join(f"{self.fld(f, 'w')} = {self.fld(f, a)}" for f in keep) + "."]
        return Statement(f"Execution Contract Read 8, the fields [{act.name}]", name, "\n".join(lines), act.name, "frame", [], [], [])

    def read_8_statement(self, act: R.Action) -> Statement | None:
        """Execution Contract Read 8, stated for an action whose rules name a write: every write an answered call makes is
        one of the kinds a rule of the action names (a record, the take out of the key the call carries). None where no rule of
        the action names a write: its Operation `MUST NOT write` says it, and the contract adds nothing to it."""
        kinds = self.write_kinds(act)
        if not kinds:
            return None
        fn, params = self.function(act)
        out_t = self.pr.need(f"{self.seam}.{camel(act.name)}Outcome")
        ws = self.pr.need(f"{self.seam}.{lower_camel(act.name)}Outcome_writes")
        if kinds == ["takeOut"] and self.pr.ctor_arg.get(self.write_ctor("takeOut")) == self.rec_t \
                and self.call_carries_key({"params": {n for n, _ in params}}):
            return self.take_out_frame(act, fn, params, out_t, ws)
        named = []
        for k in kinds:
            ctor = self.write_ctor(k)
            arg = self.pr.ctor_arg.get(ctor)
            if k in ("record", "takeOut") and arg == self.rec_t:
                named.append(f"(exists r : {self.rec_t}, w = {ctor} r)")
            elif k == "takeOut" and arg != self.rec_t and self.kp(self.key) in [n for n, _ in params]:
                named.append(f"w = {ctor} {self.kp(self.key)}")
            elif k == "append" and arg:
                # the journal's record the rule has the call append (Execution Contract Database 3): any one of its type
                named.append(f"(exists e : {arg}, w = {ctor} e)")
            else:
                raise Unstated(f"a rule of [{act.name}] names a {k} write, which no frame statement is printed for")
        binders = " ".join(f"({n} : {t})" for n, t in params)
        call = " ".join(n for n, _ in params)
        name = "execution_contract_read_8_" + re.sub(r"\W+", "_", act.name.lower())
        lines = [f"(* Execution Contract Read 8, for [{act.name}]: an admitted call writes only what a rule of its action names. *)",
                 f"Definition {name} : Prop :=", f"  forall {binders} (out : {out_t}),",
                 f"    {self.fnref(fn)} {call} = inr out ->",
                 "    (* every write the call makes is one a rule of the action names: " +
                 " or ".join({"record": "a record", "takeOut": "a take out", "append": "a journal record"}[k] for k in kinds) + " *)",
                 f"    forall w, In w ({ws} out) -> " + " \\/ ".join(named) + "."]
        return Statement(f"Execution Contract Read 8 [{act.name}]", name, "\n".join(lines), act.name, "frame", [], [], [])

    def take_out_frame(self, act: R.Action, fn: str, params, out_t: str, ws: str) -> Statement:
        """Execution Contract Read 8, for an action whose one write is a take out that carries the record itself (Due Date's
        [Clear]): every write the call makes is the take out of the record the call addresses, that record said as every
        other statement says it. `a take out of some record` lets a build that takes out every record the store holds
        pass every statement printed about the action (unit `proof: a take out names the record it takes, and Due Date
        closes whole`). A take out that carries the key is the call's own, and stands as it was."""
        ctor = self.write_ctor("takeOut")
        binders = " ".join(f"({n} : {t})" for n, t in params) + \
            f" (before after : list {self.rec_t}) ({self.addressed} : {self.rec_t}) (out : {out_t})"
        call = " ".join(n for n, _ in params)
        name = "execution_contract_read_8_" + re.sub(r"\W+", "_", act.name.lower())
        lines = [f"(* Execution Contract Read 8, for [{act.name}]: an admitted call writes only what a rule of its action names. *)",
                 f"Definition {name} : Prop :=", f"  forall {binders},"]
        for why, h in self.bind():
            if why:
                lines.append(f"    (* {why} *)")
            lines.append(f"    {h} ->")
        lines += [f"    {self.fnref(fn)} {call} = inr out ->",
                  f"    (* every write the call makes is the take out of the {self.lx.record} the call addresses *)",
                  f"    forall w, In w ({ws} out) -> w = {ctor} {self.addressed}."]
        return Statement(f"Execution Contract Read 8 [{act.name}]", name, "\n".join(lines), act.name, "frame", [], [], [])

    def input_4_statement(self, act: R.Action) -> Statement:
        """Execution Contract Input 4, stated for an action that records: an admitted call writes only records that
        carry each input the record keeps (an input and a field of one name) as that field, as the call carries it. The
        page leans on the rule (it says `a list carries the name the call gives` nowhere); over any build it is a
        statement of its own, else a build that saves every list under another name passes every rule of the page."""
        fn, params = self.function(act)
        env: dict = {"params": {n for n, _ in params}, "types": dict(params)}
        out_t = self.pr.need(f"{self.seam}.{camel(act.name)}Outcome")
        ws = f"{self.pr.need(f'{self.seam}.{lower_camel(act.name)}Outcome_writes')} out"
        hyps, bound = self.admitted(act, env)
        if env.get("reads_addressed") and not bound:
            # a frame (`MUST NOT write`) the admitted call is outside of reads the record the call addresses (Due Date's
            # Operation 7): the lookup by key binds it
            hyps = self.bind() + hyps
            bound = True
        keeps = [i for i in act.inputs if i in self.lx.fields and i not in act.optional]
        if not keeps:
            raise Unstated("no input of the call has a field of its name")
        rec = self.write_ctor("record")
        concl = [f"(forall w : {self.rec_t}, In ({rec} w) ({ws}) -> {self.fld(i, 'w')} = {lower_camel(i)})" for i in keeps]
        binders = " ".join(f"({n} : {t})" for n, t in params)
        if bound:
            binders += f" (before after : list {self.rec_t}) ({self.addressed} : {self.rec_t})"
        name = "execution_contract_input_4_" + re.sub(r"\W+", "_", act.name.lower())
        call = " ".join(["rt", self.read_var] + [lower_camel(i) for i in act.inputs])
        what = "every list the call writes carries " + " and ".join(f"the {i} the call carries" for i in keeps)
        lines = [f"(* Execution Contract Input 4, for [{act.name}]: an admitted call records the inputs its record keeps. *)",
                 f"Definition {name} : Prop :=", f"  forall {binders},", "    (* an admitted call *)"]
        seen = set()
        for why, h in hyps:
            if h in seen:
                continue
            seen.add(h)
            if why:
                lines.append(f"    (* {why} *)")
            lines.append(f"    {h} ->")
        lines += [f"    exists out : {out_t},", f"      {self.fnref(fn)} {call} = inr out /\\",
                  f"      (* Execution Contract Input 4: {what} *)", "      " + " /\\\n      ".join(concl) + "."]
        return Statement(f"Execution Contract Input 4 [{act.name}]", name, "\n".join(lines), act.name, "record",
                         [h for _, h in hyps] + concl, [], [])

    def cond_text(self, rule) -> str:
        m = re.match(r"IF (.+?) THEN ", rule["text"] if isinstance(rule, dict) else rule.text)
        if m:
            return m.group(1)
        # a condition the resolver reads off a rule with no IF (Notification String 8, `read an over-length recipient
        # reference as matching nothing`; String 9, a blank one): the comparison it reads (unit `proof: generated
        # checks for Notification`)
        c = (rule.get("cond") if isinstance(rule, dict) else rule.cond) or {}
        if "cmp" in c and c["cmp"] in R_CMP | {"Exceeds": "EXCEEDS"}:
            return f"{c['left'].get('text', '')} {(R_CMP | {'Exceeds': 'EXCEEDS'})[c['cmp']]} {c['right'].get('text', '')}"
        return ""

    def ordering_require(self, texts) -> list[str]:
        """Hydra's order, loaded where a statement compares by it and the printed service loads it not (Assignment's
        service compares no instants: Operation 28, Invariant 8.1, 8.2; unit `proof: generated checks for
        Assignment`)."""
        if any("hydra.core.lib.ordering." in t for t in texts) \
                and "hydra.core.lib.ordering" not in self.pr.text[f"{self.atom}_service"].split("\n(* Module dependencies *)\n", 1)[-1].split("\n", 1)[0]:
            return ["Require hydra.core.lib.ordering.   (* Hydra's order, which the printed service does not load *)"]
        return []

    def seam_rules(self) -> list[Rule]:
        """Over any build, the contract's own answer for an input the call carries wrong, stated as a rule of the page's
        form (unit `proof: List's statements hold any build to one outcome`, step 3): Execution Contract Input 3 (an input
        that is no string, or malformed) and Input 2 (a value over its cap) answer invalid-request, the first refusal
        of the action's refuses line. The condition is the one the printer assumed false in every other statement
        (group.py's seam guard), now stated as a rule of its own."""
        out = []
        if not self.any_build:
            return out
        for act in self.lx.actions.values():
            sg = G.seam_guard(self.lx, act, self.guard_conds.get(act.name, []))
            if not sg or act.refuses.index("invalid-request") != 0:
                continue
            ds = sg["cond"].get("or", [sg["cond"]])
            txt = " OR ".join(d["pred"]["text"] if "pred" in d else f"{d['left']['text']} EXCEEDS {d['right']['text']}"
                              for d in ds)
            out.append(Rule(sg["label"], f"IF {txt} THEN [{act.name}] MUST answer invalid-request (Execution Contract "
                            "Input 2 and Input 3).", act, "invalid-request", sg["cond"], 0, True))
        return out

    def run(self) -> tuple[list[Statement], list[dict]]:
        out, unstated = [], []
        for r in self.seam_rules() + self.rules:
            try:
                env = {"params": {n for n, _ in self.function(r.action)[1]}}
                rest = self.or_absence(r.cond, env)
                if rest is not None:
                    # an OR guard whose first arm is the absence by key: the absence stated as it was alone, and the
                    # second arm on the record the key finds, each a statement of its own
                    out.append(self.statement(dataclasses.replace(r, cond=r.cond["or"][0])))
                    out.append(self.statement(dataclasses.replace(r, cond=rest, arm="found")))
                else:
                    out.append(self.statement(r))
            except Unstated as e:
                unstated.append({"label": r.label, "why": e.why})
        return out, unstated

    # ---- the one outcome, printed (unit `proof: one outcome is one line an action, and an unchanging field prints`) ----

    def one_outcome_bites(self) -> str:
        """The method bites (same unit, step 6): for each action, take each statement of it away in turn, and the proof
        `one_outcome <printed function>` must leave a branch open, shown by `Fail`: no statement of the page is idle.
        Read after one_outcome_module, which collects what it needs."""
        mod = self.atom.replace("-", "_")
        body = []
        for name, ftype, hyp, agree, binders, args, fn, idle in self.bites:
            for k in range(len(hyp)):
                rest = hyp[:k] + hyp[k + 1:]
                names = [f"H{i}" for i in range(len(rest))]
                gap = hyp[k].rsplit(" f", 1)[0]
                named = getattr(self, "idle_list", {}).get((name, gap))
                if gap in idle or named is not None:
                    # a statement about two calls, or that an invariant of the read is kept: it says nothing of the one
                    # outcome of one call, and the proof closes every branch without it
                    why = ("idle, the folder's idle list names it" + (f" ({named})" if named else "") + ": the proof closes every branch without it"
                           if named is not None and gap not in idle else
                           "idle, the one outcome of one call needs none of it (it is of two calls, of the read kept, of a record the action never writes, of a field another statement keeps, or of an answer the ordered list says again)")
                    body.append(f"(* [{name}] without {gap}: {why}. *)\n"
                                f"Goal forall (f : {ftype}), " + "".join(f"{h} -> " for h in rest) +
                                f"forall {binders}, {agree} (f {args}) ({fn} {args}).\n"
                                f"Proof. intros f {' '.join(names)}" + (f"; hnf in {', '.join(names)}" if names else "") +
                                f". one_outcome {fn}. Unshelve. Qed.")
                    continue
                body.append(f"(* [{name}] without {gap}: a branch stays open. *)\n"
                            f"Goal forall (f : {ftype}), " + "".join(f"{h} -> " for h in rest) +
                            f"forall {binders}, {agree} (f {args}) ({fn} {args}).\n"
                            f"Proof. intros f {' '.join(names)}" + (f"; hnf in {', '.join(names)}" if names else "") + ".\n"
                            f"Fail (one_outcome {fn}; fail). Abort.")
        mods = [f"{self.atom}_{x}" for x in ("statements", "effect_statements", "answer_statements", "frame_statements",
                                              "invariant_statements")]
        head = [f"(* Generated from library/{self.page.parent.name}/{self.page.name} by tools/grace/rocq_statements.py: the method bites. Of each",
                f"   action, each statement taken away in turn, `one_outcome` leaves a branch open (`Fail`), so no statement of the page",
                f"   is idle in {self.atom}_one_outcome.v. *)",
                "",
                "Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.",
                f"Require Import {self.ns} {self.seam} {self.svc}.",
                "Require Import " + " ".join(mods) + f" {self.atom}_one_outcome.",
                "Require Import hydra.lib.base hydra.core.lib.ordering equality refusal_form outcome_form.",
                "Import ListNotations.", "",
                "(* What equal and gt mean on the two types the rules compare, from equality.v's statements. *)",
                "#[local] Instance equal_means_string : Equal_means string.",
                "Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.",
                "#[local] Instance gt_means_z : Gt_means.",
                "Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.",
                ""]
        return "\n".join(head + [b + "\n" for b in body])

    def atom_mod(self) -> str:
        return self.atom.replace("-", "_")

    def open_actions(self, path: str | None) -> dict[str, list[str]]:
        """The actions whose one outcome has a branch open, read from the folder's `<atom>_one_outcome_open.txt` (made by
        tools/grace/outcome_try.py, which tries each action's proof and lists each branch the proof leaves): a line with no
        indent names an action (`*`: every action, the first pass), the indented lines below it the branches."""
        out: dict[str, list[str]] = {}
        if not path or not Path(path).exists():
            return out
        cur = None
        for line in Path(path).read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            if line.startswith(" "):
                if cur is not None:
                    out[cur].append(line.strip())
            else:
                cur = line.strip()
                out[cur] = []
        return out

    def idle_named(self, path: str | None) -> dict[tuple[str, str], str]:
        """The statements the folder's `<atom>_one_outcome_idle.txt` names idle for an action's one outcome, with their reasons:
        a line `<Action> <statement> # <reason>`. The bites file proves each such action's one outcome without it, so a statement
        named here that is not idle is a Goal Rocq refuses (unit `tooling: an action's one answer is read from its signature`: the
        answer an action's signature gives fixes what the other statements of a write said, and some of them stand idle)."""
        out: dict[tuple[str, str], str] = {}
        if not path or not Path(path).exists():
            return out
        for line in Path(path).read_text(encoding="utf-8").splitlines():
            body, _, why = line.partition("#")
            if not body.strip():
                continue
            act, _, stmt = body.strip().rpartition(" ")
            out[(act.strip(), stmt.strip())] = why.strip()
        return out

    def one_outcome_module(self, groups: list[tuple[str, list[Statement]]], opened: dict[str, list[str]] | None = None) -> str:
        """The file that holds any build to one outcome: for each action, the statements about that action alone, each a
        function of the build, are the hypotheses of one theorem whose proof is the one line `one_outcome <printed
        function>` (demos/todo/task/proof/outcome_form.v), then a theorem for two builds that pass them. The frame rule is
        among them, printed from the contract's Read 8 (an admitted call writes only what a rule of its action names;
        read_8_statement). A statement that takes what the host owes or what the atom's invariants owe is no hypothesis
        a build can be asked for: the file is not printed. What the atom's invariants owe is a premise of each theorem about the
        read (the call is made on a read where it holds)."""
        mod = self.atom.replace("-", "_")
        self.bites = []
        opened = opened or {}
        # an invariant kept under what the host owes says nothing that tells two builds apart: it is no hypothesis here
        every = [s for g, ss in groups for s in ss if not (g == "invariant" and s.laws)]
        for s in every:
            if s.laws:
                raise Unstated(f"{s.label} takes what the host owes: no build is asked for it")
        seam = self.seam
        body = []
        self.no_outcome: list[tuple[str, str]] = []
        for act in self.lx.actions.values():
            ss = [s for s in every if s.action == act.name]
            if not ss:
                continue
            try:
                fn, params = self.function(act)
            except Unstated as e:
                self.no_outcome.append((act.name, e.why))    # an action the coder printed no function for: no outcome to hold
                continue
            t = self.pr.text[f"{self.atom}_service"]
            m = re.search(rf"^Definition {re.escape(fn)} : (.*?) :=\s*fun", t, re.M | re.S)
            if not m:
                raise Unstated(f"the printed {fn} has no type to read")
            ftype = m.group(1)
            snake = act.name.lower().replace(" ", "_")
            outcome = self.pr.need(f"{seam}.{lower_camel(act.name)}Outcome_answer")
            writes = self.pr.need(f"{seam}.{lower_camel(act.name)}Outcome_writes")
            args = " ".join(n for n, _ in params)
            binders = " ".join(n for n, _ in params)
            kinds = set(self.write_kinds(act))
            owed = list(dict.fromkeys(n for s in ss for n in s.owed))
            pre = "".join(f"{n} rt {self.read_var} -> " for n in owed)
            ho = "".join(f" Ho{i}" for i in range(len(owed)))
            hyp = [f"{s.name} f" for s in ss]
            idle = {s.name for s in ss if "two calls on one read" in s.text or "_kept_by_" in s.name
                    or ("_unchanging_" in s.name and "record" not in kinds)}   # an action that writes no record leaves a field alone
            # the fields half of Read 8 says of each field no rule names what an unchanging rule says of its one (List's
            # author, Invariant 2.1): where every field it keeps is kept by an unchanging statement of the action, it is idle
            held = lambda t: set(re.findall(r"(grace\.[\w.]+) w = ", t.split("->")[-1]))
            unch = set().union(*[held(u.text) for u in ss if "_unchanging_" in u.name and "record" in kinds])
            idle |= {f.name for f in ss if "_read_8_fields_" in f.name and held(f.text) and held(f.text) <= unch}
            # an answer that is the ids of one ordered list of the records the page names (Pending For's Operation 19) says
            # which ids it holds, both ways: a statement that no record of another kind has its id answered says it again
            if any("Stdlib.Sorting.Sorted.StronglySorted" in x.text for x in ss):
                idle |= {x.name for x in ss if "-> ~ In (" in x.text and "Outcome_answer out" in x.text}
            fld = set().union(*[held(f.text) for f in ss if "_read_8_fields_" in f.name])
            idle |= {u.name for u in ss if "_unchanging_" in u.name and "record" in kinds and held(u.text) and held(u.text) <= fld}
            self.bites.append((act.name, ftype, hyp, f"{pre}agree {outcome} {writes}", binders, args, self.fnref(fn), idle))
            passes = f"passes_{snake}"
            body.append(f"(* What it is for a build to pass [{act.name}]: every statement the page makes about it alone. *)\n"
                        f"Definition {passes} (f : {ftype}) : Prop :=\n  " + " /\\\n  ".join(hyp) + ".")
            names = [f"H{i}" for i in range(len(hyp))]
            pat = " & ".join(names)
            agree = f"{pre}agree {outcome} {writes}"
            if act.name in opened or "*" in opened:
                branches = opened.get(act.name) or opened.get("*") or []
                self.bites.pop()
                body.append(f"(* [{act.name}]: a build that passes answers as the printed one does, on every call. Stated, not proved: the\n"
                            f"   proof leaves {str(len(branches)) + ' branch' + ('es' if len(branches) != 1 else '') if branches else 'a branch'} open (tools/grace/outcome_try.py"
                            f", {self.atom_mod()}_one_outcome_open.txt):\n" +
                            "".join(f"   - {b}\n" for b in branches) + "   *)\n"
                            f"Definition {snake}_one_outcome (f : {ftype}) : Prop := {passes} f ->\n"
                            f"  forall {binders}, {agree} (f {args}) ({self.fnref(fn)} {args}).")
                continue
            body.append(f"(* [{act.name}]: a build that passes answers as the printed one does, on every call. *)\n"
                        f"Theorem {snake}_one_outcome (f : {ftype}) : {passes} f ->\n"
                        f"  forall {binders}, {agree} (f {args}) ({self.fnref(fn)} {args}).\n"
                        f"Proof. intros ({pat}). hnf in {', '.join(names)}. one_outcome {self.fnref(fn)}. Unshelve. Qed.\n"
                        f"Print Assumptions {snake}_one_outcome.\n\n"
                        f"(* [{act.name}]: two builds that pass give one outcome. *)\n"
                        f"Theorem {snake}_two_builds (f g : {ftype}) : {passes} f -> {passes} g ->\n"
                        f"  forall {binders}, {agree} (f {args}) (g {args}).\n"
                        f"Proof. intros Pf Pg {binders}{ho}. exact (agree_trans _ _ _ _ _ ({snake}_one_outcome f Pf {args}{ho}) ({snake}_one_outcome g Pg {args}{ho})). Qed.")
        if not body:
            raise Unstated("no action has a statement about it")
        mods = [f"{self.atom}_{x}" for x in ("statements", "effect_statements", "answer_statements", "frame_statements",
                                              "invariant_statements")]
        head = [f"(* Generated from library/{self.page.parent.name}/{self.page.name} by tools/grace/rocq_statements.py: any two builds that",
                f"   pass every statement of the folder about an action give the same answer and the same set of writes on every call of it,",
                f"   each through the printed function (outcome_form.v, one line an action). The statements are the printed ones, each a",
                f"   function of the build, the frame rule (Execution Contract Read 8) among them. \"The same writes\" is the same set: no",
                f"   statement says the order, or that a write is not repeated. *)",
                "",
                ] + [f"(* [{n}] has no one-outcome theorem: {why}. *)" for n, why in self.no_outcome] + [
                "Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.",
                f"Require Import {self.ns} {seam} {self.svc}.",
                "Require Import " + " ".join(m.replace("-", "_") for m in mods) + ".",
                "Require Import hydra.lib.base hydra.core.lib.ordering equality refusal_form outcome_form.",
                "Import ListNotations.", "",
                "(* What equal and gt mean on the two types the rules compare, from equality.v's statements. *)",
                "#[local] Instance equal_means_string : Equal_means string.",
                "Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.",
                "#[local] Instance gt_means_z : Gt_means.",
                "Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.",
                ""]
        if self.value_set_equalities():
            head.insert(head.index("Import ListNotations.") , f"Require Export {self.atom}_value_sets.")
        return "\n".join(head + [b + "\n" for b in body])

    def value_sets_module(self) -> str:
        """What `equal` means on each value set of the atom, in a module of its own: the one-outcome file and a hand proof of a
        printed function that tests a status both read it (unit `proof: an answer that is a list says its order, on Pending For
        alone`). Empty where the atom has none."""
        eqs = self.value_set_equalities()
        if not eqs:
            return ""
        head = [f"(* Generated from library/{self.page.parent.name}/{self.page.name} by tools/grace/rocq_statements.py: what `equal` means",
                "   on each value set the rules compare. Trusted, not proved: Hydra's library declares hydra_eq an axiom over every type. *)",
                "", f"Require Import {self.ns}.", "Require Import hydra.lib.base equality refusal_form.", ""]
        return "\n".join(head + eqs)

    def value_set_equalities(self) -> list[str]:
        """What `equal` means on each value set the atom prints (Notification's state, Permissions' grant state,
        Assignment's state): one trusted statement for each, in the words of task_equality.v's `equal_task_state`, and the
        instance it gives refusal_form's class, which a branch that tests a status reads (unit `proof: no printed
        statement is false of the printed code, and four open actions close`, step 4). Trusted, not proved: Hydra's
        library declares hydra_eq an axiom over every type."""
        out: list[str] = []
        for t, cs in self.pr.ctors.items():
            if not t.startswith(self.ns + ".") or not all(self.pr.ctor_arg.get(c) == "unit" for c in cs):
                continue
            n = re.sub(r"(?<!^)([A-Z])", r"_\1", t.split(".")[-1]).lower()
            out += [f"(* What equal means on {t.split('.')[-1]}, a value set the rules compare: two of its values are equal exactly "
                    "when they are the same value. Trusted, not proved; a person reads it. *)",
                    f"Axiom equal_{n} : forall a b : {t}, @hydra_eq {t} a b = true <-> a = b.",
                    f"#[export] Instance equal_means_{n} : Equal_means {t} := equal_{n}.", ""]
        return out

    def module(self, stmts: list[Statement], form: str = FORM) -> str:
        head = [f"(* Generated from library/{self.page.parent.name}/{self.page.name} by tools/grace/rocq_statements.py: one "
                f"statement for each rule",
                f"   of the form `{form}`, about the function Hydra's coder",
                (f"   printed ({self.svc}), or of any build of the action's type: the function is a Variable, and a theorem about "
                 f"the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)")
                if self.any_build else
                f"   printed ({self.svc}). Never edited: a statement changes only when its rule or the printer does. *)",
                "",
                "Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.",
                f"Require Import {self.ns} {self.seam} {self.svc}."]
        if any(s.laws for s in stmts):
            head.append("Require Import host_laws.")      # what the host owes, each law with its rule (host_laws.v)
        head += self.ordering_require(s.text for s in stmts)
        if any("Stdlib.Sorting.Sorted." in s.text for s in stmts):
            head.append("Require Import Stdlib.Sorting.Sorted.   (* a list in one strict order *)")
        head.append("")
        owed: list[str] = []
        for s in stmts:
            owed += [n for n in s.owed if n not in owed]
        head += [self.owed_defs[n][1] for n in owed]
        top, bottom = self.any_section([s.text for s in stmts if not s.any_fn])
        body = [s.text + "\n" for s in stmts if not s.any_fn]
        svc = self.pr.text[f"{self.atom}_service"]
        for s in stmts:
            if s.any_fn:
                ty = re.search(rf"^Definition {re.escape(s.any_fn)} : (.*?) :=\s", svc, re.M | re.S).group(1)
                body += ["Section AnyBuild.", f"Variable {s.any_fn} : {ty}.", "", s.text + "\n", "End AnyBuild.", ""]
        return "\n".join(head + top + body + bottom)


# ---------------------------------------------------------------- the invariant form

KEPT = "IF <invariant> holds of the read THEN it holds of the read after the call's writes"


class Invariants:
    """The invariant form (unit `proof: the invariants are kept by every action`): for each invariant of the atom read
    as a property of one read, and each action that writes (its refuses line names storage-failure, the failure of a
    write: Execution Contract, the pipeline's Step 3), the statement that a call answering its right side keeps the
    invariant: IF it holds of the read THEN it holds of the read after the call's writes, as the store keeps them.

    The read after the writes is printed once per atom from the printed Read and Write, naming nothing of one atom: a
    record write stands the record under its key in place of any record the key named; a take out takes out the record
    the key names; a row of another of the atom's tables stands under its noun the same way (store.sdd: a put, a
    remove; Database 4 and 6); an append is the journal's and changes no record the read holds.

    An invariant is read by its form, as the page writes it, never by its label:
    - no two records share a field, perhaps in a set, perhaps of one group, perhaps normalized: `Two <records> in one
      <owner>'s <set> MUST NOT share a [normalized] <field>.`, `The atom MUST NOT reuse a <field>.` (read as a property
      of one read: no two records it holds carry the field), `Two <records> one <x> carries MUST NOT share a <field>.`,
      `A <field> MUST NOT name two <record> records.`, `Two distinct [<qualifier> ]<records> of one <field> MUST NOT
      share a <field>.` (a qualifier a Term defines as `a <record> a successful [<Action>] wrote`, which every record
      the read holds is);
    - one record's instants: `IF <instant> DOES NOT EQUAL blank [AND ...] THEN <instant> MUST NOT PRECEDE <instant>.`
    Every other invariant is reported unstated with the reason its form gives."""

    def __init__(self, pr: "Printer"):
        self.unique_of: dict[str, str] = {}   # an invariant of one field's uniqueness: that field
        self.pr = pr
        lx = pr.lx
        seam = pr.seam
        t = pr.pr.text[f"{pr.atom}_seam"]
        m = re.search(r"^Record Read : Type := (\w+) \{\n(.*?)^\}\.", t, re.M | re.S)
        if not m:
            raise Unstated("the printed seam has no Read record")
        self.read_ctor = f"{seam}.{m.group(1)}"
        self.read_fields = re.findall(r"^(\w+) : (.+?) ;$", m.group(2), re.M)
        if not lx.keys:
            raise Unstated("the record has no key: no store write is printed")
        # a key of several fields (Ordering Identity 2: `an entry by the entry's list id and item id`): the store puts
        # and removes by every part of it (store.sdd: a key of several fields), so a write compares each part
        self.key_accs = [pr.fld(k, "").strip() for k in lx.keys]
        self.key_acc = self.key_accs[0] if len(self.key_accs) == 1 else self.key_accs
        self.lists: dict[str, tuple[str, str, str]] = {}   # read field -> (record type, write ctor, key accessor)
        rec_list = f"read_{lower_camel(lx.records)}"
        self.lists[rec_list] = (pr.rec_t, pr.write_ctor("record"), self.key_acc)
        for (owner, noun), row in pr.rows.items():
            fname = next((f for f, ty in self.read_fields if ty.strip() == f"(list) ({row['type']})"), None)
            acc = f"{row['type'].rsplit('.', 1)[0]}.{lower_camel(owner + ' ' + noun)}_{lower_camel(noun)}"
            if fname and acc in pr.pr.names:
                self.lists[fname] = (row["type"], pr.pr.need(f"{seam}.{row['write']}"), acc)
        self.take_out = f"{seam}.Write_TakeOut" if f"{seam}.Write_TakeOut" in pr.pr.names else None
        self.take_out_arg = pr.pr.ctor_arg.get(self.take_out or "", "")
        self.erase = f"{seam}.Write_Erase" if pr.pr.ctor_arg.get(f"{seam}.Write_Erase") == pr.rec_t else None
        self.defs: dict[str, tuple[str, str]] = {}   # name -> (label, Definition), the invariants this module prints
        self.read_from_answers: set[str] = set()     # names the answer module already prints (owed there)
        self.fresh_names: set[str] = set()            # an invariant a record written under a reused key would break
        self.chain_of: dict[str, list[str]] = {}       # an invariant of those, and the one its field naming a record is
        self.with_of: dict[str, list[str]] = {}        # an invariant kept only where others hold of the read too
        self.instants_of: dict[str, list[str]] = {}    # an invariant that orders two instants of one record: the two
        self.stands_with: dict[str, tuple[str, str, str]] = {}    # and the page's rule of what a record carrying the later stands in

    # ---- the store's writes --------------------------------------------------------------------------
    def store_text(self) -> str:
        pr = self.pr
        out = ["(* The read after a call's writes, as the store keeps them (demos/todo/store/store.sdd: a put stands the",
               "   record under its key in place of any record the key named, a remove takes out the record the key names;",
               "   Database 4 and 6): a record write puts, a take out removes, a row of another of the atom's tables puts",
               "   under its own key, and an append is the journal's, no record of the read. *)"]
        if self.erase:
            out[-1] = out[-1][:-3] + " An erase takes out the record and every version of it (Database 5). *)"
        w = f"{pr.seam}.Write"
        for f, (ty, ctor, acc) in self.lists.items():
            name = f"put_{f.removeprefix('read_')}"
            if isinstance(acc, list):
                # a key of several fields: a record of the same key is one whose every part is the same
                same = lambda x: "(" + " && ".join(f"String.eqb ({a} o) ({a} {x})" for a in acc) + ")"  # noqa: E731
                arms = [f"  | {ctor} r => r :: List.filter (fun o => negb {same('r')}) rs"]
                if self.take_out and ctor.endswith("Write_Record"):
                    if self.take_out_arg != ty:
                        raise Unstated(f"a take out carrying {self.take_out_arg}, where the key has {len(acc)} fields")
                    arms.append(f"  | {self.take_out} k => List.filter (fun o => negb {same('k')}) rs")
                arms.append("  | _ => rs")
                out.append(f"Definition {name} (rs : list ({ty})) (w : {w}) : list ({ty}) :=\n  match w with\n"
                           + "\n".join(arms) + "\n  end.")
                continue
            arms = [f"  | {ctor} r => r :: List.filter (fun o => negb (String.eqb ({acc} o) ({acc} r))) rs"]
            if self.take_out and ctor.endswith("Write_Record"):
                # a take out carrying the record itself (Profile's) removes the record its key names, as one carrying
                # the key does
                k = f"({acc} k)" if self.take_out_arg == ty else "k"
                arms.append(f"  | {self.take_out} k => List.filter (fun o => negb (String.eqb ({acc} o) {k})) rs")
            if self.erase and ctor.endswith("Write_Record"):
                # an erase (Profile's [Destroy], Execution Contract Database 5): the store takes out the record and
                # every version of it, so the read after holds none under its key
                arms.append(f"  | {self.erase} k => List.filter (fun o => negb (String.eqb ({acc} o) ({acc} k))) rs")
            arms.append("  | _ => rs")
            out.append(f"Definition {name} (rs : list ({ty})) (w : {w}) : list ({ty}) :=\n  match w with\n"
                       + "\n".join(arms) + "\n  end.")
        args = []
        for f, ty in self.read_fields:
            q = f"{pr.seam}.{f}"
            args.append(f"(List.fold_left put_{f.removeprefix('read_')} ws ({q} r))" if f in self.lists else f"({q} r)")
        out.append(f"Definition after (r : {pr.seam}.Read) (ws : list {w}) : {pr.seam}.Read :=\n  "
                   f"{self.read_ctor} " + " ".join(args) + ".")
        return "\n".join(out) + "\n"

    # ---- the invariants, read by form ------------------------------------------------------------------
    def candidates(self) -> list[tuple[str, str]]:
        """Every Invariant rule of the page, and every Identity rule `The atom MUST NOT reuse a <field>.` (an invariant
        an earlier sitting took as owed: Event Log's Identity 5), in page order."""
        out = []
        for m in re.finditer(r"^\s*((Invariant|Identity) \d+(?:\.\d+)?): (.+)$", self.pr.page_text, re.M):
            if m.group(2) == "Invariant" or re.fullmatch(r"The atom MUST NOT reuse an? [\w ]+\.", m.group(3)):
                out.append((m.group(1), m.group(3)))
        return out

    def unique(self, lab: str, text: str, field: str, same: list[str]) -> str:
        pr = self.pr
        name = re.sub(r"\W+", "_", lab.lower())
        a, b = "a", "b"
        parts = [f"In {a} ({pr.records()})", f"In {b} ({pr.records()})"]
        parts += [f"{pr.fld(x, a)} = {pr.fld(x, b)}" for x in same + [field]]
        d = (f"(* {lab}: {text} *)\n"
             f"Definition {name} (rt : {pr.pr.need(pr.seam + '.Runtime')}) ({pr.read_var} : {pr.pr.need(pr.seam + '.Read')}) : Prop :=\n"
             f"  forall {a} {b} : {pr.rec_t}, " + " -> ".join(parts) + f" -> {a} = {b}.\n")
        self.defs[name] = (lab, d)
        if not same:
            self.unique_of[name] = field
        return name

    def instants(self, lab: str, text: str, conds: list[str], left: str, right: str) -> str:
        pr = self.pr
        name = re.sub(r"\W+", "_", lab.lower())
        t = "t"
        binds, vals, hyps = [], {}, []
        for k, f in enumerate(dict.fromkeys(conds + [left, right])):
            acc = pr.fld(f, t)
            opt = pr.pr.field_type.get(acc.split(" ")[0], "").startswith("(option)")
            if f in conds and not opt:
                raise Unstated(f"`{f} DOES NOT EQUAL blank` on a field that is never blank")
            if opt:
                v = f"x{k}"
                binds.append(f"({v} : string)")
                hyps.append(f"{acc} = Some {v}")
                vals[f] = v
            else:
                vals[f] = f"({acc})"
        key = pr.rt("instantKey")
        concl = f"hydra.core.lib.ordering.lt ({key} rt {vals[left]}) ({key} rt {vals[right]}) = false"
        d = (f"(* {lab}: {text} *)\n"
             f"Definition {name} (rt : {pr.pr.need(pr.seam + '.Runtime')}) ({pr.read_var} : {pr.pr.need(pr.seam + '.Read')}) : Prop :=\n"
             f"  forall ({t} : {pr.rec_t}) " + " ".join(binds) + ", "
             + " -> ".join([f"In {t} ({pr.records()})"] + hyps) + f" -> {concl}.\n")
        self.defs[name] = (lab, d)
        return name

    def carries(self, lab: str, text: str, given: str | None, f: str, what: str) -> str:
        """`EVERY <record> MUST carry a <field> that IS IN the <set>` (a set a Term defines, the runtime's membership),
        `... that DOES NOT EXCEED the <bound>` (its length, as Rocq counts a string, within the bound the runtime
        carries), `IF a <record> carries a <field> THEN the <record> MUST carry a <field> that ...` (an optional field,
        where it holds a value), and `... with no leading whitespace, no trailing whitespace AND no uppercase letter A to
        Z`, where a Term normalized <field> is exactly that (`... with its leading and trailing whitespace taken off ...
        and every letter A to Z made the matching letter a to z; nothing else in it changes`): the field is its own
        normalized form, by the runtime's piece for it (Profile Invariant 2.1, 3.1 to 3.3)."""
        pr = self.pr
        if f not in pr.lx.fields or given and given != f:
            raise Unstated(f"no field {f!r}, or a condition on another field")
        name = re.sub(r"\W+", "_", lab.lower())
        t = "t"
        acc = pr.fld(f, t)
        opt = pr.optional(f)
        if opt != bool(given):
            raise Unstated(f"what every {pr.lx.record} carries of the {'optional' if opt else 'required'} {f}")
        v = "x" if opt else f"({acc})"
        if (m := re.fullmatch(r"that IS IN the ([\w ]+)", what)) and f"{pr.seam}.runtime_in{camel(m.group(1))}" in pr.pr.names:
            concl = f"{pr.rt('in' + camel(m.group(1)))} rt {v} = true"
        elif (m := re.fullmatch(r"that IS IN the ([\w ]+)", what)) and f"{pr.svc}.in{camel(m.group(1))}" in pr.pr.names \
                and f"{pr.seam}.runtime_readDate" in pr.pr.names and not opt:
            # `The atom MUST NOT hold a due day that IS NOT IN the date range` (Due Date Invariant 3.1, read here as
            # `EVERY due date MUST carry a due day that IS IN the date range`): the generated membership of the year,
            # month and day the runtime reads from it (unit `proof: generated checks for Due Date`)
            concl = f"{pr.svc}.in{camel(m.group(1))} ({pr.rt('readDate')} rt {v}) = true"
        elif (m := re.fullmatch(r"that DOES NOT EXCEED the ([\w ]+)", what)) and m.group(1) in pr.lx.terms \
                and f"{pr.seam}.runtime_{lower_camel(m.group(1))}" in pr.pr.names \
                and re.search(r"\blength\b", pr.lx.terms[m.group(1)]):
            concl = f"(Z.of_nat (String.length {v}) <= {pr.rt(lower_camel(m.group(1)))} rt)%Z"
        elif what == "with no leading whitespace, no trailing whitespace AND no uppercase letter A to Z" \
                and re.search(r"with its leading and trailing whitespace taken off .*and every letter A to Z made the "
                              r"matching letter a to z; nothing else in it changes", pr.lx.terms.get(f"normalized {f}", "")) \
                and f"{pr.seam}.runtime_normalize{camel(f)}" in pr.pr.names:
            concl = f"{pr.rt('normalize' + camel(f))} rt {v} = {v}"
        else:
            raise Unstated(f"what every {pr.lx.record} carries, {what!r}: a form the invariant form does not read")
        hyp = f" -> {acc} = Some x" if opt else ""
        d = (f"(* {lab}: {text} *)\n"
             f"Definition {name} (rt : {pr.pr.need(pr.seam + '.Runtime')}) ({pr.read_var} : {pr.pr.need(pr.seam + '.Read')}) : Prop :=\n"
             f"  forall ({t} : {pr.rec_t}){' (x : string)' if opt else ''}, In {t} ({pr.records()}){hyp} -> {concl}.\n")
        self.defs[name] = (lab, d)
        return name

    def state_carries(self, lab: str, text: str, mem: str, f: str, not_blank: bool) -> str:
        """`EVERY <member> <record> MUST carry a <field> [that DOES NOT EQUAL blank]` (Credential Invariant 9.1 to 9.3):
        every record the read holds in that state holds the optional field, not blank where the rule says so."""
        pr = self.pr
        if not pr.optional(f):
            raise Unstated(f"what every {mem} {pr.lx.record} carries of the required {f}")
        name = re.sub(r"\W+", "_", lab.lower())
        st = f"{pr.fld(pr.lx.state, 't')} = ({pr.member({'member': mem, 'of': pr.lx.state})})"
        acc = pr.fld(f, "t")
        concl = f"exists x : string, {acc} = Some x /\\ {pr.rt('isBlank')} rt x = false" if not_blank else f"{acc} <> None"
        d = (f"(* {lab}: {text} *)\n"
             f"Definition {name} (rt : {pr.pr.need(pr.seam + '.Runtime')}) ({pr.read_var} : {pr.pr.need(pr.seam + '.Read')}) : Prop :=\n"
             f"  forall t : {pr.rec_t}, In t ({pr.records()}) -> {st} -> {concl}.\n")
        self.defs[name] = (lab, d)
        return name

    def names_one(self, lab: str, text: str, mem: str, f: str, pair: list[str] | None) -> str:
        """`EVERY <member> <record>'s <field> MUST name a <record>` (Credential Invariant 7.1): the key the field holds
        is a record's the read holds; `EVERY <member> <record>'s <role> MUST carry the <member> <record>'s <pair>`
        (Invariant 7.2): every record the read holds under that key carries the pair's fields."""
        pr = self.pr
        if not pr.optional(f):
            raise Unstated(f"the required {f}")
        name = re.sub(r"\W+", "_", lab.lower())
        st = f"{pr.fld(pr.lx.state, 't')} = ({pr.member({'member': mem, 'of': pr.lx.state})})"
        k = lambda v: pr.fld(pr.lx.key, v)  # noqa: E731
        if pair is None:
            concl = f"exists x : string, {pr.fld(f, 't')} = Some x /\\ exists o : {pr.rec_t}, In o ({pr.records()}) /\\ {k('o')} = x"
        else:
            concl = (f"forall x : string, {pr.fld(f, 't')} = Some x -> forall o : {pr.rec_t}, In o ({pr.records()}) -> "
                     f"{k('o')} = x -> " + " /\\ ".join(f"{pr.fld(p, 'o')} = {pr.fld(p, 't')}" for p in pair))
            self.fresh_names.add(name)
            self.chain_of[name] = [n for n, (_, dd) in self.defs.items() if f"{pr.fld(f, 't')} = Some x /\\ exists o" in dd]
        d = (f"(* {lab}: {text} *)\n"
             f"Definition {name} (rt : {pr.pr.need(pr.seam + '.Runtime')}) ({pr.read_var} : {pr.pr.need(pr.seam + '.Read')}) : Prop :=\n"
             f"  forall t : {pr.rec_t}, In t ({pr.records()}) -> {st} -> {concl}.\n")
        self.defs[name] = (lab, d)
        return name

    def below_next(self, lab: str, text: str, f: str, g: str, by: str) -> str:
        """`A landed <record> MUST carry a <field> below the next <field> of the <record>'s <group>` (Event Log Invariant
        4.2): every record the read holds carries a number below the one the owner's row keeps for its group, or, where
        the read holds no row for it, below the number the page begins the field at, as the lowering reads both (unit
        `proof: a stream's next number stands above its events, and no printed statement is shown false`)."""
        pr = self.pr
        key = next((k for k in pr.rows if k[1] == g), None)
        if not key or any(x not in pr.lx.fields for x in (f, g, by)):
            raise Unstated(f"the {by} of a {g}, in no row the lowering prints")
        r, t, noun, acc = pr.row({"owner": key[0], "per": g, "field": by})
        m = re.search(rf"^([A-Z][\w ]*? \d+): .*?MUST begin the {re.escape(by)} of EVERY {re.escape(g)} at (\w+)\.$", pr.page_text, re.M)
        if not (m and m.group(2) in NUMBERS):
            raise Unstated(f"no rule begins the {by} of a {g} at a number the lowering reads")
        name, nx = re.sub(r"\W+", "_", lab.lower()), lower_camel(by)
        rows, of = f"{pr.pr.need(pr.seam + '.read_' + r['tag'] + 's')} {pr.read_var}", pr.fld(g, "t")
        d = (f"(* {lab}: {text} *)\n"
             f"Definition {name} (rt : {pr.pr.need(pr.seam + '.Runtime')}) ({pr.read_var} : {pr.pr.need(pr.seam + '.Read')}) : Prop :=\n"
             f"  forall (t : {pr.rec_t}) ({nx} : {pr.pr.field_type[acc]}), In t ({pr.records()}) ->\n"
             f"    (* the {by} of its {g}: the first row of the read's {r['tag']}s that carries it, or, where none does, {m.group(2)} ({m.group(1)}) *)\n"
             f"    ((exists (row_before row_after : list {t}) (row : {t}), {rows} = row_before ++ row :: row_after /\\ "
             f"Forall (fun r : {t} => {noun} r <> {of}) row_before /\\ {noun} row = {of} /\\ {nx} = {acc} row) \\/ "
             f"(Forall (fun r : {t} => {noun} r <> {of}) ({rows}) /\\ {nx} = {NUMBERS[m.group(2)]}%Z)) ->\n"
             f"    ({pr.fld(f, 't')} < {nx})%Z.\n")
        self.defs[name] = (lab, d)
        return name

    def carried_stands(self, lab: str, text: str, f: str, mem: str) -> str:
        """`A <record> carrying <field> MUST stand in <member>` (Notification Invariant 4.2, 4.4, 4.6): every record the
        read holds that carries the optional field stands in that member (unit `proof: generated checks for
        Notification`)."""
        pr = self.pr
        if not pr.optional(f):
            raise Unstated(f"a record carrying the required {f}")
        name = re.sub(r"\W+", "_", lab.lower())
        st = f"{pr.fld(pr.lx.state, 't')} = ({pr.member({'member': mem, 'of': pr.lx.state})})"
        d = (f"(* {lab}: {text} *)\n"
             f"Definition {name} (rt : {pr.pr.need(pr.seam + '.Runtime')}) ({pr.read_var} : {pr.pr.need(pr.seam + '.Read')}) : Prop :=\n"
             f"  forall t : {pr.rec_t}, In t ({pr.records()}) -> {pr.fld(f, 't')} <> None -> {st}.\n")
        self.defs[name] = (lab, d)
        return name

    def one_of(self, lab: str, text: str, mem: str, term: str) -> str:
        """`A <record> whose <state> DOES NOT EQUAL <member> MUST carry EXACTLY ONE <term>`, the Term a value set of
        the record's optional fields (Notification Invariant 3.1; Term terminal stamp): every record the read holds in
        another state carries exactly one of them. A call that writes one of the fields on a record in the member keeps
        it only where the others are none there, which the page's rules of what a record carrying each field stands in
        say (Invariant 4.2, 4.4, 4.6): the statement takes those as holding of the read too (unit `proof: generated
        checks for Notification`)."""
        pr, lx = self.pr, self.pr.lx
        fs = [x.strip() for x in re.split(r"\s*\|\s*", re.split(r" — ", lx.terms.get(term, ""))[0])]
        if len(fs) < 2 or any(f not in lx.fields or not pr.optional(f) for f in fs):
            raise Unstated(f"Term {term} is no value set of the {lx.record}'s optional fields")
        name = re.sub(r"\W+", "_", lab.lower())
        st = f"{pr.fld(lx.state, 't')} <> ({pr.member({'member': mem, 'of': lx.state})})"
        some = "fun o : option string => match o with Some _ => true | None => false end"
        d = (f"(* {lab}: {text} *)\n"
             f"Definition {name} (rt : {pr.pr.need(pr.seam + '.Runtime')}) ({pr.read_var} : {pr.pr.need(pr.seam + '.Read')}) : Prop :=\n"
             f"  forall t : {pr.rec_t}, In t ({pr.records()}) -> {st} -> "
             f"List.length (List.filter ({some}) ({' :: '.join(pr.fld(f, 't') for f in fs)} :: nil)) = 1%nat.\n")
        self.defs[name] = (lab, d)
        withs = []
        for m in re.finditer(r"^\s*((?:Invariant|State) \d+(?:\.\d+)?): (.+)$", pr.page_text, re.M):
            c = re.fullmatch(rf"An? {re.escape(lx.record)} carrying ([\w ]+?) MUST stand in (\w+)\.", m.group(2))
            if c and c.group(1) in fs and lx.members.get(c.group(2)) == lx.state:
                withs.append(self.carried_stands(m.group(1), m.group(2), c.group(1), c.group(2)))
        self.defs[name] = self.defs.pop(name)   # printed after the rules it takes
        self.with_of[name] = withs
        return name

    def next_of(self, text: str) -> tuple[str, str, str] | None:
        """The number, the group and the group's next number, where the rule is `A landed <record> MUST carry a <number>
        below the next <number> of the <record>'s <group>`, landed being the record a successful call wrote."""
        lx = self.pr.lx
        m = re.fullmatch(rf"An? (\w+) {re.escape(lx.record)} MUST carry an? ([\w ]+?) below the (next \2) of the {re.escape(lx.record)}'s ([\w ]+)\.", text)
        if not m or not re.fullmatch(rf"an? {re.escape(lx.record)} a successful \[\w[\w ]*\] wrote\.?", lx.terms.get(m.group(1), "")):
            return None
        return m.group(2), m.group(4), m.group(3)

    def read(self, lab: str, text: str, owed_names: set[str]) -> str:
        """The invariant's Definition name, or Unstated with the reason its form gives."""
        pr, lx = self.pr, self.pr.lx
        recs, rec = re.escape(lx.records), re.escape(lx.record)
        if m := re.fullmatch(rf"Two {recs} in one ([\w ]+?)'s ([\w ]+?) MUST NOT share an? (normalized )?([\w ]+)\.", text):
            name = pr.owed_unique(m.group(4), bool(m.group(3)), m.group(2))
        elif m := re.fullmatch(r"The atom MUST NOT reuse an? ([\w ]+)\.", text):
            if m.group(1) not in lx.fields:
                raise Unstated(f"no field {m.group(1)!r}")
            name = pr.owed_unique(m.group(1), False, None)
        else:
            name = None
        if name:
            if name in owed_names:
                self.read_from_answers.add(name)
            else:
                # printed here, as an invariant this form proves kept, not as a hypothesis another statement owes
                lab_, d_ = pr.owed_defs[name]
                self.defs[name] = (lab_, d_.replace(" Owed by the atom's invariants: a later form proves that every "
                                                    "action keeps it.", ""))
            return name
        if m := re.fullmatch(rf"Two {recs} one ([\w ]+) carries MUST NOT share an? ([\w ]+)\.", text):
            # the carrier is one of the page's other records whose key is a field the record carries (Ordering
            # Invariant 1.1: one sequence, identified by its list id): two records of one carrier share that field
            by = lx.identities.get(m.group(1))
            return self.unique(lab, text, m.group(2), [by] if by in lx.fields else [])
        if m := re.fullmatch(rf"An? ([\w ]+) MUST NOT name two {rec} records\.", text):
            return self.unique(lab, text, m.group(1), [])
        # added by `proof: generated checks for Permissions`: `Two <records> MUST NOT share a <field>` (Invariant 5.1),
        # no two records of the read carry one <field>; and `The <set> MUST NOT hold two <records> over one <pair>`
        # (Invariant 11.1), as Operation 33's statement owes it
        if (m := re.fullmatch(rf"Two {recs} MUST NOT share an? ([\w ]+)\.", text)) and m.group(1) in lx.fields:
            return self.unique(lab, text, m.group(1), [])
        # added by `proof: generated checks for Assignment`: `Two <member> <records> MUST NOT share a <field>` (Invariant
        # 1.1), no two records of the read in that member carry one <field>, as Operation 12's and 25's statements owe it
        if (m := re.fullmatch(rf"Two (\w+) {recs} MUST NOT share an? ([\w ]+)\.", text)) \
                and lx.members.get(m.group(1)) == lx.state and m.group(2) in lx.fields:
            name = pr.owed_state_unique(m.group(1), m.group(2))
            if name in owed_names:
                self.read_from_answers.add(name)
            else:
                lab_, d_ = pr.owed_defs[name]
                self.defs[name] = (lab_, d_.replace(" Owed by the atom's invariants: a later form proves that every "
                                                    "action keeps it.", ""))
            return name
        if m := re.fullmatch(rf"The ([\w ]+?) MUST NOT hold two {recs} over one ([\w ]+?)(?: \([^)]*\))?\.", text):
            st = re.search(rf"\bwhose {re.escape(lx.state or '')} EQUALS (\w+)\b", lx.terms.get(m.group(1), ""))
            fs = re.findall(r"\bone ([a-z][a-z ]*?)(?= with |, each\b| \(|$)", lx.terms.get(m.group(2), ""))
            if not st or not fs or any(f not in lx.fields for f in fs):
                raise Unstated(f"Term {m.group(1)} or Term {m.group(2)} in no form the printer reads")
            name = pr.owed_pair(st.group(1), fs, m.group(2))
            if name in owed_names:
                self.read_from_answers.add(name)
            else:
                lab_, d_ = pr.owed_defs[name]
                self.defs[name] = (lab_, d_.replace(" Owed by the atom's invariants: a later form proves that every "
                                                    "action keeps it.", ""))
            return name
        # added by `proof: generated checks for Profile`: `Two <record> records MUST NOT share an <field>` (Invariant
        # 1.1, 1.2), as `Two <records> MUST NOT share`; and what EVERY record carries, one record at a time (Invariant
        # 2.1, 3.1 to 3.3)
        if (m := re.fullmatch(rf"Two {rec} records MUST NOT share an? ([\w ]+)\.", text)) and m.group(1) in lx.fields:
            return self.unique(lab, text, m.group(1), [])
        if m := re.fullmatch(rf"(?:IF an? {rec} carries an? ([\w ]+?) THEN the {rec}|EVERY {rec}) MUST carry an? ([\w ]+?) "
                             r"(that .+|with .+)\.", text):
            return self.carries(lab, text, m.group(1), m.group(2), m.group(3))
        if (m := re.fullmatch(r"The atom MUST NOT hold an? ([\w ]+?) that IS NOT IN the ([\w ]+)\.", text)) \
                and m.group(1) in lx.fields and f"{pr.svc}.in{camel(m.group(2))}" in pr.pr.names:
            # `The atom MUST NOT hold a due day that IS NOT IN the date range` (Due Date Invariant 3.1): EVERY record
            # carries one that IS IN it (unit `proof: generated checks for Due Date`)
            return self.carries(lab, text, None, m.group(1), f"that IS IN the {m.group(2)}")
        # added by `proof: generated checks for Credential`: what EVERY record in one state carries (Invariant 9.1 to
        # 9.3), and what the record its field names carries (Invariant 7.1, 7.2). Held for now to a page that has the
        # host supply id material naming no record (Credential's Capability requirement 34): without it the first would
        # reach Session's Invariant 8.1 too, whose proof folder this unit does not reprint
        try:
            pr.fresh_hyp()
            own = True
        except Unstated:
            # a page whose key the seam computes (Invitation's token digest), as no earlier page's is (unit `proof:
            # generated checks for Invitation`)
            own = bool(pr.seam_key)
        if pr.seam_key and (m := re.fullmatch(rf"An? ([\w ]+) MUST resolve to EXACTLY ONE {rec}\.", text)) \
                and m.group(1) == lx.key:
            # `A token digest MUST resolve to EXACTLY ONE invitation` (Invitation Invariant 11.1): no two records of the
            # read carry one key (unit `proof: generated checks for Invitation`)
            return self.unique(lab, text, m.group(1), [])
        if own and (m := re.fullmatch(rf"EVERY (\w+) {rec} MUST carry an? ([\w ]+?)( that DOES NOT EQUAL blank)?\.", text)) \
                and lx.members.get(m.group(1)) == lx.state and m.group(2) in lx.fields:
            return self.state_carries(lab, text, m.group(1), m.group(2), bool(m.group(3)))
        if own and (m := re.fullmatch(rf"EVERY (\w+) {rec}'s ([\w ]+?) MUST name an? {rec}\.", text)) \
                and lx.members.get(m.group(1)) == lx.state and m.group(2) in lx.fields:
            return self.names_one(lab, text, m.group(1), m.group(2), None)
        if own and (m := re.fullmatch(rf"EVERY (\w+) {rec}'s (\w+) MUST carry the \1 {rec}'s (\w+)\.", text)) \
                and lx.members.get(m.group(1)) == lx.state and pr.pair_of(m.group(3)):
            f = next((x for x in lx.fields if x == f"{m.group(2)} {lx.key}"), None)
            if not f:
                raise Unstated(f"no field names the {m.group(2)}")
            return self.names_one(lab, text, m.group(1), f, pr.pair_of(m.group(3)))
        if m := re.fullmatch(rf"Two distinct ((?:\w+ )*?){recs} of one ([\w ]+?) MUST NOT share an? ([\w ]+)\.", text):
            for q in m.group(1).split():
                if not re.fullmatch(rf"an? {rec} a successful \[\w[\w ]*\] wrote\.?", lx.terms.get(q, "")):
                    raise Unstated(f"the qualifier {q!r}: no Term defines it as every {lx.record} a successful call wrote")
            nm = re.sub(r"\W+", "_", lab.lower())
            for r in re.finditer(r"^\s*(Invariant \d+\.\d+): (.+)$", pr.page_text, re.M):
                if (c := self.next_of(r.group(2))) and c[1:] == (m.group(2), f"next {m.group(3)}"):
                    # a call that lands a record under the group's next number keeps the numbers apart only where that
                    # number stands above every one the read holds, which this rule of the page says of the read
                    self.with_of[nm] = [self.below_next(r.group(1), r.group(2), *c)]
            if nm in owed_names:
                self.read_from_answers.add(nm)   # a read's answer takes it as owed (Printer.read_statement)
                return nm
            return self.unique(lab, text, m.group(3), [m.group(2)])
        if c := self.next_of(text):
            return self.below_next(lab, text, *c)
        # added by `proof: generated checks for Notification`: what a record carrying an optional field stands in
        # (Invariant 4.2, 4.4, 4.6), and the one field of a value set of fields every record not in a state carries
        # (Invariant 3.1, Term terminal stamp: `delivery instant | failure instant | lapse instant`); and the instant
        # form with the citation a rule closes on (Invariant 8.1 to 8.3: `(Execution Contract Logic confinement 7)`)
        if (m := re.fullmatch(rf"An? {rec} carrying ([\w ]+?) MUST stand in (\w+)\.", text)) \
                and m.group(1) in lx.fields and lx.members.get(m.group(2)) == lx.state:
            return self.carried_stands(lab, text, m.group(1), m.group(2))
        if (m := re.fullmatch(rf"An? {rec} whose ([\w ]+?) DOES NOT EQUAL (\w+) MUST carry EXACTLY ONE ([\w ]+?)\.", text)) \
                and m.group(1) == lx.state and lx.members.get(m.group(2)) == lx.state:
            return self.one_of(lab, text, m.group(2), m.group(3))
        if m := re.fullmatch(r"IF (.+?) THEN ([\w ]+?) MUST NOT PRECEDE ([\w ]+?)(?: \((?:Execution Contract )?[A-Z][\w ]* \d+\))?\.", text):
            conds = []
            for c in m.group(1).split(" AND "):
                cm = re.fullmatch(r"([\w ]+?) DOES NOT EQUAL blank", c)
                if not cm:
                    raise Unstated(f"a condition {c!r} the instant form does not read")
                conds.append(cm.group(1))
            name = self.instants(lab, text, conds, m.group(2), m.group(3))
            self.instants_of[name] = [m.group(2), m.group(3)]
            for r in re.finditer(r"^\s*((?:Invariant|State) \d+(?:\.\d+)?): (.+)$", pr.page_text, re.M):
                c = re.fullmatch(rf"An? {rec} carrying ([\w ]+?) MUST stand in (\w+)\.", r.group(2))
                if c and c.group(1) == m.group(2) and pr.optional(c.group(1)) and lx.members.get(c.group(2)) == lx.state:
                    # `A task carrying completion instant MUST stand in done` (Task State 14): a call that stamps the
                    # earlier of the two instants on a record in another member finds the later one blank there
                    self.stands_with[name] = (r.group(1), r.group(2), self.carried_stands(*r.groups(), *c.groups()))
                    self.defs[name] = self.defs.pop(name)   # printed after the rule it takes
            return name
        if lx.key_term and text == f"Two {lx.records} MUST NOT share a {lx.key_term}." \
                and len(lx.keys) > 1:
            # `Two favorites MUST NOT share a pair` (Favorite Invariant 1.1; Term pair names the key's two fields): no two
            # records of the read carry every part of one key (unit `proof: generated checks for Favorite`). Read from
            # the answers' module where Operation 26's statement takes it as owed (unit `tooling: the printer reads
            # Favorite's Operation 26 to 28`)
            if (name := re.sub(r"\W+", "_", lab.lower())) in owed_names and pr.owed_key_unique() == name:
                self.read_from_answers.add(name)
                return name
            return self.unique(lab, text, lx.keys[-1], lx.keys[:-1])
        # added by `proof: generated checks for Deletion Record`: `Two <records> MUST NOT share a <f> and a <g>` (Invariant
        # 2.1), the key's two fields named one by one (Identity 1): no two records of the read carry both; `The atom MUST
        # NOT record a <record> whose <field> IS NOT IN the <set>` (Invariant 4.1): EVERY record carries one that IS IN
        # it (the runtime's membership); `EVERY <record>'s <field> MUST stand as a value that DOES NOT EQUAL blank`
        # (Invariant 4.2, 4.3): the runtime's blank test is false of every record's field
        if not lx.key_term and len(lx.keys) == 2 \
                and (m := re.fullmatch(rf"Two {recs} MUST NOT share an? ([\w ]+?) and an? ([\w ]+)\.", text)) \
                and sorted(m.groups()) == sorted(lx.keys):
            return self.unique(lab, text, m.group(2), [m.group(1)])
        if (m := re.fullmatch(rf"The atom MUST NOT record an? {rec} whose ([\w ]+?) IS NOT IN the ([\w ]+)\.", text)) \
                and m.group(1) in lx.fields and f"{pr.seam}.runtime_in{camel(m.group(2))}" in pr.pr.names:
            return self.carries(lab, text, None, m.group(1), f"that IS IN the {m.group(2)}")
        if (m := re.fullmatch(rf"EVERY {rec}'s ([\w ]+?) MUST stand as a value that DOES NOT EQUAL blank\.", text)) \
                and m.group(1) in lx.fields and not pr.optional(m.group(1)):
            name = re.sub(r"\W+", "_", lab.lower())
            d = (f"(* {lab}: {text} *)\n"
                 f"Definition {name} (rt : {pr.pr.need(pr.seam + '.Runtime')}) ({pr.read_var} : {pr.pr.need(pr.seam + '.Read')}) : Prop :=\n"
                 f"  forall t : {pr.rec_t}, In t ({pr.records()}) -> {pr.rt('isBlank')} rt ({pr.fld(m.group(1), 't')}) = false.\n")
            self.defs[name] = (lab, d)
            return name
        # the reason the form gives, for a rule this form does not take
        if re.search(r"MUST NOT change|between two versions|MUST remain|MUST NOT remove", text):
            raise Unstated("a rule between two versions of the records (a transition), not about one read")
        if re.search(r"\[[A-Z][\w ]*\]|EXISTS|deleted|landed earlier", text):
            raise Unstated("a rule about the calls made or the records once held (a history), not about one read")
        if "EXACTLY ONE order" in text:
            raise Unstated("an order of two records, which no form reads: the order a stream's events stand in is their "
                           "sequence numbers' (Invariant 7.2's form), so it says no more than that no two share one")
        if re.match(r"An? read\b", text):
            raise Unstated("a rule about what a read answers, which the printer states in no form")
        if "IS AUTHORITATIVE FOR" in text:
            raise Unstated("a definition (what decides the order), no state to keep")
        raise Unstated("a form the invariant form does not read")

    # ---- the statements -------------------------------------------------------------------------------
    def writers(self) -> list[R.Action]:
        return [a for a in self.pr.lx.actions.values() if "storage-failure" in a.refuses]

    def stamped(self, act: R.Action | None = None) -> set[str]:
        """The fields a rule stamps from the call's own reading (`stamp | record now as`): of the page, or of the action on a
        record it does not make (a field in the role `new` is the new record's)."""
        out = set()
        for e in self.pr.effects:
            if act is not None and act.name not in [a.name for a in e["acts"]]:
                continue
            ds = [x.get("detail") or {} for x in e["shapes"]]
            if any(d.get("constant") in ("now", "injected now") for d in ds):
                out |= {f for d in ds for f in (d.get("field"), d.get("as"))
                        if f in self.pr.lx.fields and not (act is not None and d.get("role") == "new")}
        return out

    def clock_law(self, name: str, act: R.Action, lab: str = "") -> list[tuple[str, str]]:
        """What the host owes where the call stamps the later of the two instants an invariant orders: its reading is no
        earlier than the other, which an earlier call stamped (Execution Contract Logic confinement 24), taken where the
        page's Term now cites the rule. An instant no call stamps from its own reading (a caller's) is not reached by it."""
        pr, fs = self.pr, self.instants_of.get(name, [])
        now_t = re.search(r"^Term now: .*$", pr.page_text, re.M)
        if not fs or fs[0] not in self.stamped(act) or fs[1] not in self.stamped():
            return []
        if not (now_t and "Logic confinement 24" in now_t.group(0)):
            # the page's Term now does not cite the rule: the statement goes without the law, and the law is named as wanted
            # (as a bound's law is, Event Log's Operation 6), so the invariant stands stated and not proved
            pr.laws_wanted.append({"label": f"{lab}, [{act.name}]" if lab else name, "law": HOST_LAWS["clock_never_back"]["cites"]})
            return []
        f = fs[1]
        key = pr.rt("instantKey")
        lt = f"(fun a b : string => hydra.core.lib.ordering.lt ({key} rt a) ({key} rt b))"
        now = f"({pr.pr.need(f'{pr.seam}.read_now')} {pr.read_var})"
        return [(HOST_LAWS["clock_never_back"]["cites"],
                 f"host_laws.clock_never_back {lt} {now} (fun i : string => exists t : {pr.rec_t}, In t ({pr.records()}) /\\ "
                 f"{pr.fld(f, 't')} = {'Some i' if pr.optional(f) else 'i'})")]

    def kept(self, lab: str, text: str, name: str, act: R.Action) -> Statement:
        pr = self.pr
        fn, params = pr.function(act)
        outcome = pr.pr.need(f"{pr.seam}.{camel(act.name)}Outcome")
        ws = pr.pr.need(f"{pr.seam}.{lower_camel(act.name)}Outcome_writes")
        binders = " ".join(f"({n} : {ty})" for n, ty in params)
        args = " ".join(n for n, _ in params)
        sname = f"{name}_kept_by_{act.name.lower().replace(' ', '_')}"
        fresh = ""
        if (f := self.unique_of.get(name)) and (h := self.host_fresh(f, fn)):
            # a field the host allocates for the call, which the page has it supply as one no record has carried
            # (Session Invariant 7.3 under Capability requirement 14): what the host owes, a hypothesis (unit `proof:
            # generated checks for Session`)
            fresh = f"    (* {h[0]} *)\n    {h[1]} ->\n"
        elif name in self.fresh_names and f"read_allocated{camel(pr.lx.key)}" in \
                (re.search(rf"^Definition {re.escape(fn)} :.*$", pr.pr.text[f"{pr.atom}_service"], re.M) or [""])[0]:
            # a call that records under the key the host allocates (Credential's [Register], [Rotate]), which the page
            # has name no record (Capability requirement 34): put by key would otherwise replace the record another's
            # field names (unit `proof: generated checks for Credential`)
            h = pr.fresh_hyp()
            fresh = f"    (* {h[0]} *)\n    {h[1]} ->\n"
            for other, (olab, _) in self.defs.items():
                if other in self.chain_of.get(name, ()):
                    # the invariant that every such field names a held record (Invariant 7.1): else a key the host
                    # allocates may be one a field already names, and the record put under it would carry another pair
                    fresh += f"    (* {olab} holds of the read too *)\n    {other} rt {pr.read_var} ->\n"
        clock = self.clock_law(name, act, lab)
        for why, h in clock:
            fresh += f"    (* the host owes it: {why} *)\n    {h} ->\n"
        if name in self.stands_with and self.instants_of[name][1] in self.stamped(act) \
                and self.instants_of[name][0] not in self.stamped(act) and pr.lx.key in act.inputs:   # a record it addresses
            olab, _, other = self.stands_with[name]
            fresh += f"    (* {olab} holds of the read too *)\n    {other} rt {pr.read_var} ->\n"
        for other in self.with_of.get(name, ()):
            # the page's other invariants the call keeps it under (Notification Invariant 3.1 under 4.2, 4.4, 4.6)
            fresh += f"    (* {self.defs[other][0]} holds of the read too *)\n    {other} rt {pr.read_var} ->\n"
        txt = (f"(* {lab}, kept by [{act.name}]: {text} *)\n"
               f"Definition {sname} : Prop :=\n"
               f"  forall {binders} (out : {outcome}),\n"
               f"    (* the invariant holds of the read *)\n"
               f"    {name} rt {pr.read_var} ->\n" + fresh +
               f"    {pr.fnref(fn)} {args} = inr out ->\n"
               f"    (* it holds of the read after the call's writes *)\n"
               f"    {name} rt (after {pr.read_var} ({ws} out)).")
        return Statement(lab, sname, txt, act.name, "", laws=["clock_never_back"] if clock else [])

    def unchanging_fields(self, text: str) -> list[str] | None:
        """`A <record>'s <field> MUST NOT change[ between two versions of the <record>].` (List's Invariant 2.1; a list of
        fields, `A recorded <record>'s <field>, <field> and <field> MUST NOT change.`): the fields, or None where the
        rule is not of this form. A field the page's record does not have is reported unstated."""
        lx = self.pr.lx
        m = re.fullmatch(rf"An? (?:recorded |landed )?{re.escape(lx.record)}'s ([\w ,]+?) MUST NOT change"
                         rf"(?: between two versions of the {re.escape(lx.record)})?\.", text)
        if not m:
            # `A task id MUST NOT change.` (Task's Invariant 8.2): the field alone, where the page's record has it
            m = re.fullmatch(r"An? ([\w ]+?) MUST NOT change\.", text)
            if not m or m.group(1) not in lx.fields:
                return None
        return [f.strip() for f in re.split(r",| and ", m.group(1)) if f.strip()]

    def unchanging(self, lab: str, text: str, fields: list[str], act: R.Action) -> Statement | None:
        """Unit `proof: one outcome is one line an action, and an unchanging field prints`, step 3: of an action that
        addresses a record by the key the call carries, every record the call writes carries, for each of the fields, the
        value of the record it addresses. None where the action does not carry the key (it addresses none)."""
        pr = self.pr
        lx = pr.lx
        for f in fields:
            if f not in lx.fields:
                raise Unstated(f"`{f}` is no field of the {lx.record} the page declares")
        fn, params = pr.function(act)
        if pr.kp(pr.key) not in [n for n, _ in params] or len(lx.keys) != 1:
            return None
        outcome = pr.pr.need(f"{pr.seam}.{camel(act.name)}Outcome")
        ws = pr.pr.need(f"{pr.seam}.{lower_camel(act.name)}Outcome_writes")
        wr = pr.write_ctor("record")
        binders = " ".join(f"({n} : {ty})" for n, ty in params)
        args = " ".join(n for n, _ in params)
        name = re.sub(r"\W+", "_", lab.lower())
        sname = f"{name}_unchanging_{act.name.lower().replace(' ', '_')}"
        a = pr.addressed
        hyps = [h for _, h in pr.bind()]
        concl = " /\\ ".join(f"{pr.fld(f, 'w')} = {pr.fld(f, a)}" for f in fields)
        txt = (f"(* {lab}, of [{act.name}]: {text} *)\n"
               f"Definition {sname} : Prop :=\n"
               f"  forall {binders} (before after : list {pr.rec_t}) ({a} : {pr.rec_t}) (out : {outcome}),\n"
               f"    (* the {lx.record} the call addresses: the first of the read's {lx.records} that carries the {pr.key} the call carries *)\n"
               + "".join(f"    {h} ->\n" for h in hyps).replace("(read)", "") +
               f"    {pr.fnref(fn)} {args} = inr out ->\n"
               f"    (* every {lx.record} the call writes carries the addressed one's value of each field *)\n"
               f"    forall w : {pr.rec_t}, In ({wr} w) ({ws} out) -> {concl}.")
        return Statement(lab, sname, txt, act.name, "")

    def host_fresh(self, field: str, fn: str) -> tuple[str, str] | None:
        """`... supply at the seam, for each [<Action>] call, a <field> no <record> has carried` (Session Capability
        requirement 14), where the printed call reads the <field> the host allocated: (the rule, the hypothesis)."""
        pr, lx = self.pr, self.pr.lx
        acc = f"{pr.seam}.read_allocated{camel(field)}"
        m = re.search(rf"^([A-Z][\w ]*? \d+): The (?:deployment|host) MUST supply at the seam, for each \[[\w ]+\] "
                      rf"call, an? {re.escape(field)} no {re.escape(lx.record)} has carried\b", pr.page_text, re.M)
        body = re.search(rf"^Definition {re.escape(fn)} :.*$", pr.pr.text[f"{pr.atom}_service"], re.M)
        if field == lx.key:
            return None   # the key: the store's put by key keeps it whatever the host supplies (Permissions' grant id)
        if not (m and acc in pr.pr.names and body and f"read_allocated{camel(field)}" in body.group(0)):
            return None
        return (f"{m.group(1)}: the host supplies a {field} no {lx.record} has carried",
                f"Forall (fun r : {pr.rec_t} => {pr.fld(field, 'r')} <> {acc} {pr.read_var}) ({pr.records()})")

    def run(self, owed_names: set[str]) -> tuple[list[Statement], list[dict]]:
        out, unstated = [], []
        self.pr.read_var = READS
        taken, unread = self.pr.read_rules()
        for lab, text in self.candidates():
            if lab in [t[0] for t in taken] + [u["label"] for u in unread]:
                continue   # a rule about what a read answers: stated of the read with the answers, or unstated by their form
            fields = self.unchanging_fields(text)
            if fields is not None:
                made = 0
                for a in self.writers():
                    try:
                        st = self.unchanging(lab, text, fields, a)
                    except Unstated as e:
                        unstated.append({"label": f"{lab}, [{a.name}]", "why": e.why})
                        continue
                    if st:
                        out.append(st)
                        made += 1
                if not made:
                    unstated.append({"label": lab, "why": "no action that writes addresses a record by the key the call carries"})
                continue
            try:
                name = self.read(lab, text, owed_names)
            except Unstated as e:
                unstated.append({"label": lab, "why": e.why})
                continue
            for a in self.writers():
                try:
                    out.append(self.kept(lab, text, name, a))
                except Unstated as e:
                    unstated.append({"label": f"{lab}, [{a.name}]", "why": e.why})
        # a rule of the state an invariant takes as holding of the read: every action keeps it, or the premise is owed
        done = {s.label for s in out}
        for lab, text, name in sorted({v for k, v in self.stands_with.items() if any(f"{v[2]} rt " in s.text for s in out)}):
            for a in self.writers() if lab not in done else []:
                try:
                    out.append(self.kept(lab, text, name, a))
                except Unstated as e:
                    unstated.append({"label": f"{lab}, [{a.name}]", "why": e.why})
        return out, unstated

    def module(self, stmts: list[Statement]) -> str:
        pr = self.pr
        head = [f"(* Generated from library/{pr.page.parent.name}/{pr.page.name} by tools/grace/rocq_statements.py: one "
                f"statement for each invariant",
                f"   read as a property of one read, and each action that writes, of the form `{KEPT}`,",
                f"   about the function Hydra's coder printed ({pr.svc})" + (", or any build of the action's type" if pr.any_build else "")
                + ". Never edited: a statement changes only when its rule",
                f"   or the printer does. *)",
                "",
                "Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.",
                f"Require Import {pr.ns} {pr.seam} {pr.svc}."]
        if self.read_from_answers:
            head.append(f"Require Import {pr.atom}_answer_statements.   (* the invariants the answers take as owed *)")
        if any(s.laws for s in stmts):
            head.append("Require Import host_laws.")      # what the host owes, each law with its rule (host_laws.v)
        head += pr.ordering_require([d for n, (_, d) in self.defs.items() if any(f" {n} rt " in s.text for s in stmts)]
                                    + [s.text for s in stmts])
        head += ["", self.store_text()]
        used = []
        for n, (lab, d) in self.defs.items():
            if any(f" {n} rt " in s.text for s in stmts):
                used.append(d)
        top, bottom = pr.any_section([s.text for s in stmts])
        return "\n".join(head + used + top + [s.text + "\n" for s in stmts] + bottom)


def pretest_of(page: Path) -> dict:
    p = subprocess.run([sys.executable, str(ROOT / "tools/grammar/grammar.py"), "pretest", str(page), "--no-locks"],
                       capture_output=True, text=True, check=True)
    return json.loads(p.stdout)


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print(__doc__)
        return 2
    page, printed = Path(argv[1]), Path(argv[2])
    pre = json.loads(Path(argv[argv.index("--pretest") + 1]).read_text()) if "--pretest" in argv else pretest_of(page)
    pr = Printer(page, pre, printed)
    stmts, unstated = pr.run()
    eff, eff_un = pr.run_effects()
    ans, ans_un = pr.run_form(pr.answers, pr.answer_statement)
    nots, nots_un = pr.run_form(pr.nots, pr.frame_statement)
    # the invariant form, last: an invariant the answers already take as owed is read from their module
    inv = Invariants(pr)
    kept, kept_un = inv.run({n for s in ans for n in s.owed})
    if "--out" in argv:
        Path(argv[argv.index("--out") + 1]).write_text(pr.module(stmts), encoding="utf-8")
    if "--out-dir" in argv:
        d = Path(argv[argv.index("--out-dir") + 1])
        (d / f"{pr.atom}_statements.v").write_text(pr.module(stmts), encoding="utf-8")
        (d / f"{pr.atom}_effect_statements.v").write_text(pr.module(eff, EFFECT), encoding="utf-8")
        (d / f"{pr.atom}_answer_statements.v").write_text(pr.module(ans, ANSWER), encoding="utf-8")
        (d / f"{pr.atom}_frame_statements.v").write_text(pr.module(nots, FRAME), encoding="utf-8")
        (d / f"{pr.atom}_invariant_statements.v").write_text(inv.module(kept), encoding="utf-8")
        if "--one-outcome" in argv:
            opened = pr.open_actions(argv[argv.index("--open") + 1] if "--open" in argv else None)
            pr.idle_list = pr.idle_named(argv[argv.index("--idle") + 1] if "--idle" in argv else None)
            (d / f"{pr.atom}_one_outcome.v").write_text(
                pr.one_outcome_module([("refusal", stmts), ("effect", eff), ("answer", ans), ("frame", nots), ("invariant", kept)],
                                      opened),
                encoding="utf-8")
            (d / f"{pr.atom}_one_outcome_bites.v").write_text(pr.one_outcome_bites(), encoding="utf-8")
            vs = pr.value_sets_module()
            if vs:
                (d / f"{pr.atom}_value_sets.v").write_text(vs + "\n", encoding="utf-8")
    if "--json" in argv:
        print(json.dumps({"form": FORM, "stated": [s.label for s in stmts], "unstated": unstated,
                          "effects": [s.label for s in eff], "effects_unstated": eff_un,
                          "answers": [s.label for s in ans], "answers_unstated": ans_un,
                          "frames": [s.label for s in nots], "frames_unstated": nots_un,
                          "others": pr.others, "also": pr.also,
                          "laws": {s.label: s.laws for s in stmts + eff + ans + nots if s.laws},
                          "owed": {s.label: [pr.owed_defs[n][0] for n in s.owed] for s in stmts + eff + ans + nots if s.owed},
                          "laws_wanted": pr.laws_wanted,
                          "kept": [s.name for s in kept], "kept_unstated": kept_un}, indent=1))
        return 0
    for u in unstated + eff_un + ans_un + nots_un + kept_un:
        print(f"{u['label']}: unstated — {u['why']}")
    for s in stmts + eff + ans + nots:
        if s.laws:
            print(f"{s.label}: takes what the host owes — {', '.join(s.laws)}")
        if s.owed:
            print(f"{s.label}: takes what the atom's invariants owe — {', '.join(pr.owed_defs[n][0] for n in s.owed)}")
    for w in pr.laws_wanted:
        print(f"{w['label']}: wants a law no rule of the page states — {w['law']}")
    forms: dict[str, int] = {}
    for o in pr.others:
        forms[o["form"]] = forms.get(o["form"], 0) + 1
    print(f"rocq_statements: {len(stmts)} of {len(pr.rules) + len(pr.seam_rules())} rules of the form `{FORM}` stated; "
          f"{len(eff)} statements of the form `{EFFECT}` for {len(pr.effects)} rules; "
          f"{len(ans)} of {len(pr.answers) + sum(1 for s in ans if s.any_fn)} of `{ANSWER}`; {len(nots)} of {len(pr.nots)} of `{FRAME}`; "
          f"{len(pr.others)} code-bearing rules in other forms; "
          f"{len(kept)} statements of `{KEPT}` for {len({s.label for s in kept})} invariants")
    for f, n in sorted(forms.items(), key=lambda x: -x[1]):
        print(f"  {n:3d}  {f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
