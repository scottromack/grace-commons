(* bridge.v: the contract's words and the interpreter's agree (unit `spec-first: what each rule form means, the two theorems, and List checked, in
   Rocq`, step 4a). meaning.v says the forms of a run rule with each JUDGMENT said again in the contract's words (judge_inputs.v, judge_cond.v,
   judge_new.v); meaning_i.v says them with the interpreter's own functions, and the proofs of the theorems are built on it. Here the two are shown
   to be the same, form by form, from the equality of each judgment (`callInputs_eq`, `contractRefuses_eq`, `cond_holds_eq`, `cond_decided_eq`,
   `new_record_eq`, `arm_says_eq`): a form of meaning.v kept is a form of meaning_i.v kept, and the other way, on every call.

   meaning.v's `keeps_lines` has no `keeps_answers_only` (it is no line: it follows from the check and the rules kept); meaning_i.v's has, so
   `kept_eq` is `kept_i = kept && answers only`. Written by hand, once. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp reading judge_inputs judge_cond judge_new.
Require meaning meaning_i.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* ------------------------------------------------------------------------------------------------ the judgments, said to agree *)
Lemma holds_is : forall cx c, meaning.holds cx c = condHolds cx c.
Proof. intros. unfold meaning.holds. symmetry. apply cond_holds_eq. Qed.

(* what bad_input_m says of an input that is the call's own is what inputBad says of it *)
Lemma read_is_bad_cong : forall cx (b1 b2 : string -> Input -> bool),
  (forall n i, inputOf cx n = Some i -> b1 n i = b2 n i) -> forall rd, read_is_bad cx b1 rd = read_is_bad cx b2 rd.
Proof.
  intros cx b1 b2 H [r|ref]; unfold read_is_bad.
  - destruct (keyIndex cx r) as [k|]; [|reflexivity].
    destruct (hydra.core.lib.lists.at_ (k - 1) (ctx_inputs cx)) as [i|] eqn:Ei; [|reflexivity].
    apply H. unfold input_constant. apply (inputOf_const cx k i Ei).
  - destruct (inputOf cx (refName ref)) as [i|] eqn:Ei; [|reflexivity]. apply H. exact Ei.
Qed.

Lemma cond_decided_cong : forall cx (b1 b2 : string -> Input -> bool),
  (forall n i, inputOf cx n = Some i -> b1 n i = b2 n i) -> forall c, cond_decided_m cx b1 c = cond_decided_m cx b2 c.
Proof.
  intros cx b1 b2 H c. unfold cond_decided_m. cbn zeta.
  assert (E : forall rs, existsb (read_is_bad cx b1) rs = existsb (read_is_bad cx b2) rs).
  { intros rs. apply existsb_congr. intros rd. apply read_is_bad_cong. exact H. }
  destruct c as [m|x|x|x|x]; try (rewrite ?E; reflexivity).
  rewrite (E (cmp_reads (cOrArgs_cmp x))). f_equal. apply existsb_congr. intros y. rewrite E. reflexivity.
Qed.

Lemma decided_is : forall cx c, meaning.decided cx c = condHeld cx c.
Proof.
  intros cx c. unfold meaning.decided. rewrite <- (cond_decided_eq cx c). apply cond_decided_cong.
  intros n i Hin. symmetry. apply inputBad_eq. exact Hin.
Qed.

Lemma read_call_is : forall sp h st c, meaning.read_call sp h st c = meaning_i.read_call sp h st c.
Proof.
  intros sp h st c. unfold meaning.read_call, meaning_i.read_call. destruct (List.find _ _) as [a|]; [|reflexivity].
  rewrite callInputs_eq. reflexivity.
Qed.

(* ------------------------------------------------------------------------------------------------ the forms, one by one *)
(* A definition of meaning.v that no judgment reaches is the same text as meaning_i.v's, and equal by unfolding. Each that one does reach is shown equal
   from the definitions it rests on, bottom up. *)
Ltac cases ru := destruct ru as [[x]|c|h|h|l].

Lemma holds_k_is : forall cx k, meaning.holds_k cx k = cndHolds cx k.
Proof. intros cx [u|c]; [reflexivity|]. exact (holds_is cx c). Qed.
Lemma decided_k_is : forall cx k, meaning.decided_k cx k = cndHeld cx k.
Proof. intros cx [u|c]; [reflexivity|]. exact (decided_is cx c). Qed.

(* the effect of a rule of one call, taken apart: the tactic leaves the four cases of a set (give or replace, from the host or of a value) one each *)
Ltac eff x := destruct (rDoArgs_eff x) as [w|p|y|r|w]; try (destruct y as [v r f sr]; destruct v as [v|v], sr as [sr|sr]).

Lemma put_of_give_is : forall cx r fld, meaning.put_of_give cx r fld = meaning_i.put_of_give cx r fld.
Proof. intros cx r fld. unfold meaning.put_of_give, meaning_i.put_of_give. rewrite new_record_eq. reflexivity. Qed.

(* what a rule's effect sets is the same list in the contract's words and in the interpreter's `setsOf` (step 2 of `spec-first: every rule that sets a field is read as a list of fields set`) *)
Lemma sets_of_is : forall e, meaning.sets_of e = setsOf e.
Proof.
  intros e. unfold meaning.sets_of, setsOf. destruct e as [w|p|y|r|w]; try reflexivity.
Qed.

Lemma repl_pairs_is : forall cx r, meaning.repl_pairs cx r = meaning_i.repl_pairs cx r.
Proof.
  intros cx r. unfold meaning.repl_pairs, meaning_i.repl_pairs. apply flat_map_ext. intros ru. cases ru; try reflexivity.
  rewrite holds_k_is, sets_of_is. reflexivity.
Qed.

Lemma replaces_any_is : forall cx r, meaning.replaces_any cx r = meaning_i.replaces_any cx r.
Proof. intros cx r. unfold meaning.replaces_any, meaning_i.replaces_any. rewrite repl_pairs_is. reflexivity. Qed.

Lemma fold_left_ext_b : forall {A B} (f g : A -> B -> A) (l : list B) (x : A), (forall a b, f a b = g a b) -> List.fold_left f l x = List.fold_left g l x.
Proof. intros A B f g l. induction l as [|b l IH]; intros x H; simpl; [reflexivity|]. rewrite H. apply IH. exact H. Qed.

Lemma set_cell_is : forall cs p, meaning.set_cell cs p = setCell cs (fst p) (snd p).
Proof.
  intros cs [f o]. unfold meaning.set_cell, setCell, hydra.core.lib.optionals.match_. simpl. destruct o as [t|].
  - rewrite replaceCell_put. unfold put_cell. simpl. reflexivity.
  - unfold dropCell, hydra.core.lib.lists.filter. apply filter_ext. intros c. unfold hydra.core.lib.logic.not. rewrite eqStr_spec. reflexivity.
Qed.

Lemma replaced_record_is : forall cx r s, meaning.replaced_record cx r s = meaning_i.replaced_record cx r s.
Proof.
  intros cx r s. unfold meaning.replaced_record, meaning_i.replaced_record. rewrite repl_pairs_is. f_equal.
  apply fold_left_ext_b. intros cs p. apply set_cell_is.
Qed.

Lemma put_of_replace_is : forall cx r, meaning.put_of_replace cx r = meaning_i.put_of_replace cx r.
Proof.
  intros cx r. unfold meaning.put_of_replace, meaning_i.put_of_replace. rewrite replaces_any_is.
  destruct (meaning_i.replaces_any cx r); [|reflexivity]. destruct (addressed cx r) as [s|]; [|reflexivity]. rewrite replaced_record_is. reflexivity.
Qed.

Lemma named_writes_is : forall cx, meaning.named_writes cx = meaning_i.named_writes cx.
Proof.
  intros cx. unfold meaning.named_writes, meaning_i.named_writes. apply flat_map_ext. intros ru. cases ru; try reflexivity.
  rewrite sets_of_is, holds_k_is. f_equal.
  apply flat_map_ext. intros f. destruct (fieldSet_becomes f) as [u|v]; [rewrite put_of_give_is|rewrite put_of_replace_is]; reflexivity.
Qed.

Lemma keeps_writes_named_is : forall cx o, meaning.keeps_writes_named cx o = meaning_i.keeps_writes_named cx o.
Proof. intros cx o. unfold meaning.keeps_writes_named, meaning_i.keeps_writes_named. rewrite named_writes_is. reflexivity. Qed.

Lemma keeps_give_is : forall cx a c r fld o, meaning.keeps_give cx a c r fld o = meaning_i.keeps_give cx a c r fld o.
Proof. intros cx a c r fld o. unfold meaning.keeps_give, meaning_i.keeps_give. rewrite put_of_give_is. reflexivity. Qed.

Lemma arm_says_is : forall cx pay, meaning.arm_says cx pay = meaning_i.arm_says cx pay.
Proof.
  intros cx pay. unfold meaning.arm_says, meaning_i.arm_says. change (meaning.arm_of cx pay) with (meaning_i.arm_of cx pay).
  destruct (meaning_i.arm_of cx pay) as [arm|]; [|reflexivity]. rewrite arm_says_eq, named_writes_is. reflexivity.
Qed.

Lemma answer_rules_is : forall cx, meaning.answer_rules cx = meaning_i.answer_rules cx.
Proof.
  intros cx. unfold meaning.answer_rules, meaning_i.answer_rules. apply flat_map_ext. intros ru. unfold meaning.answer_rule_of, meaning_i.answer_rule_of. cases ru; try reflexivity.
  destruct (rDoArgs_eff x); try reflexivity. cbn. rewrite holds_k_is. reflexivity.
Qed.

Lemma says_answer_is : forall cx pay o, meaning.says_answer cx pay o = meaning_i.says_answer cx pay o.
Proof. intros cx pay o. unfold meaning.says_answer, meaning_i.says_answer. rewrite arm_says_is. reflexivity. Qed.

Lemma keeps_answer_is : forall cx a c pay o, meaning.keeps_answer cx a c pay o = meaning_i.keeps_answer cx a c pay o.
Proof. intros. unfold meaning.keeps_answer, meaning_i.keeps_answer. rewrite says_answer_is. reflexivity. Qed.

Lemma keeps_answers_only_is : forall cx o, meaning.keeps_answers_only cx o = meaning_i.keeps_answers_only cx o.
Proof.
  intros cx o. unfold meaning.keeps_answers_only, meaning_i.keeps_answers_only. rewrite answer_rules_is. destruct o as [w|a|u]; cbn; [reflexivity| |].
  - apply existsb_congr. intros p. rewrite arm_says_is. reflexivity.
  - apply forallb_congr. intros p. rewrite arm_says_is. reflexivity.
Qed.

Lemma rule_gives_is : forall cx j, meaning.rule_gives cx j = meaning_i.rule_gives cx j.
Proof.
  intros cx j. unfold meaning.rule_gives, meaning_i.rule_gives. apply existsb_congr. intros ru. cases ru; try reflexivity.
  destruct (rDoArgs_eff x); try reflexivity. cbn. rewrite decided_k_is. reflexivity.
Qed.

Lemma contract_gives_is : forall cx j, meaning.contract_gives cx j = meaning_i.contract_gives cx j.
Proof.
  intros cx j. unfold meaning.contract_gives, meaning_i.contract_gives. change (meaning.word_at cx j) with (meaning_i.word_at cx j).
  destruct (meaning_i.word_at cx j) as [w|]; [|reflexivity]. rewrite contractRefuses_eq. reflexivity.
Qed.

Lemma refusal_holds_is : forall cx j, meaning.refusal_holds cx j = meaning_i.refusal_holds cx j.
Proof. intros cx j. unfold meaning.refusal_holds, meaning_i.refusal_holds. rewrite rule_gives_is, contract_gives_is. reflexivity. Qed.

Lemma keeps_refuse_is : forall cx a k w o, meaning.keeps_refuse cx a k w o = meaning_i.keeps_refuse cx a k w o.
Proof. intros cx a k w o. unfold meaning.keeps_refuse, meaning_i.keeps_refuse. rewrite decided_k_is. reflexivity. Qed.

Lemma keeps_refusal_line_is : forall cx o, meaning.keeps_refusal_line cx o = meaning_i.keeps_refusal_line cx o.
Proof.
  intros cx o. unfold meaning.keeps_refusal_line, meaning_i.keeps_refusal_line. destruct o as [w|a|u].
  - apply existsb_congr. intros j. rewrite refusal_holds_is. f_equal. apply forallb_congr. intros i. rewrite refusal_holds_is. reflexivity.
  - apply forallb_congr. intros j. rewrite refusal_holds_is. reflexivity.
  - apply forallb_congr. intros j. rewrite refusal_holds_is. reflexivity.
Qed.

Lemma makes_rec_is : forall cx r, meaning.makes_rec cx r = meaning_i.makes_rec cx r.
Proof.
  intros cx r. unfold meaning.makes_rec, meaning_i.makes_rec. apply existsb_congr. intros ru. cases ru; try reflexivity.
  rewrite holds_k_is, sets_of_is. reflexivity.
Qed.

Lemma keeps_giveval_is : forall cx a c r f v o, meaning.keeps_giveval cx a c r f v o = meaning_i.keeps_giveval cx a c r f v o.
Proof. intros cx a c r f v o. unfold meaning.keeps_giveval, meaning_i.keeps_giveval. rewrite makes_rec_is. reflexivity. Qed.

Lemma keeps_set_is : forall cx a c f o, meaning.keeps_set cx a c f o = meaning_i.keeps_set cx a c f o.
Proof.
  intros cx a c f o. unfold meaning.keeps_set, meaning_i.keeps_set. destruct (fieldSet_becomes f) as [u|v]; [apply keeps_give_is|].
  destruct (fieldSet_made f); [apply keeps_giveval_is|reflexivity].
Qed.

Lemma keeps_rule_is : forall cx ru o, meaning.keeps_rule cx ru o = meaning_i.keeps_rule cx ru o.
Proof.
  intros cx ru o. unfold meaning.keeps_rule, meaning_i.keeps_rule. cases ru; try reflexivity.
  destruct (rDoArgs_eff x) as [w|p|y|r|w]; cbn zeta.
  - apply keeps_refuse_is.
  - rewrite holds_k_is. apply keeps_answer_is.
  - rewrite sets_of_is, holds_k_is. destruct (setsOf (Eff_ESet y)) as [|f l]; [reflexivity|].
    apply forallb_congr. intros g. apply keeps_set_is.
  - rewrite holds_k_is. reflexivity.
  - rewrite holds_k_is. reflexivity.
Qed.

Lemma keeps_lines_is : forall cx o, meaning_i.keeps_lines cx o = (meaning.keeps_lines cx o && meaning_i.keeps_answers_only cx o)%bool.
Proof.
  intros cx o. unfold meaning.keeps_lines, meaning_i.keeps_lines. rewrite keeps_refusal_line_is, keeps_writes_named_is. reflexivity.
Qed.

Lemma same_outcome_is : forall sp h st c o p, meaning.same_outcome sp h st c o p = meaning_i.same_outcome sp h st c o p.
Proof.
  intros sp h st c o p. unfold meaning.same_outcome, meaning_i.same_outcome. rewrite read_call_is. destruct (meaning_i.read_call sp h st c) as [cx|]; [|reflexivity].
  reflexivity.
Qed.

(* kept: the contract's words keep every rule and line, and the answer is one a rule that holds gives, exactly where the interpreter's reading is kept *)
Lemma kept_is : forall sp h st c o,
  meaning_i.kept sp h st c o = (meaning.kept sp h st c o && match meaning_i.read_call sp h st c with Some cx => meaning_i.keeps_answers_only cx o | None => true end)%bool.
Proof.
  intros sp h st c o. unfold meaning.kept, meaning_i.kept. rewrite read_call_is. destruct (meaning_i.read_call sp h st c) as [cx|]; [|rewrite andb_true_r; reflexivity].
  rewrite keeps_lines_is. assert (E : forallb (fun ru => meaning.keeps_rule cx ru o) (ctx_rules cx) = forallb (fun ru => meaning_i.keeps_rule cx ru o) (ctx_rules cx)).
  { apply forallb_congr. intros ru. apply keeps_rule_is. }
  rewrite E. rewrite andb_assoc. reflexivity.
Qed.
