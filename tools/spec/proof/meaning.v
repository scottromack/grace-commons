(* meaning.v: what each form of a run rule says of a build (unit `spec-first: what each rule form means, the two theorems, and List
   checked, in Rocq`, step 3 and step 4a). Written by hand, once. For an outside reader, who reads this file alone apart from the shared names.

   A BUILD is a function from the host's four judgments, a snapshot of the store and a call to an outcome. It is any program that
   answers calls: the interpreter is one, a render of a page in a language is another. A form of a rule of the spec is KEPT by a build
   where the build's outcome says what the form says, on every call (`keeps_*` below, each a decision on one outcome; a build keeps a
   form where it does on every host, snapshot and call).

   WHAT NAMES A THING IS SHARED with the interpreter and is not said again: which action a call names, the declarations found by counting, which
   declaration a constant names, a record looked up by its key, the operand a phrase of a rule names (an input, a stored field, blank, a bound),
   the host's four judgments (blank, malformed, a length, each bound's value), and the rules as they run (step 8 of `spec-first: [Revoke] of Credential has its meaning, and
   both theorems are said of it`: a rule of the fifth kind that stands a record in a member, or records fields of one record, is read once as the rules that replace
   one field each, the interpreter's `unfoldRules`; what each of those rules says is said here). WHAT JUDGES IS SAID HERE AGAIN, in the contract's words
   and not by copying the interpreter's function, each by a file of its own and each shown EQUAL to the interpreter's function on every call (so a
   second reading that disagrees is a lemma that does not close, bridge.v): the inputs a call has (Input 3: judge_inputs.v `inputs_have`), an input
   that is bad (Input 3, Input 10: `bad_input_m`), what the contract refuses (Input 3, 8, 10: `contract_refuses_m`), that a condition holds
   (judge_cond.v `cond_holds_m`), that it is decided (Refusal 2: `cond_decided_m`), the fields of a new record (Input 4: judge_new.v
   `new_record_m`), and what an answer's arm says (Closed vocabulary 37 and the execution pipeline's Step 4: `arm_says_m`).

   AN ABSENT VALUE IS BLANK (GRACE-lang, Term blank: "a value that is absent, empty, or carries only whitespace"): an input the call leaves out is blank
   and is not malformed, a field a record that stands lacks is blank, and only an input that is no string, and a field of a record that does not stand, is
   read as nothing at all.

   WHAT THIS DOES NOT SAY (planning, 2026-12-31 03:02Z): Read 1, Read 9 and Input 17 are the runner's. A build here is a function of a store that was
   read, and its outcome is what it hands over to be written. That the database fails (Read 1, Read 9), or that no id is left to allocate
   (Input 17), is the runner's (step 3 of the plan): `storage-failure` and `state-unavailable` are answered by no outcome of a build here. That the
   database COMMITS the writes of an admitted call (Term admitted call) is the runner's too: a build hands the writes over and cannot commit them.
   A refused call hands over no write: that is right for an atom that keeps no record of a protocol, as List, Credential and Task keep none. The
   contract's Read 4 and Read 3 (grace-commons 51f13f50) except a record the action's protocol has already had acknowledged under Database 3, and an
   atom that runs such a protocol (Durable Intent is one) is outside this meaning: what a refusal keeps of it is not said here.

   A place in the tree is a declaration's number: `rfs_2_3` is the third refusal on the refuses line of the second action, `pay_4_1`
   the first answer of the fourth, `rec_1` the first Term records line, `fld_1_2` its second field. The words come from the spec's
   own declarations. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp judge_inputs judge_cond judge_new.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* the two judgments of a condition, as the forms below use them: it HOLDS (the language's comparisons, EXISTS, AND, OR), and it is DECIDED
   (Refusal 2: where it names a record by an input that is bad, no refusal is decided on it) *)
Definition holds (cx : Ctx) (c : Cond) : bool := cond_holds_m cx c.
Definition decided (cx : Ctx) (c : Cond) : bool := cond_decided_m cx (bad_input_m cx) c.
(* a rule's condition, or none: a rule with none holds, and is decided, always (a rule of one condition and one effect, Term rule) *)
Definition holds_k (cx : Ctx) (k : Cnd) : bool := match k with Cnd_CNone _ => true | Cnd_CIf c => holds cx c end.
Definition decided_k (cx : Ctx) (k : Cnd) : bool := match k with Cnd_CNone _ => true | Cnd_CIf c => decided cx c end.

(* ------------------------------------------------------------------------------------------------ a build, and a call read *)
Definition Build := Host -> list Stored -> Call -> Outcome.

(* The call read in a spec: nothing where the call names no action of the spec. *)
Definition read_call (sp : Spec) (h : Host) (st : list Stored) (c : Call) : option Ctx :=
  let ds := declsOf sp in
  match List.find (fun a => String.eqb (actDecl_name a) (call_action c)) (decls_acts ds) with
  | None => None
  | Some a =>
      let cx0 := Build_Ctx h ds (unfoldRules ds (spec_rules sp)) a (inputs_have (actDecl_ins a) (call_inputs c)) st (call_allocated c) (call_now c) [] in
      Some (with_names_m cx0 (names_m cx0 [] (spec_lines sp)))
  end.

Definition admitted (o : Outcome) : bool := match o with Outcome_Refused _ => false | _ => true end.
(* an admitted call that has an outcome: a call whose answer cannot be read (its arm reads a field the record lacks) has none, and what it wrote is
   no outcome's, so a form about the writes of a call says nothing of it *)
Definition answered (o : Outcome) : bool := match o with Outcome_Answered _ => true | _ => false end.
Definition writes_of (o : Outcome) : list Write := match o with Outcome_Answered a => answered_writes a | _ => [] end.
Definition is_unreadable (o : Outcome) : bool := match o with Outcome_Unreadable _ => true | _ => false end.

Definition on_action (cx : Ctx) (a : string) : bool := String.eqb a (actDecl_name (ctx_act cx)).
Definition opt_eqb {A} (f : A -> A -> bool) (x y : option A) : bool :=
  match x, y with Some a, Some b => f a b | None, None => true | _, _ => false end.

(* ------------------------------------------------------------------------------------------------ the refuses line (Refusal 1) *)
(* The k-th place of the action's refuses line: its word, and the constant a rule gives it by. *)
Definition places (cx : Ctx) : list Z := indices (hydra.core.lib.lists.length (actDecl_refuses (ctx_act cx))).
Definition word_at (cx : Ctx) (j : Z) : option string := hydra.core.lib.lists.at_ (j - 1) (actDecl_refuses (ctx_act cx)).
Definition rfs_name (cx : Ctx) (j : Z) : string :=
  "rfs_" ++ actDecl_no (ctx_act cx) ++ "_" ++ hydra.core.lib.literals.printInt32 j.

(* A rule of the action gives the refusal at place j, and its condition holds and is decided on the record it speaks of (Refusal 2). *)
Definition rule_gives (cx : Ctx) (j : Z) : bool :=
  existsb (fun r => match r with
                    | Rule_PRun (Run_RDo x) => on_action cx (rDoArgs_a x) &&
                        match rDoArgs_eff x with Eff_ERefuse w => String.eqb w (rfs_name cx j) && decided_k cx (rDoArgs_cnd x) | _ => false end
                    | _ => false end) (ctx_rules cx).
(* The contract refuses a call whose input is no string, malformed, over its cap or blank with no rule naming an answer for it: with
   `invalid-request`, where the action's refuses line lists it (Input 3, 8, 10). It stands at the place the line gives it. *)
Definition contract_gives (cx : Ctx) (j : Z) : bool :=
  match word_at cx j with Some w => String.eqb w "invalid-request" && contract_refuses_m cx | None => false end.
Definition refusal_holds (cx : Ctx) (j : Z) : bool := rule_gives cx j || contract_gives cx j.

(* Where a refusal at place j holds, the call is refused, with that refusal or one listed before it. That the refusal listed first wins is the
   LINE's to say (`keeps_refusal_line`, Refusal 1), not a refusal rule's: a rule says only IF <condition> THEN <action> MUST answer <refusal>, so
   `keeps_refuse` takes any refusal listed at or before its own (`listed_by`). *)
Definition listed_by (cx : Ctx) (w : string) (j : Z) : bool :=
  existsb (fun i => Z.leb i j && opt_eqb String.eqb (word_at cx i) (Some w)) (places cx).
Definition keeps_refuse (cx : Ctx) (a : string) (k : Cnd) (w0 : string) (o : Outcome) : bool :=
  if on_action cx a && decided_k cx k
  then existsb (fun j => String.eqb (rfs_name cx j) w0 &&
                         match o with Outcome_Refused w => listed_by cx w j | _ => false end) (places cx)
  else true.
(* A call is refused only with a refusal that holds, and the first that holds on the line (Refusal 1, Closed vocabulary 37); and where no
   refusal holds the call is not refused, and where one holds it is (a refusal the contract gives, Input 3, 8, 10, is no rule's, so no rule
   says the call is refused). *)
Definition keeps_refusal_line (cx : Ctx) (o : Outcome) : bool :=
  match o with
  | Outcome_Refused w =>
      existsb (fun j => opt_eqb String.eqb (word_at cx j) (Some w) && refusal_holds cx j &&
                        forallb (fun i => negb (Z.ltb i j && refusal_holds cx i)) (places cx)) (places cx)
  | _ => forallb (fun j => negb (refusal_holds cx j)) (places cx)
  end.

(* ------------------------------------------------------------------------------------------------ the writes (Read 4, Read 8) *)
(* A record is the same where its table is and a look-up of each of its fields answers the same (the order of the cells says nothing, and a look-up of a
   field neither has answers nothing for both). *)
Definition same_look_up (s t : Stored) (c : Cell) : bool :=
  opt_eqb String.eqb (cellOf s (cell_name c)) (cellOf t (cell_name c)).
Definition stored_same (s t : Stored) : bool :=
  String.eqb (stored_rec s) (stored_rec t) && forallb (same_look_up s t) (stored_cells s ++ stored_cells t).
Definition answer_same (a b : Answer) : bool :=
  match a, b with
  | Answer_Member x, Answer_Member y => String.eqb x y
  | Answer_Value x, Answer_Value y => String.eqb x y
  | Answer_Found f, Answer_Found g =>
      String.eqb (found_member f) (found_member g) && Nat.eqb (List.length (found_values f)) (List.length (found_values g)) &&
      forallb (fun p => String.eqb (fst p) (snd p)) (List.combine (found_values f) (found_values g))
  | _, _ => false
  end.

(* A write is of a record by its table and key (Execution Contract Database; plan.md): the key of a put is the cell of the field the atom
   identifies the record by. Of the writes to one record the last stands, and a record put twice is one put. That the LAST write to a record stands is
   plan.md's one form of a call's writes: Execution Contract Database 1 says only that the writes of a call commit together, and says nothing of two
   writes to one record. *)
Definition wkey (cx : Ctx) (w : Write) : option (string * string) :=
  match w with
  | Write_Put s => match keyField cx (stored_rec s) with
                   | Some kf => match cellOf s kf with Some k => Some (stored_rec s, k) | None => None end
                   | None => None end
  | Write_Remove r => Some (removal_rec r, removal_key r)
  end.
Definition key_same (a b : string * string) : bool := String.eqb (fst a) (fst b) && String.eqb (snd a) (snd b).
(* what the writes leave of one record: nothing said, taken out, or put as this *)
Definition final (cx : Ctx) (ws : list Write) (k : string * string) : option (option Stored) :=
  List.fold_left (fun acc w => match wkey cx w with
                               | Some k' => if key_same k' k then Some (match w with Write_Put s => Some s | Write_Remove _ => None end) else acc
                               | None => acc end) ws None.
Definition same_final (a b : option (option Stored)) : bool :=
  match a, b with
  | None, None => true
  | Some x, Some y => opt_eqb stored_same x y
  | _, _ => false
  end.
Definition keyed (cx : Ctx) (ws : list Write) : bool := forallb (fun w => match wkey cx w with Some _ => true | None => false end) ws.
(* two lists of writes are the same where each leaves every record as the other does *)
Definition same_writes (cx : Ctx) (a b : list Write) : bool :=
  keyed cx a && keyed cx b &&
  forallb (fun w => match wkey cx w with Some k => same_final (final cx a k) (final cx b k) | None => false end) (a ++ b).

(* The key of a stored record: the cell of the field the atom identifies its kind by. *)
Definition key_text_of (cx : Ctx) (s : Stored) : option string :=
  match keyField cx (stored_rec s) with Some kf => cellOf s kf | None => None end.

(* The writes the rules of the action name, for an admitted call. *)
Definition put_of_give (cx : Ctx) (r fld : string) : Write :=
  Write_Put (Build_Stored r (new_record_m cx r fld (ctx_allocated cx))).
(* What a rule's effect sets, read once, in the contract's words (unit `spec-first: every rule that sets a field is read as a list of fields set`, steps 2 and 4): a give of what the
   host allocates is one field set, the new record's key; a give of a value is one, of the new record (an action that makes the record); a replace with a value is one, of the record
   the call names; any other effect sets nothing (a replace with what the host allocates is no form the interpreter runs). The interpreter says it again in `setsOf`; bridge.v shows
   the two agree (`sets_of_is`). *)
Definition sets_of (e : Eff) : list FieldSet :=
  match e with
  | Eff_ESet y =>
      match eSetArgs_verb y, eSetArgs_src y with
      | Verb_VGive _, Src_SHost _ => [Build_FieldSet (eSetArgs_r y) (eSetArgs_fld y) true (Becomes_Allocated tt)]
      | Verb_VGive _, Src_SVal v => [Build_FieldSet (eSetArgs_r y) (eSetArgs_fld y) true (Becomes_Value v)]
      | Verb_VReplace _, Src_SVal v => [Build_FieldSet (eSetArgs_r y) (eSetArgs_fld y) false (Becomes_Value v)]
      | _, _ => []
      end
  | _ => []
  end.

(* the fields a rule of the action that holds replaces of record r, each with the text it becomes, in the order of the rules: a replacement of a bound is none; what is
   blank (left out, or a text the host calls blank) leaves the field with nothing (the pair has no text) *)
Definition repl_pairs (cx : Ctx) (r : string) : list (string * option string) :=
  List.flat_map (fun ru =>
      match ru with
      | Rule_PRun (Run_RDo x) =>
          if on_action cx (rDoArgs_a x) && holds_k cx (rDoArgs_cnd x)
          then List.flat_map (fun f =>
                   match fieldSet_becomes f with
                   | Becomes_Value v =>
                       if negb (fieldSet_made f) && String.eqb (fieldSet_rec f) r
                       then match operandSet cx (operandOf cx v) with Some t => [(fieldSet_fld f, Some t)] | None => if isBlankOp cx (operandOf cx v) then [(fieldSet_fld f, None)] else [] end else []
                   | Becomes_Allocated _ => []
                   end) (sets_of (rDoArgs_eff x))
          else []
      | _ => []
      end) (ctx_rules cx).
Definition replaces_any (cx : Ctx) (r : string) : bool := match repl_pairs cx r with [] => false | _ => true end.
(* a cell of the record set to what a rule says: the cell changed, or put at the record's end where it has none; or, for what is blank, the record left without it *)
Definition set_cell (cs : list Cell) (p : string * option string) : list Cell :=
  match snd p with
  | Some t => if existsb (fun c => String.eqb (cell_name c) (fst p)) cs
              then List.map (fun c => if String.eqb (cell_name c) (fst p) then Build_Cell (fst p) t else c) cs
              else (cs ++ [Build_Cell (fst p) t])%list
  | None => List.filter (fun c => negb (String.eqb (cell_name c) (fst p))) cs
  end.
(* the record as the call found it, each field a rule sets set in the order of the rules: replaced, put where the record lacks it, or left out *)
Definition replaced_record (cx : Ctx) (r : string) (s : Stored) : Stored :=
  Build_Stored r (List.fold_left set_cell (repl_pairs cx r) (stored_cells s)).
Definition put_of_replace (cx : Ctx) (r : string) : option Write :=
  if replaces_any cx r then match addressed cx r with Some s => Some (Write_Put (replaced_record cx r s)) | None => None end else None.
Definition remove_of (cx : Ctx) (r : string) : option Write :=
  match keyText cx r with
  | Some k => match storedFor cx r k with Some _ => Some (Write_Remove (Build_Removal r k)) | None => None end
  | None => None
  end.

Definition has_write (cx : Ctx) (o : Outcome) (w : Write) : bool := existsb (fun v => same_writes cx [v] [w]) (writes_of o).
Definition has_opt_write (cx : Ctx) (o : Outcome) (w : option Write) : bool := match w with Some w => has_write cx o w | None => true end.

(* MUST give the new record a value (Operation; Identity 2: the host allocates the key): the put of the new record is among the writes. *)
Definition keeps_give (cx : Ctx) (a : string) (c : bool) (r fld : string) (o : Outcome) : bool :=
  if on_action cx a && c && answered o then has_write cx o (put_of_give cx r fld) else true.
(* MUST replace a field with a value [IF ...]: the record, as the call found it, is among the writes put with this field changed (with nothing: without it).
   (The record is put once with every field its rules replace: no other field changes, which Read 8 says below.) *)
Definition keeps_replace (cx : Ctx) (a : string) (r f : string) (v : Val) (c : bool) (o : Outcome) : bool :=
  if on_action cx a && c && answered o then
    match operandSet cx (operandOf cx v), addressed cx r with
    | Some t, Some _ => existsb (fun w => match w with
                                          | Write_Put s => String.eqb (stored_rec s) r && opt_eqb String.eqb (cellOf s f) (Some t)
                                                           && match addressed cx r with Some s0 => opt_eqb String.eqb (key_text_of cx s) (key_text_of cx s0) | None => false end
                                          | _ => false end) (writes_of o)
    | None, Some _ => if isBlankOp cx (operandOf cx v)
                      then existsb (fun w => match w with
                                             | Write_Put s => String.eqb (stored_rec s) r && opt_eqb String.eqb (cellOf s f) None
                                                              && match addressed cx r with Some s0 => opt_eqb String.eqb (key_text_of cx s) (key_text_of cx s0) | None => false end
                                             | _ => false end) (writes_of o)
                      else true
    | _, _ => true
    end
  else true.
(* A rule the interpreter gives no meaning (a replace with what the host allocates; a give of a value now has its own, a set of the new record's field): false on an admitted call of the rule's own action where it holds,
   as every other rule is kept or not there, and true on another action's call. The check refuses a spec that says one (form-without-a-meaning), so on a call of a spec it passes
   no such rule is of the call's action (WfMeant, theorems.v). *)
Definition keeps_unmeant (cx : Ctx) (a : string) (c : bool) (o : Outcome) : bool :=
  if on_action cx a && c && answered o then false else true.
(* a record is made where a rule of the action that holds gives the key the host allocates *)
Definition makes_rec (cx : Ctx) (r : string) : bool :=
  existsb (fun ru => match ru with
                     | Rule_PRun (Run_RDo x) => on_action cx (rDoArgs_a x) && holds_k cx (rDoArgs_cnd x) &&
                                                existsb (fun f => match fieldSet_becomes f with Becomes_Allocated _ => fieldSet_made f && String.eqb (fieldSet_rec f) r | _ => false end) (sets_of (rDoArgs_eff x))
                     | _ => false end) (ctx_rules cx).
(* MUST give the new record a field a value [IF ...] (credential-meanings.md, 1): where the action makes the record, the put of it carries the field with the text the value is;
   a value that is nothing gives no field, and a record the action does not make has no put to carry it (the check refuses a give of a value there). *)
Definition keeps_giveval (cx : Ctx) (a : string) (c : bool) (r f : string) (v : Val) (o : Outcome) : bool :=
  if on_action cx a && c && answered o then
    match operandSet cx (operandOf cx v) with
    | Some t => if makes_rec cx r then existsb (fun w => match w with Write_Put s => String.eqb (stored_rec s) r && opt_eqb String.eqb (cellOf s f) (Some t) | _ => false end) (writes_of o) else true
    | None => true
    end
  else true.
(* a field set on a rule's list (step 2 of `spec-first: every rule that sets a field is read as a list of fields set`): what the host allocated is the put of the new record,
   a value is the record as the call found it with the field changed. *)
Definition keeps_set (cx : Ctx) (a : string) (c : bool) (f : FieldSet) (o : Outcome) : bool :=
  match fieldSet_becomes f with
  | Becomes_Allocated _ => keeps_give cx a c (fieldSet_rec f) (fieldSet_fld f) o
  | Becomes_Value v => if fieldSet_made f then keeps_giveval cx a c (fieldSet_rec f) (fieldSet_fld f) v o else keeps_replace cx a (fieldSet_rec f) (fieldSet_fld f) v c o
  end.
(* MUST take out the record: the record the call names is among the writes taken out. *)
Definition keeps_takeout (cx : Ctx) (a : string) (c : bool) (r : string) (o : Outcome) : bool :=
  if on_action cx a && c && answered o then has_opt_write cx o (remove_of cx r) else true.
(* MUST NOT write [IF ...]: an admitted call writes nothing. *)
Definition keeps_nowrite (cx : Ctx) (a : string) (c : bool) (o : Outcome) : bool :=
  if on_action cx a && c && answered o then match writes_of o with [] => true | _ => false end else true.

(* The writes the rules of the action name, all of them (Read 8: an admitted call writes only what a rule of its action names). *)
Definition named_writes (cx : Ctx) : list Write :=
  List.flat_map (fun ru => match ru with
                           | Rule_PRun (Run_RDo x) =>
                               (List.flat_map (fun f =>
                                   match fieldSet_becomes f with
                                   | Becomes_Allocated _ => if on_action cx (rDoArgs_a x) && holds_k cx (rDoArgs_cnd x) then [put_of_give cx (fieldSet_rec f) (fieldSet_fld f)] else []
                                   | Becomes_Value _ => if fieldSet_made f then [] else match put_of_replace cx (fieldSet_rec f) with Some w => if on_action cx (rDoArgs_a x) then [w] else [] | None => [] end
                                   end) (sets_of (rDoArgs_eff x))
                                ++ match rDoArgs_eff x with
                                   | Eff_ETakeOut r => if on_action cx (rDoArgs_a x) && holds_k cx (rDoArgs_cnd x) then (match remove_of cx r with Some w => [w] | None => [] end) else []
                                   | _ => []
                                   end)%list
                           | _ => []
                           end) (ctx_rules cx).
Definition keeps_writes_named (cx : Ctx) (o : Outcome) : bool :=
  if answered o then same_writes cx (writes_of o) (named_writes cx) else true.

(* ------------------------------------------------------------------------------------------------ the answer (Closed vocabulary 37) *)
(* The arm of the action an answer rule names: the k-th arm is `pay_<action>_<k>`. *)
Definition arm_of (cx : Ctx) (pay : string) : option Arm :=
  match List.find (fun k => String.eqb ("pay_" ++ actDecl_no (ctx_act cx) ++ "_" ++ hydra.core.lib.literals.printInt32 k) pay)
                  (indices (hydra.core.lib.lists.length (actDecl_arms (ctx_act cx)))) with
  | Some k => hydra.core.lib.lists.at_ (k - 1) (actDecl_arms (ctx_act cx))
  | None => None
  end.
(* what the arm says of the call: read from the records the call leaves, which are those the rules' writes make *)
Definition arm_says (cx : Ctx) (pay : string) : option Answer :=
  match arm_of cx pay with Some arm => arm_says_m cx (named_writes cx) arm | None => None end.

(* An answer rule of the action that holds, and the arm it names. *)
Definition answer_rule_of (cx : Ctx) (ru : Rule) : list (bool * string) :=
  match ru with
  | Rule_PRun (Run_RDo x) =>
      match rDoArgs_eff x with
      | Eff_EAnswer p => if on_action cx (rDoArgs_a x) then [(holds_k cx (rDoArgs_cnd x), p)] else []
      | _ => []
      end
  | _ => []
  end.
Definition answer_rules (cx : Ctx) : list (bool * string) := List.flat_map (answer_rule_of cx) (ctx_rules cx).
(* The call's answer is the one of the answer rule that holds: IF <condition> THEN <action> MUST answer <answer>. An admitted call
   no answer rule answers, or whose answer carries a field the record does not have, has no outcome. *)
Definition says_answer (cx : Ctx) (pay : string) (o : Outcome) : bool :=
  match arm_says cx pay, o with
  | Some ans, Outcome_Answered a => answer_same ans (answered_answer a)
  | None, Outcome_Unreadable _ => true
  | _, _ => false
  end.
Definition keeps_answer (cx : Ctx) (a : string) (c : bool) (pay : string) (o : Outcome) : bool :=
  if on_action cx a && c && admitted o then says_answer cx pay o else true.
(* An outcome with an answer is an answer some rule that holds gives; a call no answer rule that holds answers has no outcome. *)
Definition keeps_answers_only (cx : Ctx) (o : Outcome) : bool :=
  match o with
  | Outcome_Answered a => existsb (fun p => fst p && match arm_says cx (snd p) with Some ans => answer_same ans (answered_answer a) | None => false end) (answer_rules cx)
  | Outcome_Unreadable _ => forallb (fun p => negb (fst p) || match arm_says cx (snd p) with Some _ => false | None => true end) (answer_rules cx)
  | Outcome_Refused _ => true
  end.

(* ------------------------------------------------------------------------------------------------ every rule, and the whole *)
Definition keeps_rule (cx : Ctx) (ru : Rule) (o : Outcome) : bool :=
  match ru with
  | Rule_PRun (Run_RDo x) =>
      let a := rDoArgs_a x in let k := rDoArgs_cnd x in
      match rDoArgs_eff x with
      | Eff_ERefuse w => keeps_refuse cx a k w o
      | Eff_EAnswer p => keeps_answer cx a (holds_k cx k) p o
      | Eff_ESet y =>
          match sets_of (Eff_ESet y) with
          | [] => keeps_unmeant cx a (holds_k cx k) o     (* a replace with what the host allocates: no form of the interpreter runs it, and it is no write: false on an admitted call of its action, and the check refuses it (form-without-a-meaning) *)
          | l => forallb (fun f => keeps_set cx a (holds_k cx k) f o) l
          end
      | Eff_ETakeOut r => keeps_takeout cx a (holds_k cx k) r o
      | Eff_ENoWrite _ => keeps_nowrite cx a (holds_k cx k) o
      end
  | Rule_PLat l => keeps_unmeant cx (pLatArgs_a l) true o     (* a rule of the fifth kind: no form of the interpreter runs it, so it is false on a call of its action, and the check refuses it (form-without-a-meaning) *)
  | _ => true     (* a rule checked against the declarations (the atom identifies..., EVERY record carries..., an action takes no id from the caller) or said of a history: no call runs it *)
  end.

(* The lines that no one rule says: the order of the refuses line and what is written. *)
Definition keeps_lines (cx : Ctx) (o : Outcome) : bool := keeps_refusal_line cx o && keeps_writes_named cx o.
(* "an outcome with an answer is an answer some rule that holds gives" (`keeps_answers_only`, above) is NOT a line here: it is no rule, and it follows
   from the check (some answer rule holds on every call: the cover points) and the rules kept, so it is a lemma of the proof (step 4a), not a form. *)

(* A build keeps every run rule on a call where its outcome keeps each rule of the spec and each line; a call that names no action of
   the spec has no outcome. *)
Definition kept (sp : Spec) (h : Host) (st : list Stored) (c : Call) (o : Outcome) : bool :=
  match read_call sp h st c with
  | None => is_unreadable o
  | Some cx => forallb (fun ru => keeps_rule cx ru o) (ctx_rules cx) && keeps_lines cx o
  end.
Definition keeps_every_rule (sp : Spec) (b : Build) : Prop := forall h st c, kept sp h st c (b h st c) = true.

(* The same outcome: the same answer, and writes that leave every record as the other's do. *)
Definition same_outcome (sp : Spec) (h : Host) (st : list Stored) (c : Call) (o p : Outcome) : bool :=
  match read_call sp h st c with
  | None => is_unreadable o && is_unreadable p
  | Some cx =>
      match o, p with
      | Outcome_Refused v, Outcome_Refused w => String.eqb v w
      | Outcome_Answered a, Outcome_Answered b => answer_same (answered_answer a) (answered_answer b) && same_writes cx (answered_writes a) (answered_writes b)
      | Outcome_Unreadable _, Outcome_Unreadable _ => true
      | _, _ => false
      end
  end.
