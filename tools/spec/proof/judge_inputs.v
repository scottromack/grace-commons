(* judge_inputs.v: what judges an input, said again in the contract's own words (unit `spec-first: what each rule form means, the two theorems, and
   List checked, in Rocq`, step 4a, bullet 2). The interpreter (Hydra, spec_interp.v) decides which inputs a call has, whether an input is bad, and what
   the contract refuses. Here each is said a second time, from Execution Contract Input 1, 2, 3, 8 and 10, in Rocq's own words (recursion over the
   signature's inputs, `List.existsb`, `String.eqb`, `Z.gtb`) and not by copying the printed function, and each is shown EQUAL to the interpreter's on
   every call. A second reading that disagrees is a lemma that does not close.

   What NAMES a thing is shared: which action a call names, the declarations, the constant `inp_<action>_<k>` of an input, the input a constant names
   (`inputOf`), the operand a value names (`operandOf`), the host's four judgments (blank, malformed, a length, the bounds). What JUDGES is said here.
   Written by hand, once. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
From Stdlib Require Import micromega.Lia DecimalString DecimalZ Decimal.
Require Import grace.spec_tree grace.spec_interp reading.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* ------------------------------------------------------------------------------------------------ the inputs a call has (Input 3) *)
(* "Input 3: An untyped input MUST carry a string." An input the call does not carry is not an input that is no string: it is an input LEFT OUT, and
   a value left out is blank (GRACE-lang Term blank). The call has exactly the inputs the action's signature has, each the one the call carries in its
   place, or left out where the call carries none (and the inputs beyond the signature are no input of the action). *)
Fixpoint inputs_have (signature : list (list string)) (carried : list Input) : list Input :=
  match signature with
  | [] => []
  | _ :: more => match carried with
                 | i :: rest => i :: inputs_have more rest
                 | [] => Input_LeftOut tt :: inputs_have more []
                 end
  end.

(* the numbers 1 to n, counted up from k *)
Fixpoint count_from (k : Z) (n : nat) : list Z := match n with O => [] | S m => k :: count_from (k + 1) m end.

Lemma range_aux_filter : forall m cur,
  List.filter (fun i => negb (Z.gtb i (cur + Z.of_nat m - 1))) (hydra.core.lib.math.range_aux (S m) cur) = count_from cur m.
Proof.
  induction m as [|m IH]; intros cur.
  - assert (R : hydra.core.lib.math.range_aux 1 cur = [cur]) by reflexivity. rewrite R. cbn [List.filter count_from].
    replace (cur + Z.of_nat 0 - 1) with (cur - 1) by lia. destruct (Z.gtb cur (cur - 1)) eqn:E; cbn [negb]; [reflexivity|].
    rewrite Z.gtb_ltb in E. apply Z.ltb_ge in E. lia.
  - assert (R : hydra.core.lib.math.range_aux (S (S m)) cur = cur :: hydra.core.lib.math.range_aux (S m) (cur + 1)) by reflexivity. rewrite R.
    cbn [List.filter count_from].
    destruct (Z.gtb cur (cur + Z.of_nat (S m) - 1)) eqn:E.
    + rewrite Z.gtb_ltb in E. apply Z.ltb_lt in E. lia.
    + cbn [negb]. f_equal. rewrite <- IH. apply List.filter_ext. intros a. f_equal. f_equal. lia.
Qed.

Lemma indices_count : forall m, indices (Z.of_nat m) = count_from 1 m.
Proof.
  intros m. unfold indices, hydra.core.lib.lists.filter, hydra.core.lib.math.range, hydra.core.lib.math.add, hydra.core.lib.logic.not.
  replace (Z.of_nat m + 1 - 1 + 1) with (Z.of_nat (S m)) by lia.
  assert (Hl : Z.leb (Z.of_nat (S m)) 0 = false) by (apply Z.leb_gt; lia). rewrite Hl. rewrite Nat2Z.id.
  rewrite <- (range_aux_filter m 1). apply List.filter_ext. intros a. rewrite gtZ_spec. f_equal. f_equal. lia.
Qed.

(* the input the call carries in place k, left out where it carries none *)
Definition carried_at (ins : list Input) (k : Z) : Input :=
  match hydra.core.lib.lists.at_ (k - 1) ins with Some i => i | None => Input_LeftOut tt end.

Lemma carried_shift : forall ins k, 1 <= k -> carried_at ins (k + 1) = carried_at (List.tl ins) k.
Proof.
  intros ins k Hk. unfold carried_at, hydra.core.lib.lists.at_. replace (k + 1 - 1) with k by lia.
  assert (Hk1 : Z.ltb (k - 1) 0 = false) by (apply Z.ltb_ge; lia). rewrite Hk1.
  assert (Hk0 : Z.ltb k 0 = false) by (apply Z.ltb_ge; lia). rewrite Hk0.
  destruct ins as [|i r]; simpl; [destruct (Z.to_nat k), (Z.to_nat (k - 1)); reflexivity|].
  replace (Z.to_nat k) with (S (Z.to_nat (k - 1))) by lia. reflexivity.
Qed.

Lemma map_carried_shift : forall m ins k, 1 <= k ->
  List.map (carried_at ins) (count_from (k + 1) m) = List.map (carried_at (List.tl ins)) (count_from k m).
Proof.
  induction m as [|m IH]; intros ins k Hk; simpl; [reflexivity|].
  rewrite (carried_shift ins k Hk). f_equal. replace (k + 1 + 1) with ((k + 1) + 1) by lia. apply (IH ins (k + 1)). lia.
Qed.

Lemma carried_head : forall ins, carried_at ins 1 = match ins with i :: _ => i | [] => Input_LeftOut tt end.
Proof. intros [|i r]; reflexivity. Qed.

Lemma inputs_have_count : forall signature ins,
  List.map (carried_at ins) (count_from 1 (List.length signature)) = inputs_have signature ins.
Proof.
  induction signature as [|s more IH]; intros ins; simpl; [reflexivity|].
  rewrite carried_head. destruct ins as [|i r]; simpl.
  - f_equal. rewrite <- (IH []). change (1 + 1) with 2.
    pose proof (map_carried_shift (List.length more) [] 1 ltac:(lia)) as H. simpl in H. exact H.
  - f_equal. rewrite <- (IH r). change (1 + 1) with 2.
    exact (map_carried_shift (List.length more) (i :: r) 1 ltac:(lia)).
Qed.

(* Input 3: the inputs a call has are the interpreter's `callInputs` *)
Lemma callInputs_eq : forall a ins, callInputs a ins = inputs_have (actDecl_ins a) ins.
Proof.
  intros a ins. unfold callInputs, hydra.core.lib.lists.map, hydra.core.lib.lists.length. rewrite indices_count.
  rewrite <- (inputs_have_count (actDecl_ins a) ins). apply List.map_ext. intros k.
  unfold carried_at, hydra.core.lib.optionals.match_. reflexivity.
Qed.
Print Assumptions callInputs_eq.

(* ------------------------------------------------------------------------------------------------ a rule that names an answer for an input (Input 8, Input 10) *)
(* "A specification that states another answer for a blank input keeps it" (Input 8); "IF an input of a call is malformed AND no rule of the action's
   specification names another answer for the input" (Input 10). A rule names an answer for an input where its condition is said of the input alone:
   `the input EQUALS blank`, or `the input EXCEEDS a bound`, either by itself or as one alternative of an OR. A comparison joined to others by AND names
   nothing (Input 8 and Input 10 stand for the calls it leaves). *)
Definition part_cmp (p : Prt) : list Cmp := match p with Prt_PCmp m => [m] | _ => [] end.
Definition alone_cmps (c : Cond) : list Cmp :=
  match c with
  | Cond_COne p => part_cmp p
  | Cond_COr x => flat_map part_cmp (cOrArgs_prt x :: List.map (fun d => match d with PrtO_PrtOOf p => p end) (cOrArgs_prto x))
  | _ => []
  end.

Lemma nameCmps_alone : forall c, nameCmps c = alone_cmps c.
Proof.
  intros [p|x|x]; [|reflexivity|].
  - destruct p; reflexivity.
  - unfold nameCmps, alone_cmps. cbv beta iota. change (hydra.core.lib.lists.bind _ _) with (flat_map partNameCmps (condParts (Cond_COr x))). 
    apply flat_map_ext. intros p. destruct p; reflexivity.
Qed.

(* the comparison says: the input named n EQUALS blank (blank = true), or the input named n EXCEEDS a bound (blank = false) *)
Definition names_answer_m (blank : bool) (n : string) (m : Cmp) : bool :=
  match m with
  | Cmp_CmpOf x =>
      match cmpOfArgs_val x with
      | Val_VRef r => String.eqb (refName r) n &&
                      match cmpOfArgs_op x, cmpOfArgs_val2 x with
                      | Op_OEq _, Val_VBlank _ => blank
                      | Op_OExc _, Val_VBound _ => negb blank
                      | _, _ => false
                      end
      | _ => false
      end
  | Cmp_CLat _ => false      (* a comparison no run gives a meaning yet names no answer *)
  end.

(* the conditions of the action's refusal rules *)
Definition refusal_conds (cx : Ctx) : list Cond :=
  List.flat_map (fun ru => match ru with
                           | Rule_PRun (Run_RDo x) =>
                               if String.eqb (rDoArgs_a x) (actDecl_name (ctx_act cx))
                               then match rDoArgs_eff x, rDoArgs_cnd x with Eff_ERefuse _, Cnd_CIf c => [c] | _, _ => [] end
                               else []
                           | _ => []
                           end) (ctx_rules cx).

Definition answer_named (cx : Ctx) (n : string) (blank : bool) : bool :=
  existsb (fun c => existsb (names_answer_m blank n) (alone_cmps c)) (refusal_conds cx).

Lemma existsb_flat_map' : forall {A B} (f : B -> bool) (g : A -> list B) (xs : list A),
  existsb f (List.flat_map g xs) = existsb (fun x => existsb f (g x)) xs.
Proof. intros A B f g xs. induction xs as [|x xs IH]; simpl; [reflexivity|]. rewrite existsb_app, IH. reflexivity. Qed.

Lemma cmpSays_eq : forall m n blank, cmpSays m n blank = names_answer_m blank n m.
Proof.
  intros [x| ] n blank; [| reflexivity]. unfold cmpSays, names_answer_m, hydra.core.lib.logic.and, hydra.core.lib.logic.not.
  destruct (cmpOfArgs_val x); try reflexivity. rewrite eqStr_spec.
  destruct (cmpOfArgs_op x), (cmpOfArgs_val2 x); simpl; destruct (String.eqb (refName r) n); simpl; try reflexivity;
    destruct blank; reflexivity.
Qed.

Lemma named_eq : forall cx n blank, named cx n blank = answer_named cx n blank.
Proof.
  intros cx n blank. unfold named, answer_named.
  change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b.
  rewrite any_b_map, bind_refusalRules. unfold refusal_conds. repeat rewrite existsb_flat_map'. apply existsb_congr. intros ru. destruct ru as [u|c|c|c|c]; try reflexivity. destruct u as [x].
  destruct (String.eqb (rDoArgs_a x) (actDecl_name (ctx_act cx))); [|reflexivity]. destruct (rDoArgs_eff x); try reflexivity. destruct (rDoArgs_cnd x) as [u|c]; [reflexivity|].
  unfold cndNameCmps. simpl. rewrite orb_false_r, nameCmps_alone. apply existsb_congr. intros m. apply cmpSays_eq.
Qed.
Print Assumptions named_eq.

(* ------------------------------------------------------------------------------------------------ an input over its cap (Input 1, Input 2) *)
(* "Term over a cap: of a value, that the value's length EXCEEDS the cap. An input over its cap is malformed (Input 1)." The cap of an input is the
   page's one bound where the page declares one (Input 2: every cap has a default); where it declares several, a rule names the bound for the input:
   `the input EXCEEDS bound k`. *)
Definition length_of (cx : Ctx) (t : string) : Z := host_length (ctx_host cx) t.

Definition page_cap_exceeded (cx : Ctx) (t : string) : bool :=
  Nat.eqb (List.length (decls_bounds (ctx_decls cx))) 1 &&
  match List.hd_error (host_bounds (ctx_host cx)) with Some cap => Z.gtb (length_of cx t) cap | None => false end.

(* the bound a value names holds, and the text is longer than it *)
Definition exceeds_named_bound (cx : Ctx) (m : Cmp) (t : string) : bool :=
  match m with
  | Cmp_CmpOf x => match cmpOfArgs_val2 x with
                   | Val_VBound w => match operandOf cx (Val_VBound w) with Operand_Bound b => Z.gtb (length_of cx t) b | _ => false end
                   | _ => false
                   end
  | Cmp_CLat _ => false
  end.

Definition over_cap_m (cx : Ctx) (n : string) (t : string) : bool :=
  page_cap_exceeded cx t ||
  existsb (fun c => existsb (fun m => names_answer_m false n m && exceeds_named_bound cx m t) (alone_cmps c)) (refusal_conds cx).

(* Input 1, Input 3: an input is malformed where it is no string, is malformed by the host's judgment, or is over its cap. `n` is the constant the
   input is named by. *)
Definition bad_input_m (cx : Ctx) (n : string) (i : Input) : bool :=
  match i with
  | Input_NotText _ => true
  | Input_LeftOut _ => false      (* an input left out is not malformed (Input 1); it is blank *)
  | Input_Text t => host_isMalformed (ctx_host cx) t || over_cap_m cx n t
  end.

Lemma cmp_says_cap_holds : forall cx n t m, inputOf cx n = Some (Input_Text t) -> names_answer_m false n m = true ->
  cmpHolds cx m = exceeds_named_bound cx m t.
Proof.
  intros cx n t [x| ] Hin Hn; [| discriminate Hn]. unfold names_answer_m in Hn.
  destruct (cmpOfArgs_val x) as [r| | | |] eqn:Ev; try discriminate.
  destruct (cmpOfArgs_op x) eqn:Eo; destruct (cmpOfArgs_val2 x) eqn:Ev2; simpl in Hn; try (rewrite andb_false_r in Hn; discriminate);
    try (destruct (String.eqb (refName r) n); discriminate).
  apply andb_prop in Hn. destruct Hn as [Hr _]. apply String.eqb_eq in Hr.
  unfold cmpHolds, exceeds_named_bound. rewrite Ev, Eo, Ev2. cbn zeta iota.
  assert (Hl : operandOf cx (Val_VRef r) = Operand_Text t) by (cbn; unfold refOperand, operandOfInput; rewrite Hr, Hin; reflexivity).
  rewrite Hl. unfold exceedsOp. cbn iota. destruct (operandOf cx (Val_VBound s)); try reflexivity.
  unfold length_of. rewrite gtZ_spec. reflexivity.
Qed.

Lemma overCap_eq : forall cx n t, inputOf cx n = Some (Input_Text t) -> overCap cx n t = over_cap_m cx n t.
Proof.
  intros cx n t Hin. unfold overCap, over_cap_m, page_cap_exceeded, oneBound, hydra.core.lib.logic.or, hydra.core.lib.logic.and.
  f_equal.
  - f_equal.
    + unfold eqZ, isZero. unfold hydra.core.lib.math.sub, hydra.core.lib.math.div, hydra.core.lib.optionals.isNone, hydra.core.lib.lists.length.
      destruct (Nat.eqb (List.length (decls_bounds (ctx_decls cx))) 1) eqn:E.
      * apply Nat.eqb_eq in E. rewrite E. reflexivity.
      * simpl. destruct (Z.of_nat (List.length (decls_bounds (ctx_decls cx))) - 1) eqn:E2; [|reflexivity|reflexivity].
        exfalso. apply Nat.eqb_neq in E. lia.
    + unfold hydra.core.lib.lists.head. destruct (host_bounds (ctx_host cx)) as [|cap bs]; simpl; [reflexivity|]. rewrite gtZ_spec. reflexivity.
  - change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b.
    rewrite any_b_map, bind_refusalRules. unfold refusal_conds. repeat rewrite existsb_flat_map'.
    apply existsb_congr. intros ru. destruct ru as [u|c|c|c|c]; try reflexivity. destruct u as [x].
    destruct (String.eqb (rDoArgs_a x) (actDecl_name (ctx_act cx))); [|reflexivity]. destruct (rDoArgs_eff x); try reflexivity. destruct (rDoArgs_cnd x) as [u|c]; [reflexivity|].
    unfold cndNameCmps. simpl. rewrite orb_false_r, nameCmps_alone. apply existsb_congr. intros m. rewrite cmpSays_eq.
    destruct (names_answer_m false n m) eqn:En; [|reflexivity].
    unfold hydra.core.lib.logic.and. rewrite (cmp_says_cap_holds cx n t m Hin En). reflexivity.
Qed.

(* Input 1, Input 3: an input that is bad is the interpreter's `inputBad`, the input being the one the constant names *)
Lemma inputBad_eq : forall cx n i, inputOf cx n = Some i -> inputBad cx n i = bad_input_m cx n i.
Proof.
  intros cx n [t|u|u] Hin; unfold inputBad, bad_input_m; [|reflexivity|reflexivity].
  unfold hydra.core.lib.logic.or. rewrite (overCap_eq cx n t Hin). reflexivity.
Qed.
Print Assumptions inputBad_eq.

(* ------------------------------------------------------------------------------------------------ what the contract refuses (Input 3, 8, 10) *)
(* "Input 3: An untyped input MUST carry a string."; "Input 10: IF an input of a call is malformed AND no rule of the action's specification names
   another answer for the input THEN the action MUST answer invalid-request."; "Input 8: A required input left blank answers invalid-request ... A
   specification that states another answer for a blank input keeps it in place of this one." The contract refuses the call (with invalid-request,
   at the place the action's refuses line gives it) where some input k of the call is
     - no string (Input 3), or
     - malformed by the host's judgment, with no rule naming another answer (Input 10; a rule that names an answer for a malformed input is no rule
       of the contract's: the interpreter takes the host's judgment of malformed to be refused outright), or
     - over the page's one cap, with no rule naming an answer for the input over its cap (Input 10), or
     - blank or left out, with no rule naming an answer for the input blank (Input 8), unless the signature marks the input optional: "A required
       input left blank answers invalid-request" speaks of the required inputs alone (Input 8), so an optional input blank or left out is no refusal.
   An input left out is blank (GRACE-lang Term blank): it is no string that is malformed (Input 1), and it is refused as a blank one is. `o` says the
   signature marks the input optional (`optional_at`). *)
Definition refuses_input_m (cx : Ctx) (o : bool) (n : string) (i : Input) : bool :=
  match i with
  | Input_NotText _ => true
  | Input_LeftOut _ => negb o && negb (answer_named cx n true)
  | Input_Text t =>
      host_isMalformed (ctx_host cx) t ||
      (page_cap_exceeded cx t && negb (answer_named cx n false)) ||
      (host_isBlank (ctx_host cx) t && negb o && negb (answer_named cx n true))
  end.

(* the signature marks the k-th input optional (`optional`, the mark MkSnakeOpt, kept in the action's declaration) *)
Definition optional_at (cx : Ctx) (k : Z) : bool :=
  match hydra.core.lib.lists.at_ (k - 1) (actDecl_opts (ctx_act cx)) with Some o => o | None => false end.

(* the constant the k-th input of the action is named by *)
Definition input_const (cx : Ctx) (k : Z) : string := "inp_" ++ actDecl_no (ctx_act cx) ++ "_" ++ hydra.core.lib.literals.printInt32 k.

(* some input, counted from k, is refused *)
Fixpoint any_from (f : Z -> Input -> bool) (k : Z) (ins : list Input) : bool :=
  match ins with
  | [] => false
  | i :: rest => f k i || any_from f (k + 1) rest
  end.

Definition contract_refuses_m (cx : Ctx) : bool :=
  any_from (fun k i => refuses_input_m cx (optional_at cx k) (input_const cx k) i) 1 (ctx_inputs cx).

Lemma any_b_zip : forall (f g : Z -> Input -> bool) ins k, (forall k i, f k i = g k i) ->
  any_b (hydra.core.lib.lists.zipWith f (count_from k (List.length ins)) ins) = any_from g k ins.
Proof.
  intros f g ins. induction ins as [|i r IH]; intros k H; simpl; [reflexivity|].
  assert (C : forall x xs, any_b (x :: xs) = x || any_b xs) by (intros x xs; rewrite !any_b_existsb; reflexivity).
  rewrite C, (IH (k + 1) H), (H k i). reflexivity.
Qed.

Lemma append_nil_s : forall s : string, (s ++ "")%string = s.
Proof. induction s as [|c s IH]; simpl; [reflexivity|]; rewrite IH; reflexivity. Qed.

Lemma optionalAt_eq : forall cx k, optionalAt cx k = optional_at cx k.
Proof. intros cx k. unfold optionalAt, optional_at. reflexivity. Qed.

Lemma input_const_concat : forall cx k, hydra.core.lib.strings.concat ["inp_"; actDecl_no (ctx_act cx); "_"; hydra.core.lib.literals.printInt32 k] = input_const cx k.
Proof.
  intros cx k. unfold input_const, hydra.core.lib.strings.concat. simpl. rewrite ?append_assoc_s. simpl. rewrite ?append_nil_s. reflexivity.
Qed.

Lemma contractRefuses_eq : forall cx, contractRefuses cx = contract_refuses_m cx.
Proof.
  intros cx. unfold contractRefuses, contract_refuses_m. unfold hydra.core.lib.lists.length. rewrite indices_count.
  change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b.
  apply any_b_zip. intros k i.
  destruct i as [t|u|u]; [| reflexivity |].
  - unfold refuses_input_m, input_const, hydra.core.lib.logic.or, hydra.core.lib.logic.and, hydra.core.lib.logic.not, page_cap_exceeded, oneBound.
    rewrite optionalAt_eq, !named_eq.
    assert (E : hydra.core.lib.strings.concat ["inp_"; actDecl_no (ctx_act cx); "_"; hydra.core.lib.literals.printInt32 k]
                = ("inp_" ++ actDecl_no (ctx_act cx) ++ "_" ++ hydra.core.lib.literals.printInt32 k)%string).
    { unfold hydra.core.lib.strings.concat. simpl. rewrite ?append_assoc_s. simpl. rewrite ?append_nil_s. reflexivity. }
    unfold hydra.core.lib.lists.cons_, hydra.core.lib.optionals.match_. rewrite E.
    assert (Hn : (eqZ (hydra.core.lib.lists.length (decls_bounds (ctx_decls cx))) 1) = Nat.eqb (List.length (decls_bounds (ctx_decls cx))) 1).
    { unfold eqZ, isZero, hydra.core.lib.math.sub, hydra.core.lib.math.div, hydra.core.lib.optionals.isNone, hydra.core.lib.lists.length.
      destruct (Nat.eqb (List.length (decls_bounds (ctx_decls cx))) 1) eqn:E1.
      - apply Nat.eqb_eq in E1. rewrite E1. reflexivity.
      - destruct (Z.of_nat (List.length (decls_bounds (ctx_decls cx))) - 1) eqn:E2; [|reflexivity|reflexivity].
        exfalso. apply Nat.eqb_neq in E1. lia. }
    rewrite Hn. unfold hydra.core.lib.lists.head.
    generalize (answer_named cx ("inp_" ++ actDecl_no (ctx_act cx) ++ "_" ++ hydra.core.lib.literals.printInt32 k) false) as a1.
    generalize (answer_named cx ("inp_" ++ actDecl_no (ctx_act cx) ++ "_" ++ hydra.core.lib.literals.printInt32 k) true) as a2.
    intros a1 a2. unfold length_of.
    destruct (host_bounds (ctx_host cx)) as [|cap bs]; cbn; [|rewrite gtZ_spec];
      destruct (host_isMalformed (ctx_host cx) t), (Nat.eqb (List.length (decls_bounds (ctx_decls cx))) 1), a1, a2, (host_isBlank (ctx_host cx) t), (optional_at cx k); try reflexivity;
      destruct (Z.gtb (host_length (ctx_host cx) t) cap); reflexivity.
  - (* an input left out is blank: refused unless the signature marks it optional or a rule names an answer for a blank one (Input 8) *)
    unfold refuses_input_m, hydra.core.lib.logic.and, hydra.core.lib.logic.not.
    unfold hydra.core.lib.lists.cons_. rewrite optionalAt_eq, input_const_concat, named_eq.
    fold (input_const cx k). destruct (optional_at cx k), (answer_named cx (input_const cx k) true); reflexivity.
Qed.
Print Assumptions contractRefuses_eq.

(* What the second reading says of an input left out, and of the mark `optional` (Input 3, Input 8): a place the call carries nothing in is left out; a
   left-out input is not bad (Input 1 speaks of an input that is malformed or over its cap); it is refused as a blank one is, unless the signature marks
   it optional or a rule names an answer for a blank input; and an optional input that is blank, left out or a text the host calls blank, is no refusal. *)
Lemma inputs_have_left_out : forall signature, inputs_have signature [] = List.map (fun _ => Input_LeftOut tt) signature.
Proof. induction signature as [|w more IH]; simpl; [reflexivity|]. rewrite IH. reflexivity. Qed.

Lemma left_out_not_bad : forall cx n u, bad_input_m cx n (Input_LeftOut u) = false.
Proof. reflexivity. Qed.

Lemma left_out_refused_unless_named : forall cx n u, refuses_input_m cx false n (Input_LeftOut u) = negb (answer_named cx n true).
Proof. reflexivity. Qed.

Lemma optional_left_out_not_refused : forall cx n u, refuses_input_m cx true n (Input_LeftOut u) = false.
Proof. reflexivity. Qed.

Lemma optional_blank_not_refused : forall cx n t, host_isMalformed (ctx_host cx) t = false -> page_cap_exceeded cx t = false ->
  refuses_input_m cx true n (Input_Text t) = false.
Proof. intros cx n t Hm Hc. unfold refuses_input_m. rewrite Hm, Hc. simpl. destruct (host_isBlank (ctx_host cx) t); reflexivity. Qed.

Lemma required_blank_refused_unless_named : forall cx n t, host_isMalformed (ctx_host cx) t = false -> page_cap_exceeded cx t = false -> host_isBlank (ctx_host cx) t = true ->
  refuses_input_m cx false n (Input_Text t) = negb (answer_named cx n true).
Proof. intros cx n t Hm Hc Hb. unfold refuses_input_m. rewrite Hm, Hc, Hb. reflexivity. Qed.


(* ------------------------------------------------------------------------------------------------ the input a record's key is spelled as *)
(* the constant of an input names it: no two places of the call have one constant (the number is printed in decimal) *)
Lemma sis_case : forall d : Decimal.signed_int, exists e, DecimalString.NilZero.int_of_string (DecimalString.NilZero.string_of_int d) = Some e /\ Z.of_int e = Z.of_int d.
Proof.
  intros d. destruct (Decimal.signed_int_eq_dec d (Decimal.Pos Decimal.Nil)) as [H|H]; [|destruct (Decimal.signed_int_eq_dec d (Decimal.Neg Decimal.Nil)) as [H2|H2]].
  - subst. eexists. split; [apply DecimalString.NilZero.isi_posnil|reflexivity].
  - subst. eexists. split; [apply DecimalString.NilZero.isi_negnil|reflexivity].
  - eexists. split; [apply DecimalString.NilZero.isi; assumption|reflexivity].
Qed.
Lemma printInt32_inj : forall a b, hydra.core.lib.literals.printInt32 a = hydra.core.lib.literals.printInt32 b -> a = b.
Proof.
  intros a b H. unfold hydra.core.lib.literals.printInt32 in H.
  destruct (sis_case (Z.to_int a)) as [e [He1 He2]]. destruct (sis_case (Z.to_int b)) as [f [Hf1 Hf2]].
  rewrite H in He1. rewrite He1 in Hf1. injection Hf1 as <-.
  rewrite (DecimalZ.of_to a) in He2. rewrite (DecimalZ.of_to b) in Hf2. congruence.
Qed.
Print Assumptions printInt32_inj.

Lemma append_cancel_l_s : forall p a b : string, (p ++ a)%string = (p ++ b)%string -> a = b.
Proof. induction p as [|c p IH]; simpl; [auto|]. intros a b H. injection H as H. apply IH, H. Qed.

Lemma input_const_inj : forall cx j k, String.eqb (input_const cx j) (input_const cx k) = true -> j = k.
Proof.
  intros cx j k H. apply String.eqb_eq in H. unfold input_const in H.
  rewrite <- (append_assoc_s "inp_" (actDecl_no (ctx_act cx))) in H. rewrite <- (append_assoc_s ("inp_" ++ actDecl_no (ctx_act cx))%string "_") in H.
  rewrite <- (append_assoc_s "inp_" (actDecl_no (ctx_act cx))) in H. rewrite <- (append_assoc_s ("inp_" ++ actDecl_no (ctx_act cx))%string "_") in H.
  apply append_cancel_l_s in H. apply printInt32_inj in H. exact H.
Qed.

Lemma lists_find_eq : forall (A : Type) (p : A -> bool) l, hydra.core.lib.lists.find p l = List.find p l.
Proof. intros A p l. induction l as [|x l IH]; simpl; [reflexivity|]. destruct (p x); [reflexivity|]. exact IH. Qed.

(* the interpreter finds the input a constant names by counting, as the k-th input is found by its place *)
Lemma inputOf_const : forall cx k i, hydra.core.lib.lists.at_ (k - 1) (ctx_inputs cx) = Some i -> inputOf cx (input_const cx k) = Some i.
Proof.
  intros cx k i H. unfold inputOf, hydra.core.lib.optionals.match_. rewrite lists_find_eq.
  assert (Hk : 1 <= k <= hydra.core.lib.lists.length (ctx_inputs cx)).
  { unfold hydra.core.lib.lists.at_ in H. destruct (Z.ltb (k - 1) 0) eqn:E; [discriminate|]. apply Z.ltb_ge in E.
    unfold hydra.core.lib.lists.length. assert (Hn : (Z.to_nat (k - 1) < List.length (ctx_inputs cx))%nat).
    { revert H. generalize (Z.to_nat (k - 1)) as n. generalize (ctx_inputs cx) as l. induction l as [|x l IH]; intros n H; [destruct n; simpl in H; discriminate|].
      destruct n as [|n]; simpl in *; [lia|]. specialize (IH n H). lia. }
    lia. }
  assert (Hin : In k (indices (hydra.core.lib.lists.length (ctx_inputs cx)))) by (apply indices_spec; lia).
  match goal with |- context [match List.find ?f ?l with _ => _ end] => destruct (List.find f l) as [j|] eqn:Ef end.
  - apply List.find_some in Ef. destruct Ef as [_ Ej]. rewrite eqStr_spec in Ej.
    assert (Hj : j = k).
    { apply input_const_inj with cx.
      replace (input_const cx j) with (hydra.core.lib.strings.concat2 (hydra.core.lib.strings.concat (hydra.core.lib.lists.cons_ "inp_" (hydra.core.lib.lists.cons_ (actDecl_no (ctx_act cx)) (hydra.core.lib.lists.cons_ "_" [])))) (hydra.core.lib.literals.printInt32 j)); [exact Ej|].
      unfold input_const, hydra.core.lib.strings.concat2, hydra.core.lib.strings.concat, hydra.core.lib.lists.cons_. simpl. rewrite ?append_nil_s, ?append_assoc_s. reflexivity. }
    subst j. exact H.
  - exfalso. pose proof (find_none_all _ _ Ef k Hin) as Hf. cbv beta in Hf. rewrite eqStr_spec in Hf.
    assert (Hk2 : String.eqb (hydra.core.lib.strings.concat2 (hydra.core.lib.strings.concat (hydra.core.lib.lists.cons_ "inp_" (hydra.core.lib.lists.cons_ (actDecl_no (ctx_act cx)) (hydra.core.lib.lists.cons_ "_" [])))) (hydra.core.lib.literals.printInt32 k)) (input_const cx k) = true).
    { unfold input_const, hydra.core.lib.strings.concat2, hydra.core.lib.strings.concat, hydra.core.lib.lists.cons_. simpl. rewrite ?append_nil_s, ?append_assoc_s. apply eqb_reflx_str. }
    rewrite Hk2 in Hf. discriminate.
Qed.

(* the input spelled as the key of record r, where the call has one, is bad (Input 1, Input 3, Input 10) *)
Definition key_bad_m (cx : Ctx) (r : string) : bool :=
  match keyIndex cx r with
  | Some k => match hydra.core.lib.lists.at_ (k - 1) (ctx_inputs cx) with Some i => bad_input_m cx (input_const cx k) i | None => false end
  | None => false
  end.

Lemma keyBad_eq : forall cx r, keyBad cx r = key_bad_m cx r.
Proof.
  intros cx r. unfold keyBad, key_bad_m, hydra.core.lib.optionals.match_, hydra.core.lib.math.sub. destruct (keyIndex cx r) as [k|]; [|reflexivity].
  destruct (hydra.core.lib.lists.at_ (k - 1) (ctx_inputs cx)) as [i|] eqn:Ei; [|reflexivity].
  assert (E : hydra.core.lib.strings.concat ["inp_"; actDecl_no (ctx_act cx); "_"; hydra.core.lib.literals.printInt32 k] = input_const cx k).
  { unfold input_const, hydra.core.lib.strings.concat. simpl. rewrite ?append_nil_s, ?append_assoc_s. reflexivity. }
  unfold hydra.core.lib.lists.cons_. rewrite E. apply inputBad_eq. apply inputOf_const. exact Ei.
Qed.
Print Assumptions keyBad_eq.

(* a value no run gives a meaning yet, and now, are no blank: now is its text, where it is not blank, or nothing *)
Lemma vlat_not_blank : forall cx m, isBlankOp cx (operandOf cx (Val_VLat m)) = false.
Proof.
  intros cx m. unfold operandOf. cbn. destruct m; try reflexivity.
  - unfold hydra.core.lib.optionals.match_. destruct (memWord cx s) as [w|]; [|reflexivity]. unfold hydra.core.lib.logic.ifElse.
    destruct (host_isBlank (ctx_host cx) w) eqn:Ew; [reflexivity|]. unfold isBlankOp. cbn. exact Ew.
  - unfold hydra.core.lib.optionals.match_. destruct (ctx_now cx) as [t|]; [|reflexivity]. unfold hydra.core.lib.logic.ifElse.
    destruct (host_isBlank (ctx_host cx) t) eqn:Et; [reflexivity|]. unfold isBlankOp. cbn. exact Et.
Qed.
Print Assumptions vlat_not_blank.
