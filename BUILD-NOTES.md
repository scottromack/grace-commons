# build: Ordering lowers by form — working notes

Unit text: grace-council assets/rewrite.md, "When any of `build: List lowers by form`, `build: Ordering lowers by
form`, ..." (the nine atoms' build unit). Clone of grace-commons; it spans sittings and no session removes it before
the unit's last commit. Pipeline commands: grace-council assets/design/lowering-task-notes.md and
lowering-list-notes.md; Hydra: pass /Users/sromack/Develop/grace-scratch/hydra-head-run as <hydra-ts dir>.
Byte-identity guard: Task's, List's and Event Log's resolve --json, group, lowered json/gen and tests must not change
(baselines: take them fresh from grace-commons HEAD tools before changing a generator; a reboot clears scratchpads).
`PATH=$HOME/.local/opt/gf/bin:$PATH` for grammar.py.

## Sitting 1, 2026-12-02 04:55-05:10Z (step gc-asq, pool gc-wisp-08fjv)

Measured at fe5226d9: resolve 9 of 17 code-bearing rules.

**Page cure LANDED b78d2415 (pushed)**, `Ordering: the effect verbs, found by the build`, as Event Log's 807f0b42:
Ordering 2/3/4 had subjects `a placed item`, `a move`, `a remove` and verbs enter/carry (v0.73 draft). Now
Ordering 2 `IF the item holds no entry in the sequence THEN [Place Item] MUST record ONE entry, the entry carrying
the bottom`; Ordering 3 `IF the place DOES NOT EQUAL the entry's place THEN [Move Item] MUST replace the entry's place
with the place`; Ordering 4 `[Remove Item] MUST take out the item's entry`; Remove Item Everywhere's row drops
Ordering 4; record verbs + record, replace. Meaning unchanged; page stays under `## Done`, `(delta)` line queued at the
head of `## Queue`. Slot a's to-do app round reads Ordering's declared-surface cut: same hash (5fc29439), no drift.

Resolver (clone, this commit): **21 of 21** code-bearing rules (Ordering 2-4 now code; Operation 1 code through
`the writing action`). Task/List/Event Log resolve --json and group byte-identical; test_resolve 43/43. Forms:
- Lexicon: `keys` (a key of two parts: `list id and item id`), `identities` (another record's key: sequence by list
  id), `writing` (the member the page's entry calls the refusal `a writing action answers`), plural entry -> entries.
- subject `the writing action` = every action whose refuses line names that member (5 of 6).
- `<input> a writing action is given`; a bare noun phrase in an OR/AND before a comparison shares it (Operation 1:
  GF splits `a list id OR an item id ... EQUALS blank` into CPred + CCmp; cond marks it `shared`).
- `the item` names the key part `item id` (key_owner); `the item's entry` = the addressed record (lookup, `by` both
  key parts); `the place of the item's entry`; `the item holds (an|no) entry in the sequence` = exists/negated with
  both key parts; `the item in the sequence` = input item id `in` {sequence, list id}.
- `the whole numbers from the first place to the last` = derived range {first place, last place} (two Terms).
- `the entry's new place` = field, `new`; `EVERY entry's item id, first place to last` = field, every, order place
  rising; `an empty list for a list id whose sequence holds no entry` = constant empty, unmatched list id.
- An answer arm spelled as an input or field (`answers place`) reads as the input/field, not a member.
- Left as is: `no entry` resolves `derived` (Term entry), as List's `no list` does; lowering reads it as List's.
- lower_types: `a whole number` is int32 (Term place).
- Operation 13 (`the entry MUST carry the action's list id`) stays contract: its content is the `in the sequence`
  scope every read of a list-id action takes. Ordering 1 (the run) stays contract: see the lowering plan.

## Sitting 1, continued (05:10-05:20Z): the lowering, five of six actions

Clone commit 752f9955 (lower_actions; Task/List/Event Log lowered JSON and store plans byte-identical by
scratchpad guard.sh against HEAD's tools; a reboot clears it: rebuild the baselines from grace-commons HEAD):
- Lowering.keys: a key of several parts (no `<record> id`, no host-allocated key, no `allocated*` in Read). The Read
  list is named by lx.records (`entries`). lookup_by_key ANDs every part; `takeOut` carries the record (not a key
  text) where the key has several parts; absence `no entry EXISTS for the item in the sequence`; the absent split
  reads a `where` of every key part (is_key_where).
- The run (read_run): `For each <x>, the atom MUST hold ONE <group>, the <field>s running from the first <field> to
  the last with none missing` + Identity of the group + Term first <field> `the place 1`. run_members (the group's
  records the transaction read, sorted by the field, the taken ones left out), run_writes (zipWith over math.range
  [first, first+len): a record write for each whose value changes; Hydra's overlay range is half-open),
  run_value (Term `the place 1`; `the place equal to the number of entries a sequence holds` = length of the
  group the call names; `the place one after the last place` = +1). Move: take/drop the others at the new place
  minus first, the moved one between; no separate `record changedEntry` write. Take out: the group closes. Every-set
  take out: each taken record's group closes over what the call leaves (Remove List Sequence: nothing left).
- Present split (Place Item, Operation 9 `IF the item holds an entry ... MUST NOT write`): found answers its place
  and writes nothing; else Ordering 2 records at the bottom. `the entry carrying the bottom`: Term bottom names
  `the place`, so the field place. Answer kind `field` (`answers place`), only where the atom has a run.
- cond: `IN the whole numbers from the first place to the last` = gte first AND lte last place; an OR arm on an
  input the action is not given is dropped (Operation 1 on Remove Item Everywhere / Remove List Sequence).
- isMalformedInt runtime piece for a whole-number input (Execution Contract Input 1 by declared type).
- Built through hydra-head-run into hydra-head-run/ord-out (five actions); tsc clean but Hydra's own Buffer
  (node types); smoke tools/grace/testdata/ordering-smoke.ts.txt (copy to hydra-head-run/ord-smoke.ts, `npx tsx`)
  26/26: the page's Example, own-place move, moves up and down, refusals, removes, both lists closing.

**Queued ahead of this unit by Scott (2026-12-01 11:17 PM Central)**: `atom: Ordering, Move Item's input is the
destination` (rewrite.md; council 33043d22). After it lands, Ordering 3/4/12 read `the destination`; Move Item's
signature `move_item(list_id, item_id, destination)` with a Term destination `... a [Place]`. Adjust: input_type must
give `destination` the Place field's type (int32) from its Term's `a [Place]` (today input_type gives a non-field
input text); the resolver's `answer arm spelled as an input` form stays for `answers place`. Rerun resolve (21/21?)
and the smoke with the renamed input. Rebase the clone first (`git fetch /Users/sromack/Develop/grace-commons main`
and rebase 3a42dec7..752f9955 onto it).

## Sitting 2, 2026-12-02 05:55-06:05Z (step gc-79ut)

Rebased on be4a29e0 (Move Item's input is `destination`, Term destination `... — a [Place]`). resolve 21/21;
test_resolve 44/44 (`the place` now reads as the field, `the destination` as the input). lower_actions:
- input_type: an input named for its job whose Term ends `— a [<Entry>]` naming a field's entry takes that field's
  type (destination: int32).
- Read Order lowers (lower_field_list): answer kind `field list` (`answers items(item_id)`, one carried field, only
  where the atom has a run); scope by form from Operation 13 (`IF an action given a <key> reads OR writes a <record>
  THEN the <record> MUST carry the action's <key>`) = filter by the list id input; Operation 6's field and order;
  Operation 7 `empty` by form; Operation 8 frame.
- **All six actions lower**; tsc clean; smoke 30/30 (testdata/ordering-smoke.ts.txt). Guard identical.
- Baselines in scratchpad rebuilt from grace-commons be4a29e0 (base/*-pre.json, *-res.json, la-base/).

## Sitting 3, 2026-12-02 06:19-06:30Z (step gc-yf6z): the store

Clone d710ac26, 273f5909 (rebased on b49e7f5e):
- lower_store: table() for a key of parts (`key: ["listId", "itemId"]`, no `_id` column, Read without `allocated`);
  a `key` read where a find's conditions are exactly the key's parts; `lists.map` over a let bound to a set read binds
  its parameter to that read, and a read depending on a set read is marked `each: <read>`. Ordering's plans:
  placeItem r1 key (itemId, listId), r2 set listId; moveItem r1 key, r2 set listId, r3 set listId=r1.listId;
  removeItem r1 key, r2 set listId=r1.listId; removeItemEverywhere r1 set itemId, r2 set listId=r1.listId each r1;
  removeListSequence r1 set listId, r2 each r1; readOrder r1 set listId.
- store.ts (AI-built): `Table.key: string | string[]`; keyOf of parts = JSON text of the fields in key order; toRow
  writes `_id` from keyOf for a key of parts; ReadSpec.each. memory.ts checks every key part on a put. runner.ts:
  allocated optional in the Read; the key read's key from every key condition; the each read (one set read per
  record of the named set read, each distinct condition once, one set check each); takeOut of a record for a key of
  parts. stored.ts: takeOut by keyOf. store.sdd and runner.sdd say both; specdd lint 0 in 21 specs.
- proof/10-key-of-several-fields.sql + prove.test.ts test 10; store.test.ts: keyOf of parts shares a text only
  when every field does. memory 218 + 9 skipped, XTDB 227/227 (Task, List, Event Log unchanged).

## Sitting 4, 2026-12-02 06:36-06:41Z (step gc-8i0d): the guard tests

gen_tests: World takes a key of several parts (`keys`; the addressed record matches every part) and the run
(read_run, the same regex as lower_actions): Ordering's world is (l1, a, 1), (l1, b, 2), (l2, c, 1); a whole-number
input (a field so typed, or Term `— a [Place]`) starts at the first place; the Read has no allocated key. New atom
forms: `out-of-range` (NotIn a derived range: truth against first..last place of the group the call names; fires above
the last, and a second firing world below the first); `absent` reads its own input (Operation 3's item id). An OR arm on
an input the action is not given is dropped (Operation 1), in gen and in holds. test-runtime.ts.txt gains
isMalformedInt. **32 guard tests, 32 pass** against hydra-head-run/ord-out; mutations: blank list id dropped -> 4 fail;
destination's lower bound dropped -> 1 fails (the below-the-first world). Task/List/Event Log tests byte-identical;
test_gen_tests 27/27. gen() reports the case rows and the Checks as stops for a key of several parts.

## Sitting 5, 2026-12-02 06:47-06:50Z (step gc-g3mw): the case rows

gen_cases gains the run's phrasebook, built from the page's own nouns (entry, sequence, item, place, destination) and
active only where the atom has a run (run_names, run_clause_forms, run_answer, run_effects, RUN_HELPERS emitted only
for a run): 13 Case clauses (holds an/no entry in the sequence, the destination lies in / is no whole number / is the
entry's own place, one or more / no sequences hold an entry, the list's sequence holds entries / no entry, `no entry, a
blank list id among the cases`), 6 answers (ok, its new place at the bottom, its place as it stands, the new place,
the entry's place, item ids first place to last, an empty list), 7 effects over the writes applied to the read
(applyWrites, runOf, runs: one entry lands at the bottom, stands at the destination, the others keep their order, is
gone and the sequence closes, each such ... each sequence closes, every entry of the list is gone, no other list's
sequence changes). The run's world is now three entries in l1 and one in l2 (a two-entry list hid a wrong insertion
point); the in-range destination is the middle one other than its own. **47 tests (32 guards + 15 case rows), 47 pass.**
Mutations caught: move's take point off by one (1 fails), closing from 2 (1 fails). Task/List/Event Log tests
byte-identical; test_gen_tests 27/27.

Gap, owed: case row 114 (Operation 13: an entry carrying another list id counts as absent) has no test of its own;
gen_cases lists it as the guards' and it is not. Add a world where the item holds an entry in another list only (item
`d` called on l1) for Move Item (unknown-item), Place Item (lands at l1's bottom) and Remove Item (no write).

## Sitting 6, 2026-12-02 06:59-07:03Z (step gc-xs79): the Checks, and Operation 13's own tests

gen_checks: run_names (the page's nouns), run_predicate (Check 1.3 places run first..last per list; 1.4 a record's
first version at the bottom, h.firsts; 2.1 and 2.2 relative order across successive sequence versions, h.seqPairs;
1.2 listed: held by the key), run_harness (store keyed by every key field, takeOut of a record, no allocated key, pools:
item ids a/b/c/z, destination first-1..first+4 and malformed). Emitted only for a key of several fields, so Task's,
List's and Event Log's harness is unchanged. gen_cases: run_other_group_tests for case row 114 (Operation 13): an item
that holds an entry in another list only, called on l1 (Place lands at l1's bottom, Move unknown-item, Remove no write).
**55 tests (32 guards, 15 rows, 3 row-114, 5 Checks; Check 1.2 listed), 55 pass.** Mutation: closing from 2 fails
case row 229 and Check 1.3. Task/List/Event Log tests byte-identical; test_gen_tests 27/27.

## Next: sitting 7, the demo, the measure, the commit

emit_demo into demos/todo/ordering/ (Task's layout, .sdd per module, runtime.ts gains isMalformedInt with a CORNERS
ai-built line; the test runtime is the shared one), package.json's test lines (pure, memory, XTDB: stored.ts runs the
service through the runner with Ordering's plans), npm test, measure.py on ordering.idd (rules lowered of 21
code-bearing, generated vs AI-built lines, tests, knockouts), the escalations line (stop and ask only if under 50%),
receipts in a clean grace-commons (gate, lint, tools/grace tests, specdd lint, npm test), one commit
`build: Ordering lowers by form`, body ending `Co-Authored-By: Claude, GLM, others`.

## Next: the lowering (sittings 2+)

lower_actions assumes one key field `<record> id` (Lowering.__init__ `self.key`, 38 sites across lower_actions,
lower_store, gen_*, emit_demo, measure) and `lower_camel(record)+"s"` for the Read list (use lx.records: identical
for task/list/event). Order of work:
1. Lowering.keys: a key of several parts. The addressed record is `lists.find` on every part equal to its input.
   `takeOut` a Write of the record's key: for a key of several parts, takeOut carries the record (or a key text
   the store makes: see 4). Keep Task/List/EL identical.
2. The run (Ordering 1 + Invariant 2.1/2.2, Term first/last place, bottom): a field whose Term entry says the places
   run from the first place to the last with none missing. Lower by form:
   - Place Item: bottom = (length of the sequence's entries) + 1 — Term last place `the number of entries a
     sequence holds`, Term bottom `the place one after the last place`: read `one after X` = X + 1 and `the number
     of <records> a <record2> holds` = length of the records carrying the input key part. If no form is plain,
     AI-built piece `bottomOf` with an ai-built line in CORNERS.
   - Move Item: replace place, then every other entry of the sequence renumbered to keep the run with relative
     order kept (shift +1 for places in [new, old), -1 for (old, new]). Each changed entry a `record` write.
   - Remove Item / Everywhere: take out, then close: every entry of that sequence above the removed place -1.
   - Remove List Sequence: take out every entry carrying the list id (nothing to close).
   - Read Order: lower_query: filter entries carrying list id, sortBy place rising, map item id (Read 5 order
     form exists); Operation 7 `empty` by form (Event Log's Operation 16).
   - Operation 4's range: place < 1 OR place > last place -> invalid-place (int compare, ordering.lt/gt).
3. Answers: Place Item answers place (an int: answer_kind gains a field answer), Move Item the new place.
4. Store: Table.key is one field; Ordering's entry key is (list id, item id). Extend the store contract (AI-built,
   under store.sdd, with a proof under store/proof/ like e30c9dc3): `key: string | string[]`, keyOf joins parts as
   JSON text of the parts in key order; _id holds it; each part also its own column. Reads stay at end of valid time.
5. gen_tests/gen_cases/gen_checks, emit_demo (demos/todo/ordering/), package.json test lines, CORNERS, specdd lint.
6. measure.py, the escalations line, receipts, one grace-commons commit `build: Ordering lowers by form`.
