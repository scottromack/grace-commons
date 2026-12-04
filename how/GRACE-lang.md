---
title: GRACE lang
nav_order: 2
---

# GRACE lang v0.77 — Minimal Earned Grammar

GRACE is a small domain-specific language for specifying software behaviour, written as a controlled subset of English: a person reads it as plain English, and a machine parses it.

Grace UX is abstracted microcopy and interaction behavior derived from verified logical state.

NOTE: self-classification — this document obeys itself: fences classify by first line (Surface 18), everything outside fences and `Term` lines carries nothing (Surface 3), and this document's own vocabulary is Section 13's.

---

### 1. Core Principles

NOTE: What the grammar admits, who decides, and why it stays small: a form joins only when real patterns keep needing it, so hard behaviour is built from many short rules. The shortest rule in the library, from Recoverable Invocation: `yield 1: [Yield] MUST NOT write.`

```
Principle 1: The grammar MUST contain only forms earned by repeated use in real specifications.
Principle 2: The lock list MAY admit a form ONLY IF the form's concept recurs across specifications AND the concept satisfies contested.
Principle 3: The lock list MUST NOT admit a form on one occurrence.
Principle 4: The grammar MAY admit sugar.
Principle 5: The grammar MUST NOT admit inference.
Principle 6: Complexity MUST live in the number and arrangement of simple rules.
Principle 7: Complexity MUST NOT live in the grammar of one rule.
Principle 8: The maintainer MUST decide EVERY admission under Principle 2.
Principle 9: A specification MUST declare the specification's domain meaning.
Principle 10: A specification MUST NOT declare grammar meaning.
Principle 11: A writer MUST declare a meaning locally ONLY IF the domain forces the declaration.
Principle 12: The corpus MUST NOT carry a retired form outside a historical record.
Principle 13: A code span MAY name a retired form.
Principle 14: The maintainer MAY mark a retirement closed ONLY IF no use of the retired form EXISTS outside the historical records.
Principle 15: The grammar MUST express a form in the most natural English that keeps the form's meaning exact.
Principle 16: A writer MUST express a name and a rule in the most natural English that keeps the meaning exact.
Principle 17: IF the most natural wording leaves the meaning inexact THEN the grammar and a writer MUST keep the meaning exact.
```

Term contested: the concept's free-prose expression drifted, was read two ways, OR produced a finding.

Term maintainer: the human in charge of the corpus; decides admission.

Term corpus: every file the repository tracks — the specifications, this document, the teaching pages, the agent instructions, the format guide, the generated views and the demos.

Term retired form: a notation a rule of this document forbids, or one the Changes section records as replaced.

Term retirement: the change that forbids a form, open from the version that records it until the maintainer marks it closed under Principle 14.

Term historical record: a dated entry on a page whose front matter names Project Log as its parent, a dated entry in the register in `governance.md`, a dated entry in a specification's Decisions section (in its history file since 2026-11-16), or a dated entry in this document's Changes section; the undated text around such an entry is not one, and neither is an open Ledger line, which is live work.

WHY:
The test is the concept, not the token; recurrence alone admits noise (*Measure the form, not the word*, `pressure-testing.md`). The council advises and never admits; its process is `governance.md`'s, not the grammar's. *Notation is law*: a retired form survives nowhere a reader learns it, because a half-done retirement is itself the defect. Local specs declare domain meaning; a spec that restates a grammar-owned concept adds a second owner for something it does not own. Natural wording is the default and meaning is king: the instances stand where they are, sugar that shortens a rule and may not add to it (Sugar 2), and Strict Caveman, which gives up a natural turn, the pronoun, where meaning needs it.

---

### 2. Surfaces

NOTE: Every line of a pattern is of one kind: a rule, or an explanation on a line that opens `WHY:`, `UX:`, `NOTE:` or `PROVISIONAL:`. This section says how a reader and the parser tell the kinds apart, and which kind binds a system. A rule stands in a code block, as in Approval Step: `State 8: A step MAY carry reason.`

Term surface: normative | `WHY:` | `UX:` | `PROVISIONAL:` | `NOTE:` | nothing (a line outside every fenced block and outside a `Term` declaration).

```
Surface 1: EVERY line MUST belong to exactly one surface.
Surface 2: The parser MUST read an unprefixed line in a normative block as normative.
Surface 3: The parser MUST NOT read a line outside a normative block as normative.
Surface 4: EVERY normative line MUST parse.
Surface 5: A normative line MUST state `WHAT`.
Surface 6: WHY: MUST NOT create, satisfy or alter an obligation, an enumeration or a reverse-diff result.
Surface 7: A reader MUST NOT infer a normative line from WHY:.
Surface 8: A human or a language model MAY generate WHY: from a normative line.
Surface 9: A writer MAY regenerate or discard WHY: at any time.
Surface 10: UX: MUST NOT create behavior absent from every normative line.
Surface 11: UX: MUST NOT alter normative meaning.
Surface 12: A reader MUST NOT infer a normative line from UX:.
Surface 13: A writer MAY write UX: warm, explanatory or context-specific.
Surface 14: A provisional form MUST NOT carry normative force.
Surface 15: The parser MUST ignore WHY:, UX:, NOTE: and PROVISIONAL: lines.
Surface 16: A system MUST obey EVERY normative line.
Surface 17: A system MUST NOT obey WHY:, UX: or NOTE:.
Surface 18: The parser MUST classify a bare fence by the block's first line: a labelled rule opens a normative block; a tombstone opens a normative block, in the spec and in the section titled Deleted rules of the spec's history file; a surface prefix opens that surface; a signature opens a signature block.
Surface 19: The parser MUST reject a fenced block that carries a labelled rule under a first line that opens no normative block and no surface.
Surface 20: The parser MUST read a signature block as a declaration.
Surface 21: The parser MUST read EVERY other fenced block as the surface nothing.
Surface 22: A surface prefix on a block's first line MUST cover every line of the block.
Surface 23: A surface prefix on a later line of a normative block MUST cover that line alone.
Surface 24: The parser MUST read a line outside every fenced block and outside every declaration as the surface nothing.
Surface 25: The parser MUST read a term entry as the surface nothing.
Surface 26: The parser MUST resolve a bracket marker to the declaration the marker names.
Surface 27: A term entry MUST NOT carry an obligation.
Surface 28: A writer MUST write EVERY block the parser classifies in a bare fence.
Surface 29: A rule MUST name another specification by the specification's name alone.
Surface 30: A writer MUST NOT write a name the specification declares in a code span.
```

Term normative block: a fenced block of labelled rules, a `Term` declaration, or a signature block — a spec's whole normative surface (the entry *The normative surface* in `spec-format.md`).

Term code span: text between backticks outside a fence; it quotes literal text — a code spelling, an expression, a file name, a wire token on a `Projection:` line, a form quoted as a form — and never marks a name, which a reader knows by its declaration rather than by its type.

Term bare fence: a fenced block whose opening line carries no info string — the one fence kind a normative block, a surface block and a signature block take; a block's first line, not its fence, says which it is.

Term term entry: a Terms registry entry — a heading, prose and a `Kind` line — the reader's copy of a declaration (the section titled *The term entry* in `spec-format.md`).

Term bracket marker: `[Name]` in prose or in a rule, naming an action or a term the specification declares, and the link line that lands it on the name's term entry; a pointer to the declaration, never a second copy of the declaration. Another specification is named without brackets — a rule sits in a fence, where a link does not render, so `[Permissions](../permissions.md)` there reads as a bracket marker with nothing to resolve to.

Term signature block: a bare fence whose first line is a signature, in the signature form, one signature per action and one or more per block; each signature is the declaration of that action's outcomes, read as the value set the action's rules land on.

Term normative: unprefixed Strict Caveman (Section 20) inside a normative block, other than a tombstone.

Term run: one execution of a system.

Term conformance failure: a run that violates a rule.

Term obey: a system obeys a rule when every run of the system satisfies the rule's obligation under the rule's condition; a run that does not is a conformance failure, decided from records by the spec's acceptance checks (Generation acceptance: `spec-format.md`); an inequality rule (Timing 9) obliges the party that binds the terms; a rule whose subject is not an agent is a constraint on the writer.

Term MAY rule: a rule under MAY; a system satisfies a MAY rule vacuously, and a MAY rule obliges nothing, except that a MAY rule carrying an ONLY IF tail leaves the act unpermitted wherever the tail's condition does not hold (Timing 12).

```
NOTE: a fragment, not a rule — no label, no actor, no modal; the tail alone:
      close intent ONLY AFTER hold_bound
```

```
WHY:
The sweep waits for the longer of two possible holders, so an intent record is never closed mid-write by another invocation.
```

```
UX:
We are still checking whether this action completed.
Please do not submit it again yet.
```

```
PROVISIONAL:
open_invocations IS DERIVED FROM journal.
```

Term hold_bound: max(completion_bound, (closure_latency + journal_write_bound)).

NOTE: hold_bound is the example's term; the arithmetic lives in the declaration, never in the rule (Closed vocabulary 9).

---

### 3. WHAT / WHY / HOW

NOTE: The three things a pattern says: what the system does (its rules), why (WHY: lines) and how it reads to a person (UX: lines). A rule says the what, as in Recurrence: `Operation 30: [End] MUST answer ok.`

NOTE: Normative = WHAT; WHY = WHY; UX = HOW. Only the normative line binds a system (Surface 16, Surface 17); WHY and UX are downstream and disposable.

---

### 4. Direction of Generation

NOTE: Which way writing may flow between a rule and the words that explain it, so the rules stay the one source of truth. A rule that stands alone, from Comment: `Operation 15: [Edit] MUST answer ok.`

```
Direction 1: A writer MAY generate WHY: from a normative line.
Direction 2: A writer MAY generate UX: from a normative line.
Direction 3: A writer MUST NOT generate a normative line from WHY:.
Direction 4: A writer MUST NOT generate a normative line from UX:.
Direction 5: A drafter MAY use fuzzy intent while drafting.
Direction 6: A written normative rule MUST stand alone and pass every check this grammar declares.
Direction 7: A writer MUST NOT keep fuzzy intent as a source of truth.
```

---

### 5. Core Rule Shape

NOTE: The shape of every rule: a label, then one sentence with a subject, a fixed word such as MUST, a verb and an object. Its subsections hold the label families, the casing, the standard sentences and the fixed words, whose key opens this page. From Favorite: `Operation 8: [Mark] MUST answer ok.`

Term statement shape: subject modal verb object | subject modal verb object tail | `IF condition THEN statement` | `WHEN condition:` followed by statements | quantifier subject modal verb object | `subject IS AUTHORITATIVE FOR proposition`.

Term object: a declared identifier, or an enumeration introduced by EXACTLY ONE OF naming the outcomes among which exactly one holds.

Term label: the rule's label family, three words at most, then the rule's number under that name — `Principle 1`, `Non-goal 4`, retention_policy 2; under a heading that carries its own number, that number, a dot and the rule's number — `Invariant 2.3`, `record_action step 3.2`; a WHEN child adds a lower-case letter — `Take 2a`; unique within a spec.

Term label family: the name of the heading a rule sits under, in the heading's own words, singular; on a specification in the tree order (the section titled The tree order in `spec-format.md`), a family the table titled Rule families in `spec-format.md` lists is the family of a rule wherever the rule stands, and any other family is still the heading the rule sits under.

Term rule form: `LABEL: statement` on one line, or `LABEL: WHEN condition:` followed by indented child rules each in rule form.

Term child: a rule inside a WHEN block.

Term citation: a parenthesis that closes a rule and names rules, sections or documents, each label carrying the label's number, as `(Execution Contract Read 1)` or `(Operation 3, Invariant 2.1)`.

Term arm payload: the names an answer's arm carries in parentheses against the arm's name, as `invalid-request(step-3)`; a call written with its inputs, as `take((kind, act key), invocation id, invocation completion bound)`, is spelled the same way.

```
Rule shape 1: EVERY rule MUST carry a label.
Rule shape 2: EVERY statement MUST match one statement shape.
Rule shape 3: A normative sentence MUST carry exactly one obligation.
Rule shape 4: A writer MUST write a copula enumeration as a value-set declaration.
Rule shape 5: A writer MUST NOT write a copula enumeration as a rule.
Rule shape 6: EVERY rule MUST match the rule form.
Rule shape 7: A label MUST name the label's family.
Rule shape 8: A label MUST NOT carry an abbreviation.
Rule shape 9: A writer MUST write a citation only at the rule's end.
Rule shape 10: A writer MUST write an arm's payload, and a call written with the call's inputs, in a code span.
Rule shape 11: A writer MUST NOT write a parenthesis in a rule outside a citation or a code span.
Rule shape 12: A writer MUST join a list of subjects with lower-case and.
Rule shape 13: The parser MUST read one subject's predicates joined by AND, and a list of citations a tail names, as one obligation.
```

NOTE: a copula enumeration is *X is one of a, b, c*.

NOTE: the forms Rule shape 9 through 13 settle, from the grammar's run over the corpus: a citation mid-rule, `(Execution Contract Read 1) THEN ...`, moves to the rule's end; `invalid-request(step-3)` and `act-in-flight(invocation id)` sit in a code span; a tuple such as `(kind, act key)` sits in a code span, and a gloss in parentheses is rephrased; `[Assign], [Recall] and [Reassign] MUST append ...` joins its subjects in lower case, since upper-case AND joins a condition's clauses and an object's members; `a consent id that DOES NOT EQUAL blank AND DOES NOT EXCEED the string cap` and `PER Execution Contract Logic confinement 3, Execution Contract Logic confinement 14 AND Execution Contract Logic confinement 16` are each one obligation.

WHY:
Rule shape 9 through 13 are v0.76's, the maintainer's ruling of 2026-11-27, 8:02 to 8:06 AM Central, on the grammar's run over the corpus: a citation that stands mid-rule cuts the statement in two, and the parser reads a closing citation alone, as `tools/grace/normalize.py` lowers a rule's cited field; an arm's payload against the arm's name is a spelling, so the payload sits in a code span as other spellings do (Earned vocabulary 16); a list of one subject's predicates, or of citations, adds no act, so the list obliges once.

A label is read by people before a parser: *Non-goal 4* says where to look, *NG4* says nothing. Never mint an acronym (the entry *Never mint an acronym* in `spec-format.md`). In the section shape a rule's family is the heading it sits under, so Rule shape 7 reads as it read through v0.74; in the tree order a rule stands where its subject is first used, an Identity rule after the term entry of the field it rules over, and its standard family names it there (v0.75, the maintainer's approval of the tree order on 2026-11-18 and his question the same day, "should the parser be that brittle?").

#### Standard label families

Term standard label family: a label family the table titled Rule families in `spec-format.md` lists.

```
Standard label 1: The table titled Rule families in `spec-format.md` IS AUTHORITATIVE FOR the standard label families.
Standard label 2: A specification MUST NOT redeclare a standard label family.
Standard label 3: A label family outside the standard set MUST carry the meaning of the heading the family names.
Standard label 4: A label family three specifications name MUST stand as a promotion candidate.
Standard label 5: The lock list MUST NOT promote a label family two specifications name.
Standard label 6: The maintainer MUST decide EVERY promotion.
Standard label 7: A promotion MUST rest on a drift pass finding the candidate's specifications carrying one concept.
Standard label 8: A promotion MUST declare the promoted family's meaning EXACTLY ONE time.
Standard label 9: A promoted family MUST take the family's position PER the section titled Heading standard in `spec-format.md`.
Standard label 10: The grammar MUST NOT rank a standard label family beside the family's position.
Standard label 11: A specification MAY omit a standard label family ONLY IF the section titled Heading standard in `spec-format.md` does not require the family's heading.
Standard label 12: A specification carrying two standard label families MUST order the families PER the section titled Heading standard in `spec-format.md`.
Standard label 13: A rule of the Invariant family MUST claim only what holds in EVERY reachable state.
Standard label 14: A rule of the Invariant family MUST NOT oblige an act.
Standard label 15: A rule of the Invariant family MUST claim only what holds of the records the rule's specification keeps.
Standard label 16: A rule over a thing the rule's specification does not keep MUST stand in the Capability requirement family.
```

NOTE: the promotion census is `tools/grace/cites.py --drift`'s, checked by `lint.py`'s `W-stale-census`; this NOTE carries no counts of its own, and standing as a candidate is not being promoted (Principle 8, restated by Standard label 6).

NOTE: a pattern writes a move as what may not happen, *a cancelled status MUST NOT move to active*, or as where a record stands, the State family's EXACTLY ONE OF, never as a move a record owes; `tools/grace/check.py`'s `R-invariant-move` gates `MUST move` inside the Invariant family (Standard label 14).

WHY:
Standard label 4 through 8 are the promotion path; the threshold is a count because the grammar carries no `≥`. Standard label 7 is the gate that matters: three names prove recurrence and nothing about meaning — the drift pass separates *the same word* from *the same concept*. Standard label 9 and 10 settle position from the dependence order a spec's sections already follow; Standard label 11 and 12 let an instrument read a spec's shape without a spec declaring it. A family carries meaning the rule's own words leave out, and declaring the families once makes that meaning owned rather than conventional (Principle 9 through 11). They are declared beside the heading tables rather than here because a family is the label of a heading: one list, in the document that owns the headings, where the instruments already read them, and two lists of one thing drift. Standard label 13 and 14 keep a safety claim from reading as a liveness claim: *A status MUST move from pending to …* obliges every pending record to move, so a pending record nobody resolves breaks a rule meant only to say which way a move goes. Standard label 15 and 16 keep an invariant something the records can falsify (Scott, 2026-12-01 12:04 PM Central, on the open question of the world-scope invariant): a rule about what the specification cannot observe, as every transmission of a subject's data, is the deployment's to meet, counted on its own line by `tools/harness/coverage.py` and never as checked or proved, and inside an app a bond closes the half the app can reach.

#### Casing tiers

Term reserved token: a modal, a quantifier, a condition operator, a tail, IF, THEN, WHEN, IS AUTHORITATIVE FOR, one of the reserved grammar verbs, a surface prefix, or a diff result — each declared elsewhere in this document and cited here (Closed vocabulary 15); what each fixed word of a rule means is its one line under The fixed words, below.

Term casing tier: upper case | title case | sentence case | lower case.

Term domain identifier: a record verb, a value-set member, a field name or an action name — a name the specification declares rather than the grammar.

```
Casing 1: The grammar IS AUTHORITATIVE FOR the casing tiers.
Casing 2: EVERY reserved token MUST carry upper case.
Casing 3: The parser MUST NOT read a lower-case token as a reserved token.
Casing 4: EVERY bracket marker MUST carry title case.
Casing 5: EVERY domain identifier MUST carry lower case.
Casing 6: The parser MUST read a token's tier from the token's case.
```

WHY:
The tiers were already in force and declared nowhere, which is why the cheap tier checks work at all: lower case is the tell. Casing 3 is the load-bearing one — a lower-case `and` is English and carries no operator, so prose stays legal and the drift becomes visible without a new prohibition. A family's casing is not this section's to set (Rule shape 7 owns it) but the tier set must contain sentence case, or Casing 6 has no tier for the corpus's commonest family casing; families named as compound identifiers are Casing 5 winning, not exceptions. Casing 6 is what the tiers buy: a parser classifies by shape before lookup. The census that admitted this and the drift numbers are `cites.py --drift`'s.

#### The fixed words

What each fixed word of a rule means, one plain line each, written once here: every other sentence of this document that touches a word's meaning points here, and a tool finds a word's line as the `Term` line under this heading that names the word in upper case; the site builds the key that opens this page, `#the-fixed-words`, from these lines. Where a word may stand in a rule is the section that declares it.

Must and may:

Term MUST: it has to happen. Anything else is a defect.

Term MUST NOT: it is never allowed.

Term MAY: allowed, not required. Doing it and not doing it are both fine.

How many:

Term EVERY: each one, no exceptions.

Term EXACTLY ONE: one, and only one.

Term EXACTLY ONE OF: one, and only one, of the outcomes named.

Conditions:

Term IF: starts the condition a rule depends on.

Term THEN: starts what the rule requires when that condition is so.

Term WHEN: starts a group of rules that all apply under one condition.

Term EXISTS: the thing is there. Said of a record or an event, never of a value.

Term EQUALS: the two values are the same.

Term DOES NOT EQUAL: the two values are different.

Term IS IN: the value is one of the set.

Term IS NOT IN: the value is not one of the set.

Term EXCEEDS: is more than. Said of amounts and counts, never of times.

Term DOES NOT EXCEED: is the same or less.

Term PRECEDES: comes earlier in time.

Term DOES NOT PRECEDE: comes at the same time or later.

Term AND: both parts are so.

Term OR: at least one part is so. Both may be.

Endings of a rule:

Term ONLY AFTER: not until the named thing has happened.

Term ONLY IF: only when the condition is so.

Term WITHIN: by the time the named span has run out.

Term PER: as the named rule or definition says.

Term BEFORE: earlier than the named thing. Used only to forbid, as MUST NOT ... BEFORE.

Authority:

Term IS AUTHORITATIVE FOR: is the one source that settles the named fact.

#### Standard sentences

Term data claim: a rule that says what a specification's records hold whatever any call does — a key, a key within an owner, a link or a range.

Term key: two records of one record type never carrying one value of one field.

Term key within an owner: two records of one record type that one record of another record type carries never carrying one value of one field.

Term link: a field of every record of one record type naming a record of a record type.

Term range: a field of every record of one record type holding a whole number of one or more, `positive`, or of zero or more, `whole`, the bound named by a term the specification declares.

Term record type: a record a specification keeps, declared in a term entry of Kind Type, each of the record's fields a term entry of Kind Field whose `Field of` line names the record type (the section titled The term entry in `spec-format.md`).

Term standard sentence: the one sentence form of a data claim, Standard sentence 1 through 4; in a form, `<Type>` and `<Owner>` are record types the specification declares, `<Type>s` the record type's regular English plural (lines, categories, boxes), `<field>` a field of the record type the sentence names (in a link, of the record type either side names, since a record carrying another record's id carries that record's field), and `<Term>` a term the specification declares whose name opens with the bound's word, as positive count and whole amount do.

```
Standard sentence 1: A writer MUST write a key as `Two <Type>s MUST NOT share a <field>`.
Standard sentence 2: A writer MUST write a key within an owner as `Two <Type>s one <Owner> carries MUST NOT share a <field>`.
Standard sentence 3: A writer MUST write a link as `EVERY <Type>'s <field> MUST name a <Type>`.
Standard sentence 4: A writer MUST write a range as `EVERY <Type> MUST carry a positive|whole <Term> as the <Type>'s <field>`.
Standard sentence 5: A specification MUST declare EVERY record the specification keeps as a record type.
Standard sentence 6: A writer MUST name a record type in the `Field of` line of EVERY term entry of Kind Field.
Standard sentence 7: A writer MUST NOT write a data claim in a sentence other than the data claim's standard sentence.
Standard sentence 8: The parser MUST read EVERY standard sentence as the data claim the sentence's form names.
```

NOTE: the forms in use, from Cart: `Two lines one cart carries MUST NOT share an item reference.`, `EVERY line's cart id MUST name a cart.`, `EVERY line MUST carry a positive count as the line's quantity.` The variants they replace, found by the trial that generated the data half of a pattern from the IR (2026-11-19): fields declared `Field of: Permissions`, where Permissions is the pattern's own name and no record type; and one key said four ways, `Two lines one cart carries`, `Two grants`, `Two distinct landed events`, `Two events in the log`.

NOTE: a key over several fields, a key over some of a record type's records (`Two active subscriptions`) and a link to a constituent's record from a composition have no standard sentence yet; `tools/linter/lint.py` reports each as said another way, and the maintainer decides its form.

WHY:
One claim, one sentence: a reader, the IR and a generator of the data half read a key, a link or a range in one form, so the generator needs no code for any one pattern. The form is admitted under Principle 2: the concept recurs across the specifications and is contested, read two ways by the generator that met the variants, and the maintainer decided on 2026-11-19 at 9:39 PM Central (Principle 8). Standard sentence 7 opens a retirement (Term retirement) of every other way of saying a data claim, which the reorganisation sweep closes one pattern at a time; `lint.py`'s `Y-key-sentence`, `Y-owner-key-sentence`, `Y-link-sentence`, `Y-range-sentence` and `Y-record-type` report each one left and stay advisory until the sweep is done, and `tools/grace/ir.py` reads each standard sentence into the IR's keys, links, ranges and records (Standard sentence 8). A link's field may be the linked record type's, since one term entry names one field, and the record that carries another record's id carries that record's term entry.

---

### 6. Earned Vocabulary

NOTE: The words a condition may use, and the one way to say each thing: a missing value, a value in a set, two instants compared, and the nouns every pattern shares. From Approval Step: `Operation 4: IF scope EQUALS blank THEN [Submit] MUST answer invalid-request.`

Term quantifier: EVERY | EXACTLY ONE | EXACTLY ONE OF — each word's meaning its line under The fixed words.

Term modal: MUST | MUST NOT | MAY — each word's meaning its line under The fixed words.

Term condition operator: EQUALS | DOES NOT EQUAL | EXISTS | IS IN | IS NOT IN | EXCEEDS | DOES NOT EXCEED | PRECEDES | DOES NOT PRECEDE | AND (flat) | OR (flat) — each word's meaning its line under The fixed words.

Term blank: a value that is absent, empty, or carries only whitespace, code points with the Unicode White_Space property as Unicode 6.3 and every later version define it (U+180E, the Mongolian vowel separator, has none since 6.3) — a caller's input, a stored field or a deployment setting that holds nothing.

Term absence form: `no thing EXISTS`, with a preposition phrase after EXISTS where one places the thing — `for` and the identifier where one names the thing, or another preposition, as `EXISTS among two verifications`, `EXISTS under the grant`, `EXISTS between the two commits` — the one way a condition says a record, an event or a condition is not there.

Term predicate: a condition's clause carrying a verb the specification declares, with the verb's subject and the verb's object, as `the database refuses the write`.

Term relative comparison: a phrase whose relative clause, opened by whose, that or which, carries a condition operator, as `a workflow whose current state IS IN the terminal states` or `a consent id that DOES NOT EQUAL blank`; the parser reads the comparison as the comparison of the subject, the object or the clause the phrase stands as.

Term proper name: a name the English dictionary the grammar reads (the Grammatical Framework's DictEng) writes capitalised, as European or Monday.

Term rule symbol: a character a rule's own text does not carry — the section sign, the arrow, a brace, the bar, an angle bracket, the en dash, the slash, the asterisk; a section is *the section titled X*, a map entry *k mapped to v*, a call's answer *answering x*, a record *carrying a, b and c*, a range of steps *steps 2 through 5*, and a code spelling such as a template sits in a code span.

Term arithmetic operator: `+` | `-` | `*` | `/` — addition, subtraction, multiplication and division, with their usual meaning; nothing is read by precedence, since every operator sits in the operator's own pair of parentheses, and the parser reads `×` as `*`.

Term operand: a declared field, a declared term or a number inside declared arithmetic, never a negative literal — a negative constant is a named term (Closed vocabulary 34).

Term declared arithmetic: arithmetic in a declaration's definition, where every operator sits with the operator's two operands inside the operator's own pair of parentheses, a single operator included, and a pair may hold another pair, as in `(read_bound + (2 * journal_write_bound))`; a function such as max may enclose declared arithmetic, as in `max(completion_bound, (closure_latency + journal_write_bound))`.

Term rounding: rounded down | rounded up | rounded to nearest with ties to even — named after the division a declaration carries, as `Term average: (total / count), rounded down.` names rounded down.

Term rule noun: a noun the rules of every specification share, declared once here — call, answer, write, input, field, instant, act, clock, instance, section.

Term call: one invocation of an action, carrying the inputs the caller supplied.

Term answer: what an action returns to a call — one arm of the action's signature.

Term write: one change a system makes to a database.

Term input: a value a call supplies to an action, named in the action's signature.

Term field: a named part of a record.

Term instant: a point in time, as the clock a specification reads gives it.

Term act: something an actor or a pattern does that its records account for — a commit, a suspension, a purge; the specification's own declarations say which.

Term clock: a source of instants — the deployment's, read at a specification's seam, or one an auditor supplies.

Term instance: one deployed copy of a pattern, or of a database a pattern is routed to.

Term section: a titled part of a document, cited as *the section titled X*.

```
Earned vocabulary 1: A condition MUST NOT mix `AND` and `OR`.
Earned vocabulary 2: A writer MUST route a mixed condition through a declared term.
Earned vocabulary 3: A rule MUST NOT carry `OR` in an obligation or between obligations.
Earned vocabulary 4: A writer MUST write an exclusive choice as `EXACTLY ONE OF`.
Earned vocabulary 5: A condition MUST NOT nest.
Earned vocabulary 6: A writer MUST write a thing's absence in the absence form.
Earned vocabulary 7: A writer MUST write a missing value as `value EQUALS blank`.
Earned vocabulary 8: A writer MUST NOT write EXISTS with a value as the subject.
Earned vocabulary 9: A writer MUST write membership in a set as `value IS IN set`.
Earned vocabulary 10: A writer MUST write a value outside a set as `value IS NOT IN set`.
Earned vocabulary 11: A writer MUST write a field a write sets as `field set to value`.
Earned vocabulary 12: A writer MUST NOT write `=` in a rule.
Earned vocabulary 13: A specification MUST NOT write a `Term` declaration for a rule noun.
Earned vocabulary 14: A writer MUST write a rule noun under the rule noun's own name.
Earned vocabulary 15: A writer MUST write a test of a record's state as a value test, `the record's state EQUALS member`.
Earned vocabulary 16: A writer MUST NOT write a rule symbol in a rule outside a code span.
Earned vocabulary 17: A writer MUST write the negative of EXCEEDS as DOES NOT EXCEED.
Earned vocabulary 18: A writer MUST compare two instants with PRECEDES.
Earned vocabulary 19: A writer MUST write the negative of PRECEDES as DOES NOT PRECEDE.
Earned vocabulary 20: A writer MUST NOT compare two instants with EXCEEDS.
Earned vocabulary 21: The parser MUST read `the call supplies an optional input` as `the optional input DOES NOT EQUAL blank`.
Earned vocabulary 22: The parser MUST read `the call omits an optional input` as `the optional input EQUALS blank`.
Earned vocabulary 23: A writer MAY write a condition's clause as a predicate.
Earned vocabulary 24: A subject, an object or a clause MAY carry one relative comparison.
Earned vocabulary 25: A phrase MAY carry could or cannot, stating what is possible and obliging nothing.
Earned vocabulary 26: A rule MAY carry a proper name.
Earned vocabulary 27: The parser MUST read a name on an action's signature, in a rule about that action, as the value the call carries.
Earned vocabulary 28: The parser MUST read `the <name> the call carries` and `a supplied <name>` as Earned vocabulary 27 reads the name.
```

WHY:
Earned vocabulary 27 and 28 are v0.77's, the maintainer's ruling of 2026-11-28, 2:44 PM Central ("yes to all six", on the language fixes the to-do app's lowering measure found): `IF the list id EQUALS blank` in List Operation 1 names the list id the call carries, as `the list id the call carries` and `a supplied ttl` do in other specifications, and twelve rules of the to-do app's atoms rest on reading it so. The longer spellings stay legal and mean the same.

Earned vocabulary 23 through 26 are v0.76's, the maintainer's ruling of 2026-11-27, 8:02 to 8:06 AM Central. A predicate is the corpus's commonest condition, `IF the database refuses the write`, 382 rules when the grammar first read the corpus: a declared verb reads one way, and rephrasing each as a comparison buys nothing. A relative comparison names a thing by a test, `a value that DOES NOT EQUAL blank`; one to a subject, an object or a clause, because the phrase *a field whose value EQUALS blank* reads the same as the comparison of *a field whose value* with blank, and a second operator in one phrase has two readings. Could and cannot inside a phrase say what is possible, `every code that could land on more than one side of the commit`, and the three modals stay the only obligations. A proper name is the dictionary's, never minted: *European* in *the European Union*; a negative number stays a named term (Closed vocabulary 34).

One operator, one sense, each sense its line under The fixed words (section 5): EXISTS for a thing, EQUALS blank for a missing value, IS IN for a set. The operators are English words so a rule read aloud says what it means. `=` and `|` stay only where a value set is declared. The rule nouns are the grammar's for the reason blank is: every spec's rules lean on them, so a declaration in each spec would redeclare a constituent's term (Closed vocabulary 17); words a spec declares for itself stay the spec's. Renamed second senses (*argument*, State Machine's *instance*, Party Identity's *identifier*, Audit Trail's *tail*, bare *section* beside *critical section*) are history, in the Changes section.

---

### 7. Earned Tails

NOTE: The endings that narrow a rule: ONLY AFTER, ONLY IF, WITHIN, PER and BEFORE. From Audit Trail: `Invariant 1.2: [Record Action] MUST NOT append BEFORE attesting.`

Term tail: `ONLY AFTER term` | `ONLY IF condition` | `WITHIN term` | `PER term` | `BEFORE term` (under MUST NOT only, Timing 5) — each word's meaning its line under The fixed words.

```
Tail 1: A reader MUST NOT infer beyond a tail's text.
```

WHY:
ONLY IF is admitted by Principle 2: the concept recurs, and the repair finding is the contested half. `ONLY UNDER` is provisional (Section 18): no controlled use, no finding.

```
NOTE:
/people MAY serve actor ONLY IF invite_actor EXISTS OR grant_permission EXISTS.
```

---

### 8. Timing and Bounds

NOTE: How a rule says when, and how much: an order between two acts, a deadline, a window to finish in, and a bound that must hold, each in one form. From Money: `Invariant 4.1: The leftover MUST NOT EXCEED the short count.`

```
Timing 1: A writer MUST write a positive lower-bound ordering as `actor MUST action ONLY AFTER term`.
Timing 2: The parser MUST normalize `actor MUST action AFTER term` to `actor MUST action ONLY AFTER term`.
Timing 3: The parser MUST normalize `actor MAY action AFTER term` to `actor MAY action ONLY AFTER term`.
Timing 4: A writer MUST NOT write `AFTER` under `MUST NOT`.
Timing 5: A writer MUST write a forbidden-before ordering as `actor MUST NOT action BEFORE term`.
Timing 6: A writer MUST NOT write positive `MUST … BEFORE`.
Timing 7: A writer MUST write a deadline as `IF measure EXCEEDS bound THEN actor MUST NOT action`.
Timing 8: A writer MUST write a completion window as `actor MUST action WITHIN bound`.
Timing 9: A writer MUST write ≥ as `term MUST NOT EXCEED term`.
Timing 10: A writer MUST NOT write `AT LEAST`.
Timing 11: A writer MUST NOT write `STRICTLY`.
Timing 12: A writer MUST write a strict lower bound as `actor MAY action ONLY IF term EXCEEDS term`.
Timing 13: A reader MUST NOT infer timing from rule order.
```

WHY:
`run_floor MUST NOT EXCEED run_bound` means `run_bound ≥ run_floor`. Timing 12 is no new form — a permission gated on a condition. A bound whose two readings, at or past, make different rules real is written by Timing 9 or Timing 12, so equality falls on a named side and no specification restates it. Positive `MUST … BEFORE` smuggles a liveness claim into an ordering claim; liveness goes through WITHIN.

---

### 9. WHEN Blocks

NOTE: One condition over several rules: a WHEN line, then the rules it governs, indented under it. From Recoverable Invocation, a block's first line: `resolve 14: WHEN no closing stands:`

```
WHEN block 1: The parser MUST read EVERY child of a WHEN block as an independent rule.
WHEN block 2: A reader MUST NOT infer ordering among the children of a WHEN block.
WHEN block 3: A WHEN block MUST NOT nest.
```

```
NOTE:
WHEN condition:
    statement
    statement
    ...
```

---

### 10. Authority

NOTE: How a pattern names the one source that settles a fact, and how another pattern cites it. From Event Log: `Invariant 7.2: sequence number IS AUTHORITATIVE FOR the stream's order.`

```
Authority 1: A writer MUST write authority as `subject IS AUTHORITATIVE FOR proposition`.
Authority 2: A synonym MUST NOT carry authority semantics.
Authority 3: Two rules MUST NOT claim authority for one proposition.
Authority 4: The parser MUST treat two propositions as one proposition ONLY IF the propositions normalize identically (Reverse diff 3).
Authority 5: A citing spec MUST name the owner.
Authority 6: A citing spec MUST NOT restate the rule.
```

WHY:
No synonym carries authority semantics. Authority 3 reads *two rules*, covering both altitudes — a proposition owned twice across specs and one owned twice inside one, the common case. A spec pays for a proposition once; deleting the first copy breaks Hard invariant 16, which makes the rule mechanical. IS AUTHORITATIVE FOR is an introduced form, not a discovered one, and the grammar's one labelled exception to Principle 1.

---

### 11. Hard Invariants (parser-enforced)

NOTE: The checks the parser makes on its own, and refuses a pattern for: a rule with no subject, a pronoun, two duties in one sentence, a nested WHEN and the rest. An absence written the one way the parser reads it, from Favorite: `Operation 11: IF no favorite EXISTS for the pair THEN [Unmark] MUST NOT write.`

```
Hard invariant 1: The parser MUST reject an unprefixed line in a normative block that does not parse.
Hard invariant 2: The parser MUST reject a normative rule with no explicit subject.
Hard invariant 3: The parser MUST reject a normative rule with no explicit modal where the statement shape requires one.
Hard invariant 4: The parser MUST reject a normative rule carrying a pronoun.
Hard invariant 5: The parser MUST reject a normative sentence carrying two obligations.
Hard invariant 6: The parser MUST reject a nested WHEN block.
Hard invariant 7: The parser MUST reject a condition mixing `AND` and `OR`.
Hard invariant 8: The parser MUST reject `OR` outside a condition or a term declaration.
Hard invariant 9: The parser MUST reject `BEFORE` outside `MUST NOT`.
Hard invariant 10: The parser MUST reject `AFTER` outside `ONLY AFTER` or the deterministic sugar.
Hard invariant 11: The parser MUST reject a positive `MUST … BEFORE` ordering.
Hard invariant 12: The parser MUST resolve a cross-rule reference by label.
Hard invariant 13: The parser MUST reject a cross-rule reference by ordinal.
Hard invariant 14: The parser MUST reject a value used with EQUALS or DOES NOT EQUAL that is not blank and belongs to no declared closed value set.
Hard invariant 15: The parser MUST NOT infer from rule order.
Hard invariant 16: The parser MUST NOT infer from the absence of a rule.
Hard invariant 17: The parser MUST NOT infer exclusivity among outcomes unless `EXACTLY ONE OF` states the exclusivity.
Hard invariant 18: The parser MUST normalize sugar without adding meaning.
Hard invariant 19: The parser MUST normalize EVERY sugar form to exactly one canonical form.
Hard invariant 20: The parser MUST NOT infer missing semantics.
Hard invariant 21: The parser MUST NOT give WHY: normative force.
Hard invariant 22: The parser MUST NOT give UX: normative force.
Hard invariant 23: The parser MUST NOT infer normative meaning from WHY: or UX:.
Deleted: Hard invariant 24. Closed vocabulary 31 through 34 and Hard invariant 35 through 37 own it: arithmetic lives only in a declaration, and a rule names the term (Closed vocabulary 9).
Hard invariant 35: The parser MUST reject an arithmetic operator in a definition outside the operator's own pair of parentheses.
Hard invariant 36: The parser MUST reject a division outside a definition.
Hard invariant 37: The parser MUST reject a division whose definition names no rounding.
Hard invariant 25: The parser MUST reserve the label a tombstone carries, from the section titled Deleted rules of the spec's history file whatever the spec's status, and from the spec where the spec carries a tombstone.
Hard invariant 26: A writer MUST NOT renumber an invariant.
Hard invariant 27: A writer MUST NOT reuse a tombstoned label.
Hard invariant 28: A cross-spec reference in a normative block MUST name the spec before the label — `Lease Operation 2`, `Audit Trail Invariant 1.2`.
Hard invariant 29: The parser MUST read a range citation as a cross-rule reference to EVERY label of the cited family from the first number through the last number.
Hard invariant 30: The parser MUST reject a range citation whose last number does not follow the first number.
Hard invariant 31: The parser MUST reject a run of labels written in a form other than the range citation.
Hard invariant 32: The parser MUST reject `NOT EXISTS`.
Hard invariant 33: The parser MUST read `no thing EXISTS` as the thing's absence.
Hard invariant 34: The parser MUST reject `NOT EXCEEDS`.
```

Term pronoun: it | its | itself | they | their | them | he | she | his | her, and this, that, these, those standing alone — the set Hard invariant 4 rejects and `tools/grace/check.py` enforces; a relative whose, that or which opening a clause is not a pronoun.

Term tombstone: a line inside a normative block in the form `Deleted: Label. The owner, and why.` — the label, a period, one space, and a sentence ending with a period; it reserves the label (Hard invariant 25, Hard invariant 27), carries no obligation, and is recognized by that form alone. It stands under the heading *Deleted rules* at the end of the spec's history file (`<spec>.hist.md`, beside the spec), whatever the spec's status, byte for byte and under the heading it stood under; one still written in the spec is read there as well, and the label is reserved wherever the line stands.

Term range citation: a run of labels of one family written as the first label, the word through and the last number — `Operation 3 through 7`, `Invariant 2.1 through 2.4`, `reconcile step 5.2 through 5.4`; a cross-spec range names the spec first (Hard invariant 28); the family is written once and singular, the last number carries the first number's shape, and both ends are included.

Term run of labels: the labels of one family from a first number through a last number, cited as one span; a list of labels each written whole and separated by commas, as `Invariant 3.2, Invariant 4.1, Invariant 4.2`, is a list of cross-rule references, each resolved by label (Hard invariant 12), and no run of labels.

WHY:
Section 11 is the parser's contract; the writer-facing rules that mirror it oblige a different actor, and the two are kept as two norms on purpose. A cross-reference survives a version because labels never move and never collide across specs. A range citation says one thing four spellings used to say; *through* includes both ends in plain English, so the range reads the way it resolves, and `tools/grace/cites.py` counts it.

---

### 12. Sugar Rule

NOTE: The shorter spellings the parser rewrites into the full form, and why a rule names a computed value instead of doing arithmetic. The full form of an order, from Attributed Permissions Admin: `Atomic writes 1: An invocation MUST attest ONLY AFTER the boundary predicate.`

```
Sugar 1: Sugar MAY shorten a rule.
Sugar 2: Sugar MUST NOT add information.
Sugar 3: A writer MUST NOT place a sentence that matches no admitted form and no deterministic sugar in a normative block.
Deleted: Sugar 4. Closed vocabulary 31 through 34 and Hard invariant 35 through 37 own it: arithmetic lives only in a declaration, and a rule names the term (Closed vocabulary 9).
Deleted: Sugar 5. Closed vocabulary 31 through 34 and Hard invariant 35 through 37 own it: arithmetic lives only in a declaration, and a rule names the term (Closed vocabulary 9).
Deleted: Sugar 6. Closed vocabulary 31 through 34 and Hard invariant 35 through 37 own it: arithmetic lives only in a declaration, and a rule names the term (Closed vocabulary 9).
Deleted: Sugar 7. Closed vocabulary 31 through 34 and Hard invariant 35 through 37 own it: arithmetic lives only in a declaration, and a rule names the term (Closed vocabulary 9).
Deleted: Sugar 8. Closed vocabulary 31 through 34 and Hard invariant 35 through 37 own it: arithmetic lives only in a declaration, and a rule names the term (Closed vocabulary 9).
Deleted: Sugar 9. Closed vocabulary 31 through 34 and Hard invariant 35 through 37 own it: arithmetic lives only in a declaration, and a rule names the term (Closed vocabulary 9).
Deleted: Sugar 10. Closed vocabulary 31 through 34 and Hard invariant 35 through 37 own it: arithmetic lives only in a declaration, and a rule names the term (Closed vocabulary 9).
Deleted: Sugar 11. Closed vocabulary 31 through 34 and Hard invariant 35 through 37 own it: arithmetic lives only in a declaration, and a rule names the term (Closed vocabulary 9).
Deleted: Sugar 12. Closed vocabulary 31 through 34 and Hard invariant 35 through 37 own it: arithmetic lives only in a declaration, where Term arithmetic operator reads `×` as `*`.
```

NOTE: a rule carries no arithmetic: a value a rule computes is a declared term, its arithmetic declared arithmetic, and the rule names the term, as Session's rules name the expiry deadline, `(issued_at + session_duration)` (Closed vocabulary 9, Closed vocabulary 31).

```
NOTE: the sugar and its normalization.
NOTE: sweep MUST run AFTER examine_edge.
```

```
NOTE: sweep MUST run ONLY AFTER examine_edge.
```

```
NOTE: PER and a cadence, exercised once; the examples in this document borrow Recoverable Invocation's vocabulary and are exemplars, not citations — Hard invariant 28 does not reach a NOTE:.
NOTE: sweep MUST examine PER reconciliation_cadence.
```

---

### 13. Closed Vocabulary

NOTE: How a pattern declares every name its rules use, once: its records, its verbs, its actions and what each action answers. From Approval Step, with record, a verb the grammar gives one sense: `Operation 7: An admitted submit MUST record EXACTLY ONE step.`

```
Closed vocabulary 1: EVERY specification MUST declare the specification's own closed vocabulary.
Closed vocabulary 2: A vocabulary MUST carry EVERY category the specification uses, from the category value set.
Closed vocabulary 3: A vocabulary MUST declare a category with no member as empty.
Closed vocabulary 4: EVERY normative identifier MUST resolve to a declaration.
Closed vocabulary 5: The parser MUST NOT infer a term's type from the term's name.
Closed vocabulary 6: A specification MUST declare record verbs explicitly.
Closed vocabulary 7: A record MUST NOT acquire behavior from the record's noun.
Closed vocabulary 8: A rule carrying a modal MUST carry a declared record verb or a reserved grammar verb after the modal.
Closed vocabulary 9: A rule MUST name a term where the rule needs arithmetic.
Closed vocabulary 10: A writer MUST write a declaration in the declaration form.
Closed vocabulary 11: A definition MAY carry arithmetic, comparison operators, a value set, or a sentence saying what the name is.
Closed vocabulary 12: A writer MUST write a definitional sentence as a declaration.
Closed vocabulary 13: A writer MUST write a value set in the value-set form.
Closed vocabulary 14: A writer MUST NOT write a definitional sentence as a rule.
Closed vocabulary 15: A declaration MAY cite the declaration's owner instead of restating the definition.
Closed vocabulary 16: The parser MUST resolve a cited declaration against the owner's Terms registry, migrated or not.
Closed vocabulary 17: A specification MUST NOT redeclare a constituent's term.
Closed vocabulary 18: A specification MUST NOT declare `EXCEED` or `IS AUTHORITATIVE FOR` as record verbs.
Closed vocabulary 19: The parser MUST resolve an inflected form of a declared record verb to the declared form.
Closed vocabulary 20: A specification MUST declare EVERY action's outcomes in a signature block.
Closed vocabulary 21: The parser MUST read a signature block, together with the family answers of Closed vocabulary 30, as the value set of the action's outcomes.
Closed vocabulary 22: A rule MUST NOT land an outcome absent from the action's signature block and from the family answers of Closed vocabulary 30.
Closed vocabulary 23: The parser MUST NOT infer order from an answers line's arms.
Closed vocabulary 24: A writer MUST write a signature in the signature form.
Closed vocabulary 25: The parser MUST read the arms of an answers line as the action's answers.
Closed vocabulary 26: The parser MUST read the arms of a refuses line as the action's refusals.
Closed vocabulary 27: A writer MUST declare a record an action answers as a term.
Closed vocabulary 28: The parser MUST keep the order of a refuses line's arms.
Closed vocabulary 29: The parser MUST read a rule whose subject takes in several actions as binding each such action only where the action's signature block, together with the family answers of Closed vocabulary 30, carries the outcome the rule lands.
Closed vocabulary 30: The parser MUST read an action's outcomes as the action's signature block together with the answers the Execution Contract's families give EVERY action, Read 1's `state-unavailable` included, counting each family answer as written under Value set 3.
Closed vocabulary 31: A writer MUST write a definition's arithmetic as declared arithmetic.
Closed vocabulary 32: A writer MUST name the rounding of EVERY division in a definition.
Closed vocabulary 33: A writer MUST NOT write a division outside a definition.
Closed vocabulary 34: A writer MUST declare a negative constant as a term.
Closed vocabulary 35: The parser MUST read an effect verb that follows a modal in the sense Term effect verbs gives the verb.
```

Term category: actor | record | record verb | value set | bound | cadence | term | qualifier | cited | composing pattern.

Term declaration form: `Term name: definition.` on one line — the name runs from `Term ` to the first colon and carries no colon and no backtick, one space follows the colon, and the definition ends with a period.

Term value-set form: member names separated by `|`.

Term signature form: three lines — `name(input, input, optional input)`; then an answers line, two spaces and answers and the arms; then, where the action refuses anything, a refuses line, two spaces and refuses and the arms, listed in the order the refusals answer (Execution Contract Refusal 1). An input is a declared name, and optional marks one the caller may omit. Arms are separated by `|`; an arm is a declared name, followed by the names it carries in parentheses where it carries any, and never holds another arm. A blank line separates two signatures.

Term name: a spec's name is the spec's file stem, case preserved; this document's is `GRACE-lang` (the title spaces it for reading).

Term definitional sentence: *X is Y*, *X counts Z*, *the key is (kind, act_key)* — a sentence with no modal.

Term effect verbs: the record verbs whose obligation changes what an action leaves or answers, each in one sense — record, adds one record to the database; stand, puts a record in a state; stamp, sets an instant field from the injected now; give, sets a field of a record from an input or from a value the host allocates; replace, sets a field that holds a value to another value; take out, ends a record or an entry, so that a later read answers none for it; append, adds one record at the end of a journal's stream; leave, keeps a record or a field as it stands; write, any change an action makes to the database, so that a rule saying MUST NOT write forbids every change; answer, lands the action's outcome for the caller. A specification still declares each one it uses among its own record verbs (Closed vocabulary 6).

Term reserved grammar verbs: EXCEED (in MUST NOT EXCEED), PRECEDE (in DOES NOT PRECEDE) and IS AUTHORITATIVE FOR carry grammar semantics; a specification never declares them as record verbs. Every other verb in a rule is a record verb the specification declares.

Term identifier: a subject, an object, a term name or a value in a rule; every identifier resolves to a declaration (Closed vocabulary 4).

Term actor: a declared identifier that may serve as a rule's subject.

Term agent: an actor that can perform a rule's verb — the grammar; the lock list; the parser; a specification; a citing spec; an owner; a system; a reader; a writer; a drafter; a human; a language model; the reverse diff; a maintainer; a party. A rule whose subject is an actor and not an agent constrains the writer (obey).

WHY:
Closed vocabulary 35 and Term effect verbs are v0.77's, the maintainer's ruling of 2026-11-28, 2:44 PM Central. The 190 rules of the to-do app's ten atoms that step an action's records carry 27 verbs after the modal, and these ten carry 158 of them: record 46, answer 32, write 29, stand 18, stamp 16, take out 6, append 6, give 2, leave 2, replace 1. Each specification's Term record verbs still lists the verbs flat and stays as it is. The other seventeen, carry first among them, which states what a record holds rather than a change, keep the sense their specification gives them.

A named expression has one owner, and a diff can match it by name. Closed vocabulary 8 is what rejects the passive — no declared record verb after the modal. A citation form lets a composition use a constituent's term without restating it.

```
NOTE:
record verb record_action: Audit Trail
```

#### This document's own vocabulary

Term actors: (every subject in this document, agent or not) the grammar; the lock list (Section 21); the parser; a specification (a spec); a rule; a statement; a sentence (a rule's text); a condition; a form; a sugar form; a term; a declaration; a WHEN block; a tail; a surface; a system; a reader; a writer; a drafter; a human; a language model; the reverse diff; the normalized form (the representation); fuzzy intent; a value set; a value; an enumeration; a synonym; a citing spec; an owner (the spec that declares a term); a registry (a spec's Terms section); `WHY:`; `UX:`; `NOTE:`; `PROVISIONAL:`; sugar; complexity; arithmetic; a label; an obligation; a proposition; an invariant; a tombstone; an ordinal; a pronoun; a line; a fenced block; a party; a run; a maintainer; a child; a category; an actor; an agent; the corpus; a code span.

Term record verbs: decide, join, contain, admit, recur, satisfy, live, state, read, parse, create, alter, infer, generate, regenerate, discard, write, obey, ignore, carry, use, stand, pass, route, mix, nest, normalize, name, restate, resolve, cite, declare, acquire, redeclare, renumber, reuse, enumerate, reject, lower, report, treat, assume, keep, express, mark, shorten, add, accept, supply, earn, belong, cover, classify, claim, qualify, give, match, place, bind, reserve, compare, land, promote, rest, take, rank, omit, order, oblige.

Term qualifiers: ratified — accepted into Section 21 by Principle 2; migrated — rewritten in this language, declared by the spec's own qualifiers line as `migrated — rewritten in GRACE lang vN (date)`, which is how a tool tells a migrated spec from an unmigrated one without guessing from a fence.

Term records: empty.

Term bounds: empty.

Term cadences: empty.

Term terms: contested, hold_bound, run_floor and the bounds the examples compute over — completion_bound, closure_latency, journal_write_bound, read_bound, borrowed from Recoverable Invocation and exemplars here, never citations (Hard invariant 28 does not reach an example) — and every other name declared in this document — a comprehension over the document's `Term` lines, determinate by construction.

Term value sets: surface; quantifier, modal, condition operator; tail; diff result — ADDED | REMOVED | CHANGED; category (declared once, at `Term category`; cited here by Closed vocabulary 15).

NOTE: the words outside the grammar live in two places: a specification's own words in its Terms section ([spec-format.md](./spec-format.md)), and the few English words whose ambiguity leaks into specifications in [glossary.md](./glossary.md), which admits a word only when specifications force it, as Principle 1 admits a form.

---

### 14. Closed Value Sets

NOTE: What a set of named values, such as the answers an action may give, must hold. From Duplicate Prevention: `Operation 5: [Check] MUST answer EXACTLY ONE OF seen, not-seen.`

```
Value set 1: A value set MUST enumerate every admitted value.
Value set 2: The parser MUST reject an undeclared value.
Value set 3: A value set MUST NOT carry an implicit other.
```

---

### 15. Canonical Examples

NOTE: Six model rules, one for each common shape, in one pattern's words. The same shape in the library, from Recoverable Invocation: `open step 4.5: IF step 4 lands a refusal THEN [Open] MUST release.`

```
NOTE: exemplars in Recoverable Invocation's vocabulary, not citations; the labels are illustrative.
Canonical example 1:
IF commit EQUALS unknown THEN invocation MUST yield.

Canonical example 2:
EVERY writer MAY write outcome ONLY IF section_lease EXISTS.

Canonical example 3:
operator MUST NOT resolve BEFORE acquiring section.

Canonical example 4:
sweep MUST reconcile AFTER examine_edge.
```

```
NOTE: Canonical example 4 normalizes to `ONLY AFTER`.
Canonical example 5:
IF intent_age EXCEEDS retention_edge THEN sweep MUST NOT examine intent.

Canonical example 6:
run_floor MUST NOT EXCEED run_bound.
```

Term run_floor: `(max(completion_bound, (closure_latency + journal_write_bound)) + closure_latency)` — Recoverable Invocation's declaration, borrowed with the name.

---

### 16. Normalized Form

NOTE: What the parser turns each rule into: a plain structure that carries only what the rule says. From Moderation: `Operation 29: IF the item stands hidden THEN [Flag] MUST NOT write.`

```
Normalized form 1: The parser MUST lower EVERY parsed rule to an explicit structural representation.
Normalized form 2: The representation MUST carry only information present in the normative source or added by a ratified deterministic sugar rewrite.
Normalized form 3: The representation MUST NOT carry information from WHY:, UX:, NOTE:, PROVISIONAL: or context.
```

---

### 17. Reverse Diff

NOTE: How two versions of a pattern are compared, rule against rule, reporting what was added, removed or changed. From Tag: `Invariant 1.2: Two tags MUST NOT share a tag id.`

```
Reverse diff 1: The reverse diff MUST compare normalized normative obligations.
Reverse diff 2: The reverse diff MUST report ADDED, REMOVED and CHANGED.
Reverse diff 3: The reverse diff MUST treat two forms that normalize identically as equivalent.
Reverse diff 4: The reverse diff MUST NOT assume equivalence otherwise.
Reverse diff 5: The reverse diff MUST NOT report a change to WHY: or UX:.
```

---

### 18. Candidate Forms

NOTE: Forms on trial, which carry no force until the grammar admits them, and the Watch list of cures the rounds keep making. From Recoverable Invocation: `service identity 2: PROVISIONAL: Invariant 4's liveness arm DEGRADES TO surfaced under service identity EQUALS none.`

```
Candidate form 1: The parser MUST treat a form as provisional until the lock list admits the form.
Candidate form 2: A spec MUST state a degraded rule in admitted forms under IF or WHEN.
Candidate form 3: A spec MUST mark a `DEGRADES TO` pairing PROVISIONAL:.
```

```
PROVISIONAL: ONLY UNDER
PROVISIONAL: IS DERIVED FROM
PROVISIONAL: COMPOSES / BINDS
PROVISIONAL: positive MUST … BEFORE
PROVISIONAL: WHILE condition THEN statement
PROVISIONAL: <strong rule> DEGRADES TO <weak rule>
PROVISIONAL: a code span inside a rule quotes text — the grammar's own meta-rules (Timing 1 through 12, Earned vocabulary 1 through 4, Hard invariant 7 through 11, Authority 1, Closed vocabulary 18) mention the tokens they govern
```

WHY:
`DEGRADES TO` is a pairing slot: the condition stays on the strong rule's ONLY IF, so the pairing adds no third rule and the reverse diff sees only the two rules. The signature block was admitted on recurrence across specs and a parse-error finding; the release-and-reject idiom was withdrawn the same day, and its withdrawal stands on Principle 2 — two sites in one specification are not recurrence. A claim of absence later found false was corrected in the Changes section rather than quietly repaired: a grammar that misreports its own corpus is the one document that cannot afford to.

`WHILE condition THEN statement` is admitted as provisional (Scott, 2026-11-15, "Y Y"), beside `IF condition THEN statement`: the rule holds for as long as the condition stands. It is a scope word standing where IF stands and brings no new shape of obligation, so a rule written with it still carries one modal and one obligation. The rules that wanted it are those that say *for the rest of the run*, *through the outage*, *for as long as* and *until the scan closes it*: Audit Trail's Per-act critical section 5 and Composition-level invariant 1b, Defensible Retention's purge event 3c and its purge event 4b, Capacity Constraint Enforcement's Invariant 8.3, and Recoverable Invocation's family scoped by `IF position = …` (Primitive policy 19 through 23 and 27 through 43): five rules in three specifications, a sixth family in a fourth, under the five specifications at which the Watch list's Repeats rule states a cure once (the Watch list's *persistent state* entry stands at one). `UNTIL` is not added: `WHILE the scan EQUALS open` says it. The lowercase *while* stays a watch word. No controlled use yet: no rule in any specification is changed and nothing is swept; the next rule that needs the form is its first controlled use, in that rule's own unit. What makes the form permanent is Candidate form 1 with Principle 2, and no other criterion is written here.

#### Watch list

NOTE: a repeated cure is flagged beside the strained rule, `NOTE: watch <name>`.
NOTE: each flag is counted per specification on [the Watch list](../essays/watch-list.md) until the cure is stated once.
NOTE: at five specifications the cure is stated once, in the Execution Contract or this document, by the mayor under settle.md *Repeats*.

---

### 19. Language Growth

NOTE: The path a new form takes, from a real need through repeated use to the parser and the gate. A form at the end of it, admitted in v0.77, from Task: `Operation 38: [Add] MUST give the task the list id the call carries.`

```
NOTE:
real need
→ repeated use
→ stable wording
→ pressure testing
→ canonical form
→ parser support
→ normalized form
→ linter support
→ corpus sweep
→ gating
```

---

### 20. Strict Caveman

NOTE: The plain style every rule is written in: short sentences, one duty each, nothing implied. From Task: `State 11: EVERY task MUST carry list id.`

Term Strict Caveman: short sentences; one obligation per sentence; explicit subject, modal, action and object; explicit condition when needed; one canonical term for one meaning; no pronouns; no rhetorical dependency; no hidden implication.

```
Caveman 1: A writer MUST express complex behavior as more simple rules.
Caveman 2: A writer MUST NOT express complex behavior as a more complicated sentence.
```

---

### 21. What the grammar locks

NOTE: The whole list of forms the parser accepts, and how one more joins it. From Actor Identity: `State 8: EVERY actor MUST carry actor id.`

Term locked forms: Strict Caveman normative prose; WHAT / WHY / HOW separation; `WHY:` and `UX:` with zero normative force; MUST / MUST NOT / MAY; EVERY / EXACTLY ONE / EXACTLY ONE OF; flat IF and flat WHEN; flat AND, flat OR, never both in one condition; OR only inside conditions and term declarations; EQUALS / DOES NOT EQUAL / EXISTS / the absence form with a preposition phrase / IS IN / IS NOT IN / EXCEEDS / DOES NOT EXCEED / PRECEDES / DOES NOT PRECEDE; blank; `=` and `|` only in a value set; ONLY AFTER / ONLY IF / WITHIN / PER; MUST NOT EXCEED for ≥, no AT LEAST, no STRICTLY; the strict lower bound as `MAY … ONLY IF … EXCEEDS …`; IS AUTHORITATIVE FOR (introduced, labelled); one site is one spec; forbidden-before (`MUST NOT … BEFORE`); deterministic AFTER sugar under MUST and MAY; positive `MUST … BEFORE` illegal; one obligation per sentence, one subject's predicates joined by AND and a tail's list of citations each one obligation; the predicate clause; one relative comparison to a subject, an object or a clause; could and cannot inside a phrase; a proper name the dictionary capitalises; a citation only at a rule's end, an arm's payload in a code span and no other parenthesis in a rule; lower-case and joining a list of subjects; labels named for their family, never abbreviated; the standard sentences of a key, a key within an owner, a link and a range, and every record a record type; the tombstone, in the spec or in the spec's history file; the range citation; closed vocabulary including record verbs; the `Term` declaration form; the signature block as a declaration form, one line per action; the standard label families; the casing tiers; the term entry and the bracket marker as reader sugar; a declaration may cite its owner; arithmetic only in term declarations, as declared arithmetic, every operator in the operator's own pair of parentheses and a division only there, naming the division's rounding, and never in a rule; nothing read by precedence; closed value sets; no pronouns, Section 13 rejects the passive; no inference; normalized representation; reverse diff over normalized rules; admission by Principle 2 — recurrence AND contested.

```
Lock 1: The parser MUST accept only the locked forms and the locked forms' deterministic sugar.
Lock 2: The lock list MUST NOT admit a form outside the locked forms except by Principle 2.
```

---

### 22. Core Rules

NOTE: A recap: every claim it makes is a rule in a section above. From Durable Intent: `yield 1: [Yield] MUST NOT write.`

NOTE: recap only — every claim here is owned by a rule elsewhere; read the sections above. Strict Caveman grows slowly. Grace itself can grow enormously.

---

### 23. Changes

NOTE: Where the grammar's history is kept: its history file and git. A rule in the newest version's forms, from Task: `Operation 41: [Complete] MUST give the task the completer the call carries.`

NOTE: the version history is archived — [the grammar's history](./GRACE-lang.hist.md) and git history (`git log -- GRACE-lang.md`, last commit before the relabel `e80fd21`); open retirements are recorded per Term retirement.

NOTE: End of GRACE-lang. We love you. 🖤
